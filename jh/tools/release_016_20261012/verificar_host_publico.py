from pathlib import Path
import requests,hashlib,json
b='https://zabat-code.github.io/Braviestale-demo/jugar/'
m=requests.get(b+'hosting-chunks.json',timeout=30).json();total=hashlib.sha256();partes={}
for p in m['parts']:
 h=hashlib.sha256();n=0
 with requests.get(b+p['url'],stream=True,timeout=30) as r:
  r.raise_for_status()
  for chunk in r.iter_content(1024*1024):
   h.update(chunk);total.update(chunk);n+=len(chunk)
 assert n==p['bytes'] and h.hexdigest()==p['sha256'],p['url']
 partes[p['url']]=h.hexdigest();print('PASS',p['url'],n,flush=True)
assert total.hexdigest()==m['game_zip_sha256']
Path('/home/gerardo/Desktop/btm/jh/docs/release_016_20261012/TRANSPORTE_PUBLICO.json').write_text(json.dumps({'estado':'PASS','game_zip_sha256':total.hexdigest(),'partes_sha256':partes},indent=2))
print('PASS archivo completo reconstruido sin cambios',flush=True)
