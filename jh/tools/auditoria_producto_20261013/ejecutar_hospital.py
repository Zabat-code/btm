from pathlib import Path
import os,subprocess,signal,json
R=Path('/home/gerardo/Desktop/btm/jh');O=R/'docs/auditoria_producto_20261013/qa';SDK='/home/gerardo/renpy-8.5.3-sdk/renpy.sh';P=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017/qa-hospital');reports=[]
for don in ('luz','fuego'):
 out=O/don;out.mkdir(parents=True,exist_ok=True);(out/'resultado.json').unlink(missing_ok=True)
 env=dict(os.environ,RENPY_RENDERER='sw',LP_NUM_THREADS='1',RENPY_SKIP_SPLASHSCREEN='1',SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11',ASALTO_QA_VARIANTE=don)
 with (out/'motor.log').open('w') as f:
  p=subprocess.Popen(['nice','-n','19','xvfb-run','-a',SDK,str(P),'run','--savedir',str(out/'saves')],stdout=f,stderr=subprocess.STDOUT,env=env,start_new_session=True)
  try:c=p.wait(timeout=240)
  except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait();c='timeout'
 data=json.loads((out/'resultado.json').read_text()) if (out/'resultado.json').exists() else {}
 reports.append({'don':don,'codigo':c,'resultado':data});print(don,c,data,flush=True)
 if c!=0:
  for fail in (P/'fallo.txt',P/'traceback.txt'):
   if fail.exists():print(fail.read_text()[-2200:],flush=True)
  break
(O/'HOSPITAL.json').write_text(json.dumps(reports,indent=2,ensure_ascii=False))
