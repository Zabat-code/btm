#!/usr/bin/env python3
"""Valida el catálogo real y exporta una fila por enemigo y objeto de botín."""
from pathlib import Path
import argparse, csv, json, sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "game/python-packages"))
from datos_enemigos import validar_catalogo
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--json", type=Path, default=ROOT / "game/data/enemigos.json")
p.add_argument("--csv", type=Path)
a = p.parse_args()
d = json.loads(a.json.read_text(encoding="utf-8"))
validar_catalogo(d)
print(f"Catálogo válido: {len(d['enemigos'])} enemigos y {len(d['items'])} objetos.")
if a.csv:
    fields = ["id", "nombre", "zona", "nivel", "job", "elemento", "arma", "jefe", "sprite", "hp", "mp", "atk", "df", "agi", "mag", "mdef", "exp", "oro_min", "oro_max", "item", "probabilidad", "cantidad_min", "cantidad_max", "valor", "requiere_flag", "excluye_flag"]
    with a.csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for eid, enemy in d["enemigos"].items():
            for drop in enemy["drops"] or [{}]:
                row = {k: enemy.get(k, "") for k in fields}; row.update(drop); row["id"] = eid
                w.writerow(row)
    print(f"Tabla exportada: {a.csv}")
