"""Archiva la salida y su prompt exacto; informa el siguiente fondo pendiente."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / 'docs/arte/ciudades_20261011'
r = json.loads(sys.argv[1])
subprocess.run([sys.executable, str(Path(__file__).with_name('guardar_fondo.py')),
                r['id'], r.get('variante', 'dia'), r['origen']], check=True,
               capture_output=True, text=True)
p = DOC / 'GENERADAS.json'
d = json.loads(p.read_text())
d[r['id'] + ':' + r.get('variante', 'dia')].update(
    prompt=r['prompt'], referencias=r['referencias'])
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
next_script = 'siguiente_noche.py' if r.get('variante') == 'noche' else 'siguiente_fondo.py'
next_f = subprocess.run([sys.executable, str(Path(__file__).with_name(next_script))],
                        check=True, capture_output=True, text=True)
print(next_f.stdout.strip())
