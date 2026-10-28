from pathlib import Path
import shutil,json,hashlib,subprocess,os,signal,time
R=Path('/home/gerardo/Desktop/btm/jh');O=R/'docs/revision_agentes_20261012';P=O/'qa/proyecto';G=P/'game';G.mkdir(parents=True,exist_ok=True)
for p in (R/'game').iterdir():
 t=G/p.name
 if p.suffix=='.rpy':shutil.copy2(p,t)
 elif p.name in ('data','python-packages','tl'):
  if t.is_symlink():t.unlink()
  if t.exists():shutil.rmtree(t)
  shutil.copytree(p,t,ignore=shutil.ignore_patterns('__pycache__'))
 elif p.name not in ('saves','cache','__pycache__') and p.suffix!='.rpyc' and not t.exists():t.symlink_to(p,target_is_directory=p.is_dir())
snapshot={str(p.relative_to(R/'game')):hashlib.sha256(p.read_bytes()).hexdigest() for p in (R/'game').rglob('*') if p.is_file() and (p.suffix=='.rpy' or 'python-packages' in p.parts and p.suffix=='.py' or p.parent.name=='data' and p.suffix=='.json')}
(O/'QA_SNAPSHOT.json').write_text(json.dumps(snapshot,indent=2))
sdk='/home/gerardo/renpy-8.5.3-sdk/renpy.sh';env=dict(os.environ,RENPY_RENDERER='sw',LP_NUM_THREADS='1',RENPY_SKIP_SPLASHSCREEN='1',SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11',MQ_SKIP_BALANCE='1')
fixtures=[('magia','docs/magia_acuerdos_20261012/qa/qa_magia.rpy.txt'),('combos','docs/combos_estrategicos_20261012/qa.rpy.txt'),('iconos','docs/iconos_estados_20261012/qa.rpy.txt'),('armas','tools/armas_accesibles_20261012/qa_armas.rpy'),('ocio','tools/ocio_20261012/qa_ocio.rpy'),('tandas','tools/tandas_20261012/qa_tandas.rpy'),('ladrones','docs/ladrones_jugables_20261012/QA_AISLADA.rpy.txt')]
resultados=[]
for name,src in fixtures:
 out=O/'qa'/name;out.mkdir(parents=True,exist_ok=True)
 for p in G.glob('zz_revision*'):p.unlink()
 text=(R/src).read_text()
 shutil.copy2(R/'game/09_combate.rpy',G/'09_combate.rpy')
 shutil.copy2(R/'game/99_dev_herramientas.rpy',G/'99_dev_herramientas.rpy')
 if name=='ladrones':
  c=(G/'09_combate.rpy').read_text().replace('label iniciar_batalla(','label qa_ld_combate_real(')
  (G/'09_combate.rpy').write_text(c)
  d=(G/'99_dev_herramientas.rpy').read_text().replace('label ld_prueba_inicio:','label ld_prueba_inicio:\n    show screen qa_ld_auto')
  (G/'99_dev_herramientas.rpy').write_text(d)
 for old in ('/home/gerardo/Desktop/btm/jh/docs/magia_acuerdos_20261012/qa','/home/gerardo/Desktop/btm/jh/docs/combos_estrategicos_20261012','/home/gerardo/Desktop/btm/jh/docs/iconos_estados_20261012'):
  text=text.replace(old,str(out))
 text=text.replace('qaq_dir=qaq_Path(config.basedir).parent','qaq_dir=qaq_Path('+repr(str(out))+')').replace('qo_dir = qo_Path(config.basedir).parent','qo_dir = qo_Path('+repr(str(out))+')').replace('qt_dir=qt_Path(config.basedir).parent','qt_dir=qt_Path('+repr(str(out))+')')
 # El gremio añadió un estado después de la entrega original de 38 iconos.
 if name=='tandas':text=text.replace('len(EQUIPO_ARMAS)==14','len(EQUIPO_ARMAS)==16')
 if name=='iconos':text=text.replace('len(ICONOS_ESTADOS)==38','len(ICONOS_ESTADOS)==39').replace("'iconos':38","'iconos':39")
 if name=='ladrones':
  text=text.replace('config.label_overrides["_main_menu"]="qa_ld_start"','config.label_overrides["_main_menu"]="qa_revision_menu"')+'\nlabel qa_revision_menu:\n    return\n'
  text=text.replace('Path(config.basedir,','Path('+repr(str(out))+',')
 (G/'zz_revision.rpy').write_text(text)
 for p in G.glob('zz_revision*.rpyc'):p.unlink()
 logfile=out/'motor.log'
 with logfile.open('w') as f:
  proc=subprocess.Popen(['nice','-n','19','xvfb-run','-a',sdk,str(P),'run','--savedir',str(out/'saves')],stdout=f,stderr=subprocess.STDOUT,env=env,start_new_session=True)
  try:code=proc.wait(timeout=240)
  except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);proc.wait();code='timeout'
 candidates=[out/'resultado.json',out/'RESULTADO.json',out/'RESULTADOS.json',out/'QA_RESULTADO.json']
 data={}
 for p in candidates:
  if p.exists():data=json.loads(p.read_text());break
 resultados.append({'grupo':name,'codigo':code,'resultado':data,'fixture':src,'salida':str(out)})
 (O/'QA_RESULTADOS.json').write_text(json.dumps(resultados,ensure_ascii=False,indent=2))
 print(name,code,json.dumps(data,ensure_ascii=False)[:600],flush=True)
 if code=='timeout':print(logfile.read_text()[-1800:],flush=True)
# Lint del conjunto, sin harness de pruebas.
shutil.copy2(R/'game/09_combate.rpy',G/'09_combate.rpy')
for p in G.glob('zz_revision*'):p.unlink()
with (O/'lint.log').open('w') as f:code=subprocess.call(['nice','-n','19',sdk,str(P),'lint'],stdout=f,stderr=subprocess.STDOUT,env=env)
print('lint',code,flush=True)
