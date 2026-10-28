from pathlib import Path
import requests,json,time,hashlib,subprocess
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[2];D=R/'docs/auditoria_producto_20261013';O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017');U='https://zabat-code.github.io/Braviestale-demo/'
for i in range(60):
 try:
  v=requests.get(U+'version.json?auditoria=017',timeout=20);v.raise_for_status()
  if v.json()['version']=='0.1.7':break
 except Exception:pass
 print('Esperando Pages',i,flush=True);time.sleep(5)
else:raise RuntimeError('Pages todavía no expone017')
remote=json.loads(subprocess.check_output(['gh','api','repos/Zabat-code/Braviestale-demo/releases/tags/v0.1.7']));assert not remote['draft'];assets={a['name']:a for a in remote['assets']};rows=[]
for p in sorted((O/'Para-subir').iterdir()):
 if not p.is_file():continue
 a=assets[p.name]
 with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 assert a['size']==p.stat().st_size and a['digest']=='sha256:'+h
 for offset in (0,max(0,p.stat().st_size-1024)):
  last=min(p.stat().st_size-1,offset+1023)
  with requests.get(a['browser_download_url'],headers={'Range':f'bytes={offset}-{last}'},stream=True,timeout=(20,45)) as response:
   assert response.status_code in (200,206),(p.name,response.status_code)
   if offset and response.status_code!=206:raise AssertionError('Servidor no respetó rango final')
   data=response.raw.read(last-offset+1)
   with p.open('rb') as f:f.seek(offset);assert data==f.read(len(data)) and len(data)==last-offset+1
  rows.append({'archivo':p.name,'offset':offset,'http':response.status_code,'bytes_comparados':len(data)})
 print('Descarga comprobada',p.name,flush=True)
page=requests.get(U+'?revision=017',timeout=30);page.raise_for_status();assert '0.1.7' in page.text
links=BeautifulSoup(page.text,'html.parser').select('a.download-link');assert len(links)>=3
for link in links:assert '/v0.1.7/' in link['href'],link['href']
for path in ('guia.html','manual.html','jugar/index.html','jugar/renpy-pre.js','jugar/archive-transport.js','jugar/hosting-chunks.json'):
 q=requests.get(U+path,timeout=30);assert q.status_code==200,(path,q.status_code)
(D/'PUBLICACION_HTTP.json').write_text(json.dumps({'estado':'PASS','version':'0.1.7','release_publica':True,'sha256_servidor_coincide':True,'rangos_inicio_final':rows,'limite':'No se redescargaron completos los cuatro paquetes: digest de servidor y bytes iniciales/finales comparados.'},indent=2));print('PASS enlaces públicos y archivos remotos',flush=True)
