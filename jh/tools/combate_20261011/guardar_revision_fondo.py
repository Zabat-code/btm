"""Conserva versiones anteriores y registra una revisión de imagegen sin alterar píxeles."""
import hashlib
import json
import shutil
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / 'docs/arte/ciudades_20261011'
request = json.loads(sys.argv[1]) if sys.argv[1].startswith('{') else json.loads(Path(sys.argv[1]).read_text())
fp = DOC / 'FICHAS_Y_PROMPTS.json'
mp = DOC / 'GENERADAS.json'
fichas = json.loads(fp.read_text())
manifest = json.loads(mp.read_text())
f = next(x for x in fichas if x['id'] == request['id'])
key = f['id'] + ':dia'
old = manifest[key]
version = 2
while True:
    dest = ROOT / f"game/images/bg/ciudades_20261011/{f['id']}-dia-v{version}.png"
    if not dest.exists():
        break
    version += 1
source = Path(request['origen'])
shutil.copy2(source, dest)
with Image.open(dest) as im:
    size = list(im.size)
record = dict(id=f['id'], variante='dia', archivo=str(dest.relative_to(ROOT)),
              origen=str(source), tamano=size, sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),
              herramienta='image_gen integrada', prompt=request['prompt'],
              referencias=request['referencias'], historial=old.get('historial', []) +
              [{k: v for k, v in old.items() if k != 'historial'}])
manifest[key] = record
f['archivo'] = record['archivo']
f['prompt_revision'] = request['prompt']
fp.write_text(json.dumps(fichas, ensure_ascii=False, indent=2) + '\n')
mp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'id': f['id'], 'archivo': record['archivo'], 'version': version}))
