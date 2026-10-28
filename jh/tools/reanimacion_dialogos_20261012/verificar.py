from pathlib import Path
import shutil,subprocess,os,signal
R=Path(__file__).resolve().parents[2];P=Path('/tmp/jh-reanimacion-dialogos-20261012');G=P/'game';G.mkdir(parents=True,exist_ok=True);O=R/'docs/reanimacion_dialogos_20261012';(O/'qa').mkdir(exist_ok=True)
for p in (R/'game').iterdir():
 q=G/p.name
 if p.suffix=='.rpy':shutil.copy2(p,q)
 elif p.name in ('data','python-packages','tl'):
  if q.exists():shutil.rmtree(q)
  shutil.copytree(p,q,ignore=shutil.ignore_patterns('__pycache__'))
 elif p.name in ('gui','images','audio') and not q.exists():q.symlink_to(p,target_is_directory=True)
sdk='/home/gerardo/renpy-8.5.3-sdk/renpy.sh';env=dict(os.environ,RENPY_RENDERER='sw',LP_NUM_THREADS='1',RENPY_SKIP_SPLASHSCREEN='1',SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11')
with (O/'lint.log').open('w') as f:code=subprocess.call(['nice','-n','19',sdk,str(P),'lint'],stdout=f,stderr=subprocess.STDOUT,env=env)
print('Lint',code,flush=True)
assert code==0
(O/'qa/RESULTADO.json').unlink(missing_ok=True)
shutil.copy2(R/'tools/reanimacion_dialogos_20261012/qa.rpy',G/'zz_ui_qa.rpy')
with (O/'qa/motor.log').open('w') as f:
 p=subprocess.Popen(['nice','-n','19','xvfb-run','-a',sdk,str(P),'run','--savedir',str(O/'qa/saves')],stdout=f,stderr=subprocess.STDOUT,env=env,start_new_session=True)
 try:c=p.wait(timeout=180)
 except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait();c='timeout'
print('QA',c,flush=True)
if (P/'traceback.txt').exists():print((P/'traceback.txt').read_text()[-2500:])
if (O/'qa/RESULTADO.json').exists():print((O/'qa/RESULTADO.json').read_text())
