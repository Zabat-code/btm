from pathlib import Path
import json,subprocess,hashlib,time
R=Path(__file__).resolve().parents[2];D=R/'docs/auditoria_producto_20261013';O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017');repo='Zabat-code/Braviestale-demo';tag='v0.1.7'
def gh(args):return subprocess.run(['gh']+args,check=True,capture_output=True,text=True)
report=json.loads((O/'ENTREGA.json').read_text());assert report['version']=='0.1.7'
assert all(t['codigo']==0 for t in json.loads((D/'qa/ARRANQUES.json').read_text()))
exists=subprocess.run(['gh','release','view',tag,'--repo',repo,'--json','isDraft'],capture_output=True,text=True)
if exists.returncode:gh(['release','create',tag,'--repo',repo,'--target','main','--draft','--title','Braviestale · Demo 0.1.7','--notes-file',str(D/'NOTAS_RELEASE.md')])
else:assert json.loads(exists.stdout)['isDraft'], 'No sobrescribir release publicado'
for p in sorted((O/'Para-subir').iterdir()):
 if not p.is_file():continue
 for attempt in range(3):
  try:gh(['release','upload',tag,str(p),'--repo',repo,'--clobber']);break
  except subprocess.CalledProcessError:
   if attempt==2:raise
   time.sleep(3)
 print('Subido',p.name,flush=True)
remote=next(v for v in json.loads(gh(['api','repos/'+repo+'/releases']).stdout) if v['tag_name']==tag);assets={a['name']:a for a in remote['assets']};verified=[]
for p in sorted((O/'Para-subir').iterdir()):
 if not p.is_file():continue
 with p.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
 a=assets[p.name];assert a['size']==p.stat().st_size and a.get('digest')=='sha256:'+digest,(p.name,a.get('digest'))
 verified.append({'archivo':p.name,'sha256':digest,'bytes':a['size'],'digest_remoto_coincide':True})
(D/'SUBIDA_BORRADOR.json').write_text(json.dumps({'release':tag,'draft':True,'archivos':verified},indent=2));print('Todos los digests remotos coinciden',flush=True)
