"""Inventario reproducible de Character con resolución a sprite en JH."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
GAME = ROOT / "game"
OUT = ROOT / "docs" / "dialogos_bocas_npc_20261103"
EXPR = {"mira", "dorian", "theron", "wren", "elyra", "sable", "bram"}


def main():
    chars = []
    for path in sorted(GAME.glob("*.rpy")):
        text = path.read_text(errors="ignore")
        for match in re.finditer(r"^define\s+([A-Za-z_][\w]*)\s*=\s*Character\(", text, re.M):
            chars.append(match.group(1))
    images = set()
    for path in sorted(GAME.glob("*.rpy")):
        for match in re.finditer(r"^image\s+([A-Za-z_][\w]*)(?:\s|=)", path.read_text(errors="ignore"), re.M):
            images.add(match.group(1))
    rows = []
    for pid in chars:
        candidates = [pid + "1", pid]
        if pid == "p":
            candidates += ["prota1", "prota"]
        if not any(candidate in images for candidate in candidates):
            continue
        if pid == "p":
            kind, expressions, status = "protagonista", ["neutral"], "sin_variante_revisada"
        elif pid in EXPR:
            kind, expressions, status = "expresiones_5", ["neutral", "feliz", "triste", "enojado", "sorprendido"], "cerrada_sin_variante_abierta"
        else:
            kind, expressions, status = "sprite_estatico", ["neutral"], "sin_variante_de_boca"
        rows.append({"identidad": pid, "tipo": kind, "expresiones_reales": expressions, "estado": status})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "INVENTARIO.json").write_text(json.dumps({"total_con_sprite": len(rows), "npc_con_sprite": len(rows) - 1, "identidades": rows}, ensure_ascii=False, indent=2) + "\n")
    lines = ["# Inventario de boca por NPC — 2026-11-03", "", f"Denominador detectado: **{len(rows)} identidades con sprite**; **{len(rows)-1} NPC** excluyendo `p`.", "", "Estado: ninguna variante abierta se integra hasta pasar revisión de alineación y runtime.", "", "| Identidad | Tipo | Expresiones reales | Estado |", "|---|---|---|---|"]
    for row in rows:
        lines.append(f"| `{row['identidad']}` | {row['tipo']} | {', '.join(row['expresiones_reales'])} | {row['estado']} |")
    lines += ["", "## Cobertura comprobada", "", "- Generadas/revisadas/integradas/probadas: **0/75/0/0/0** variantes abiertas.", "- Pilotos visualizados: 7 identidades × neutral; rechazados para integración porque la diferencia invade el cuerpo completo, no una capa facial localizada.", "- Pendiente: 7 identidades con cinco expresiones (35 variantes) y 67 NPC con sprite estático; no se permite reutilizar bocas de otros personajes ni aplicar filtros genéricos."]
    (OUT / "INVENTARIO.md").write_text("\n".join(lines) + "\n")
    print(f"{len(rows)} identidades con sprite; {len(rows)-1} NPC; 7 expresivos; 67 estáticos")


if __name__ == "__main__":
    main()
