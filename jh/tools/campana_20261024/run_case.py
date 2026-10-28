import os,sys,subprocess,time,json
from pathlib import Path
root=Path(Path('/home/gerardo/.hermes/documentacion/braviestale-campana-jugable/ACTUAL.txt').read_text());case=sys.argv[1];run=root/sys.argv[2];run.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,BRV_QA_ROUTE=case,BRV_QA_OUTPUT=str(run),RENPY_SKIP_MAIN_MENU='1',RENPY_SKIP_SPLASHSCREEN='1',SDL_AUDIODRIVER='dummy',LIBGL_ALWAYS_SOFTWARE='1')
if len(sys.argv)>3:env['BRV_QA_DON']=sys.argv[3]
if env.get('BRV_QA_RESUME'):env['RENPY_AUTO_LOAD']=env['BRV_QA_RESUME']
cmd=['taskset','-c','0','nice','-n','15','ionice','-c','3','xvfb-run','-a','/home/gerardo/renpy-8.5.3-sdk/renpy.sh','/home/gerardo/.hermes/cache/scratch/brv-campana-20261024']
t=time.monotonic()
with (run/(case+'-engine.log')).open('w') as log:
 proc=subprocess.Popen(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
 try:status=proc.wait(timeout=int(env.get("BRV_QA_TIMEOUT","900")))
 except subprocess.TimeoutExpired:
  import signal
  os.killpg(proc.pid,signal.SIGTERM);proc.wait();status=124
result=run/(case+'-resultado.json');error=run/(case+'-error.json');report={'status':status,'seconds':round(time.monotonic()-t,1),'output':str(run),'complete':status==0 and result.exists()}
if result.exists():
 r=json.loads(result.read_text());report.update({k:r[k] for k in ['case','level','steps','moves','lessons','infiltration','final']})
if error.exists():
 e=json.loads(error.read_text());report['error']={k:v for k,v in e.items() if k not in ['events','moves']};report['last_events']=e['events'][-3:]
else:
 report['last_log']=(run/(case+'-engine.log')).read_text(errors='replace')[-1800:]
print(json.dumps(report,ensure_ascii=False,indent=2));sys.exit(0 if report['complete'] else 1)
