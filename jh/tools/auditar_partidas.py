#!/usr/bin/env python3
"""Audita las partidas guardadas de JH sin abrir el juego.

Recorre los .save (formato LT1) del directorio portátil del proyecto
(game/saves) y los guardados externos de ~/.renpy, extrae el estado real
de cada uno (día, nodo, oro, grupo, flags, misiones), verifica su salud
(zip, entradas, nodos válidos) y agrupa los checkpoints idénticos.

    python3 tools/auditar_partidas.py                 # tabla + informe en docs/
    python3 tools/auditar_partidas.py --sin-reporte   # solo tabla por consola
    python3 tools/auditar_partidas.py --verbose       # detalle de problemas

El informe se escribe en docs/auditoria_partidas_<fecha>.md (y .tsv).
No modifica nada: solo lee.
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from partidas_lib import (  # noqa: E402
    Contexto, PROGRESO_JSON, RAIZ, SAVES, leer_save,
)

COLUMNAS = ("ranura", "fecha", "don", "nodo", "día", "bloque", "nivel",
            "oro", "grupo", "flags", "misiones", "salud")


def resumir(meta, estado):
    fila = {
        "ranura": meta["ranura"],
        "fecha": meta["fecha"],
        "don": estado.get("player_don") or meta.get("don") or "-",
        "nodo": estado.get("current_node") or meta.get("nodo") or "-",
        "día": estado.get("dia", "-"),
        "bloque": estado.get("bloque", "-"),
        "nivel": estado.get("nivel", "-"),
        "oro": estado.get("oro", "-"),
        "grupo": ",".join(estado.get("party_activa") or ()) or "-",
        "flags": len(estado.get("flags") or {}),
        "misiones": len(estado.get("misiones_completadas") or ()),
        "salud": "OK",
        "_meta": meta,
        "_estado": estado,
    }
    return fila


def huella_checkpoint(estado):
    """Identidad de checkpoint: variables de progreso seleccionadas."""
    claves = ("player_name", "player_don", "current_node", "dia", "bloque",
              "nivel", "oro", "exp_actual", "party_activa", "party_reserva",
              "flags", "misiones_completadas", "misiones_activas", "inventario",
              "campana_etapa", "nodos_visitados")
    base = {k: estado.get(k) for k in claves}
    try:
        texto = json.dumps(base, ensure_ascii=False, sort_keys=True,
                          default=str, separators=(",", ":"))
    except Exception:
        return None
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12]


def revisar_salud(fila, ctx, verbose=False):
    problemas = []
    meta, estado = fila["_meta"], fila["_estado"]
    if not meta["tiene_screenshot"]:
        problemas.append("sin captura")
    if not meta["tiene_firmas"]:
        problemas.append("sin firmas")
    if meta.get("contexto_version") not in (None, 1):
        problemas.append(f"contexto desconocido: {meta['contexto_version']}")
    nodo = estado.get("current_node")
    if nodo and nodo not in ctx.nodos:
        problemas.append(f"nodo no catalogado: {nodo}")
    fila["salud"] = "OK" if not problemas else "; ".join(problemas)
    return fila


def auditar_directorio(ctx, patron, etiqueta, verbose=False):
    filas = []
    for ruta in sorted(glob.glob(str(patron))):
        try:
            meta, estado = leer_save(ruta)
        except ValueError as e:
            filas.append({"ranura": Path(ruta).name, "fecha": "-", "don": "-",
                          "nodo": "-", "día": "-", "bloque": "-", "nivel": "-",
                          "oro": "-", "grupo": "-", "flags": "-", "misiones": "-",
                          "salud": f"ILEGIBLE: {e}", "_meta": {"ranura": Path(ruta).name,
                          "fecha": "-"}, "_estado": {}})
            continue
        fila = resumir(meta, estado)
        revisar_salud(fila, ctx, verbose)
        filas.append(fila)
    if filas:
        print(f"\n── {etiqueta} ({len(filas)} partidas) ──")
        imprimir_tabla(filas)
    return filas


def imprimir_tabla(filas):
    anchos = {}
    for c in COLUMNAS:
        anchos[c] = max(len(c), *(len(str(f.get(c, "-"))) for f in filas))
    print("  ".join(c.ljust(anchos[c]) for c in COLUMNAS))
    print("  ".join("-" * anchos[c] for c in COLUMNAS))
    for f in filas:
        print("  ".join(str(f.get(c, "-")).ljust(anchos[c]) for c in COLUMNAS))


def exportaciones_json(ctx):
    """Lista y valida las exportaciones portable existentes."""
    resultados = []
    archivos = sorted(PROGRESO_JSON.glob("progreso-*.json")) if PROGRESO_JSON.is_dir() else []
    for ruta in archivos:
        try:
            texto = ruta.read_text(encoding="utf-8")
            estado = ctx.portable.read_document(texto, ctx.campos)
            ctx.validar(estado)
            resultados.append((ruta.name, f"OK · nodo {estado.get('current_node')} · "
                                          f"día {estado.get('dia')} · nivel {estado.get('nivel')}"))
        except Exception as e:
            resultados.append((ruta.name, f"INVÁLIDO: {e}"))
    return resultados


def guardar_informe(filas_activas, filas_externas, exportaciones, ctx):
    fecha = filas_activas[0]["_meta"]["fecha"][:10] if filas_activas else "-"
    import datetime
    fecha = datetime.date.today().strftime("%Y%m%d")
    md = RAIZ / "docs" / f"auditoria_partidas_{fecha}.md"
    tsv = md.with_suffix(".tsv")
    md.parent.mkdir(parents=True, exist_ok=True)
    lineas = [
        "# Auditoría de partidas guardadas — JH",
        "",
        f"Generada por `tools/auditar_partidas.py` el {datetime.date.today().isoformat()}.",
        "",
        f"- Partidas activas en `game/saves`: **{len(filas_activas)}**",
        f"- Guardados externos en `~/.renpy`: **{len(filas_externas)}**",
        f"- Exportaciones JSON portables: **{len(exportaciones)}**",
        "",
        "## Partidas activas (game/saves)",
        "",
        "| " + " | ".join(COLUMNAS) + " |",
        "| " + " | ".join("---" for _ in COLUMNAS) + " |",
    ]
    for f in filas_activas:
        lineas.append("| " + " | ".join(str(f.get(c, "-")) for c in COLUMNAS) + " |")

    grupos = {}
    for f in filas_activas:
        h = huella_checkpoint(f["_estado"])
        if h and f["salud"] == "OK":
            grupos.setdefault(h, []).append(f["ranura"])
    repetidos = {h: rs for h, rs in grupos.items() if len(rs) > 1}
    lineas += ["", "## Checkpoints duplicados (mismo estado en varias ranuras)", ""]
    if repetidos:
        for h, rs in sorted(repetidos.items(), key=lambda kv: -len(kv[1])):
            lineas.append(f"- `{h}`: " + ", ".join(f"`{r}`" for r in rs))
    else:
        lineas.append("- Ninguno.")

    lineas += ["", "## Guardados externos (~/.renpy)", ""]
    if filas_externas:
        lineas.append("| " + " | ".join(COLUMNAS) + " |")
        lineas.append("| " + " | ".join("---" for _ in COLUMNAS) + " |")
        for f in filas_externas:
            lineas.append("| " + " | ".join(str(f.get(c, "-")) for c in COLUMNAS) + " |")
        lineas.append("")
        lineas.append("> Históricos de versiones anteriores (directorios `bt-*`/`jh-*`). "
                       "El juego activo lee solo `game/saves`.")
    else:
        lineas.append("- Ninguno.")

    lineas += ["", "## Exportaciones JSON portables (game/saves/progreso-json)", ""]
    if exportaciones:
        for nombre, estado in exportaciones:
            lineas.append(f"- `{nombre}` — {estado}")
    else:
        lineas.append("- Ninguna todavía. Se crean con `tools/generar_partidas.py` "
                      "o exportando desde el juego (Cargar → Progreso JSON).")

    lineas += ["", "## Notas", "",
        "- Formato LT1 (Ren'Py 8): ZIP con metadatos JSON y pickle del log.",
        "- La lectura usa stubs: nunca se ejecuta código del pickle.",
        "- `flags`/`misiones` cuentan claves activas, no su contenido.",
        "- Restaurar una partida: menú Cargar del juego, ranura correspondiente.",
        "- Exportar/importar estado portable: Cargar → Progreso JSON.",
        "",
    ]
    md.write_text("\n".join(lineas), encoding="utf-8")
    with tsv.open("w", encoding="utf-8") as fp:
        fp.write("\t".join(COLUMNAS) + "\n")
        for f in filas_activas + filas_externas:
            fp.write("\t".join(str(f.get(c, "-")) for c in COLUMNAS) + "\n")
    return md, tsv


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sin-reporte", action="store_true",
                    help="no escribir el informe en docs/")
    ap.add_argument("--verbose", action="store_true", help="detalle de problemas")
    args = ap.parse_args()

    ctx = Contexto()
    filas_activas = []
    estados = []
    for ruta in sorted(SAVES.glob("*-LT1.save")):
        try:
            meta, estado = leer_save(ruta)
        except ValueError as e:
            filas_activas.append({"ranura": ruta.name, "fecha": "-", "don": "-",
                                  "nodo": "-", "día": "-", "bloque": "-", "nivel": "-",
                                  "oro": "-", "grupo": "-", "flags": "-", "misiones": "-",
                                  "salud": f"ILEGIBLE: {e}",
                                  "_meta": {"ranura": ruta.name, "fecha": "-"}, "_estado": {}})
            continue
        fila = resumir(meta, estado)
        revisar_salud(fila, ctx, args.verbose)
        filas_activas.append(fila)
        estados.append(estado)
    # ampliar nodos conocidos con lo recorrido en partidas reales
    ctx.ampliar_nodos(e.get("nodos_visitados") for e in estados)
    ctx.ampliar_nodos(e.get("historial_nodos_recorridos") for e in estados)
    for fila in filas_activas:
        revisar_salud(fila, ctx, args.verbose)

    print(f"JH · auditoría de partidas · versión juego {ctx.version}")
    print(f"nodos conocidos: {len(ctx.nodos)} · arquetipos: {len(ctx.arquetipos)}")
    if filas_activas:
        print(f"\n── game/saves ({len(filas_activas)} partidas) ──")
        imprimir_tabla(filas_activas)
    else:
        print("\nNo hay partidas en game/saves.")

    filas_externas = []
    for patron in (Path.home() / ".renpy" / "bt-*" / "*-LT1.save",
                   Path.home() / ".renpy" / "bta-*" / "*-LT1.save",
                   Path.home() / ".renpy" / "jh-*" / "*-LT1.save"):
        for ruta in sorted(glob.glob(str(patron))):
            ruta = Path(ruta)
            try:
                meta, estado = leer_save(ruta)
                fila = resumir(meta, estado)
                fila["ranura"] = f"{meta['ranura']} ({ruta.parent.name})"
                filas_externas.append(fila)
            except ValueError as e:
                filas_externas.append({"ranura": f"{ruta.name} ({ruta.parent.name})",
                                       "salud": f"ILEGIBLE: {e}", **{c: "-" for c in COLUMNAS
                                       if c != "ranura" and c != "salud"},
                                       "_meta": {"ranura": ruta.name}, "_estado": {}})
    if filas_externas:
        print(f"\n── ~/.renpy externos ({len(filas_externas)}) ──")
        imprimir_tabla(filas_externas)

    exportaciones = exportaciones_json(ctx)
    if exportaciones:
        print(f"\n── progreso-json ({len(exportaciones)}) ──")
        for nombre, estado in exportaciones:
            print(f"  {nombre} — {estado}")
    else:
        print("\nprogreso-json: sin exportaciones.")

    if not args.sin_reporte:
        md, tsv = guardar_informe(filas_activas, filas_externas, exportaciones, ctx)
        print(f"\nInforme: {md}")
        print(f"Detalle: {tsv}")


if __name__ == "__main__":
    main()
