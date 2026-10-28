"""Verifica los binarios locales de la demo sin instalar ni publicar."""
from pathlib import Path
import hashlib, json, pickle, shutil, tarfile, zipfile, zlib

OUT=Path('/home/gerardo/Desktop/Braviestale-demo-20261010')
QA=Path('/home/gerardo/Desktop/btm/jh/docs/demo_20261010/qa')
manifest=json.loads((OUT/'manifiesto-recursos.json').read_text())
required={a['archivo'] for a in manifest['assets']}

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def inspect_rpa(path):
    with path.open('rb') as f:
        header=f.readline().split(); offset=int(header[1],16); key=int(header[2],16)
        f.seek(offset); index=pickle.loads(zlib.decompress(f.read()))
        assert required <= index.keys(), sorted(required-index.keys())
        assert {'00_demo_edicion.rpyc','59_secuencia_puente.rpyc','59_combos_freemium.rpyc'} <= index.keys()
        assert '61_continuacion.rpyc' not in index
        assert not any(any(t in n for t in ('99_qa','99_smoke','99_gameshark','design_refs','keystore','dev_placeholders')) for n in index)
        hashes={}
        for name, entries in index.items():
            h=hashlib.sha256()
            for entry in entries:
                start,length=entry[0]^key,entry[1]^key
                if len(entry)>2:h.update(entry[2])
                f.seek(start); h.update(f.read(length))
            hashes[name]=h.hexdigest()
        return hashes

reports=[]; baseline=None
for platform,pattern in [('Windows','PC/*-win.zip'),('Linux','PC/*-linux64.tar.bz2'),('Android','Android/*.apk')]:
    matches=list(OUT.glob(pattern)); assert len(matches)==1,(platform,matches)
    package=matches[0]
    rpa=Path('/tmp')/('braviestale-demo014-'+platform.lower()+'.rpa')
    temporary_rpa=True
    if platform=='Linux':
        runtime=Path('/tmp/braviestale-demo014-linux-runtime')/package.name.removesuffix('.tar.bz2')
        assert json.loads((runtime/'resultado.json').read_text())['estado']=='PASS'
        names=[str(p.relative_to(runtime.parent)) for p in runtime.rglob('*')]
        rpa=runtime/'game/jh.rpa'; temporary_rpa=False
        assert (runtime/'Braviestale.sh').is_file()
    else:
        with zipfile.ZipFile(package) as archive:
            assert archive.testzip() is None
            names=archive.namelist()
            if platform=='Windows':
                name=next(n for n in names if n.endswith('/game/jh.rpa'))
                with archive.open(name) as src,rpa.open('wb') as dst:shutil.copyfileobj(src,dst)
                assert any(n.endswith('/Braviestale.exe') for n in names)
            else:
                assert 'AndroidManifest.xml' in names and any(n.startswith('lib/arm64-v8a/') for n in names)
                # RAPT despliega el archivo RPA como assets individuales con prefijo x-.
                hashes={}
                for name in names:
                    if name.startswith('assets/x-game/') and not name.endswith('/'):
                        decoded='/'.join(p.removeprefix('x-') for p in name.split('/')[2:])
                        with archive.open(name) as src:hashes[decoded]=hashlib.file_digest(src,'sha256').hexdigest()
    # Ren'Py distribuye sus scripts de motor; el código fuente del juego queda excluido.
    assert not any(n.endswith('.keystore') or ('/game/' in n and n.endswith('.rpy')) or '99_smoke' in n for n in names if platform!='Linux' or '/game/99_smoke.' not in n)
    if platform!='Android':hashes=inspect_rpa(rpa)
    if baseline is None:baseline=hashes
    else:
        if platform=='Android':
            mobile_runtime={'cache/build_info.json','cache/bytecode-312.rpyb','script_version.txt'}
            assert hashes.keys()-baseline.keys() <= mobile_runtime
            hashes={n:h for n,h in hashes.items() if n not in mobile_runtime}
        changes=sorted(n for n in hashes.keys()|baseline.keys() if hashes.get(n)!=baseline.get(n))
        assert not changes,(platform,changes)
    sha=digest(package)
    package.with_name(package.name+'.sha256').write_text(sha+'  '+package.name+'\n')
    report={'plataforma':platform,'archivo':str(package),'bytes':package.stat().st_size,'sha256':sha,'recursos_juego':len(hashes),'estado':'PASS'}
    if platform=='Linux':report['arranque_ejecutable']=True
    else:report['entradas_paquete']=len(names)
    reports.append(report)
    if platform=='Windows':
        destination=Path('/tmp/braviestale-demo014-archivo/game/jh.rpa')
        destination.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(rpa,destination)
    if temporary_rpa and platform!='Android':rpa.unlink()
result={'estado':'PASS','recursos_identicos_tres_plataformas':True,'paquetes':reports}
(QA/'paquetes.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result,ensure_ascii=False,indent=2))
