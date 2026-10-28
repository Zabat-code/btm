"""Organiza sólo materiales BTM conocidos, conserva rutas, versiones y firmas."""
from pathlib import Path
import hashlib,json,shutil,os,time
R=Path('/home/gerardo/Desktop/btm/jh');DESK=Path('/home/gerardo/Desktop');BASE=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012');D=R/'docs/demo_20261012';LOG=D/'ORGANIZACION.json'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
private=Path('/home/gerardo/.local/share/Braviestale-firmas');private.mkdir(parents=True,exist_ok=True);private.chmod(0o700)
rows=[]
# No trasladar claves a un volumen sin permisos Unix; conservar la firma en Linux.
for root in (DESK/'Braviestale-demo-20261010',DESK/'wiki visual test',BASE/'demo/proyecto'):
 if not root.exists():continue
 for p in sorted(root.rglob('*.keystore')):
  if p.is_symlink():continue
  h=sha(p);q=private/(h[:16]+'__'+p.name)
  if not q.exists():shutil.copy2(p,q);q.chmod(0o600)
  assert sha(q)==h
  p.unlink();p.symlink_to(q)
  rows.append({'tipo':'firma_protegida','original':str(p),'destino':str(q),'sha256':h})
LOG.write_text(json.dumps(rows,ensure_ascii=False,indent=2))
plans=[('Braviestale-demo-20261010','historial/Braviestale-demo-20261010'),('wiki visual test','revisiones/wiki visual test'),('Braviestale-Avion-revision-20261011','revisiones/Braviestale-Avion-revision-20261011'),('Braviestale-BG-revision','revisiones/Braviestale-BG-revision'),('Braviestale-Audio-revision-20261011','revisiones/Braviestale-Audio-revision-20261011')]
for name,rel in plans:
 src=DESK/name;dst=BASE/rel
 if src.is_symlink():continue
 assert src.is_dir() and not dst.exists(),(src,dst)
 # Esperar a una nueva tarea si otro proceso está trabajando dentro de esa copia.
 running=[]
 for proc in Path('/proc').glob('[0-9]*/cmdline'):
  try:
   args=proc.read_bytes().split(b'\0')
   if any(a.decode(errors='replace').startswith(str(src)+'/') for a in args) or (proc.parent/'cwd').resolve().is_relative_to(src):running.append(proc.parent.name)
  except OSError:pass
 if running:
  rows.append({'original':str(src),'estado':'conservado_en_uso','procesos':running});LOG.write_text(json.dumps(rows,ensure_ascii=False,indent=2));continue
 files={str(p.relative_to(src)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in src.rglob('*') if p.is_file() and not p.is_symlink()}
 links={str(p.relative_to(src)):{'texto':os.readlink(p),'resuelto':str(p.resolve())} for p in src.rglob('*') if p.is_symlink()}
 dst.parent.mkdir(parents=True,exist_ok=True);shutil.copytree(src,dst,symlinks=True)
 for rel2,link in links.items():
  target=Path(link['resuelto']);q=dst/rel2
  if not target.is_relative_to(src) and not Path(link['texto']).is_absolute():
   q.unlink();q.symlink_to(target,target_is_directory=target.is_dir())
 for rel2,record in files.items():
  assert sha(src/rel2)==record['sha256'] and sha(dst/rel2)==record['sha256'],rel2
 for rel2,link in links.items():
  old=src/rel2;new=dst/rel2
  assert new.is_symlink()
  if old.is_file():assert new.is_file() and sha(old)==sha(new),rel2
 # Datos verificados en ambas ubicaciones: retirar la copia física y dejar alias.
 shutil.rmtree(src);src.symlink_to(dst,target_is_directory=True)
 item={'original':str(src),'destino':str(dst),'estado':'traslado_verificado_ruta_conservada','archivos':len(files),'bytes':sum(x['bytes'] for x in files.values()),'manifiesto':files,'enlaces':links}
 rows.append(item);LOG.write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('Organizado:',name,item['bytes']/1e9,'GB',flush=True)
# Entrada única y clara, con accesos compatibles anteriores conservados.
hub=DESK/'Braviestale';hub.mkdir(exist_ok=True)
for name,target in [('01_Juego_JH',R),('02_Demo_actual',BASE/'demo'),('03_Wiki',DESK/'Braviestale-Wiki'),('04_Revisiones',BASE/'revisiones'),('05_Historial',BASE/'historial'),('06_Archivo_BTM',DESK/'Braviestale-Archivo'),('07_Herramientas',DESK/'Braviestale-Herramientas')]:
 p=hub/name
 if not p.exists():p.symlink_to(target,target_is_directory=True)
(hub/'LEEME.txt').write_text('BRAVIESTALE · 12 OCTUBRE 2026\n\n01 JH: proyecto maestro; se conserva en el disco del sistema.\n02 Demo actual: copia optimizada y entregas Windows/Linux/Android/Web en disco grande; preparación en curso.\n03 Wiki: canon y estado vigente, con buscador.\n04 Revisiones: BG, avión, audio y laboratorio visual; las muestras no equivalen a integración aprobada.\n05 Historial: demo anterior conservada.\n06 Archivo BTM: documentos y versiones anteriores con procedencia.\n07 Herramientas: editor y visores activos.\n\nLas rutas anteriores del escritorio siguen funcionando mediante enlaces. No se eliminan versiones únicas ni originales. Claves de firma conservadas en almacenamiento privado; no forman parte de las entregas.\n')
print('Entrada:',hub,flush=True)
