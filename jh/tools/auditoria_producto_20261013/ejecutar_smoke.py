from pathlib import Path
import os,json,subprocess,signal,shutil,sys
R=Path('/home/gerardo/Desktop/btm/jh');O=R/'docs/auditoria_producto_20261013/qa';S=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017/proyecto/game');SDK='/home/gerardo/renpy-8.5.3-sdk/renpy.sh';reports=[]
for name,source in [('fuentes',S),('Linux',Path((O/'LINUX_RUTA.txt').read_text())/'game'),('Windows-RPA',O)]:
 if '--solo-linux' in sys.argv and name!='Linux':continue
 P=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017/qa-smoke-'+name);G=P/'game';G.mkdir(parents=True,exist_ok=True);out=O/('inicio-'+name);out.mkdir(exist_ok=True);(out/'resultado.json').unlink(missing_ok=True)
 if name=='fuentes':
  for p in source.glob('*.rpy'):shutil.copy2(p,G/p.name)
  for f in ('images','audio','gui','data','python-packages','tl'):
   if not (G/f).exists():(G/f).symlink_to(source/f,target_is_directory=True)
 elif name=='Linux':
  shutil.copy2(source/'jh.rpa',G/'jh.rpa')
  for p in source.rglob('*'):
   if p.is_file() and p.name!='jh.rpa':q=G/p.relative_to(source);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 else:shutil.copy2(O/'Windows-jh.rpa',G/'jh.rpa')
 shutil.copy2(R/'tools/demo_20261012/smoke.rpy',G/'zz_smoke.rpy')
 env=dict(os.environ,RENPY_RENDERER='sw',LP_NUM_THREADS='1',RENPY_SKIP_SPLASHSCREEN='1',SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11',DEMO_QA_OUT=str(out))
 binary=str(Path((O/'LINUX_RUTA.txt').read_text())/'Braviestale.sh') if name=='Linux' else SDK
 with (out/'motor.log').open('w') as f:
  p=subprocess.Popen(['nice','-n','19','xvfb-run','-a',binary,str(P),'run','--savedir',str(out/'saves')],env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try:c=p.wait(timeout=150)
  except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait();c='timeout'
 data=json.loads((out/'resultado.json').read_text()) if (out/'resultado.json').exists() else {};reports.append({'nombre':name,'codigo':c,'resultado':data});print(name,c,data,flush=True)
 if c!=0:
  if (out/'fallo.txt').exists():print((out/'fallo.txt').read_text()[-2200:],flush=True)
  break
(O/'ARRANQUES.json').write_text(json.dumps(reports,indent=2))
