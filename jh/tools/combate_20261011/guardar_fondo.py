"""Archiva una salida imagegen sin transformar sus píxeles."""
import hashlib,json,shutil,sys
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
DOC=ROOT/'docs/arte/ciudades_20261011'
fichas=json.loads((DOC/'FICHAS_Y_PROMPTS.json').read_text())
nid,variante,origen=sys.argv[1:]
f=next(f for f in fichas if f['id']==nid)
dest=ROOT/(f['archivo_noche'] if variante=='noche' else f['archivo'])
dest.parent.mkdir(parents=True,exist_ok=True)
if dest.exists() and dest.read_bytes()!=Path(origen).read_bytes():
    raise RuntimeError('Destino existente distinto: conservar versión anterior')
shutil.copy2(origen,dest)
with Image.open(dest) as im: size=list(im.size)
manifest=DOC/'GENERADAS.json'
datos=json.loads(manifest.read_text()) if manifest.exists() else {}
datos[nid+':'+variante]=dict(id=nid,variante=variante,archivo=str(dest.relative_to(ROOT)),origen=origen,tamano=size,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),herramienta='image_gen integrada')
manifest.write_text(json.dumps(datos,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(id=nid,variante=variante,destino=str(dest),tamano=size),ensure_ascii=False))
