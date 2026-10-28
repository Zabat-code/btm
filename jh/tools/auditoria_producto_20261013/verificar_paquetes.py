"""Integridad de cuatro distribuciones propias. No instala ni publica."""
from pathlib import Path
import json,hashlib,pickle,zlib,tarfile,zipfile,shutil,subprocess
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017');D=R/'docs/auditoria_producto_20261013/qa';D.mkdir(exist_ok=True);m=json.loads((O/'manifiesto-recursos.json').read_text());required={a['archivo']:a['sha256_demo'] for a in m['assets']};report=[]
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def rpa_hash(path):
 with path.open('rb') as f:
  header=f.readline().split();offset=int(header[1],16);key=int(header[2],16);f.seek(offset);idx=pickle.loads(zlib.decompress(f.read()));out={}
  for name,entries in idx.items():
   h=hashlib.sha256()
   for e in entries:
    off,length=e[0]^key,e[1]^key
    if len(e)>2:h.update(e[2])
    f.seek(off);payload=f.read(length);h.update(payload)
    if name.endswith('.rpyc'):compilados[name]=payload[-16:]
   out[name]=h.hexdigest()
  return out
for platform,pattern in [('Windows','PC/*-win.zip'),('Linux','PC/*-linux64.tar.bz2'),('Android','Android/*.apk'),('Web','Web/game.zip')]:
 files=list(O.glob(pattern));assert len(files)==1,(platform,files);p=files[0];hashes={};names=[];compilados={}
 if platform=='Linux':
  runtime=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017/qa-linux');runtime.mkdir(exist_ok=True)
  with tarfile.open(p,mode='r|bz2') as t:
   for miembro in t:
    names.append(miembro.name)
    t.extract(miembro,runtime,filter='data')
  games=list(runtime.glob('*/game'));assert len(games)==1;game=games[0];hashes=rpa_hash(game/'jh.rpa')
  for a in game.rglob('*'):
   if a.is_file() and a.name!='jh.rpa':hashes[str(a.relative_to(game))]=sha(a)
  assert (game.parent/'Braviestale.sh').is_file()
  (D/'LINUX_RUTA.txt').write_text(str(game.parent))
 else:
  with zipfile.ZipFile(p) as z:
   assert z.testzip() is None;names=z.namelist();assert all('..' not in Path(n).parts and not n.startswith('/') for n in names)
   if platform=='Windows':
    rpaname=next(n for n in names if n.endswith('/game/jh.rpa'));rp=D/'Windows-jh.rpa'
    with z.open(rpaname) as s,rp.open('wb') as f:shutil.copyfileobj(s,f)
    hashes=rpa_hash(rp);prefix=rpaname.removesuffix('jh.rpa')
    for n in names:
     if n.startswith(prefix) and not n.endswith('/') and not n.endswith('jh.rpa'):hashes[n[len(prefix):]]=hashlib.sha256(z.read(n)).hexdigest()
    assert any(n.endswith('/Braviestale.exe') for n in names)
   elif platform=='Android':
    assert 'AndroidManifest.xml' in names;assert any(n.startswith('lib/arm64-v8a/') for n in names)
    for n in names:
     if n.startswith('assets/x-game/') and not n.endswith('/'):
      decoded='/'.join(v.removeprefix('x-') for v in n.split('/')[2:]);payload=z.read(n);hashes[decoded]=hashlib.sha256(payload).hexdigest()
      if decoded.endswith('.rpyc'):compilados[decoded]=payload[-16:]
   else:
    for n in names:
     if n.startswith('game/') and not n.endswith('/'):
      payload=z.read(n);hashes[n[5:]]=hashlib.sha256(payload).hexdigest()
      if n.endswith('.rpyc'):compilados[n[5:]]=payload[-16:]
    for a in (O/'Web/game').rglob('*'):
     if a.is_file():hashes[str(a.relative_to(O/'Web/game'))]=sha(a)
    assert (O/'Web/index.html').exists() and list((O/'Web').glob('*.wasm'))
 assert not any(n.endswith('.keystore') or any(x in n for x in ('99_qa','zz_ui_qa','99_smoke','99_gameshark','design_refs','dev_placeholders')) for n in names)
 missing=set(required)-set(hashes);bad=[n for n,h in required.items() if hashes.get(n)!=h];assert not missing and not bad,(platform,sorted(missing),bad)
 assert all(n in hashes for n in ('80_interfaz_combate_dones.rpyc','81_reanimacion_alquimia.rpyc','82_mapa_continental.rpyc','83_mochila_materiales.rpyc'))
 assert not any(n.endswith('.rpy') or n.startswith(('95_','96_','97_','98_','99_','zz_')) for n in hashes)
 codigos=json.loads((R/'docs/auditoria_producto_20261013/SINCRONIZACION.json').read_text())
 for nombre in codigos:
  compilado=nombre+'c'
  assert sha(O/'proyecto/game'/nombre)==codigos[nombre]['demo']
  sello=hashlib.md5((O/'proyecto/game'/nombre).read_bytes()+b'_2025-07-06').digest()
  assert compilados.get(compilado)==sello,(platform,'sello_fuente',compilado)
 row={'plataforma':platform,'archivo':str(p),'bytes':p.stat().st_size,'recursos_verificados':len(required),'scripts_actualizados_verificados':len(codigos),'metodo_codigo':'SHA256 fuente y sello de fuente RenPy en rpyc','sha256':sha(p),'estado':'PASS'}
 if platform=='Android':
  signer=next(Path('/home/gerardo/renpy-8.5.3-sdk/rapt/Sdk/build-tools').glob('*/apksigner'));proc=subprocess.run([str(signer),'verify','--verbose','--print-certs',str(p)],capture_output=True,text=True);assert proc.returncode==0,proc.stderr;row['firma_verificada']=True;(D/'APK_FIRMA.txt').write_text(proc.stdout)
  aapt=signer.with_name('aapt');data=subprocess.run([str(aapt),'dump','badging',str(p)],capture_output=True,text=True,check=True).stdout
  assert "package: name='org.braviestale.demo'" in data and "versionName='0.1.7'" in data;row['manifest']=[l for l in data.splitlines() if l.startswith(('package:','sdkVersion:','targetSdkVersion:','native-code:'))]
  (D/'APK_MANIFEST.txt').write_text('\n'.join(row['manifest'])+'\n')
 p.with_name(p.name+'.sha256').write_text(row['sha256']+'  '+p.name+'\n');report.append(row);print(platform,'PASS',p.stat().st_size/1e6,'MB',flush=True)
(D/'PAQUETES.json').write_text(json.dumps({'estado':'PASS','recursos_comunes_identicos':True,'paquetes':report},ensure_ascii=False,indent=2))
