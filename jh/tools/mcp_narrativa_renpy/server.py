#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP de narrativa para proyectos Ren'Py (JH / Braviestale).

Servidor MCP local por stdio, SOLO LECTURA. No modifica ningún archivo.
Indexa los scripts `.rpy` de un proyecto Ren'Py y expone herramientas para
revisar la narrativa completa: etiquetas huérfanas, saltos rotos, banderas
muertas, contenido oculto tras compuertas de campaña/demo, revelación de
nombres, estadísticas de diálogo y un informe agregado de propuestas.

Uso: lo arranca OpenCode como servidor MCP local (ver registro en
~/.config/opencode/opencode.jsonc). También puede probarse a mano:

    echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 server.py

Proyecto por defecto: variable de entorno RENPY_PROJECT o /home/gerardo/Desktop/btm/jh
"""
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import auditoria  # módulo hermano, solo lectura
    _AUDITORIA_ERROR = None
except Exception as _exc:  # noqa: BLE001
    auditoria = None
    _AUDITORIA_ERROR = str(_exc)

DEFAULT_PROJECT = os.environ.get("RENPY_PROJECT", "/home/gerardo/Desktop/btm/jh")
SERVER_NAME = "renpy-narrativa"
SERVER_VERSION = "1.1.0"
PROTOCOL_VERSION = "2025-06-18"

# ─────────────────────────────────────────────────────────────────────────────
# Carga y análisis
# ─────────────────────────────────────────────────────────────────────────────


def _leer(path):
    with open(path, "r", encoding="utf-8-sig", errors="replace") as fh:
        return fh.read()


def _sin_comentario(linea):
    """Quita un ``#`` que no esté dentro de comillas."""
    salida = []
    comilla = None
    i = 0
    while i < len(linea):
        c = linea[i]
        if comilla:
            salida.append(c)
            if c == "\\" and i + 1 < len(linea):
                salida.append(linea[i + 1])
                i += 2
                continue
            if c == comilla:
                comilla = None
        else:
            if c in "\"'":
                comilla = c
                salida.append(c)
            elif c == "#":
                break
            else:
                salida.append(c)
        i += 1
    return "".join(salida)


def _sin_texto(linea):
    """Sustituye literales de cadena por ``""`` para no confundirlos con código."""
    return re.sub(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'', '""', linea)


def cargar_scripts(raiz):
    """Devuelve {ruta_relativa: texto} de todos los .rpy del proyecto."""
    game = os.path.join(raiz, "game")
    base = game if os.path.isdir(game) else raiz
    scripts = {}
    for dirpath, dirnames, filenames in os.walk(base):
        # Omitir carpetas de trabajo pesadas/irrelevantes.
        dirnames[:] = [d for d in dirnames if d not in ("tl", "cache", "saves", "images", "audio", "tools")]
        for name in filenames:
            if name.endswith(".rpy"):
                full = os.path.join(dirpath, name)
                scripts[os.path.relpath(full, raiz)] = _leer(full)
    return scripts


# Acepta etiquetas indentadas (Ren'Py permite `label` dentro de bloques `if`).
RE_LABEL = re.compile(r"(?m)^\s*label\s+([A-Za-z_][\w.]*)\s*(?:\([^)]*\))?\s*:")
RE_DEFINE = re.compile(r"(?m)^\s*define\s+([A-Za-z_][\w.]*)\s*=\s*([A-Za-z_][\w.]*)\s*\((.*)")
RE_CHARNAME = re.compile(r"""\(\s*(?:"([^"]*)"|'([^']*)')""")
RE_JUMP = re.compile(r"(?m)(?<![\w.])jump\s+([A-Za-z_][\w.]*)")
RE_CALL = re.compile(r"(?m)(?<![\w.])call\s+([A-Za-z_][\w.]*)")
RE_IMAGE_DEF = re.compile(r"(?m)^\s*image\s+([\w.]+(?:\s+[\w.]+)*)\s*=")
RE_MENU = re.compile(r"(?m)^\s*menu\b[^\n]*:")
RE_DIALOGO = re.compile(r"""(?m)^\s{4,}([A-Za-z_][\w.]*)\s+(?:"|')((?:[^"\\]|\\.)*)""")
RE_FLAGS_W = re.compile(r"""(?:store\.)?flags\s*\[\s*["']([^"']+)["']\s*\]\s*(?:[+\-*/]?=)""")
RE_FLAGS_SETDEFAULT = re.compile(r"""(?:store\.)?flags\.setdefault\s*\(\s*["']([^"']+)["']""")
RE_FLAGS_R = re.compile(r"""(?:store\.)?flags(?:\[|\.get\()\s*["']([^"']+)["']""")
RE_FLAGS_ANY = re.compile(r"""(?:store\.)?flags\s*(?:\[|\.get\(|\.setdefault\()""")
RE_FLAGMAP = re.compile(r"""["']flag["']\s*:\s*["']([^"']+)["']""")
RE_STRINGS = re.compile(r"""["']([^"'\n]{2,80})["']""")
RE_DEFAULT_FLAGS_INI = re.compile(r"(?m)^\s*default\s+flags\s*=\s*\{")


def _fragmentos_dinamicos(scripts):
    """Literales que forman parte de claves de bandera construidas (prefijo/sufijo).

    Ej.: flags["prueba_don_punto_"+elemento]  ->  fragmento 'prueba_don_punto_'
         flags[pid+"_muerto"]                 ->  fragmento '_muerto'
    """
    frags = set()
    for texto in scripts.values():
        for ln in texto.splitlines():
            if "flags" in ln and ("+" in ln or "%" in ln):
                for m in RE_STRINGS.finditer(ln):
                    literal = m.group(1)
                    frags.add(literal)
                    frags.add(literal.strip("_"))
                    frags.add(literal.rstrip("_"))
    return {f for f in frags if f}


def _banderas_declaradas(scripts):
    """Claves del bloque `default flags = { ... }` (inicializadas, no huérfanas)."""
    declaradas = set()
    for texto in scripts.values():
        m = RE_DEFAULT_FLAGS_INI.search(texto)
        if not m:
            continue
        resto = texto[m.end():]
        bloque = []
        for ln in resto.splitlines():
            if ln.strip() == "}" or ln.strip().startswith("}"):
                break
            bloque.append(ln)
        for ln in bloque:
            mm = re.match(r"""\s*["']([^"']+)["']\s*:""", ln)
            if mm:
                declaradas.add(mm.group(1))
    return declaradas


def span_labels(texto):
    """Devuelve [(nombre, linea_inicio, linea_fin, texto_span)]."""
    lineas = texto.splitlines()
    marcas = []
    for i, ln in enumerate(lineas):
        m = RE_LABEL.match(ln)
        if m:
            marcas.append((m.group(1), i))
    spans = []
    for idx, (nombre, ini) in enumerate(marcas):
        fin = marcas[idx + 1][1] if idx + 1 < len(marcas) else len(lineas)
        spans.append((nombre, ini + 1, fin, "\n".join(lineas[ini:fin])))
    return spans


def indexar(raiz):
    scripts = cargar_scripts(raiz)
    labels = {}                       # nombre -> [(archivo, linea)]
    labels_span = []                  # (archivo, nombre, ini, fin, span)
    jumps = []                        # (archivo, linea, destino, tipo)
    chars = []                        # (archivo, linea, var, tipo, nombre)
    images = set()
    menus = 0
    dialogos = defaultdict(lambda: {"lineas": 0, "palabras": 0})
    flags_w = defaultdict(list)
    flags_r = defaultdict(list)
    todas_flags_literales = set()

    for archivo in sorted(scripts):
        texto = scripts[archivo]
        lineas = texto.splitlines()
        for nombre, ini, fin, span in span_labels(texto):
            labels.setdefault(nombre, []).append((archivo, ini))
            labels_span.append((archivo, nombre, ini, fin, span))
        for i, ln in enumerate(lineas, 1):
            # Ignorar comentarios y cadenas: "call sites." en un comentario no es
            # un salto, y un diálogo puede contener la palabra call/jump.
            codigo = _sin_texto(_sin_comentario(ln))
            for rx, tipo in ((RE_JUMP, "jump"), (RE_CALL, "call")):
                for m in rx.finditer(codigo):
                    dest = m.group(1)
                    if dest in ("screen", "expression", "label"):
                        continue
                    jumps.append((archivo, i, dest, tipo))
            m = RE_DEFINE.match(ln)
            if m:
                var, tipo_ctr, resto = m.group(1), m.group(2), m.group(3)
                if tipo_ctr.endswith("Character"):
                    nm = RE_CHARNAME.search("(" + resto)
                    chars.append((archivo, i, var, tipo_ctr, nm.group(1) if nm else "?"))
            m = RE_IMAGE_DEF.match(ln)
            if m:
                images.add(m.group(1))
        menus += len(RE_MENU.findall(texto))
        for m in RE_DIALOGO.finditer(texto):
            quien, dicho = m.group(1), m.group(2)
            if quien in ("menu", "if", "elif", "else", "play", "stop", "show", "hide", "scene",
                         "call", "jump", "return", "python", "init", "label", "with", "window",
                         "voice", "nvl", "pause", "time", "text", "textbutton", "add", "use",
                         "centered", "extend", "define", "default"):
                continue
            dialogos[quien]["lineas"] += 1
            dialogos[quien]["palabras"] += len(dicho.split())
        for m in RE_FLAGS_W.finditer(texto):
            flags_w[m.group(1)].append(archivo)
        for m in RE_FLAGS_SETDEFAULT.finditer(texto):
            flags_w[m.group(1)].append(archivo)
        for m in RE_FLAGS_R.finditer(texto):
            todas_flags_literales.add(m.group(1))
            flags_r[m.group(1)].append(archivo)
        for m in RE_FLAGMAP.finditer(texto):
            flags_w.setdefault(m.group(1), []).append(archivo)

    fragmentos = _fragmentos_dinamicos(scripts)
    declaradas = _banderas_declaradas(scripts)
    return {
        "scripts": scripts,
        "labels": labels,
        "labels_span": labels_span,
        "jumps": jumps,
        "chars": chars,
        "images": images,
        "menus": menus,
        "dialogos": dialogos,
        "flags_w": flags_w,
        "flags_r": flags_r,
        "flags_lit": todas_flags_literales,
        "fragmentos": fragmentos,
        "declaradas": declaradas,
    }


# ─────────────────────────────────────────────────────────────────────────────
# Herramientas
# ─────────────────────────────────────────────────────────────────────────────


def t_resumen(raiz, _args):
    ix = indexar(raiz)
    n_chars = len(ix["chars"])
    total_lineas = sum(v["lineas"] for v in ix["dialogos"].values())
    total_palabras = sum(v["palabras"] for v in ix["dialogos"].values())
    return {
        "proyecto": raiz,
        "archivos_rpy": len(ix["scripts"]),
        "labels": len(ix["labels"]),
        "menus": ix["menus"],
        "personajes_definidos": n_chars,
        "imagenes_definidas": len(ix["images"]),
        "bloques_dialogo": total_lineas,
        "palabras_dialogo": total_palabras,
        "flags_distintas": len(ix["flags_lit"]),
    }


def t_listar_labels(raiz, args):
    ix = indexar(raiz)
    refs = defaultdict(int)
    for _a, _l, dest, _t in ix["jumps"]:
        refs[dest] += 1
    filas = []
    for nombre, ubicaciones in sorted(ix["labels"].items()):
        archivo, linea = ubicaciones[0]
        filas.append({"label": nombre, "archivo": archivo, "linea": linea,
                      "definido_veces": len(ubicaciones), "referencias": refs.get(nombre, 0)})
    if args.get("solo_sin_referencia"):
        filas = [f for f in filas if f["referencias"] == 0]
    return {"total": len(filas), "labels": filas}


def t_saltos_rotos(raiz, _args):
    ix = indexar(raiz)
    definidos = set(ix["labels"])
    rotos = []
    for archivo, linea, dest, tipo in ix["jumps"]:
        if dest not in definidos:
            rotos.append({"archivo": archivo, "linea": linea, "destino": dest, "tipo": tipo})
    return {"total": len(rotos), "saltos_rotos": rotos}


def t_labels_duplicados(raiz, _args):
    ix = indexar(raiz)
    dup = {n: u for n, u in ix["labels"].items() if len(u) > 1}
    return {"total": len(dup),
            "duplicados": [{"label": n, "ubicaciones": u} for n, u in sorted(dup.items())]}


def t_listar_personajes(raiz, _args):
    ix = indexar(raiz)
    hablantes = set(ix["dialogos"])
    filas = []
    for archivo, linea, var, tipo, nombre in ix["chars"]:
        filas.append({"variable": var, "nombre": nombre, "tipo": tipo,
                      "archivo": archivo, "linea": linea, "habla": var in hablantes})
    return {"total": len(filas), "personajes": filas}


def t_personajes_sin_lineas(raiz, _args):
    ix = indexar(raiz)
    hablantes = set(ix["dialogos"])
    sin = []
    for archivo, linea, var, tipo, nombre in ix["chars"]:
        if var not in hablantes:
            sin.append({"variable": var, "nombre": nombre, "archivo": archivo, "linea": linea})
    return {"total": len(sin), "personajes_sin_lineas": sin}


def t_banderas_huerfanas(raiz, _args):
    """Banderas leídas sin escribirse y escritas sin leerse.

    Delega en ``auditoria.auditar_flags``, que resuelve prefijos, sufijos,
    patrones %s/{...} y ``flags.update(clave=...)``. Si el módulo no está
    disponible, usa el índice local con un filtro conservador.
    """
    if auditoria is not None:
        r = auditoria.auditar_flags(raiz, {"incluir_listas": False})
        return {
            "leidas_sin_escribir": [x["bandera"] for x in r["solo_lectura"]],
            "total_leidas_sin_escribir": r["resumen"]["solo_lectura"],
            "escritas_sin_leer": [x["bandera"] for x in r["solo_escritura"]],
            "total_escritas_sin_leer": r["resumen"]["solo_escritura"],
            "nota": "Filtra claves construidas (prefijo/sufijo/patrón), `default flags`, "
                    "mapas 'flag': '...' y flags.update(clave=...). Aun así puede haber "
                    "escrituras desde JSON, persistent o saves: verificar antes de marcar bug.",
        }

    ix = indexar(raiz)
    escritas = set(ix["flags_w"])
    leidas = set(ix["flags_r"])
    fragmentos = ix["fragmentos"] | ix["declaradas"]
    prefijos = {f for f in fragmentos if f.endswith("_")}
    sufijos = {f for f in fragmentos if f.startswith("_") and not f.endswith("_")}
    patrones = []
    for f in fragmentos:
        if "%" in f or "{" in f:
            partes = re.split(r"%[sd]|\{[^}]*\}", f)
            patrones.append((partes[0], partes[-1]))

    def es_dinamica(k):
        return (k in fragmentos
                or any(k.startswith(p) for p in prefijos)
                or any(k.endswith(s) for s in sufijos)
                or any(k.startswith(p) and k.endswith(s) for p, s in patrones)
                or "%" in k)

    leidas_sin_escribir = sorted(k for k in leidas if not es_dinamica(k) and k not in escritas)
    escritas_sin_leer = sorted(k for k in escritas if not es_dinamica(k) and k not in leidas)
    return {
        "leidas_sin_escribir": leidas_sin_escribir,
        "total_leidas_sin_escribir": len(leidas_sin_escribir),
        "escritas_sin_leer": escritas_sin_leer,
        "total_escritas_sin_leer": len(escritas_sin_leer),
        "nota": "Filtra claves construidas (prefijo/sufijo), claves de `default flags` y "
                "escrituras vía mapa 'flag': '...'. Aun así puede haber escrituras desde JSON "
                "de datos o mapas no detectados: verificar antes de marcar como bug.",
    }


def t_estadisticas_dialogo(raiz, args):
    ix = indexar(raiz)
    filas = [{"hablante": k, **v} for k, v in ix["dialogos"].items()]
    filas.sort(key=lambda f: f["palabras"], reverse=True)
    limite = int(args.get("limite", 0) or 0)
    return {"total_hablantes": len(filas), "hablantes": filas[:limite] if limite else filas}


def t_buscar_texto(raiz, args):
    patron = args.get("patron")
    if not patron:
        return {"error": "Falta 'patron'."}
    rx = re.compile(patron, re.IGNORECASE if args.get("ignorar_mayus") else 0)
    ix = indexar(raiz)
    limite = int(args.get("limite", 200) or 200)
    hallazgos = []
    for archivo in sorted(ix["scripts"]):
        for i, ln in enumerate(ix["scripts"][archivo].splitlines(), 1):
            if rx.search(ln):
                hallazgos.append({"archivo": archivo, "linea": i, "texto": ln.strip()[:200]})
                if len(hallazgos) >= limite:
                    break
        if len(hallazgos) >= limite:
            break
    return {"total": len(hallazgos), "hallazgos": hallazgos}


def t_contenido_gateado(raiz, args):
    """Labels que contienen compuertas de campaña/demo — candidatos a contenido invisible."""
    ix = indexar(raiz)
    patrones = args.get("patrones") or ["campana_activa()", "demo_limite_ciudadela",
                                        "campana_etapa", "campana_disponible(",
                                        "campana_preparar_recuperacion"]
    resultado = []
    for archivo, nombre, ini, fin, span in ix["labels_span"]:
        encontrados = sorted({p for p in patrones if p in span})
        if encontrados:
            resultado.append({"label": nombre, "archivo": archivo, "linea": ini,
                              "compuertas": encontrados})
    resultado.sort(key=lambda r: (-len(r["compuertas"]), r["archivo"]))
    return {"total_labels_gateados": len(resultado), "labels": resultado}


def t_revelacion_nombres(raiz, args):
    """Busca apariciones de un nombre antes de una etiqueta de revelación.

    Por defecto audita 'Destigio' antes de 'asalto_holy' (el momento canónico).
    Categoriza cada aparición: 'comentario' (nunca visible), 'cadena' (texto
    potencialmente visible) o 'codigo'.
    """
    nombre = args.get("nombre", "Destigio")
    hasta = args.get("hasta_label", "asalto_holy")
    solo_visibles = bool(args.get("solo_visibles", False))
    ix = indexar(raiz)
    hallazgos = []
    corte_alcanzado = False
    for archivo in sorted(ix["scripts"]):
        if corte_alcanzado:
            break
        for i, ln in enumerate(ix["scripts"][archivo].splitlines(), 1):
            if re.search(r"(?m)^\s*label\s+%s\b" % re.escape(hasta), ln):
                corte_alcanzado = True
                break
            if nombre in ln:
                s = ln.strip()
                if s.startswith("#"):
                    categoria = "comentario"
                elif re.search(r"""["']""", ln) and not s.startswith("define "):
                    categoria = "cadena"
                elif re.search(r"""["']""", ln):
                    categoria = "cadena"
                else:
                    categoria = "codigo"
                hallazgos.append({"archivo": archivo, "linea": i,
                                  "categoria": categoria, "texto": s[:200]})
    visibles = [h for h in hallazgos if h["categoria"] == "cadena"]
    if solo_visibles:
        hallazgos = visibles
    return {"nombre": nombre, "revelacion": hasta,
            "total_antes_de_revelar": len(hallazgos),
            "total_visibles_en_cadena": len(visibles),
            "apariciones": hallazgos}


def t_propuestas(raiz, _args):
    ix = indexar(raiz)
    refs = defaultdict(int)
    for _a, _l, dest, _t in ix["jumps"]:
        refs[dest] += 1

    saltos_rotos = t_saltos_rotos(raiz, {})["saltos_rotos"]
    dup = t_labels_duplicados(raiz, {})["duplicados"]
    sin_ref = [n for n, u in ix["labels"].items() if refs.get(n, 0) == 0
               and not n.startswith("_") and n not in ("start", "splashscreen", "quit", "after_load")]
    fl = t_banderas_huerfanas(raiz, {})
    gate = t_contenido_gateado(raiz, {})["labels"]
    revel = t_revelacion_nombres(raiz, {})
    sin_lineas = t_personajes_sin_lineas(raiz, {})["personajes_sin_lineas"]

    propuestas = []
    if saltos_rotos:
        propuestas.append({"prioridad": "P0", "tipo": "saltos_rotos",
                           "detalle": "%d jump/call apuntan a etiquetas inexistentes." % len(saltos_rotos),
                           "items": saltos_rotos[:40]})
    if dup:
        propuestas.append({"prioridad": "P0", "tipo": "labels_duplicados",
                           "detalle": "%d etiquetas definidas más de una vez." % len(dup), "items": dup})
    if fl["leidas_sin_escribir"]:
        propuestas.append({"prioridad": "P1", "tipo": "banderas_leidas_sin_escribir",
                           "detalle": "%d banderas se leen pero nunca se escriben (condiciones imposibles)." % len(fl["leidas_sin_escribir"]),
                           "items": fl["leidas_sin_escribir"][:60]})
    if fl["escritas_sin_leer"]:
        propuestas.append({"prioridad": "P1", "tipo": "banderas_escritas_sin_leer",
                           "detalle": "%d banderas se escriben pero nunca se leen (decisiones sin consecuencia)." % len(fl["escritas_sin_leer"]),
                           "items": fl["escritas_sin_leer"][:60]})
    if revel["total_antes_de_revelar"]:
        propuestas.append({"prioridad": "P0", "tipo": "revelacion_nombre",
                           "detalle": "'%s' aparece %d veces antes de '%s'." % (revel["nombre"], revel["total_antes_de_revelar"], revel["revelacion"]),
                           "items": revel["apariciones"][:40]})
    if sin_ref:
        propuestas.append({"prioridad": "P1", "tipo": "labels_sin_referencia",
                           "detalle": "%d etiquetas no se referencian textualmente (posible contenido muerto; ojo con los call/jump dinámicos)." % len(sin_ref),
                           "items": sorted(sin_ref)[:80]})
    if gate:
        propuestas.append({"prioridad": "P1", "tipo": "contenido_gateado",
                           "detalle": "%d etiquetas dependen de compuertas de campaña/demo." % len(gate),
                           "items": gate[:60]})
    if sin_lineas:
        propuestas.append({"prioridad": "P2", "tipo": "personajes_sin_lineas",
                           "detalle": "%d personajes definidos no tienen diálogo (pueden ser solo marcador)." % len(sin_lineas),
                           "items": sin_lineas[:60]})
    return {"resumen": {p["tipo"]: p["detalle"] for p in propuestas}, "propuestas": propuestas}


# ─────────────────────────────────────────────────────────────────────────────
# Auditorías de integridad (delegadas a auditoria.py)
# ─────────────────────────────────────────────────────────────────────────────


def _requiere_auditoria():
    if auditoria is None:
        raise RuntimeError("auditoria.py no está disponible: %s" % _AUDITORIA_ERROR)


def t_auditar_sprites(raiz, args):
    _requiere_auditoria()
    return auditoria.auditar_sprites(raiz, args)


def t_auditar_flags(raiz, args):
    _requiere_auditoria()
    return auditoria.auditar_flags(raiz, args)


def t_auditar_combate(raiz, args):
    _requiere_auditoria()
    return auditoria.auditar_combate(raiz, args)


def t_auditar_todo(raiz, args):
    _requiere_auditoria()
    return auditoria.auditar_todo(raiz, args)


HERRAMIENTAS = [
    ("resumen_proyecto", "Conteo general del proyecto Ren'Py: archivos, etiquetas, personajes, menús, diálogo.",
     {}, lambda r, a: t_resumen(r, a)),
    ("listar_labels", "Lista todas las etiquetas con archivo, línea, veces definida y número de referencias.",
     {"solo_sin_referencia": {"type": "boolean", "description": "Solo etiquetas sin referencias."}},
     lambda r, a: t_listar_labels(r, a)),
    ("saltos_rotos", "Detecta jump/call que apuntan a etiquetas que no existen.",
     {}, lambda r, a: t_saltos_rotos(r, a)),
    ("labels_duplicados", "Etiquetas definidas más de una vez.",
     {}, lambda r, a: t_labels_duplicados(r, a)),
    ("listar_personajes", "Personajes definidos (Character) y si llegan a hablar.",
     {}, lambda r, a: t_listar_personajes(r, a)),
    ("personajes_sin_lineas", "Personajes definidos que nunca hablan.",
     {}, lambda r, a: t_personajes_sin_lineas(r, a)),
    ("banderas_huerfanas", "Banderas leídas sin escribirse y escritas sin leerse.",
     {}, lambda r, a: t_banderas_huerfanas(r, a)),
    ("estadisticas_dialogo", "Líneas y palabras por hablante, ordenado por volumen.",
     {"limite": {"type": "integer", "description": "Máximo de hablantes a devolver (0 = todos)."}},
     lambda r, a: t_estadisticas_dialogo(r, a)),
    ("buscar_texto", "Busca una expresión regular en todos los .rpy, con archivo:línea.",
     {"patron": {"type": "string", "description": "Expresión regular."},
      "ignorar_mayus": {"type": "boolean"},
      "limite": {"type": "integer"}},
     lambda r, a: t_buscar_texto(r, a)),
    ("contenido_gateado", "Etiquetas cuya ejecución depende de compuertas (campana_activa, demo_limite_ciudadela, etc.).",
     {"patrones": {"type": "array", "items": {"type": "string"},
                   "description": "Compuertas a buscar (opcional)."}},
     lambda r, a: t_contenido_gateado(r, a)),
    ("revelacion_nombres", "Apariciones de un nombre antes de su etiqueta de revelación canónica.",
     {"nombre": {"type": "string"}, "hasta_label": {"type": "string"}},
     lambda r, a: t_revelacion_nombres(r, a)),
    ("propuestas_mejora", "Informe agregado de propuestas (P0/P1/P2) para la narrativa del proyecto.",
     {}, lambda r, a: t_propuestas(r, a)),
    ("auditar_sprites", "Integridad de imágenes: definidas vs. usadas vs. presentes en disco, "
     "rutas rotas, plantillas dinámicas y sprites sin uso. Solo lectura.",
     {"incluir_auto": {"type": "boolean",
                       "description": "Incluir conteo de imágenes auto-derivadas por nombre de archivo."}},
     lambda r, a: t_auditar_sprites(r, a)),
    ("auditar_flags", "Grafo real de banderas: lecturas, escrituras, defaults, claves dinámicas "
     "(prefijo/sufijo y patrones %s/{...}) y banderas solo-lectura. Solo lectura.",
     {"incluir_listas": {"type": "boolean",
                         "description": "Incluir las listas de banderas en uso y declaradas."}},
     lambda r, a: t_auditar_flags(r, a)),
    ("auditar_combate", "Cadena de overrides de las fórmulas de combate, riesgos estáticos, "
     "simulación con actores falsos y validación de fichas de enemigo. Solo lectura.",
     {"simular": {"type": "boolean",
                  "description": "Ejecutar la simulación de calcular_dano/dano_magico (por defecto sí)."}},
     lambda r, a: t_auditar_combate(r, a)),
    ("auditar_todo", "Informe agregado de integridad: sprites, banderas, combate y enemigos, "
     "con propuestas priorizadas P0/P1/P2. Solo lectura.",
     {"incluir_auto": {"type": "boolean"},
      "incluir_listas": {"type": "boolean"},
      "simular": {"type": "boolean"}},
     lambda r, a: t_auditar_todo(r, a)),
]

TOOL_MAP = {nombre: (desc, schema, fn) for nombre, desc, schema, fn in HERRAMIENTAS}


def ejecutar(nombre, args, raiz):
    if nombre not in TOOL_MAP:
        raise ValueError("Herramienta desconocida: %s" % nombre)
    _desc, _schema, fn = TOOL_MAP[nombre]
    return fn(raiz, args or {})


# ─────────────────────────────────────────────────────────────────────────────
# Servidor JSON-RPC (MCP por stdio)
# ─────────────────────────────────────────────────────────────────────────────


def _resp(id_, result):
    return {"jsonrpc": "2.0", "id": id_, "result": result}


def _err(id_, code, message):
    return {"jsonrpc": "2.0", "id": id_, "error": {"code": code, "message": message}}


def tools_list():
    tools = []
    for nombre, desc, schema, _fn in HERRAMIENTAS:
        tools.append({
            "name": nombre,
            "description": desc,
            "inputSchema": {"type": "object", "properties": schema, "additionalProperties": False},
        })
    return {"tools": tools}


def manejar(msg):
    metodo = msg.get("method")
    id_ = msg.get("id")
    params = msg.get("params") or {}

    if metodo == "initialize":
        return _resp(id_, {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {"listChanged": False}, "resources": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            "instructions": (
                "Revisión narrativa e integridad de proyectos Ren'Py (JH/Braviestale), "
                "solo lectura. Usa `propuestas_mejora` para narrativa y `auditar_todo` "
                "para sprites, banderas y combate. Las herramientas específicas permiten "
                "profundizar. No modifica ningún archivo ni arranca el juego."
            ),
        })
    if metodo in ("notifications/initialized", "initialized"):
        return None
    if metodo == "ping":
        return _resp(id_, {})
    if metodo == "tools/list":
        return _resp(id_, tools_list())
    if metodo == "resources/list":
        return _resp(id_, {"resources": [{
            "uri": "renpy://resumen", "name": "Resumen del proyecto",
            "description": "Conteo general del proyecto Ren'Py.", "mimeType": "application/json",
        }]})
    if metodo == "resources/read":
        uri = params.get("uri", "")
        if uri == "renpy://resumen":
            texto = json.dumps(t_resumen(DEFAULT_PROJECT, {}), ensure_ascii=False, indent=2)
            return _resp(id_, {"contents": [{"uri": uri, "mimeType": "application/json", "text": texto}]})
        return _err(id_, -32602, "Recurso desconocido: %s" % uri)
    if metodo == "tools/call":
        nombre = params.get("name")
        args = params.get("arguments") or {}
        raiz = args.pop("ruta", None) or DEFAULT_PROJECT
        try:
            resultado = ejecutar(nombre, args, raiz)
        except Exception as exc:  # noqa: BLE001
            return _resp(id_, {"content": [{"type": "text", "text": "Error: %s" % exc}], "isError": True})
        texto = json.dumps(resultado, ensure_ascii=False, indent=2)
        return _resp(id_, {"content": [{"type": "text", "text": texto}]})
    if id_ is None:
        return None
    return _err(id_, -32601, "Método no soportado: %s" % metodo)


def main():
    for linea in sys.stdin:
        linea = linea.strip()
        if not linea:
            continue
        try:
            msg = json.loads(linea)
        except json.JSONDecodeError:
            continue
        respuesta = manejar(msg)
        if respuesta is not None:
            sys.stdout.write(json.dumps(respuesta, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
