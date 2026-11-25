#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditorías de integridad para un proyecto Ren'Py (JH / Braviestale).

Solo lectura: no escribe, no importa el juego y no necesita Ren'Py instalado.

Tres auditores independientes:

- ``auditar_sprites``: imágenes definidas, referenciadas y presentes en disco.
- ``auditar_flags``: grafo real de lectura/escritura de banderas, incluidas
  las que se construyen dinámicamente (prefijo + variable).
- ``auditar_combate``: cadena de overrides de las funciones de combate, riesgos
  estáticos y simulación de casos extremos con actores falsos.

También hay un ``auditar_todo`` que agrega los hallazgos por prioridad.

Filosofía: es un detector de humo, no un compilador de Ren'Py. Cada resultado
incluye ``limitaciones`` para que nadie confunda una heurística con una prueba.
"""

from __future__ import annotations

import ast
import copy
import json
import math
import os
import random
import re
import textwrap
from collections import Counter, defaultdict
from types import SimpleNamespace

# ─────────────────────────────────────────────────────────────────────────────
# Utilidades comunes
# ─────────────────────────────────────────────────────────────────────────────


def _leer(ruta):
    with open(ruta, "r", encoding="utf-8-sig", errors="replace") as fh:
        return fh.read()


def cargar_scripts(raiz):
    """{ruta_relativa: texto} de todos los .rpy, sin assets ni traducciones."""
    game = os.path.join(raiz, "game")
    base = game if os.path.isdir(game) else raiz
    scripts = {}
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames
                       if d not in ("tl", "cache", "saves", "images", "audio", "tools")]
        for nombre in filenames:
            if nombre.endswith(".rpy"):
                completa = os.path.join(dirpath, nombre)
                scripts[os.path.relpath(completa, raiz)] = _leer(completa)
    return scripts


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


def _json(ruta, defecto):
    try:
        with open(ruta, "r", encoding="utf-8-sig") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return defecto


def _linea_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def _linea_en(texto, pos):
    """Texto completo de la línea que contiene ``pos``."""
    ini = texto.rfind("\n", 0, pos) + 1
    fin = texto.find("\n", pos)
    return texto[ini:fin if fin != -1 else len(texto)]


# ─────────────────────────────────────────────────────────────────────────────
# 1. Sprites
# ─────────────────────────────────────────────────────────────────────────────

RE_IMG_DEF = re.compile(
    r"(?m)^[ \t]*image[ \t]+([A-Za-z0-9_]+(?:[ \t]+[A-Za-z0-9_]+)*)[ \t]*=[ \t]*(.+)$")
RE_RENPY_IMG_LIT = re.compile(
    r"""renpy\.image\(\s*["']([^"']+)["']\s*,\s*["']([^"']+)["']\s*\)""")
RE_RENPY_IMG_NAME = re.compile(r"""renpy\.image\(\s*["']([^"']+)["']""")
RE_SHOW = re.compile(r"(?m)^[ \t]*(show|scene)[ \t]+(.+)$")
RE_RENPY_SHOW = re.compile(r"""renpy\.show\(\s*["']([^"']+)["']""")
RE_PATH_LIT = re.compile(
    r"""["']((?:game/)?images/[^"']+\.(?:png|jpe?g|webp))["']""")
RE_GET_IMAGE = re.compile(r"""renpy\.(?:get_registered_image|has_image)\(\s*["']([^"']+)["']""")

CORTES_SHOW = {"at", "as", "behind", "with", "onlayer", "zorder", "transform", "layer"}
POSES_COMBATE = ("base", "defensa", "dano", "ataque")
PIDS_COMBATE = ("prota", "dorian", "mira", "theron", "wren", "elyra", "sable")
# Imágenes que Ren'Py define en renpy/common/00definitions.rpy.
IMAGENES_BUILTIN = {"black", "text", "vtext"}


def _es_plantilla(ruta):
    """True si la ruta se completa en runtime (%s, {pose}, ...)."""
    return "%" in ruta or "{" in ruta



def _datos_sprites(game):
    """Alias y rutas declarados en JSON de datos (no en .rpy)."""
    alias, rutas, origenes = {}, {}, {}

    def add_alias(nombre, origen):
        if nombre:
            alias.setdefault(str(nombre), origen)

    def add_ruta(ruta, origen):
        if ruta:
            ruta = str(ruta)
            if ruta.startswith("game/"):
                ruta = ruta[5:]
            rutas.setdefault(ruta, origen)

    bindings = os.path.join(game, "images/sprites/combate/revision-20261017/bindings.json")
    for nombre, datos in _json(bindings, {}).items():
        add_alias(nombre, "bindings.json")
        if isinstance(datos, dict):
            add_ruta(datos.get("file"), "bindings.json")

    for relativo in ("data/enemigos.json", "data/enemigos_postdemo.json"):
        datos = _json(os.path.join(game, relativo), {})
        for _eid, ficha in (datos.get("enemigos") or {}).items():
            add_alias(ficha.get("sprite"), relativo)
        for _eid, ficha in (datos.get("arte") or {}).items():
            add_alias(ficha.get("alias"), relativo)
            add_ruta(ficha.get("sprite"), relativo)
            add_ruta(ficha.get("boceto"), relativo)

    composicion = os.path.join(game, "images/sprites/composicion_expresiones.json")
    for _pid, datos in _json(composicion, {}).items():
        add_ruta(datos.get("base"), "composicion_expresiones.json")
        add_ruta(datos.get("mascara"), "composicion_expresiones.json")
        for _gesto, g in (datos.get("gestos") or {}).items():
            add_ruta(g.get("fuente"), "composicion_expresiones.json")

    return alias, rutas


def _inventario_disco(game):
    """Rutas relativas a game/ y nombres de imagen que Ren'Py auto-define."""
    rutas, stems = set(), set()
    raiz_imagenes = os.path.join(game, "images")
    for dirpath, _dirnames, filenames in os.walk(raiz_imagenes):
        for nombre in filenames:
            completa = os.path.join(dirpath, nombre)
            rutas.add(os.path.relpath(completa, game).replace(os.sep, "/"))
            if nombre.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                stem = os.path.splitext(nombre)[0]
                stems.add(stem)
                stems.add(stem.replace("_", " "))
    return rutas, stems


def _nombre_show(resto):
    resto = _sin_comentario(resto).strip()
    if resto.startswith("expression"):
        return None, "expression"
    if resto.startswith("screen"):
        return None, "screen"
    tokens = []
    for token in resto.split():
        if token in CORTES_SHOW:
            break
        if not re.fullmatch(r"[A-Za-z0-9_]+", token):
            break
        tokens.append(token)
    return (" ".join(tokens) or None), None


def auditar_sprites(raiz, args=None):
    """Cruza definiciones, usos y archivos reales de imágenes."""
    args = args or {}
    incluir_auto = bool(args.get("incluir_auto", False))
    game = os.path.join(raiz, "game")
    if not os.path.isdir(game):
        game = raiz
    scripts = cargar_scripts(raiz)

    definidas = {}          # nombre -> [(archivo, linea, expresion)]
    rutas_codigo = {}       # ruta -> [(archivo, linea, opcional)]
    usos = []               # (nombre, archivo, linea, tipo)
    dinamicos = []          # (archivo, linea, texto)

    for archivo, texto in scripts.items():
        for m in RE_IMG_DEF.finditer(texto):
            nombre = " ".join(m.group(1).split())
            definidas.setdefault(nombre, []).append(
                (archivo, _linea_de(texto, m.start()), m.group(2).strip()))
        # renpy.image("nombre", ...) con cualquier segundo argumento:
        # Transform(...), ConditionSwitch(...), variable o ruta.
        for m in RE_RENPY_IMG_NAME.finditer(texto):
            definidas.setdefault(m.group(1), []).append(
                (archivo, _linea_de(texto, m.start()), "<renpy.image>"))
        for m in RE_RENPY_IMG_LIT.finditer(texto):
            ruta = m.group(2)
            if ruta.startswith("game/"):
                ruta = ruta[5:]
            rutas_codigo.setdefault(ruta, []).append(
                (archivo, _linea_de(texto, m.start()), _es_plantilla(ruta)))
        for m in RE_PATH_LIT.finditer(texto):
            ruta = m.group(1)
            if ruta.startswith("game/"):
                ruta = ruta[5:]
            linea = _linea_de(texto, m.start())
            opcional = _es_plantilla(ruta) or "renpy.loadable" in _linea_en(texto, m.start())
            rutas_codigo.setdefault(ruta, []).append((archivo, linea, opcional))
        for m in RE_SHOW.finditer(texto):
            nombre, especial = _nombre_show(m.group(2))
            linea = _linea_de(texto, m.start())
            if especial == "screen":
                continue
            if especial == "expression":
                usos.append(("<expression>", archivo, linea, m.group(1)))
                dinamicos.append((archivo, linea, m.group(2).strip()[:160]))
                continue
            if nombre:
                usos.append((nombre, archivo, linea, m.group(1)))
        for m in RE_RENPY_SHOW.finditer(texto):
            usos.append((m.group(1), archivo, _linea_de(texto, m.start()), "renpy.show"))

    alias_json, rutas_json = _datos_sprites(game)
    for nombre, origen in alias_json.items():
        definidas.setdefault(nombre, []).append((origen, 0, "<json>"))
    for ruta, origen in rutas_json.items():
        rutas_codigo.setdefault(ruta, []).append(
            (origen, 0, _es_plantilla(ruta)))

    rutas_disco, stems = _inventario_disco(game)

    def existe_ruta(ruta):
        # Los assets no siempre viven bajo images/ (p. ej. danques_assets/).
        return ruta in rutas_disco or os.path.isfile(os.path.join(game, ruta))

    # Rutas declaradas que no existen en disco.
    rutas_rotas = []
    rutas_plantilla = []
    for ruta, ubicaciones in sorted(rutas_codigo.items()):
        ejemplos = [f"{u[0]}:{u[1]}" for u in ubicaciones[:3]]
        if any(u[2] for u in ubicaciones):
            # Plantillas (%s, {pose}) o rutas protegidas por renpy.loadable:
            # se completan/protegen en runtime; no son fallos de empaquetado.
            # No se consulta el disco: una plantilla nunca existe literalmente.
            rutas_plantilla.append({"ruta": ruta, "ejemplos": ejemplos})
            continue
        if existe_ruta(ruta):
            continue
        rutas_rotas.append({"ruta": ruta, "ejemplos": ejemplos})

    # Resolución de cada show/scene.
    faltantes = defaultdict(list)
    atributos_dudosos = defaultdict(list)
    for nombre, archivo, linea, tipo in usos:
        if nombre in ("<expression>",):
            continue
        if nombre in definidas or nombre in IMAGENES_BUILTIN:
            continue
        primero = nombre.split()[0]
        if (primero in definidas or primero in stems
                or primero in IMAGENES_BUILTIN):
            atributos_dudosos[nombre].append(f"{archivo}:{linea} ({tipo})")
            continue
        if nombre in stems:
            continue
        faltantes[nombre].append(f"{archivo}:{linea} ({tipo})")

    # Definidas explícitas que no se referencian en ningún lado.
    todas_las_frases = "\n".join(scripts.values())
    sin_uso = []
    for nombre, ubicaciones in sorted(definidas.items()):
        if any(o[0].endswith(".json") for o in ubicaciones):
            continue  # los alias de datos suelen usarse de forma dinámica
        # Los retratos `<pid>1` se resuelven con renpy.get_registered_image(_pid+"1");
        # nunca aparecen como literal y no son candidatos a código muerto.
        if nombre.endswith("1"):
            continue
        apariciones = len(re.findall(re.escape(nombre), todas_las_frases))
        if apariciones <= len(ubicaciones):
            sin_uso.append({"imagen": nombre,
                            "definida_en": [f"{a}:{l}" for a, l, _e in ubicaciones[:3]]})

    # Matriz de sprites de combate por personaje.
    combate = {}
    for pid in PIDS_COMBATE:
        encontradas = sorted(n for n in definidas
                             if n.startswith("combate_%s_" % pid))
        poses = sorted({n.rsplit("_", 1)[-1] for n in encontradas})
        combate[pid] = {
            "poses": poses,
            "faltan": [p for p in POSES_COMBATE if p not in poses],
            "imagenes": encontradas,
        }
    armas = sorted(n for n in definidas
                   if n.startswith("kael_arma_") or n.startswith("combate_sable_"))

    resumen = {
        "imagenes_definidas_estaticas": sum(
            1 for u in definidas.values() if not any(o[0].endswith(".json") for o in u)),
        "alias_de_datos": len(alias_json),
        "archivos_de_imagen_en_disco": len(rutas_disco),
        "nombres_auto_derivados": len(stems),
        "referencias_show_scene": len(usos),
        "shows_dinamicos": len(dinamicos),
        "faltantes": len(faltantes),
        "atributos_dudosos": len(atributos_dudosos),
        "rutas_rotas": len(rutas_rotas),
        "rutas_plantilla": len(rutas_plantilla),
        "definidas_sin_uso": len(sin_uso),
    }
    if incluir_auto:
        auto_sin_uso = sorted(stems - set(definidas) - {u[0] for u in usos})
        resumen["auto_sin_uso"] = len(auto_sin_uso)

    return {
        "resumen": resumen,
        "faltantes": [{"imagen": n, "usos": u[:5]} for n, u in
                      sorted(faltantes.items(), key=lambda kv: -len(kv[1]))],
        "atributos_dudosos": [{"imagen": n, "usos": u[:5]} for n, u in
                              sorted(atributos_dudosos.items())],
        "rutas_rotas": rutas_rotas[:80],
        "rutas_plantilla": rutas_plantilla[:80],
        "definidas_sin_uso": sin_uso[:120],
        "sprites_combate": combate,
        "sprites_armas": armas,
        "shows_dinamicos": [{"archivo": a, "linea": l, "expresion": t}
                            for a, l, t in dinamicos[:40]],
        "limitaciones": [
            "Un show con nombre dinámico (expresión o variable) no se puede resolver.",
            "Los alias creados con renpy.image(variable, ...) solo se detectan si sus "
            "datos están en JSON conocido (bindings, enemigos, composición).",
            "Ren'Py auto-define imágenes por nombre de archivo; aquí se usa el stem, "
            "que puede no coincidir si el proyecto depende de atributos de layeredimage.",
            "Las rutas con %s/{...} o protegidas por renpy.loadable se separan como "
            "'rutas_plantilla': no se puede verificar su existencia en tiempo de build.",
            "Las imágenes built-in de Ren'Py (black, text, vtext) no cuentan como faltantes.",
        ],
    }


# ─────────────────────────────────────────────────────────────────────────────
# 2. Banderas
# ─────────────────────────────────────────────────────────────────────────────

RE_FW_LIT = re.compile(
    r"""(?:store\.)?flags\s*\[\s*["']([^"']+)["']\s*\]\s*(?:[+\-*/]?=)""")
RE_FW_SETDEFAULT = re.compile(
    r"""(?:store\.)?flags\.setdefault\(\s*["']([^"']+)["']""")
RE_FW_UPDATE = re.compile(r"""(?:store\.)?flags\.update\(([^)]*)\)""")
RE_FR_LIT = re.compile(
    r"""(?:store\.)?flags(?:\[|\.get\()\s*["']([^"']+)["']""")
RE_FR_IN = re.compile(r"""["']([^"']+)["']\s+in\s+(?:store\.)?flags\b""")
RE_FMAPA = re.compile(r"""["']flag["']\s*:\s*["']([^"']+)["']""")
RE_FSUBS = re.compile(r"""(?:store\.)?flags\s*\[\s*([^\]]+)\]""")
RE_FGET = re.compile(r"""(?:store\.)?flags\.get\(\s*([^,)]+)""")
RE_FVAR_PREFIJO = re.compile(r"""(?m)^\s*([A-Za-z_]\w*)\s*=\s*["']([^"']*_)["']""")
RE_STR = re.compile(r"""["']([^"'\n]{1,80})["']""")


def _banderas_default(scripts):
    declaradas = {}
    for archivo, texto in scripts.items():
        m = re.search(r"(?m)^[ \t]*default[ \t]+flags[ \t]*=[ \t]*\{", texto)
        if not m:
            continue
        resto = texto[m.end():]
        for i, linea in enumerate(resto.splitlines(), 1):
            if linea.strip().startswith("}"):
                break
            mm = re.match(r"""\s*["']([^"']+)["']\s*:""", linea)
            if mm:
                declaradas.setdefault(mm.group(1), []).append(f"{archivo}:~{i}")
    return declaradas


def auditar_flags(raiz, args=None):
    """Grafo de banderas: lecturas, escrituras, defaults y claves dinámicas."""
    args = args or {}
    incluir_listas = bool(args.get("incluir_listas", True))
    scripts = cargar_scripts(raiz)

    lecturas, escrituras, valores = defaultdict(list), defaultdict(list), defaultdict(set)
    dinamicas = defaultdict(set)   # fragmento -> ejemplos

    for archivo, texto in scripts.items():
        lineas = texto.splitlines()
        for i, linea in enumerate(lineas, 1):
            limpia = _sin_comentario(linea)
            if "flags" not in limpia:
                continue
            ubicacion = f"{archivo}:{i}"
            for m in RE_FW_LIT.finditer(limpia):
                escrituras[m.group(1)].append(ubicacion)
                resto = limpia[m.end():].strip()
                if resto.startswith("="):
                    valor = resto[1:].strip()
                    if valor in ("True", "False"):
                        valores[m.group(1)].add(valor)
                    elif valor:
                        valores[m.group(1)].add(valor[:40])
            for m in RE_FW_SETDEFAULT.finditer(limpia):
                escrituras[m.group(1)].append(ubicacion)
            # flags.update(clave=True, otra=False) escribe claves literales.
            for m in RE_FW_UPDATE.finditer(limpia):
                for km in re.finditer(r"([A-Za-z_]\w*)\s*=", m.group(1)):
                    escrituras[km.group(1)].append(ubicacion)
                for km in re.finditer(r"""["']([^"']+)["']\s*:""", m.group(1)):
                    escrituras[km.group(1)].append(ubicacion)
            for m in RE_FR_LIT.finditer(limpia):
                lecturas[m.group(1)].append(ubicacion)
            for m in RE_FR_IN.finditer(limpia):
                lecturas[m.group(1)].append(ubicacion)
            for m in RE_FMAPA.finditer(limpia):
                escrituras[m.group(1)].append(ubicacion)

            # Claves construidas: flags[expr] o flags.get(expr)
            for m in list(RE_FSUBS.finditer(limpia)) + list(RE_FGET.finditer(limpia)):
                expr = m.group(1)
                if not any(c in expr for c in ("+", "%", "format", "join")):
                    continue
                for s in RE_STR.finditer(expr):
                    fragmento = s.group(1)
                    if fragmento:
                        dinamicas[fragmento].add(ubicacion)

        # Variables que guardan un prefijo y luego se usan como flags[var].
        prefijos = {}
        for m in RE_FVAR_PREFIJO.finditer(texto):
            prefijos[m.group(1)] = (m.group(2), _linea_de(texto, m.start()))
        for var, (frag, linea) in prefijos.items():
            if re.search(r"flags\s*\[\s*%s\s*\]" % re.escape(var), texto):
                dinamicas[frag].add(f"{archivo}:{linea}")

    declaradas = _banderas_default(scripts)
    # Descartar fragmentos basura ("-", "_") que vienen de expresiones que no
    # son claves de bandera (comparaciones, guiones, etc.).
    dinamicas = {f: v for f, v in dinamicas.items()
                 if re.search(r"[A-Za-z0-9]", f) and f.strip("_-")}
    fragmentos = set(dinamicas)
    # Un fragmento sirve como prefijo o sufijo de una clave construida.
    prefijos = {f for f in fragmentos if f.endswith("_")}
    sufijos = {f for f in fragmentos if f.startswith("_") and not f.endswith("_")}
    exactos = {f for f in fragmentos if not f.startswith("_") and not f.endswith("_")}

    # Patrones con hueco: "arco_%s_completado" -> ("arco_", "_completado").
    patrones = []
    for f in fragmentos:
        if "%" in f or "{" in f:
            partes = re.split(r"%[sd]|\{[^}]*\}", f)
            pref = partes[0] if partes else ""
            suf = partes[-1] if partes else ""
            if pref or suf:
                patrones.append((pref, suf))

    def es_dinamica(clave):
        if clave in exactos or clave in declaradas:
            return True
        if any(clave.startswith(p) for p in prefijos):
            return True
        if any(clave.endswith(s) for s in sufijos):
            return True
        for pref, suf in patrones:
            if clave.startswith(pref) and clave.endswith(suf):
                return True
        return "%" in clave

    leidas = set(lecturas)
    escritas = set(escrituras)
    solo_lectura = sorted(k for k in leidas if not es_dinamica(k) and k not in escritas)
    solo_escritura = sorted(k for k in escritas if not es_dinamica(k) and k not in leidas)
    en_uso = sorted(k for k in (leidas | escritas)
                    if k in leidas and (k in escritas or k in declaradas))

    siempre_false = sorted(
        k for k in leidas
        if k in valores and valores[k] and valores[k] <= {"False"} and k not in declaradas)

    def por_prefijo(claves):
        grupos = Counter()
        for k in claves:
            partes = k.split("_")
            grupos["_".join(partes[:2]) if len(partes) > 1 else k] += 1
        return dict(grupos.most_common(25))

    resultado = {
        "resumen": {
            "banderas_distintas": len(leidas | escritas),
            "en_uso": len(en_uso),
            "solo_lectura": len(solo_lectura),
            "solo_escritura": len(solo_escritura),
            "declaradas_en_default": len(declaradas),
            "fragmentos_dinamicos": len(fragmentos),
            "siempre_false": len(siempre_false),
        },
        "solo_lectura": [{"bandera": k, "lecturas": lecturas[k][:3]} for k in solo_lectura],
        "solo_escritura": [{"bandera": k, "escrituras": escrituras[k][:3]} for k in solo_escritura],
        "siempre_false": [{"bandera": k, "valores": sorted(valores[k]),
                           "lecturas": lecturas[k][:3]} for k in siempre_false],
        "dinamicas": [{"fragmento": f, "ejemplos": sorted(dinamicas[f])[:3]}
                      for f in sorted(fragmentos)],
        "por_prefijo": {
            "solo_lectura": por_prefijo(solo_lectura),
            "solo_escritura": por_prefijo(solo_escritura),
        },
        "limitaciones": [
            "Solo ve literales y prefijos/sufijos construidos en el propio .rpy.",
            "Banderas escritas desde JSON, persistent o saves antiguos aparecen como "
            "'solo_lectura'; pueden ser compatibilidad deliberada, no un bug.",
            "flags.update(variable) no se puede resolver: solo se detectan las claves "
            "literales pasadas por nombre o en un dict.",
            "No evalúa si una condición es alcanzable: solo si la bandera se escribe.",
        ],
    }
    if incluir_listas:
        resultado["en_uso"] = en_uso[:200]
        resultado["declaradas"] = sorted(declaradas)[:200]
    return resultado


# ─────────────────────────────────────────────────────────────────────────────
# 3. Combate
# ─────────────────────────────────────────────────────────────────────────────

RE_INIT = re.compile(r"(?m)^init[ \t]+(-?\d+)?[ \t]*(?:early[ \t]+)?python[ \t]*:")
RE_DEF = re.compile(r"(?m)^([ \t]+)def[ \t]+(\w+)[ \t]*\(([^)]*)\)[ \t]*:")
RE_ALIAS = re.compile(r"(?m)^[ \t]*(\w+)[ \t]*=[ \t]*(\w+)[ \t]*$")

FUNCIONES_CLAVE = (
    "calcular_dano", "dano_magico", "velocidad_atb", "ctb_delay",
    "multiplicador_elemento", "multiplicador_arma",
)
NOMBRES_RIESGO = ("calcular_dano", "dano_magico", "golpe", "critico", "evasion",
                  "huir", "ctb", "turno", "batalla", "combate", "dano")


def _bloques_init(texto):
    """[(prioridad, linea_inicio, texto_bloque)] de un archivo."""
    marcas = list(RE_INIT.finditer(texto))
    bloques = []
    for m in marcas:
        prioridad = int(m.group(1)) if m.group(1) else 0
        inicio = m.end()
        fin = len(texto)
        # El bloque termina en la primera línea no indentada (el siguiente init).
        offset = 0
        for linea in texto[inicio:].splitlines(True):
            if linea.strip() and not linea.startswith((" ", "\t")):
                fin = inicio + offset
                break
            offset += len(linea)
        bloques.append((prioridad, _linea_de(texto, m.start()), texto[inicio:fin]))
    return bloques


def _cuerpo_def(texto, pos_def, indent):
    """Texto desde el `def` hasta la primera línea con indentación <= la suya."""
    lineas = texto[pos_def:].splitlines(True)
    salida = [lineas[0]]
    for linea in lineas[1:]:
        if linea.strip() and len(linea) - len(linea.lstrip()) <= indent:
            break
        salida.append(linea)
    return "".join(salida)


def _contrato_retorno(cuerpo):
    """{'escalar'|'tupla'|'passthrough'|'desconocido'|'ninguno'} según los return.

    Solo se afirma un tipo cuando el ``return`` lo declara explícitamente:
    una tupla literal o una constante. ``passthrough`` marca los wrappers que
    devuelven la llamada al base; ``desconocido`` cubre variables y subíndices
    (p. ej. ``return cache[clave]``), cuyo tipo no se puede inferir aquí.
    """
    try:
        arbol = ast.parse(textwrap.dedent(cuerpo))
    except SyntaxError:
        return "ilegible"
    tipos = set()
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Return):
            if nodo.value is None:
                tipos.add("ninguno")
            elif isinstance(nodo.value, ast.Tuple):
                tipos.add("tupla")
            elif isinstance(nodo.value, ast.Constant):
                tipos.add("escalar")
            elif isinstance(nodo.value, ast.Call):
                tipos.add("passthrough")
            else:
                tipos.add("desconocido")
    concretos = tipos & {"escalar", "tupla"}
    if len(concretos) > 1:
        return "mixto:" + "+".join(sorted(concretos))
    if concretos:
        return next(iter(concretos))
    if "passthrough" in tipos:
        return "passthrough"
    if "desconocido" in tipos:
        return "desconocido"
    return "ninguno"


def _riesgos_estaticos(cuerpo, linea_base=0):
    riesgos = []
    try:
        arbol = ast.parse(textwrap.dedent(cuerpo))
    except SyntaxError as exc:
        return [{"tipo": "sintaxis", "detalle": str(exc), "severidad": "alta"}]

    # Divisiones dentro de un try que atrapa todo (Exception, ZeroDivisionError
    # o bare except) no pueden tumbar la partida: no cuentan como riesgo.
    protegidos = set()
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Try):
            atrapa_todo = any(
                h.type is None
                or (isinstance(h.type, ast.Name)
                    and h.type.id in ("Exception", "BaseException",
                                      "ZeroDivisionError"))
                for h in nodo.handlers)
            if atrapa_todo:
                for hijo in nodo.body:
                    for sub in ast.walk(hijo):
                        protegidos.add(id(sub))

    for nodo in ast.walk(arbol):
        linea = linea_base + getattr(nodo, "lineno", 1) - 1
        if (isinstance(nodo, ast.BinOp)
                and isinstance(nodo.op, (ast.Div, ast.FloorDiv))
                and id(nodo) not in protegidos):
            der = nodo.right
            # Solo nombres/atributos: len(), max(1, x) y constantes están acotados.
            if isinstance(der, (ast.Name, ast.Attribute)):
                riesgos.append({"tipo": "division_variable",
                                "detalle": ast.unparse(der),
                                "linea": linea,
                                "severidad": "alta"})
        if isinstance(nodo, ast.BinOp) and isinstance(nodo.op, ast.Mod):
            # "%s" % valor es formato, no módulo aritmético.
            if not (isinstance(nodo.left, ast.Constant)
                    and isinstance(nodo.left.value, str)):
                if isinstance(nodo.right, (ast.Name, ast.Attribute)):
                    riesgos.append({"tipo": "modulo_variable",
                                    "detalle": ast.unparse(nodo.right),
                                    "linea": linea,
                                    "severidad": "media"})
        if isinstance(nodo, ast.Call):
            f = ast.unparse(nodo.func)
            if f.endswith("randint") and len(nodo.args) == 2:
                a, b = nodo.args
                if isinstance(a, ast.UnaryOp) and isinstance(b, ast.Name):
                    pass  # randint(-var, var) es simétrico y seguro si var >= 0
                elif not all(isinstance(x, ast.Constant) for x in nodo.args):
                    riesgos.append({"tipo": "randint_variable",
                                    "detalle": ast.unparse(nodo),
                                    "linea": linea,
                                    "severidad": "baja"})
    return riesgos


def _recolectar_defs(scripts):
    defs = []
    for archivo, texto in scripts.items():
        for prioridad, linea_init, bloque in _bloques_init(texto):
            for m in RE_DEF.finditer(bloque):
                indent = len(m.group(1))
                if indent != 4:
                    continue  # solo funciones de nivel superior del init
                cuerpo = _cuerpo_def(bloque, m.start(), indent)
                defs.append({
                    "nombre": m.group(2),
                    "archivo": archivo,
                    "linea": linea_init + bloque[:m.start()].count("\n"),
                    "prioridad": prioridad,
                    "cuerpo": textwrap.dedent(cuerpo),
                    "bloque": bloque,
                    "pos": m.start(),
                    "orden": (prioridad, archivo,
                              linea_init + bloque[:m.start()].count("\n")),
                })
    defs.sort(key=lambda d: d["orden"])
    return defs


def _alias_del_bloque(bloque, pos):
    """{alias: nombre} de asignaciones `alias = nombre` antes de pos."""
    salida = {}
    for m in RE_ALIAS.finditer(bloque[:pos]):
        salida[m.group(1)] = m.group(2)
    return salida


def _cadena(defs, nombre):
    """Definiciones de `nombre` en orden, con su alias base si lo hay."""
    cadena = []
    for d in defs:
        if d["nombre"] != nombre:
            continue
        alias = _alias_del_bloque(d["bloque"], d["pos"])
        base = None
        for a, n in alias.items():
            if n == nombre:
                base = a
        cadena.append({**d, "alias_base": base})
    return cadena


class _RenpyStub:
    """Lo mínimo que las fórmulas de combate tocan de Ren'Py.

    ``display.core.get_time()`` lo usan los efectos pictóricos para medir la
    edad de un evento; devolver 0.0 mantiene la simulación determinista.
    """

    def __init__(self, rng):
        self.random = rng
        self.display = SimpleNamespace(
            core=SimpleNamespace(get_time=lambda: 0.0))

    def get_screen(self, *_a, **_k):
        return None

    def show_screen(self, *_a, **_k):
        return None

    def hide_screen(self, *_a, **_k):
        return None

    def pause(self, *_a, **_k):
        return None

    def loadable(self, *_a, **_k):
        return True

    def notify(self, *_a, **_k):
        return None

    def restart_interaction(self, *_a, **_k):
        return None

    def log(self, *_a, **_k):
        return None

    def get_registered_image(self, nombre, default=None):
        return default

    def has_image(self, *_a, **_k):
        return False


class _CombatienteStub:
    def __init__(self, **kw):
        self.nombre = kw.get("nombre", "actor")
        self.pid = kw.get("pid", "actor")
        self.nivel = kw.get("nivel", 1)
        self.hp = kw.get("hp", 100)
        self.hp_max = kw.get("hp_max", self.hp)
        self.mp = kw.get("mp", 50)
        self.mp_max = self.mp
        self.atk = kw.get("atk", 10)
        self.df = kw.get("df", 10)
        self.mag = kw.get("mag", 10)
        self.mdef = kw.get("mdef", 10)
        self.agi = kw.get("agi", 10)
        self.elemento = kw.get("elemento", "tierra")
        self.arma = kw.get("arma", "impacto")
        self.estados = dict(kw.get("estados") or {})
        self.evasion_bonus = kw.get("evasion_bonus", 0.0)
        self.afinidades_elementales = dict(kw.get("afinidades_elementales") or {})
        self.es_enemigo = kw.get("es_enemigo", False)
        self.es_jefe = kw.get("es_jefe", False)
        self.defendiendo = False
        self.vivo = True
        self.dano_flotante = 0
        self.ctb = 0
        self.ctb_mod = 1.0
        self.impacto_critico = False

    def recibir_dano(self, dano, atacante=None):
        dano = max(0, int(dano))
        self.hp = max(0, self.hp - dano)
        self.vivo = self.hp > 0
        self.dano_flotante = dano
        return dano

    def curar(self, cant):
        antes = self.hp
        self.hp = min(self.hp_max, self.hp + max(0, int(cant)))
        return self.hp - antes

    def usar_mp(self, costo):
        if self.mp >= costo:
            self.mp -= costo
            return True
        return False


def _entorno_combate():
    rng = random.Random(20261113)
    store = SimpleNamespace(
        player_don=None, nivel=1, flags={}, current_node="forja",
        combate_actual=None, gameshark_one_hit=False, gameshark_god_mode=False,
        ritual_actor_activo=None, caidos={}, personajes={}, combo_actores_activos=[],
    )
    ns = {
        "__builtins__": __builtins__,
        "renpy": _RenpyStub(rng),
        "persistent": SimpleNamespace(ritmo_rituales="instantanea"),
        "store": store,
        "random": rng,
        "copy": copy,
        "Combatiente": _CombatienteStub,
        "afinidad_elemental_obj": lambda obj, el: getattr(
            obj, "afinidades_elementales", {}).get(el, "normal"),
        "aplicar_estado_obj": lambda *_a, **_k: True,
        "mult_dificultad_enemigo": lambda: {"atk": 1.0, "hp": 1.0, "agi": 1.0},
        "magia_probabilidad_proteger": lambda _obj, p: p,
        "probabilidad_estado": lambda *_a, **_k: 1.0,
        "curar_estado": lambda *_a, **_k: True,
        "RitualVisual": lambda *_a, **_k: None,
        "Image": lambda *_a, **_k: None,
        "Transform": lambda *_a, **_k: None,
    }
    return ns, store, rng


def _ejecutar_bloque(bloque, ns):
    """Ejecuta defs, alias e imports/literales de un bloque init.

    Se ejecutan **todas** las funciones de nivel superior (no solo las de la
    lista de interés) porque los wrappers dependen de helpers como
    ``btm_fx_marcar``. Definir una función no evalúa su cuerpo, así que no
    arranca el juego ni ejecuta efectos.

    No se ejecutan llamadas de Ren'Py, bucles de registro de imágenes ni
    clases: el objetivo es reconstruir el estado de las funciones, no el juego.
    """
    try:
        arbol = ast.parse(textwrap.dedent(bloque))
    except SyntaxError:
        return {"ok": False, "motivo": "bloque no parseable"}
    fallos = []
    for nodo in arbol.body:
        try:
            if isinstance(nodo, ast.FunctionDef):
                modulo = ast.Module(body=[nodo], type_ignores=[])
                ast.fix_missing_locations(modulo)
                exec(compile(modulo, "<rpy>", "exec"), ns)
            elif isinstance(nodo, ast.Import):
                modulo = ast.Module(body=[nodo], type_ignores=[])
                ast.fix_missing_locations(modulo)
                exec(compile(modulo, "<rpy>", "exec"), ns)
            elif isinstance(nodo, ast.ImportFrom):
                modulo = ast.Module(body=[nodo], type_ignores=[])
                ast.fix_missing_locations(modulo)
                exec(compile(modulo, "<rpy>", "exec"), ns)
            elif isinstance(nodo, ast.Assign) and len(nodo.targets) == 1:
                objetivo = nodo.targets[0]
                if not isinstance(objetivo, ast.Name):
                    continue
                if isinstance(nodo.value, ast.Name):
                    if nodo.value.id in ns:
                        ns[objetivo.id] = ns[nodo.value.id]
                else:
                    try:
                        ns[objetivo.id] = ast.literal_eval(nodo.value)
                    except (ValueError, SyntaxError):
                        pass
            elif isinstance(nodo, ast.AnnAssign) and isinstance(nodo.target, ast.Name):
                try:
                    ns[nodo.target.id] = ast.literal_eval(nodo.value)
                except (ValueError, SyntaxError, TypeError):
                    pass
        except Exception as exc:  # noqa: BLE001
            fallos.append({"nodo": type(nodo).__name__, "error": str(exc)})
    return {"ok": True, "fallos": fallos}


def _actor(atk=10, df=10, nivel=1, estados=None, **kw):
    return _CombatienteStub(atk=atk, df=df, nivel=nivel, estados=estados or {},
                            hp=kw.get("hp", 500), hp_max=kw.get("hp_max", 500), **kw)


def _simular(fn, nombre, store, rng):
    """Casos extremos con actores falsos. Devuelve hallazgos, no una nota final."""
    combos = [(1, 1), (10, 10), (100, 100), (1000, 1000),
              (100, 10), (10, 100), (10000, 100), (10, 10000)]
    niveles = (1, 10, 25, 60)
    estados = ({}, {"fuerza": 1}, {"debilidad": 1},
               {"runa_ataque_doble": 1}, {"runa_defensa_doble": 1})
    dones = (None, "fuego", "sombra", "luz")

    errores, no_numericos, negativos, nan_inf = [], [], [], []
    muestras = defaultdict(list)
    total = 0
    for nivel in niveles:
        for atk, df in combos:
            for est in estados:
                store.player_don = dones[(nivel + atk + df) % len(dones)]
                store.nivel = nivel
                valores = []
                for semilla in range(12):
                    rng.seed(1000 * nivel + atk + df + semilla)
                    a = _actor(atk=atk, df=df, nivel=nivel, estados=dict(est),
                               pid="prota", elemento="luz", arma="corte")
                    d = _actor(atk=atk, df=df, nivel=nivel, estados={},
                               pid="enemigo", es_enemigo=True,
                               elemento="sombra", arma="impacto")
                    total += 1
                    try:
                        if nombre == "dano_magico":
                            r = fn(a, d, poder=max(1, atk), elemento="luz")
                        else:
                            r = fn(a, d)
                    except Exception as exc:  # noqa: BLE001
                        errores.append({"caso": f"nivel={nivel} atk={atk} df={df} "
                                                f"estados={sorted(est)}",
                                        "error": f"{type(exc).__name__}: {exc}"})
                        continue
                    valor = r[0] if isinstance(r, tuple) and r else r
                    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
                        no_numericos.append({"caso": f"nivel={nivel} atk={atk} df={df}",
                                             "valor": repr(r)[:120]})
                        continue
                    if isinstance(valor, float) and (math.isnan(valor) or math.isinf(valor)):
                        nan_inf.append({"caso": f"nivel={nivel} atk={atk} df={df}",
                                        "valor": valor})
                        continue
                    if nombre != "dano_magico" and valor < 0:
                        negativos.append({"caso": f"nivel={nivel} atk={atk} df={df}",
                                          "valor": valor})
                    valores.append(valor)
                if valores:
                    muestras[(nivel, atk, df)].append(
                        (min(valores), sum(valores) / len(valores), max(valores)))

    # Monotonía grosera: a igual nivel y df, más atk no debería bajar la mediana.
    no_monotono = []
    for nivel in niveles:
        for df in (10, 100):
            serie = [(atk, muestras.get((nivel, atk, df))) for atk in (10, 100, 1000)]
            serie = [(atk, m) for atk, m in serie if m]
            for (a1, m1), (a2, m2) in zip(serie, serie[1:]):
                med1 = sum(x[1] for x in m1) / len(m1)
                med2 = sum(x[1] for x in m2) / len(m2)
                if med2 + 1e-9 < med1:
                    no_monotono.append({"nivel": nivel, "df": df,
                                        "atk": [a1, a2], "mediana": [round(med1, 2),
                                                                     round(med2, 2)]})

    rangos = []
    for (nivel, atk, df), m in sorted(muestras.items()):
        rangos.append({"nivel": nivel, "atk": atk, "df": df,
                       "min": min(x[0] for x in m),
                       "mediana": round(sum(x[1] for x in m) / len(m), 2),
                       "max": max(x[2] for x in m)})

    return {
        "llamadas": total,
        "errores": errores[:20],
        "total_errores": len(errores),
        "no_numericos": no_numericos[:10],
        "negativos": negativos[:10],
        "nan_inf": nan_inf[:10],
        "no_monotono": no_monotono[:10],
        "rangos": rangos,
    }


def _indice_sprites(raiz):
    """(nombres definidos, rutas en disco, stems) para resolver sprites de fichas.

    Es una versión ligera de ``auditar_sprites``: no clasifica usos ni rutas
    rotas, solo reúne lo necesario para saber si el sprite de un enemigo existe.
    """
    game = os.path.join(raiz, "game")
    if not os.path.isdir(game):
        game = raiz
    scripts = cargar_scripts(raiz)
    nombres = set()
    for texto in scripts.values():
        for m in RE_IMG_DEF.finditer(texto):
            nombres.add(" ".join(m.group(1).split()))
        for m in RE_RENPY_IMG_NAME.finditer(texto):
            nombres.add(m.group(1))
    alias, _rutas = _datos_sprites(game)
    nombres |= set(alias)
    rutas_disco, stems = _inventario_disco(game)
    return nombres, rutas_disco, stems


def _auditar_enemigos(game, nombres_sprite, rutas_sprite, stems):
    datos = {}
    for relativo in ("data/enemigos.json", "data/enemigos_postdemo.json"):
        d = _json(os.path.join(game, relativo), {})
        for eid, ficha in (d.get("enemigos") or {}).items():
            datos[eid] = (relativo, ficha)

    def sprite_resuelto(sprite, eid):
        if sprite in nombres_sprite or sprite in rutas_sprite or sprite in stems:
            return True
        if sprite in (eid, eid + "1"):
            return True
        # Alias `<base>1` creados en bucle con renpy.image(_pid+"1", ...).
        if sprite.endswith("1") and (sprite[:-1] in nombres_sprite
                                     or sprite[:-1] in stems):
            return True
        # La ficha puede traer una ruta de archivo en vez de un alias.
        if "/" in sprite or sprite.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            limpia = sprite[5:] if sprite.startswith("game/") else sprite
            if limpia in rutas_sprite or os.path.isfile(os.path.join(game, limpia)):
                return True
        return False

    progresion = _json(os.path.join(game, "data/progresion_ff4_jh.json"), {})
    curvas = (progresion.get("curvas") or {}).get("prota") or []
    jobs_texto = ""
    try:
        jobs_texto = _leer(os.path.join(game, "18_enemigos_economia.rpy"))
    except OSError:
        pass
    m = re.search(r"JOB_ENEMIGO\s*=\s*(\{.*?\n    \})", jobs_texto, re.S)
    jobs = {}
    if m:
        try:
            jobs = ast.literal_eval(m.group(1))
        except (ValueError, SyntaxError):
            jobs = {}
    items = set()
    for relativo in ("data/enemigos.json", "data/enemigos_postdemo.json"):
        items |= set((_json(os.path.join(game, relativo), {}).get("items") or {}))

    hallazgos = []
    stats = []
    for eid, (origen, f) in sorted(datos.items()):
        nivel = f.get("nivel")
        job = f.get("job")
        if not isinstance(nivel, int) or not (1 <= nivel <= 100):
            hallazgos.append({"id": eid, "tipo": "nivel_invalido", "valor": nivel})
            continue
        if job not in jobs:
            hallazgos.append({"id": eid, "tipo": "job_desconocido", "valor": job})
        if not f.get("sprite"):
            hallazgos.append({"id": eid, "tipo": "sin_sprite"})
        else:
            sprite = f["sprite"]
            if not sprite_resuelto(sprite, eid):
                hallazgos.append({"id": eid, "tipo": "sprite_no_resuelto",
                                  "valor": sprite})
        for campo in ("oro_min", "oro_max"):
            if campo in f and not isinstance(f[campo], (int, float)):
                hallazgos.append({"id": eid, "tipo": f"{campo}_no_numerico",
                                  "valor": f[campo]})
        if isinstance(f.get("oro_min"), (int, float)) and isinstance(f.get("oro_max"), (int, float)):
            if f["oro_min"] > f["oro_max"]:
                hallazgos.append({"id": eid, "tipo": "oro_min_mayor_que_max",
                                  "valor": [f["oro_min"], f["oro_max"]]})
        for drop in f.get("drops") or []:
            if drop.get("item") not in items:
                hallazgos.append({"id": eid, "tipo": "drop_inexistente",
                                  "valor": drop.get("item")})
            p = drop.get("probabilidad")
            if p is not None and not (0 <= p <= 1):
                hallazgos.append({"id": eid, "tipo": "drop_probabilidad",
                                  "valor": p})
        for el, valor in (f.get("afin") or {}).items():
            if valor not in ("normal", "resiste", "debil", "nulo", "absorbe"):
                hallazgos.append({"id": eid, "tipo": "afinidad_invalida",
                                  "valor": [el, valor]})

        # Estadísticas derivadas (misma fórmula que crear_enemigo_db).
        fila = curvas[nivel - 1] if 0 < nivel <= len(curvas) else None
        if fila and job in jobs:
            j = jobs[job]
            hp = f.get("hp", int(fila["hp"] * .48 * j["hp"]))
            atk = f.get("atk", int((5 + fila["fue"]) * .75 * j["atk"]))
            df = f.get("df", int((3 + fila["def"]) * .70 * j["df"]))
            mag = f.get("mag", int((5 + fila["int"]) * .75 * j["mag"]))
            mdef = f.get("mdef", int((3 + fila["vol"]) * .70 * j["mdef"]))
            stats.append({"id": eid, "nivel": nivel, "job": job, "hp": hp,
                          "atk": atk, "df": df, "mag": mag, "mdef": mdef,
                          "jefe": bool(f.get("jefe")),
                          "poder": round(atk * (1 + nivel * .07) + mag * .5, 1)})

    # Outliers de poder dentro de la misma banda de nivel (±3).
    # Los jefes se excluyen: su pico de stats es deliberado.
    outliers = []
    for s in stats:
        if s.get("jefe"):
            continue
        banda = [o["poder"] for o in stats
                 if not o.get("jefe") and abs(o["nivel"] - s["nivel"]) <= 3
                 and o is not s]
        if len(banda) < 4:
            continue
        banda.sort()
        mediana = banda[len(banda) // 2]
        if mediana <= 0:
            continue
        ratio = s["poder"] / mediana
        if ratio >= 2.5 or ratio <= 0.35:
            outliers.append({**s, "ratio_vs_banda": round(ratio, 2)})

    return {
        "total_enemigos": len(datos),
        "hallazgos": hallazgos[:120],
        "total_hallazgos": len(hallazgos),
        "outliers_poder": outliers[:20],
        "limitaciones": [
            "Las stats derivadas replican crear_enemigo_db; los overrides de "
            "85_ajustes_jefes y otros sistemas no se aplican aquí.",
            "El índice de poder es una heurística para ordenar revisión, no una "
            "medición de dificultad real (no incluye equipo, grupo ni estados).",
        ],
    }


def auditar_combate(raiz, args=None):
    """Overrides, riesgos estáticos y simulación de las fórmulas de combate."""
    args = args or {}
    simular = bool(args.get("simular", True))
    game = os.path.join(raiz, "game")
    if not os.path.isdir(game):
        game = raiz
    scripts = cargar_scripts(raiz)
    defs = _recolectar_defs(scripts)

    nombres = set(FUNCIONES_CLAVE)
    for d in defs:
        if any(p in d["nombre"] for p in NOMBRES_RIESGO):
            nombres.add(d["nombre"])

    overrides = {}
    for nombre in sorted(nombres):
        cadena = _cadena(defs, nombre)
        if not cadena:
            continue
        efectiva = cadena[-1]
        contratos = sorted({_contrato_retorno(d["cuerpo"]) for d in cadena})
        # Un wrapper passthrough, un return sin valor o un tipo desconocido no
        # contradicen el núcleo: solo los tipos concretos (escalar/tupla) cuentan.
        concretos = sorted(c for c in contratos
                           if c in ("escalar", "tupla") or c.startswith("mixto:"))
        overrides[nombre] = {
            "definiciones": len(cadena),
            "efectiva": f"{efectiva['archivo']}:{efectiva['linea']} "
                        f"(init {efectiva['prioridad']})",
            "prioridades": [d["prioridad"] for d in cadena],
            "alias_base": [d["alias_base"] for d in cadena if d["alias_base"]],
            "contratos_retorno": contratos,
            "contratos_concretos": concretos,
            "contrato_inconsistente": len(concretos) > 1,
            "definiciones_detalle": [
                {"archivo": d["archivo"], "linea": d["linea"],
                 "prioridad": d["prioridad"],
                 "alias_base": d["alias_base"]}
                for d in cadena],
        }

    riesgos = []
    for nombre in sorted(nombres):
        for d in _cadena(defs, nombre):
            for r in _riesgos_estaticos(d["cuerpo"], d["linea"]):
                riesgos.append({"funcion": nombre, "archivo": d["archivo"],
                                **r})

    simulacion = {}
    if simular:
        ns, store, rng = _entorno_combate()
        fallos_ejecucion = []
        nodos_omitidos = []
        # Procesar bloques completos en orden de init, pero solo defs/alias/imports.
        bloques = []
        for archivo, texto in scripts.items():
            for prioridad, linea_init, bloque in _bloques_init(texto):
                bloques.append((prioridad, archivo, linea_init, bloque))
        for prioridad, archivo, linea_init, bloque in sorted(bloques):
            r = _ejecutar_bloque(bloque, ns)
            if not r.get("ok"):
                fallos_ejecucion.append({"archivo": archivo, "linea": linea_init,
                                         "motivo": r.get("motivo")})
            for fallo in r.get("fallos") or []:
                nodos_omitidos.append({"archivo": archivo, "linea": linea_init, **fallo})
        for nombre in ("calcular_dano", "dano_magico"):
            fn = ns.get(nombre)
            if not callable(fn):
                simulacion[nombre] = {"evaluado": False,
                                      "motivo": "no se pudo reconstruir la función"}
                continue
            resultado = _simular(fn, nombre, store, rng)
            resultado["evaluado"] = True
            resultado["funcion_efectiva"] = overrides.get(nombre, {}).get("efectiva")
            simulacion[nombre] = resultado
        if fallos_ejecucion:
            simulacion["_bloques_no_parseados"] = fallos_ejecucion[:20]
        if nodos_omitidos:
            simulacion["_nodos_omitidos"] = nodos_omitidos[:20]

    indice = args.get("_indice_sprites")
    if indice is None:
        indice = _indice_sprites(raiz)
    enemigos = _auditar_enemigos(game, *indice)

    return {
        "resumen": {
            "funciones_auditadas": len(overrides),
            "funciones_con_multiples_definiciones": sum(
                1 for o in overrides.values() if o["definiciones"] > 1),
            "contratos_inconsistentes": sorted(
                n for n, o in overrides.items() if o["contrato_inconsistente"]),
            "riesgos_estaticos": len(riesgos),
            "enemigos": enemigos["total_enemigos"],
            "hallazgos_enemigos": enemigos["total_hallazgos"],
        },
        "overrides": overrides,
        "riesgos_estaticos": riesgos[:80],
        "simulacion": simulacion,
        "enemigos": enemigos,
        "limitaciones": [
            "La simulación usa actores falsos y un RNG con semilla fija; no reproduce "
            "equipo, pasivas ni el estado real de una partida.",
            "Solo se ejecutan defs, alias, imports y literales de los bloques init; "
            "los registros de imágenes y bucles de datos se omiten a propósito.",
            "Los nodos que no se pudieron ejecutar se listan en "
            "`simulacion._nodos_omitidos`; no se ocultan, pero tampoco se simulan.",
            "Una función marcada 'no evaluable' no está rota: depende de código que "
            "este auditor no reconstruye.",
        ],
    }


# ─────────────────────────────────────────────────────────────────────────────
# 4. Informe agregado
# ─────────────────────────────────────────────────────────────────────────────


def auditar_todo(raiz, args=None):
    args = args or {}
    sprites = auditar_sprites(raiz, args)
    flags = auditar_flags(raiz, args)
    # Reutilizar el índice de sprites ya calculado para resolver las fichas.
    args_combate = dict(args)
    args_combate["_indice_sprites"] = _indice_sprites(raiz)
    combate = auditar_combate(raiz, args_combate)

    propuestas = []
    if sprites["resumen"]["faltantes"]:
        propuestas.append({
            "prioridad": "P0", "tipo": "sprites_faltantes",
            "detalle": "%d imágenes referenciadas no existen ni están definidas." %
                       sprites["resumen"]["faltantes"],
            "items": sprites["faltantes"][:40]})
    if sprites["resumen"]["rutas_rotas"]:
        propuestas.append({
            "prioridad": "P1", "tipo": "rutas_de_imagen_rotas",
            "detalle": "%d rutas de imagen no existen en disco." %
                       sprites["resumen"]["rutas_rotas"],
            "items": sprites["rutas_rotas"][:40]})
    if sprites["resumen"]["definidas_sin_uso"]:
        propuestas.append({
            "prioridad": "P2", "tipo": "sprites_sin_uso",
            "detalle": "%d imágenes definidas no se referencian en ningún script." %
                       sprites["resumen"]["definidas_sin_uso"],
            "items": sprites["definidas_sin_uso"][:40]})
    riesgos_altos = [r for r in combate["riesgos_estaticos"]
                     if r.get("severidad") == "alta"]
    if riesgos_altos:
        propuestas.append({
            "prioridad": "P1", "tipo": "riesgos_estaticos_combate",
            "detalle": "%d divisiones por variables sin guarda visible; verificar que "
                       "el divisor no pueda ser 0." % len(riesgos_altos),
            "items": riesgos_altos[:40]})
    if combate["resumen"]["contratos_inconsistentes"]:
        propuestas.append({
            "prioridad": "P1", "tipo": "contrato_retorno_inconsistente",
            "detalle": "Funciones con returns de tipos concretos distintos entre "
                       "overrides (los wrappers passthrough no cuentan).",
            "items": combate["resumen"]["contratos_inconsistentes"]})
    errores_sim = {n: s.get("total_errores", 0)
                   for n, s in combate["simulacion"].items()
                   if isinstance(s, dict) and s.get("total_errores")}
    if errores_sim:
        propuestas.append({
            "prioridad": "P0", "tipo": "combate_lanza_excepcion",
            "detalle": "La simulación de combate produjo excepciones.",
            "items": errores_sim})
    if flags["resumen"]["solo_lectura"]:
        propuestas.append({
            "prioridad": "P1", "tipo": "banderas_solo_lectura",
            "detalle": "%d banderas se leen pero nunca se escriben (o son legado)." %
                       flags["resumen"]["solo_lectura"],
            "items": flags["solo_lectura"][:60]})
    if flags["resumen"]["siempre_false"]:
        propuestas.append({
            "prioridad": "P1", "tipo": "banderas_siempre_false",
            "detalle": "%d banderas solo se escriben en False pero se leen." %
                       flags["resumen"]["siempre_false"],
            "items": flags["siempre_false"][:40]})
    if combate["enemigos"]["hallazgos"]:
        propuestas.append({
            "prioridad": "P1", "tipo": "enemigos_inconsistentes",
            "detalle": "%d fichas de enemigo con datos inválidos." %
                       combate["enemigos"]["total_hallazgos"],
            "items": combate["enemigos"]["hallazgos"][:40]})
    if combate["enemigos"]["outliers_poder"]:
        propuestas.append({
            "prioridad": "P2", "tipo": "enemigos_outliers",
            "detalle": "%d enemigos se salen del poder típico de su banda de nivel." %
                       len(combate["enemigos"]["outliers_poder"]),
            "items": combate["enemigos"]["outliers_poder"][:20]})

    return {
        "resumen": {
            "sprites": sprites["resumen"],
            "flags": flags["resumen"],
            "combate": combate["resumen"],
            "propuestas": len(propuestas),
        },
        "propuestas": propuestas,
        "sprites": sprites,
        "flags": flags,
        "combate": combate,
    }
