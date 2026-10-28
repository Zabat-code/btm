from pathlib import Path
import subprocess,os,json,time,sys
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017');D=R/'docs/auditoria_producto_20261013';P=O/'proyecto';SDK='/home/gerardo/renpy-8.5.3-sdk/renpy.sh';env=dict(os.environ,LP_NUM_THREADS='1',RENPY_SKIP_SPLASHSCREEN='1',SDL_AUDIODRIVER='dummy',JAVA_TOOL_OPTIONS='-XX:ActiveProcessorCount=1',GRADLE_OPTS='-Dorg.gradle.workers.max=1 -Dorg.gradle.parallel=false',JAVA_HOME='/home/gerardo/.local/share/braviestale-build/jdk-21.0.12.1+1');reports=json.loads((D/"COMPILACION.json").read_text()) if "--android-web" in sys.argv else []
for name,args in [('lint',[str(P),'lint']),('PC',['/home/gerardo/renpy-8.5.3-sdk/launcher','distribute',str(P),'--destination',str(O/'PC'),'--package','win','--package','linux64']),('Android',['/home/gerardo/renpy-8.5.3-sdk/launcher','android_build',str(P),'--destination',str(O/'Android')]),('Web',['/home/gerardo/renpy-8.5.3-sdk/launcher','web_build',str(P),'--destination',str(O/'Web')])]:
 if "--android-web" in sys.argv and name in ("lint","PC"):continue
 start=time.time();log=D/('build-'+name+'.log');print('Iniciando',name,flush=True)
 with log.open('w') as f:c=subprocess.call(['nice','-n','19',SDK]+args,env=env,stdout=f,stderr=subprocess.STDOUT)
 reports.append({'fase':name,'codigo':c,'segundos':round(time.time()-start,1),'log':str(log)});(D/'COMPILACION.json').write_text(json.dumps(reports,indent=2));print('Terminado',name,c,round(time.time()-start,1),'s',flush=True)
 if c:print(log.read_text()[-3500:],flush=True);break
