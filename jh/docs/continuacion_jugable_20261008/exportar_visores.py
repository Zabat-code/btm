"""Exportar los recursos existentes de JH a los cuatro visores locales.

No inicia Ren'Py, no modifica recursos del juego ni reconstruye demos.
Las miniaturas son copias para navegación; el visor ampliado abre el original.
"""
from pathlib import Path
import ast
import hashlib
import importlib.util
import json
import re
import shutil
import textwrap
from urllib.parse import quote
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "game"
OUT = Path("/home/gerardo/Desktop/Mapa-Ciudadela-borrador")
BASE = "/mapa-borrador"
ASSETS = OUT / "revision-assets"
THUMBS = OUT / "revision-miniaturas"
ASSETS.mkdir(exist_ok=True)
THUMBS.mkdir(exist_ok=True)
cache = {}
missing = []


def blocks(path):
    source = path.read_text()
    matches = list(re.finditer(r"^init(?: -?\d+)? python:\s*$", source, re.M))
    for match in matches:
        rest = source[match.end():]
        end = re.search(r"^(?:init |define |image |label |screen |transform |default )", rest, re.M)
        body = textwrap.dedent(rest[:end.start()] if end else rest)
        try:
            yield ast.parse(body)
        except SyntaxError:
            continue


def literal(path, name, fallback=None):
    for tree in blocks(path):
        for stmt in tree.body:
            if isinstance(stmt, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in stmt.targets):
                try:
                    return ast.literal_eval(stmt.value)
                except (ValueError, TypeError):
                    pass
    return fallback


def node_literals(path):
    result = {}
    for tree in blocks(path):
        for stmt in tree.body:
            if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                call = stmt.value
                if isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name) and call.func.value.id == "NODOS" and call.func.attr == "update":
                    try:
                        result.update(ast.literal_eval(call.args[0]))
                    except (ValueError, TypeError):
                        pass
    return result


def asset(value):
    if not value:
        return None
    source = Path(value)
    if not source.is_absolute():
        source = (ROOT / source if str(source).startswith("game/") else GAME / source)
    if not source.is_file():
        missing.append(str(source))
        return None
    source = source.resolve()
    if source in cache:
        return cache[source]
    stat = source.stat()
    key = hashlib.sha256((str(source) + str(stat.st_size) + str(stat.st_mtime_ns)).encode()).hexdigest()[:16]
    link = ASSETS / (key + "-" + source.name)
    if not link.exists():
        link.symlink_to(source)
    thumbnail = THUMBS / (key + ".webp")
    with Image.open(source) as im:
        size = list(im.size)
        if not thumbnail.exists():
            im = im.convert("RGBA")
            im.thumbnail((480, 480), Image.Resampling.LANCZOS)
            im.save(thumbnail, "WEBP", quality=80, method=3)
    info = {
        "original": BASE + "/revision-assets/" + quote(link.name),
        "miniatura": BASE + "/revision-miniaturas/" + thumbnail.name,
        "archivo": str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else source.name,
        "tamano": size,
    }
    cache[source] = info
    return info


sources = {p: p.read_text() for p in sorted(GAME.glob("*.rpy"))}
images, names = {}, {}
for path, source in sources.items():
    for match in re.finditer(r'^image\s+([\w ]+)\s*=\s*(?:Transform\()?(["\'])(images/[^"\']+)\2', source, re.M):
        images[match.group(1).strip()] = match.group(3)
    for match in re.finditer(r'^define\s+(\w+)\s*=\s*Character\((["\'])(.*?)\2', source, re.M):
        names[match.group(1)] = match.group(3)
names.update({"p": "Kael", "prota": "Kael", "vecina_cueva": "Adela", "fugitivo_ren": "Ren", "viajera_coliseo": "Ren · disfraz", "minero_galeria": "Minero de la galería"})

nights = literal(GAME / "89_fondos_horarios.rpy", "BG_VARIANTES_NOCTURNAS", {})


def background(bg, fixed=False):
    variant = nights.get(bg, {})
    day = variant.get("dia") or images.get(bg)
    night = day if fixed else variant.get("noche", day)
    return {
        "id": bg,
        "dia": asset(day),
        "noche": asset(night),
        "constante": bool(fixed or variant.get("constante")),
        "sin_noche": bool(not fixed and not variant.get("noche")),
    }


def aplicar_ciudadela_autor(datos, info):
    """Exportar el mapa vigente de JH sin editar el borrador guardado del autor."""
    source = GAME / "59_ciudadela_autor.rpy"
    if not source.is_file():
        return
    posiciones = literal(source, "CIUDADELA_AUTOR_POSICIONES", {})
    rutas = literal(source, "CIUDADELA_AUTOR_RUTAS", {})
    aliases = literal(source, "CIUDADELA_AUTOR_ALIAS", {})
    if not posiciones:
        return
    datos["mapas"]["ciudad"] = posiciones
    for nid, conexiones in rutas.items():
        datos["nodos"][nid]["conexiones"] = conexiones
    datos["nodos"]["camino_exterior_ciudadela"]["conexiones"]["norte"] = "puertas_ciudadela"
    for alias, destino in aliases.items():
        candidatos = info.setdefault(destino, {}).setdefault("npcs", [])
        for npc in info.get(alias, {}).get("npcs", []):
            if npc not in candidatos:
                candidatos.append(npc)
        datos["nodos"].pop(alias, None)


old = json.loads((OUT / "mapa-datos.json").read_text())
old_nodes = old["nodos"]
old_info = node_literals(GAME / "30_ciudadela_nodos.rpy")
aplicar_ciudadela_autor(old, old_info)
nodes = {}
maps = []
ald = node_literals(GAME / "22_aldenbrock_nodos.rpy")
ald_names = literal(GAME / "11_mochila.rpy", "MAPA_NOMBRE", {})
ald_grid = literal(GAME / "11_mochila.rpy", "MAPA_GRID", {})
for nid, data in ald.items():
    if nid not in ald_grid:
        continue
    nodes[nid] = {
        "id": nid, "nombre": ald_names.get(nid, nid).replace("[player_name!q]", "Kael"),
        "conexiones": data.get("conexiones", {}), "npcs": data.get("npcs", []),
        "fondo": background(data["bg"]), "nota": "Aldenbrock antes del ataque.",
        "salvaje": bool(data.get("salvaje")), "etapa": "Inicio",
    }
maps.append({"id": "ALD_INICIO", "nombre": "Aldenbrock · inicio", "grupo": "Inicio y Ciudadela", "posiciones": ald_grid})
for nid, data in old_nodes.items():
    nodes[nid] = {
        "id": nid, "nombre": data["nombre"], "conexiones": data["conexiones"],
        "npcs": old_info.get(nid, {}).get("npcs", []), "fondo": background(data["bg"]),
        "nota": data.get("nota", ["", ""])[-1], "etapa": "Inicio y Ciudadela",
        "salvaje": nid in ("sendero_montana", "sendero_rocas_ciudadela", "paso_montanoso", "cantera_norte", "collado_caravana", "desfiladero_norte", "cresta_norte", "cruce_cueva_huida"),
    }
old_titles = {"ciudad": "Ciudadela", "norte": "Montañas y mina", "sur": "Bosque, costa y huida", "subsuelo": "Subsuelo · siete galerías"}
for key, grid in old["mapas"].items():
    maps.append({"id": key, "nombre": old_titles[key], "grupo": "Inicio y Ciudadela", "posiciones": grid})
all_grid = {}
for key, delta in {"ciudad": (0, 0), "norte": (-3, -5), "sur": (-3, 5), "subsuelo": (-1, -1)}.items():
    for nid, (x, y) in old["mapas"][key].items():
        all_grid.setdefault(nid, [x + delta[0], y + delta[1]])
maps.insert(2, {"id": "CID_TODO", "nombre": "Ciudadela · todas las rutas", "grupo": "Inicio y Ciudadela", "posiciones": all_grid})

spec = importlib.util.spec_from_file_location("jh_mundo_visor", GAME / "python-packages/campana_mundo.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
world = module.construir_mundo()
npc_locations = literal(GAME / "65_campana_nodos.rpy", "CAMPANA_NPC_LUGARES", {})
npc_locations.update(literal(GAME / "68_aldea_habitantes.rpy", "ALDEA_REPARTO_RETORNO", {}))
post_path = GAME / "data/historias_postdemo.json"
post = json.loads(post_path.read_text()) if post_path.is_file() else {"personajes":{},"reparto":{}}
for pid, ficha in post["personajes"].items():
    names[pid] = ficha["nombre"]
title_special = {"BASE": "Base de la secta", "PALACIO": "Palacio de Extenia", "ALD_REGRESO": "Aldenbrock · regreso", "BARCO": "Barco · tres espacios", "FINAL": "Continente Olvidado"}
for nid, data in world["nodos"].items():
    code = data["region_campana"]
    npcs = list(data.get("npcs", []))
    npcs += [pid for pid, location in npc_locations.items() if location == nid]
    npcs += post["reparto"].get(nid, [])
    if nid == "qaz_muelle":
        npcs.append("maese_ferro")
    shared = sum(other["bg"] == data["bg"] for other in world["nodos"].values())
    nodes[nid] = {
        "id": nid, "nombre": data["nombre"], "conexiones": data["conexiones"], "npcs": list(dict.fromkeys(npcs)),
        "fondo": background(data["bg"], data.get("interior_constante", False)),
        "nota": "El fondo está compartido con otros lugares; la continuación aún necesita arte propio." if shared > 2 else "",
        "servicio": data.get("servicio"), "nivel": data.get("nivel_zona"), "salvaje": bool(data.get("salvaje")),
        "requiere": data.get("requiere"), "etapa": "Continuación",
    }
for code, grid in world["mapas"].items():
    maps.append({"id": code, "nombre": world["ciudades"].get(code, {}).get("nombre", title_special.get(code, code)), "grupo": "Continuación", "posiciones": grid})

# Las puertas aparecen como enlaces a otro mapa; no se inventan distancias mundiales.
for data in nodes.values():
    data["lugares"] = [m["id"] for m in maps if data["id"] in m["posiciones"]]

fichas = json.loads((ROOT / "docs/arte/enemigos120_20261008/FICHAS_Y_PROMPTS.json").read_text())["recursos"]
tanda = json.loads((ROOT / "docs/arte/enemigos120_20261008/TANDA_GENERADA_EN_PAUSA.json").read_text())["recursos"]
pending = {(r["id"], r["tipo"]): r for r in tanda}
bocetos_simples = json.loads((GAME / "data/bocetos_iniciales.json").read_text())["bocetos"]
regions = {"aldenbrock": "Aldenbrock", "ciudadela": "Ciudadela", "bosque_gris": "Bosque Gris", "norte_ciudadela": "Montañas del norte", "subsuelo": "Subsuelo", "puerto_ballenar": "Ballenar", "caleta_rovena": "Rovena", "bahia_wyndmere": "Wyndmere", "lumenia": "Lumensia", "slevferia": "Slevferia", "extenia": "Extenia", "quazelia": "Quazelia", "continente_olvidado": "Continente Olvidado", "mar_abierto": "Mar abierto", "bosque_costero": "Bosque costero", "coliseo": "Coliseo", "gremio": "Gremio", "veltes": "Veltes", "templos": "Templos"}
db = json.loads((GAME / "data/enemigos.json").read_text())["enemigos"]
post_enemigos = json.loads((GAME / "data/enemigos_postdemo.json").read_text()) if (GAME / "data/enemigos_postdemo.json").exists() else {"enemigos":{},"arte":{}}
db.update(post_enemigos["enemigos"])
enemies = []
for ficha in fichas:
    entry = {
        "id": ficha["id"], "nombre": ficha["nombre"], "grupo": regions.get(ficha["region"], ficha["region"]),
        "nota": ficha.get("nota_kael", ""), "variantes": [], "nuevo": ficha.get("origen") == "diseño original nuevo",
        "historia": ficha["id"] in post_enemigos["enemigos"],
        "en_juego": ficha["id"] in db, "tipo": "Jefe" if ficha.get("jefe") else "Criatura o rival",
    }
    for kind, title in (("sprite", "Sprite de combate"), ("boceto", "Boceto del bestiario")):
        incorporado = post_enemigos["arte"].get(ficha["id"],{})
        route = incorporado.get(kind) or ficha.get(kind)
        status = ficha.get(kind + "_estado")
        if incorporado.get(kind):
            status = "integrado"
        extra = pending.get((ficha["id"], kind))
        candidate = ROOT / route if route and route.startswith("game/") else GAME / route if route else None
        if (not candidate or not candidate.is_file()) and extra:
            route = extra["archivo_generado"]
            status = "generado"
        info = asset(route)
        sencillo = asset(bocetos_simples.get(ficha["id"])) if kind == "boceto" else None
        if sencillo:
            entry["variantes"].append({"nombre":"Boceto sencillo aprobado", "tipo":"boceto", "recurso":sencillo, "estado":"Boceto aprobado"})
            if info and info["archivo"] != sencillo["archivo"]:
                entry["variantes"].append({"nombre":"Boceto detallado conservado", "tipo":"alternativa", "recurso":info, "estado":"Alternativa"})
        elif info:
            entry["variantes"].append({"nombre": title, "tipo": kind, "recurso": info, "estado": "Pendiente de integrar" if status == "generado" else "Arte existente"})
        if extra and route != extra["archivo_generado"] and "Alternativa" in extra.get("estado", ""):
            entry["variantes"].append({"nombre": "Boceto detallado conservado", "tipo": "alternativa", "recurso": asset(extra["archivo_generado"]), "estado": "Alternativa"})
    entry["estado"] = "Sin sprite todavía" if not any(v["tipo"] == "sprite" for v in entry["variantes"]) else "Pendiente de integrar" if any(v["estado"] == "Pendiente de integrar" and v["tipo"] == "sprite" for v in entry["variantes"]) else "Arte existente"
    if entry["historia"]:
        entry["estado"] = "Integrado en JH"
        for variante in entry["variantes"]:
            if variante["tipo"] == "sprite": variante["estado"] = "Integrado en JH"
    enemies.append(entry)

# Agrupar arte compartido de NPC sin multiplicar el mismo dibujo.
population = literal(GAME / "36_ciudadela_vidas_y_misiones.rpy", "POBLACION_CIUDADELA", {})
for pid, (name, node, route, phrase) in population.items():
    names[pid] = name
    images[pid + "1"] = route
gestures = json.loads((GAME / "images/sprites/composicion_expresiones.json").read_text())
characters = {}
partners = {"prota", "mira", "dorian", "sable", "wren", "theron", "elyra", "bram"}


def add_character(pid, route, label=None):
    info = asset(route)
    if not info:
        return
    key = info["original"]
    name = label or names.get(pid, pid.replace("_", " ").title())
    if key in characters:
        if name not in characters[key]["alias"]:
            characters[key]["alias"].append(name)
        return
    characters[key] = {
        "id": pid, "nombre": name, "alias": [name],
        "grupo": "Protagonista y compañeros" if pid in partners else "Habitantes y otros personajes",
        "estado": "Arte existente", "variantes": [{"nombre": "Neutral", "tipo": "sprite", "recurso": info}],
        "nota": "",
    }
    if pid in gestures or pid == "prota":
        for gesture in ("feliz", "triste", "enojado", "sorprendido"):
            p = GAME / ("images/sprites/expresiones_kael/%s.png" % gesture if pid == "prota" else "images/sprites/expresiones_corregidas/%s/%s.png" % (pid, gesture))
            if p.is_file():
                characters[key]["variantes"].append({"nombre": gesture.capitalize(), "tipo": "sprite", "recurso": asset(p)})


for pid, data in gestures.items():
    route = "images/sprites/expresiones_corregidas/%s/neutral.png" % pid
    if not (GAME / route).is_file():
        route = data["base"]
    add_character(pid, route, names.get(pid, pid.title()))
add_character("prota", "images/sprites/prota1.png", "Kael")
for tag, route in images.items():
    if tag.startswith("bg_") or "images/sprites/combate/" in route or " " in tag:
        continue
    pid = re.sub(r"1$", "", tag)
    if pid in partners or tag.startswith(("flecha_", "combate_")):
        continue
    if route.startswith("images/sprites/") or pid in ("gorrak", "occam", "morwena", "destigio", "veltes"):
        add_character(pid, route)
# Bases sin alias público, disponibles en el simulador de arte.
known = {c["variantes"][0]["recurso"]["archivo"] for c in characters.values()}
for p in sorted((GAME / "images/sprites").glob("*.png")):
    if str(p.relative_to(ROOT)) in known or p.name in ("prota1.png", "theron.png"):
        continue
    pid = re.sub(r"(?:-v\d+|1)$", "", p.stem)
    nice = {"bastian": "Bastián", "civil_archivero": "Base del archivero", "civil_artesano": "Base del artesano", "civil_elfa": "Base de la elfa", "civil_vecina": "Base de la vecina", "ren_revelado": "Ren", "ren_disfraz": "Ren · disfraz"}
    add_character(pid, p, nice.get(pid))
npcs = sorted(characters.values(), key=lambda c: (c["grupo"] != "Protagonista y compañeros", c["nombre"]))
for pid, ficha in post["personajes"].items():
    route = "images/dev_placeholders/personajes/dev_ph_" + pid + ".png"
    if (GAME / route).is_file():
        npcs.append({"id":pid,"nombre":ficha["nombre"],"alias":[ficha["nombre"]],
            "grupo":"Vecinos posteriores · " + ficha["ciudad"],"estado":"Marcador provisional",
            "variantes":[{"nombre":"Marcador con nombre","tipo":"sprite","recurso":asset(route)}],
            "nota":ficha["oficio"] + ". Lugar: " + nodes[ficha["nodo"]]["nombre"]})
for c in npcs:
    if len(c["alias"]) > 1:
        c["nota"] = "Este dibujo también se usa para: " + ", ".join(c["alias"][1:]) + "."

battle = []
weapons = {"punzante": "Lanza · punzante", "mazas": "Maza", "impacto": "Hacha · impacto", "proyectil": "Arco · proyectil", "manolimpia": "Guantes de cuero"}
for pid in ("kael", "sable"):
    folder = GAME / "images/sprites/combate"
    main = folder / ("kael-v1.png" if pid == "kael" else "sable-base-v1.png")
    poses = {"Base": main, "Ataque": folder / (pid + "-ataque-v1.png"), "Defensa": folder / (pid + "-defensa-v1.png"), "Daño": folder / (pid + "-dano-v1.png")}
    for pose, route in poses.items():
        battle.append({"id": pid + "-" + pose, "nombre": pid.title() + " · " + pose, "grupo": pid.title(), "tipo": "Poses", "estado": "Arte existente", "nota": "Pose original de combate.", "variantes": [{"nombre": pose, "tipo": "sprite", "recurso": asset(route)}]})
    for kind, name in weapons.items():
        if pid == "sable" and kind == "manolimpia":
            name = "Guanteletes metálicos"
        version = 2 if pid == "sable" and kind == "proyectil" else 1
        route = folder / ("armas/%s-%s-base-v%d.png" % (pid, kind, version))
        battle.append({"id": pid + "-" + kind, "nombre": pid.title() + " · " + name, "grupo": pid.title(), "tipo": "Armas", "estado": "Arte existente", "nota": "Variante base por arma. El juego conserva esta misma pose durante ataque, defensa y daño para mantener el equipo visible.", "variantes": [{"nombre": name, "tipo": "sprite", "recurso": asset(route)}]})

payload = {"mapas": maps, "nodos": nodes, "nombres": names, "enemigos": enemies, "npc": npcs, "combate": battle}
(OUT / "revision-datos.js").write_text("const REVISION = " + json.dumps(payload, ensure_ascii=False) + ";\n")


def html_page(page, title, intro, content):
    links = [("mapas", BASE + "/", "Mapas y fondos"), ("editor", BASE + "/editor/", "Editar nodos"), ("enemigos", BASE + "/enemigos/", "Enemigos"), ("bocetos", BASE + "/enemigos/simples/", "Bocetos sencillos"), ("npc", BASE + "/npc/", "Personajes y NPC"), ("combate", BASE + "/combate/", "Kael y Sable"), ("placeholders", BASE + "/placeholders/", "Provisionales")]
    nav = "".join('<a href="%s"%s>%s</a>' % (url, ' aria-current="page"' if key == page else "", label) for key, url, label in links)
    version = hashlib.sha256((OUT / "revision-datos.js").read_bytes()).hexdigest()[:12]
    css_version = hashlib.sha256((OUT / "revision.css").read_bytes()).hexdigest()[:12]
    js_version = hashlib.sha256((OUT / "revision.js").read_bytes()).hexdigest()[:12]
    modal = """
    <dialog id="ampliacion" aria-labelledby="dialogo-titulo">
      <div class="dialog-heading"><h2 id="dialogo-titulo"></h2><button id="cerrar-dialogo" type="button">Cerrar · Esc</button></div>
      <div class="dialog-layout">
        <div id="dialogo-imagen" class="dialog-art" data-fondo="claro"></div>
        <aside class="dialog-aside">
          <p id="dialogo-grupo" class="eyebrow"></p><p id="dialogo-nota"></p>
          <label for="dialogo-variantes">Versión de la imagen</label><select id="dialogo-variantes"></select>
          <label for="fondo-transparencia">Fondo del visor</label><select id="fondo-transparencia"><option value="claro">Claro</option><option value="oscuro">Oscuro</option><option value="cuadricula">Cuadrícula · transparencia</option></select>
          <p id="dialogo-estado" class="badge"></p><p id="dialogo-tamano" class="meta"></p>
          <div class="dialog-nav"><button id="dialogo-anterior" type="button" aria-label="Imagen anterior">←</button><span id="dialogo-contador"></span><button id="dialogo-siguiente" type="button" aria-label="Imagen siguiente">→</button></div>
          <p><a id="dialogo-original" target="_blank" rel="noopener">Abrir imagen original</a></p><p id="dialogo-archivo" class="file"></p>
        </aside>
      </div>
    </dialog>"""
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Braviestale · {title}</title><link rel="stylesheet" href="{BASE}/revision.css?v={css_version}"></head>
<body data-page="{page}">
<header class="top"><div class="eyebrow">Braviestale · JH · revisión local</div>
<div class="headline"><h1>{title}</h1><span id="resumen" class="count"></span></div>
<p class="intro">{intro}</p><nav class="tabs" aria-label="Visores de Braviestale">{nav}</nav></header>
{content}
<footer class="footer">Pulsa una imagen para ampliarla. En el visor, ← y → recorren las imágenes y Esc cierra. Los originales del juego se conservan.</footer>
{modal}
<script src="{BASE}/revision-datos.js?v={version}"></script><script src="{BASE}/revision.js?v={js_version}"></script></body></html>"""


map_content = """
<main class="workspace">
  <nav id="lista-mapas" class="sidebar" aria-label="Regiones y mapas"></nav>
  <section class="map-area" aria-labelledby="mapa-titulo">
    <div class="toolbar"><input id="busqueda-nodos" type="search" aria-label="Buscar un lugar en todo el juego" placeholder="Buscar un lugar en todo el juego…"></div>
    <div id="resultados-nodos" class="search-results" aria-live="polite"></div>
    <div class="map-title"><h2 id="mapa-titulo"></h2><span id="mapa-cantidad" class="count"></span></div>
    <p class="legend">Norte ↑ · Sur ↓ · Oeste ← · Este →. Pulsa un nodo para ver su fondo y sus accesos.</p>
    <div class="toolbar"><div class="segmented" aria-label="Luz del mapa"><button type="button" data-luz="dia" aria-pressed="true">Día</button><button type="button" data-luz="noche" aria-pressed="false">Noche</button></div>
      <label for="zoom">Tamaño</label><input id="zoom" type="range" min="0.45" max="1.2" step="0.01" value="0.85"><span id="zoom-valor"></span>
      <button id="ajustar-mapa" type="button">Ajustar</button><button id="recorrer-bg" type="button">Recorrer fondos</button>
      <a id="editar-mapa" href="/mapa-borrador/editor/">Editar este mapa</a>
    </div>
    <div id="mapa-scroll" class="map-scroll" tabindex="0" aria-label="Mapa desplazable"><div id="mapa-canvas" class="map-canvas"></div></div>
  </section>
  <aside class="details" aria-live="polite"><div class="eyebrow">Lugar seleccionado</div><h2 id="lugar-titulo"></h2>
    <button id="ampliar-bg" class="preview" type="button"><span id="lugar-bg"></span><span>Ampliar fondo</span></button>
    <p id="lugar-meta" class="meta"></p><p id="lugar-nota" class="note"></p><p id="lugar-condicion" class="note"></p>
    <h3>Accesos</h3><div id="lugar-conexiones" class="connections"></div>
  </aside>
</main>"""
gallery_content = """
<main class="gallery-main"><div class="gallery-controls">
  <label>Buscar<input id="busqueda" type="search" placeholder="Nombre o descripción…"></label>
  <label>Región o grupo<select id="filtro-grupo"><option value="">Todos</option></select></label>
  <label id="tipo-recurso-campo">Imagen<select id="tipo-recurso"><option value="sprite">Sprite de combate</option><option value="boceto">Boceto del bestiario</option></select></label>
  <label id="tipo-combate-campo">Mostrar<select id="tipo-combate"><option value="">Armas y poses</option><option value="Armas">Variantes de armas</option><option value="Poses">Poses originales</option></select></label>
  <label>Disponibilidad<select id="filtro-estado">STATUS_OPTIONS</select></label>
  <label>Fondo<select id="filtro-fondo"><option value="claro">Claro</option><option value="oscuro">Oscuro</option><option value="cuadricula">Cuadrícula</option></select></label>
</div><p id="contador-resultados" class="meta" aria-live="polite"></p>
<div id="galeria" class="gallery-grid" data-fondo="claro"></div><p id="galeria-vacia" class="empty" hidden>No hay imágenes que coincidan con estos filtros.</p>
<nav class="pagination" aria-label="Páginas de imágenes"><button id="pagina-anterior" type="button">← Anterior</button><span id="paginacion-contador"></span><button id="pagina-siguiente" type="button">Siguiente →</button></nav></main>"""
pages = {
    OUT / "index.html": html_page("mapas", "Todos los caminos de Braviestale", "Desde Aldenbrock y Ciudadela hasta los países de la continuación, el barco y el Continente Olvidado. Los nodos nuevos muestran el fondo que tienen asignado ahora; algunos todavía comparten arte provisional.", map_content),
}
for key, title, intro in (
    ("enemigos", "Enemigos y bestiario", "Catálogo actualizado con los sprites disponibles y los 41 enemigos integrados para las historias de JH. Elige «Integrados esta ampliación» para verlos juntos. Los bocetos sencillos aprobados aparecen junto a sus sprites; las versiones detalladas se conservan como alternativas."),
    ("npc", "Los rostros de Braviestale", "Sprites de personajes, habitantes y compañeros. Cuando varias personas comparten un dibujo, sus nombres aparecen al ampliarlo. Las expresiones disponibles se eligen dentro del visor."),
    ("combate", "Kael y Sable · armas y poses", "Compara las poses de combate y las cinco familias de armas. Kael a mano limpia usa guantes de cuero; Sable usa guanteletes metálicos."),
):
    target = OUT / key / "index.html"
    target.parent.mkdir(exist_ok=True)
    options = '<option value="disponible">Con imagen</option><option value="historia">Integrados esta ampliación</option><option value="">Todo el catálogo</option><option value="nuevo">Diseños nuevos</option><option value="sin_integrar">Generados sin integrar</option><option value="pendiente">Sin imagen todavía</option>' if key == "enemigos" else '<option value="">Todos los dibujos</option><option value="disponible">Con imagen</option>'
    pages[target] = html_page(key, title if key != "npc" else "Personajes y NPC", intro, gallery_content.replace("STATUS_OPTIONS", options))
backup = Path(__file__).parent / "visor_anterior"
for target, html in pages.items():
    if target.is_file():
        original = backup / target.relative_to(OUT)
        if not original.exists():
            original.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, original)
    target.write_text(html)

# El editor trabaja con una copia en el navegador; no escribe los mapas de JH.
editor_source = ROOT / "tools" / "mapas_editor_web"
editor_out = OUT / "editor"
editor_out.mkdir(exist_ok=True)
model_version = hashlib.sha256((editor_source / "modelo.mjs").read_bytes()).hexdigest()[:12]
editor_js = (editor_source / "editor.js").read_text().replace(
    "from './modelo.mjs'", f"from './modelo.mjs?v={model_version}'")
continentes_js = (editor_source / "continentes.mjs").read_text().replace(
    "from './modelo.mjs'", f"from './modelo.mjs?v={model_version}'")
continentes_version = hashlib.sha256(continentes_js.encode()).hexdigest()[:12]
editor_js = editor_js.replace("from './continentes.mjs'", f"from './continentes.mjs?v={continentes_version}'")
editor_versions = {
    "DATA_VERSION": hashlib.sha256((OUT / "revision-datos.js").read_bytes()).hexdigest()[:12],
    "CSS_VERSION": hashlib.sha256((editor_source / "editor.css").read_bytes()).hexdigest()[:12],
    "JS_VERSION": hashlib.sha256(editor_js.encode()).hexdigest()[:12],
}
editor_html = (editor_source / "index.html").read_text()
for key, version in editor_versions.items():
    editor_html = editor_html.replace("{{" + key + "}}", version)
for filename in ("modelo.mjs", "editor.css"):
    shutil.copyfile(editor_source / filename, editor_out / filename)
(editor_out / "editor.js").write_text(editor_js)
(editor_out / "continentes.mjs").write_text(continentes_js)
(editor_out / "index.html").write_text(editor_html)

summary = {
    "mapas": len(maps), "nodos_unicos": len(nodes), "nodos_continuacion": len(world["nodos"]),
    "enemigos_catalogo": len(enemies), "sprites_enemigos": sum(any(v["tipo"] == "sprite" for v in e["variantes"]) for e in enemies),
    "npc_dibujos": len(npcs), "sprites_kael_sable": len(battle), "recursos_originales": len(cache),
    "faltantes": sorted(set(missing)),
}
(Path(__file__).parent / "VISOR_DATOS_VERIFICACION.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))
print(json.dumps(summary, ensure_ascii=False, indent=2))
