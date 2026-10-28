from pathlib import Path
import hashlib,json,datetime,shutil,os,subprocess,signal,time
R=Path('/home/gerardo/Desktop/btm/jh'); O=R/'docs/revision_agentes_20261012'; D=Path('/home/gerardo/Desktop')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def comparar(base):
 out=[]
 for p in sorted(base.glob('*.rpy')):
  q=R/'game'/p.name
  out.append({'archivo':p.name,'origen':str(p),'fecha':datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat(),'estado':'identico' if q.exists() and sha(q)==sha(p) else 'version_distinta' if q.exists() else 'solo_copia','sha256':sha(p)})
 return out
roots={'demo':D/'Braviestale-demo-20261010/proyecto/game','visual':D/'wiki visual test/game','disco':Path('/media/gerardo/1C02208A02206ACA/EXUSB/btm/jh/game')}
comparaciones={k:comparar(p) for k,p in roots.items() if p.exists()}
entregas=[]
for p in (R/'docs').rglob('*'):
 if 'revision_agentes_20261012' in p.parts:continue
 if p.is_file() and p.name.startswith(('ENTREGA','CIERRE_Y_CONTINUIDAD')) and any('20261011' in s or '20261012' in s for s in p.parts):
  entregas.append({'archivo':str(p.relative_to(R)),'sha256':sha(p),'fecha':datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat()})
recent=[]
for p in D.iterdir():
 if p.is_dir():
  for q in p.glob('*'):
   if q.is_file() and datetime.datetime.fromtimestamp(q.stat().st_mtime).date()>=datetime.date(2026,10,11) and q.suffix in ('.md','.txt','.json','.py'):
    recent.append({'archivo':str(q),'sha256':sha(q),'fecha':datetime.datetime.fromtimestamp(q.stat().st_mtime).isoformat()})
(O/'COMPARACION.json').write_text(json.dumps({'alcance':'Trabajos 11 y 12 octubre 2026; copias anteriores solo para detectar mejoras recientes sin integrar','copias':comparaciones,'entregas':entregas,'documentos_escritorio':recent},ensure_ascii=False,indent=2))
print(json.dumps({'entregas':len(entregas),'documentos_escritorio':len(recent),'copias':{k:{s:sum(x['estado']==s for x in v) for s in ('identico','version_distinta','solo_copia')} for k,v in comparaciones.items()}},ensure_ascii=False))
