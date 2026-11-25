#!/usr/bin/env python3
"""Marcadores de trabajo de JH: rectángulos con nombre, sin generar arte final.

    python3 tools/generar_placeholders.py
    python3 tools/generar_placeholders.py --visor /ruta/al/visor/placeholders

Requiere Pillow. Lee el catálogo de mapas exportado y declaraciones de Ren'Py
mediante AST; no ejecuta el guion ni cambia escenas, rutas o personajes.
Las fichas editables se conservan entre ejecuciones. Todo lo generado vive en
carpetas de desarrollo, excluidas de las distribuciones.
"""
from __future__ import annotations

import argparse
import ast
import colorsys
import functools
import hashlib
import json
import os
from pathlib import Path
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
VERSION = 2
FONT_PATHS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
)


def read_json(path: Path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(path)


def python_blocks(path: Path):
    source = path.read_text(encoding="utf-8")
    for match in re.finditer(r"^init(?:\s+(-?\d+))?\s+python:\s*$", source, re.M):
        rest = source[match.end():]
        end = re.search(r"^\S", rest, re.M)
        body = textwrap.dedent(rest[:end.start()] if end else rest)
        try:
            yield int(match.group(1) or 0), path.name, match.start(), ast.parse(body)
        except SyntaxError:
            continue


def literals(game: Path):
    """Solo diccionarios y asignaciones literales, en el orden init del juego."""
    locations, population, colors, node_npcs = {}, {}, {}, {}
    blocks = []
    for path in sorted(game.glob("*.rpy")):
        if "_qa_" not in path.name and not path.name.startswith("99_dev_"):
            blocks.extend(python_blocks(path))
    for _, _, _, tree in sorted(blocks, key=lambda b: b[:3]):
        for stmt in tree.body:
            value, key, update = None, None, False
            if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1:
                target = stmt.targets[0]
                if isinstance(target, ast.Name):
                    key = target.id
                    value = stmt.value
                elif isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name) and target.value.id == "NODOS_POR_NPC":
                    try:
                        locations[ast.literal_eval(target.slice)] = ast.literal_eval(stmt.value)
                    except (ValueError, TypeError):
                        pass
                elif isinstance(target, ast.Subscript) and isinstance(target.value, ast.Subscript) and isinstance(target.value.value, ast.Name) and target.value.value.id == "NODOS":
                    try:
                        if ast.literal_eval(target.slice) == "npcs":
                            node_npcs[ast.literal_eval(target.value.slice)] = ast.literal_eval(stmt.value)
                    except (ValueError, TypeError):
                        pass
            elif isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                call = stmt.value
                if isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name) and call.func.attr == "update" and call.args:
                    key, value, update = call.func.value.id, call.args[0], True
            table = {"NODOS_POR_NPC": locations, "CAMPANA_NPC_LUGARES": locations, "POBLACION_CIUDADELA": population, "_paleta_principal": colors}.get(key)
            if table is not None and value is not None:
                try:
                    data = ast.literal_eval(value)
                    # Las ubicaciones anteriores también sirven como reparto de
                    # escenas; conservarlas en el catálogo de nodos, no inventar horarios.
                    if isinstance(data, dict):
                        if key == "POBLACION_CIUDADELA" and not update:
                            table.clear()
                        table.update(data)
                except (ValueError, TypeError):
                    pass
    return locations, population, colors, node_npcs


def stable_color(key: str, background=False):
    digest = hashlib.sha256(key.encode("utf-8")).digest()
    hue = int.from_bytes(digest[:2], "big") / 65535
    rgb = colorsys.hls_to_rgb(hue, .27 if background else .42, .32 if background else .55)
    return "#" + "".join(f"{round(c * 255):02x}" for c in rgb)


def valid_id(value):
    if not re.fullmatch(r"[a-zA-Z0-9_]+", value):
        raise ValueError(f"ID no válido para un archivo: {value!r}")
    return value


def valid_color(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError(f"Color no válido; usa #RRGGBB: {value!r}")
    return value


def font(size):
    for path in FONT_PATHS:
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def fit_lines(draw, text, width, max_size, max_lines=3):
    for size in range(max_size, 15, -2):
        current, lines = "", []
        face = font(size)
        for word in text.split():
            candidate = (current + " " + word).strip()
            if current and draw.textlength(candidate, font=face) > width:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
        if len(lines) <= max_lines and all(draw.textlength(line, font=face) <= width for line in lines):
            return "\n".join(lines), face
    raise ValueError(f"El nombre no cabe en el marcador: {text!r}")


def centered(draw, text, xy, width, size, color="#ffffff", max_lines=3):
    lines, face = fit_lines(draw, text, width, size, max_lines)
    draw.multiline_text(xy, lines, font=face, anchor="mm", align="center", spacing=12, fill=color)


def rectangle_image(kind, entry):
    if kind == "personaje":
        canvas = Image.new("RGBA", (1024, 1536), (0, 0, 0, 0))
        d = ImageDraw.Draw(canvas)
        d.rectangle((252, 100, 772, 1508), fill=entry["color"], outline="#ffffff", width=8)
        centered(d, entry["nombre"], (512, 550), 470, 80)
        centered(d, entry["id"], (512, 900), 470, 32)
        centered(d, "PERSONAJE PROVISIONAL", (512, 1370), 470, 32)
        if entry.get("humo"):
            # Un esquema del humo, sin fijar vestuario, rostro ni diseño final.
            smoke = Image.new("RGBA", canvas.size)
            sd = ImageDraw.Draw(smoke)
            for x, y, radius in ((208, 230, 78), (814, 350, 100), (170, 540, 94), (840, 790, 98), (200, 1090, 96), (802, 1260, 98), (318, 1460, 84), (720, 1440, 80)):
                sd.ellipse((x-radius, y-radius, x+radius, y+radius), fill=(160, 160, 168, 115), outline=(210, 210, 218, 175), width=7)
            canvas = Image.alpha_composite(canvas, smoke)
            centered(ImageDraw.Draw(canvas), "HUMO ALREDEDOR", (512, 1110), 470, 42)
        return canvas
    canvas = Image.new("RGB", (1280, 720), entry["color"])
    d = ImageDraw.Draw(canvas)
    d.rectangle((24, 24, 1256, 696), outline="#d4d2db", width=3)
    centered(d, "FONDO PROVISIONAL", (640, 65), 1160, 28)
    centered(d, entry["nombre"], (640, 265), 1160, 66)
    centered(d, entry["id"], (640, 395), 1160, 29)
    centered(d, entry.get("region", ""), (640, 470), 1160, 28)
    centered(d, "Guion y recorrido en revisión · arte pendiente", (640, 630), 1160, 25)
    return canvas


def save_image(game, relative, kind, entry, previous):
    signature = hashlib.sha256(json.dumps([VERSION, kind, entry], ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    target = game / relative
    if target.is_symlink():
        raise ValueError(f"El destino generado no debe ser un enlace: {target}")
    if previous.get(relative) != signature or not target.is_file():
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_suffix(".tmp.webp")
        rectangle_image(kind, entry).save(temporary, format="WEBP", lossless=True, method=6)
        temporary.replace(target)
    return signature


IMAGE_EXTS = (".webp", ".png")


@functools.lru_cache(maxsize=None)
def _image_files(game):
    images = game / "images"
    return tuple(p.relative_to(images).as_posix() for p in images.rglob("*")
                 if p.is_file() and "dev_placeholders" not in p.relative_to(images).as_posix())


@functools.lru_cache(maxsize=None)
def _declared_image(game, name):
    for script in sorted(game.glob("*.rpy")):
        text = script.read_text(encoding="utf-8", errors="ignore")
        for pattern in (rf'image\s+{re.escape(name)}\s*=\s*[\'"]([^\'"]+)',
                        rf'renpy\.image\([\'"]{re.escape(name)}[\'"]\s*,\s*[\'"]([^\'"]+)'):
            match = re.search(pattern, text)
            if match and (game / match.group(1)).is_file():
                return match.group(1)
    return None


def _version_suffix(relative):
    match = re.search(r"-v(\d+)$", Path(relative).stem)
    return int(match.group(1)) if match else 0


def arte_fondo(game, alias):
    """Arte real del alias de escena; None si solo existe el marcador."""
    declared = _declared_image(game, alias)
    if declared:
        return declared
    candidates = [f for f in _image_files(game)
                  if f.startswith("bg/") and Path(f).suffix.lower() in IMAGE_EXTS
                  and (Path(f).stem == alias or Path(f).stem.startswith(alias + "-"))]
    if not candidates:
        return None
    candidates.sort(key=lambda f: (Path(f).stem != alias, "noche" in f,
                                   "destruida" in f, "dia" not in f, len(f), f))
    return "images/" + candidates[0]


def arte_personaje(game, pid):
    """Arte real del personaje; None si solo existe el marcador."""
    prefer = (f"sprites/{pid}1.webp", f"sprites/{pid}.webp",
              f"enemigos/{pid}.webp", f"enemigos/{pid}1.webp",
              f"sprites/personajes/{pid}/base.webp")
    direct = [f for f in prefer if (game / "images" / f).is_file()]
    if direct:
        return "images/" + direct[0]
    candidates = [f for f in _image_files(game)
                  if f.startswith(("sprites/", "enemigos/"))
                  and "/" not in f.split("/", 1)[1]
                  and Path(f).suffix.lower() in IMAGE_EXTS
                  and (Path(f).stem.startswith(pid + "-") or Path(f).stem.startswith(pid + "_"))]
    if not candidates:
        return None
    return "images/" + sorted(candidates, key=lambda f: (_version_suffix(f), len(f), f))[-1]


def viewer_asset(game, out, relative):
    if relative.startswith("images/"):
        return "imagenes/" + relative.removeprefix("images/")
    return os.path.relpath(game / relative, out).replace(os.sep, "/")


def load_catalog(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".js":
        # El visor escribe un único objeto JSON, sin evaluar JavaScript.
        text = text[text.index("{"):].strip().removesuffix(";").strip()
    source = json.loads(text)
    return {
        "mapas": source["mapas"],
        "nodos": {nid: {k: v for k, v in node.items() if k in ("id", "nombre", "conexiones", "npcs", "nota", "salvaje", "requiere", "etapa", "lugares")} | {"bg": node.get("bg") or node.get("fondo", {}).get("id")} for nid, node in source["nodos"].items()},
    }


def generate(project, catalog_path, viewer=None):
    game = project / "game"
    work = game / "tools/placeholders"
    if not (game / "02_personajes.rpy").is_file():
        raise ValueError(f"No parece un proyecto JH: {project}")
    catalog = load_catalog(catalog_path)
    locations, population, palette, node_npcs = literals(game)
    definitions, aliases = {}, {}
    for path in sorted(game.glob("*.rpy")):
        if "_qa_" in path.name or path.name.startswith("99_dev_"):
            continue
        source = path.read_text(encoding="utf-8")
        for m in re.finditer(r'^define\s+(\w+)\s*=\s*Character\((["\'])(.*?)\2([^\n]*)', source, re.M):
            pid, name, tail = m.group(1), m.group(3), m.group(4)
            if pid == "p":
                name = "Kael"
            name = name.replace("[player_name]", "Kael")
            if pid == "bardo_desmemoriado":
                name = "Bardo sin nombre"
            color = re.search(r'color\s*=\s*["\'](#[0-9a-fA-F]{6})', tail)
            definitions[pid] = {"nombre": name, "color": palette.get(pid, color.group(1) if color else stable_color(pid)), "fuente": "game/" + path.name}
        for m in re.finditer(r"^image\s+([\w ]+)\s*=", source, re.M):
            image = m.group(1).strip()
            if image.startswith("bg_"):
                aliases[image] = {"id": image, "nombre": image.removeprefix("bg_").replace("_", " ").title(), "color": stable_color(image, True)}
    for pid, (name, location, _, _) in population.items():
        definitions[pid] = {"nombre": name, "color": palette.get(pid, stable_color(pid)), "fuente": "game/36_ciudadela_vidas_y_misiones.rpy"}
        locations.setdefault(pid, location)
    # El reparto posterior se declara en datos, sin duplicar define en Ren'Py.
    post_path = game / "data/historias_postdemo.json"
    if post_path.is_file():
        post = read_json(post_path, {})
        for pid, ficha in post.get("personajes", {}).items():
            definitions[pid] = {"nombre": ficha["nombre"], "color": stable_color(pid),
                "fuente": "game/data/historias_postdemo.json"}
            locations[pid] = ficha["nodo"]
        for nid, pids in post.get("reparto", {}).items():
            if nid in catalog["nodos"]:
                catalog["nodos"][nid].setdefault("npcs", []).extend(pids)
    for nid, pids in node_npcs.items():
        if nid in catalog["nodos"]:
            catalog["nodos"][nid]["npcs"] = pids
    for pid, nid in locations.items():
        if nid in catalog["nodos"]:
            catalog["nodos"][nid].setdefault("npcs", []).append(pid)
    for nid, node in catalog["nodos"].items():
        node["npcs"] = sorted(set(node.get("npcs", [])))
        for pid in node["npcs"]:
            definitions.setdefault(pid, {"nombre": pid.replace("_", " ").title(), "color": stable_color(pid), "fuente": "Reparto declarado del nodo"})

    profile_path = work / "fichas.json"
    profiles = read_json(profile_path, {"personajes": {}, "fondos": {}})
    # No sobrescribir nombres, notas o colores revisados por el autor.
    for pid, data in sorted(definitions.items()):
        profiles["personajes"].setdefault(pid, dict(data, nota="", nodos_extra=[], humo=False))
    for nid, node in sorted(catalog["nodos"].items()):
        profiles["fondos"].setdefault(nid, {"nombre": node["nombre"], "color": stable_color(nid, True), "nota": ""})
    write_json(profile_path, profiles)
    write_json(work / "catalogo.json", catalog)

    old = read_json(work / "manifiesto.json", {})
    previous = old.get("huellas", {})
    manifest = {"version": VERSION, "tipo": "Marcadores de desarrollo; arte pendiente", "mapas": catalog["mapas"], "nodos": {}, "personajes": {}, "fondos_alias": {}, "huellas": {}}
    region_names = {m["id"]: m["nombre"] for m in catalog["mapas"]}
    repointed = set()
    repointed_escenas = repointed_nodos = repointed_personajes = 0
    for pid, profile in sorted(profiles["personajes"].items()):
        valid_id(pid)
        valid_color(profile["color"])
        extra = profile.get("nodos_extra", [])
        unknown = [n for n in extra if n not in catalog["nodos"]]
        if unknown:
            raise ValueError(f"{pid}: nodos_extra inexistentes: {unknown}")
        for nid in extra:
            if pid not in catalog["nodos"][nid]["npcs"]:
                catalog["nodos"][nid]["npcs"].append(pid)
        # Ren'Py registra automáticamente por basename: el prefijo evita que
        # un marcador se confunda con un sprite real cuando el modo está apagado.
        entry = dict(profile, id=pid)
        marker = f"images/dev_placeholders/personajes/dev_ph_{pid}.webp"
        relative = arte_personaje(game, pid)
        if relative:
            repointed.add(marker)
            repointed_personajes += 1
        else:
            relative = marker
            manifest["huellas"][relative] = save_image(game, relative, "personaje", entry, previous)
        manifest["personajes"][pid] = dict(entry, archivo=relative)
    for nid, node in sorted(catalog["nodos"].items()):
        valid_id(nid)
        profile = profiles["fondos"][nid]
        valid_color(profile["color"])
        places = node.get("lugares") or [m["id"] for m in catalog["mapas"] if nid in m["posiciones"]]
        region = " · ".join(region_names.get(p, p) for p in places if p != "CID_TODO")
        entry = dict(profile, id=nid, region=region)
        marker = f"images/dev_placeholders/fondos/dev_ph_nodo_{nid}.webp"
        final = arte_fondo(game, node["bg"]) if node.get("bg") else None
        if final:
            relative = final
            repointed.add(marker)
            repointed_nodos += 1
        else:
            relative = marker
            manifest["huellas"][relative] = save_image(game, relative, "fondo", entry, previous)
        manifest["nodos"][nid] = dict(node, nombre=profile["nombre"], color=profile["color"], nota_autor=profile.get("nota", ""), archivo=relative, lugares=places)
    for bg, entry in sorted(aliases.items()):
        valid_id(bg)
        marker = f"images/dev_placeholders/escenas/dev_ph_escena_{bg}.webp"
        final = arte_fondo(game, bg)
        if final:
            relative = final
            repointed.add(marker)
            repointed_escenas += 1
        else:
            relative = marker
            manifest["huellas"][relative] = save_image(game, relative, "fondo", entry, previous)
        manifest["fondos_alias"][bg] = dict(entry, archivo=relative)
    for pid, entry in manifest["personajes"].items():
        entry["nodos"] = [nid for nid, node in manifest["nodos"].items() if pid in node["npcs"]]
    manifest["resumen"] = {
        "mapas": len(manifest["mapas"]), "nodos": len(manifest["nodos"]),
        "personajes": len(manifest["personajes"]), "escenas": len(manifest["fondos_alias"]),
        "repointed_a_arte": len(repointed),
        "repointed_escenas": repointed_escenas, "repointed_nodos": repointed_nodos,
        "repointed_personajes": repointed_personajes,
        "marcadores_con_arte_pendiente": sum(
            1 for section in ("personajes", "nodos", "fondos_alias")
            for entry in manifest[section].values()
            if entry["archivo"].startswith("images/dev_placeholders/")),
    }
    # Los marcadores con arte real se borran; los restantes de una ejecución
    # anterior se archivan fuera de images/ para no conservar sus alias.
    for relative in (previous.keys() | repointed) - manifest["huellas"].keys():
        target = game / relative
        if not relative.startswith("images/dev_placeholders/") or target.is_symlink():
            raise ValueError(f"Ruta anterior ajena al generador: {relative}")
        if not target.is_file():
            continue
        if relative in repointed:
            target.unlink()
        else:
            archive = work / "anteriores" / previous[relative][:12] / Path(relative).relative_to("images/dev_placeholders")
            archive.parent.mkdir(parents=True, exist_ok=True)
            target.replace(archive)
    write_json(work / "manifiesto.json", manifest)
    if viewer:
        export_viewer(game, viewer, manifest)
    return manifest


def export_viewer(game, out, manifest):
    """Página liviana; enlaza todo images/ para ver marcadores y arte real."""
    out.mkdir(parents=True, exist_ok=True)
    assets = out / "imagenes"
    source = game / "images"
    if not assets.exists():
        assets.symlink_to(source, target_is_directory=True)
    elif assets.is_symlink() and assets.resolve() != source.resolve():
        if assets.resolve() == (game / "images/dev_placeholders").resolve():
            assets.unlink()
            assets.symlink_to(source, target_is_directory=True)
        else:
            raise ValueError(f"El visor ya tiene otro destino de imágenes: {assets}")
    elif not assets.is_symlink():
        raise ValueError(f"El visor ya tiene otro destino de imágenes: {assets}")
    public = {k: v for k, v in manifest.items() if k != "huellas"}
    for kind in ("personajes", "nodos", "fondos_alias"):
        public[kind] = {k: dict(v, archivo=viewer_asset(game, out, v["archivo"])) for k, v in manifest[kind].items()}
    (out / "datos.js").write_text("const PLACEHOLDERS = " + json.dumps(public, ensure_ascii=False).replace("</", "<\\/") + ";\n", encoding="utf-8")
    templates = Path(__file__).parent / "placeholders_web"
    for name in ("index.html", "visor.js", "visor.css"):
        (out / name).write_text((templates / name).read_text(encoding="utf-8"), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--proyecto", type=Path, default=ROOT)
    parser.add_argument("--catalogo", type=Path, help="JSON de mapas o revision-datos.js del visor; por defecto usa el catálogo conservado en JH.")
    parser.add_argument("--visor", type=Path, help="Exportar también una página local para recorrer nodos y personajes.")
    args = parser.parse_args()
    project = args.proyecto.resolve()
    catalog = args.catalogo or project / "game/tools/placeholders/catalogo.json"
    if not catalog.is_file():
        parser.error("Falta el catálogo. Exporta los visores y pasa --catalogo /ruta/revision-datos.js.")
    try:
        result = generate(project, catalog, args.visor)
    except (ValueError, KeyError) as exc:
        parser.error(str(exc))
    print(json.dumps(result["resumen"], ensure_ascii=False))
    print("Fichas editables: " + str(project / "game/tools/placeholders/fichas.json"))
    print("En JH: F10 → Fondos y personajes provisionales.")


if __name__ == "__main__":
    main()
