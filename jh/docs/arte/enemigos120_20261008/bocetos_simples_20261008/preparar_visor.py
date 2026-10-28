"""Visor de revisión de bocetos; enlaces a PNG intactos, sin editar imágenes."""
from pathlib import Path
import hashlib
import html
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = Path('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/enemigos/simples')
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'assets').mkdir(exist_ok=True)
fichas = json.loads((HERE / 'FICHAS_Y_PROMPTS.json').read_text())
generaciones = json.loads((HERE / 'GENERACIONES.json').read_text())
cards = []
for ficha in fichas['recursos']:
    elegido = generaciones.get(ficha['id'])
    if not elegido:
        continue
    source = Path(elegido['original'])
    assert source.is_file(), source
    slug = Path(ficha['destino']).stem
    link = OUT / 'assets' / (slug + '.png')
    if link.is_symlink() and link.resolve() != source.resolve():
        link.unlink()
    if not link.exists():
        link.symlink_to(source)
    sha = hashlib.sha256(source.read_bytes()).hexdigest()[:10]
    url = 'assets/' + link.name + '?v=' + sha
    cards.append('<figure id="' + html.escape(ficha['id'], quote=True) + '"><a href="' + url + '" target="_blank"><img src="' + url + '" alt="Boceto de ' + html.escape(ficha['nombre'], quote=True) + '"></a><figcaption>' + html.escape(ficha['nombre']) + '</figcaption></figure>')
pagina = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="only light"><meta name="darkreader-lock"><title>Cuaderno de Kael · Bocetos iniciales</title><style>
:root{color-scheme:only light}*{box-sizing:border-box}body{margin:0;background:#f5f0e6;color:#392f28;font:18px/1.5 system-ui,sans-serif}header,main{max-width:1720px;margin:auto;padding:24px}header{padding-bottom:16px}h1{font:42px/1.2 Georgia,serif;margin:14px 0 8px}p{margin:8px 0}a{color:#6b4937}main{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}figure{margin:0;background:#fff;border:1px solid #d5c5ab;border-radius:8px;overflow:hidden}figure a{display:block;height:390px;background:#fff}img{width:100%;height:100%;object-fit:contain;padding:14px}figcaption{text-align:center;padding:14px;font:23px/1.2 Georgia,serif;border-top:1px solid #e6d9c4}@media(max-width:900px){main{grid-template-columns:repeat(2,minmax(0,1fr))}figure a{height:330px}}@media(max-width:500px){main{padding:14px;gap:12px}figure a{height:250px}figcaption{font-size:18px}h1{font-size:30px}}
</style></head><body><header><a href="../">← Catálogo de enemigos</a><h1>El cuaderno de Kael</h1><p>Bocetos de la aldea y Ciudadela. Pulsa un dibujo para abrirlo completo.</p><p>__AVANCE__</p></header><main>__CARDS__</main></body></html>'''
pagina = pagina.replace('__AVANCE__', f'{len(cards)} de {len(fichas["recursos"])} dibujos disponibles.').replace('__CARDS__', '\n'.join(cards))
(OUT / 'index.html').write_text(pagina)
print(f'{len(cards)} dibujos en http://127.0.0.1:8765/mapa-borrador/enemigos/simples/')
