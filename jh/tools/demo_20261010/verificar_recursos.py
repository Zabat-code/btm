from pathlib import Path
import concurrent.futures,json,subprocess
import numpy as np
from PIL import Image
from skimage.metrics import structural_similarity
ROOT=Path(__file__).resolve().parents[2]
OUT=Path('/home/gerardo/Desktop/Braviestale-demo-20261010')
m=json.loads((OUT/'manifiesto-recursos.json').read_text())
prior_path=ROOT/'docs/demo_20261010/qa/recursos.json'
prior=json.loads(prior_path.read_text()) if prior_path.exists() else {}
cached={r['archivo']:r for r in prior.get('detalle',[])}
prior_time=prior_path.stat().st_mtime if prior else 0
def check(a):
    src=ROOT/'game'/a['original'];dst=OUT/'proyecto/game'/a['archivo']
    assert dst.is_file() and dst.stat().st_size>0,str(dst)
    if a['archivo'] in cached and dst.stat().st_mtime<=prior_time:
        return cached[a['archivo']]
    if a['modo'].startswith('WebP'):
        with Image.open(src) as s,Image.open(dst) as d:
            assert s.size==d.size
            if 'sin pérdida' in a['modo']:
                assert np.array_equal(np.asarray(s.convert('RGBA')),np.asarray(d.convert('RGBA'))),str(dst)
                return {'archivo':a['archivo'],'pixeles_identicos':True}
            s=s.convert('RGB').resize((1280,720));d=d.convert('RGB').resize((1280,720))
            score=float(structural_similarity(np.asarray(s),np.asarray(d),channel_axis=2,data_range=255))
            return {'archivo':a['archivo'],'ssim_pantalla':score}
    if a['archivo'].startswith('audio/'):
        assert src.read_bytes()==dst.read_bytes()
        r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,sample_rate,channels','-of','json',str(dst)],capture_output=True,text=True,check=True)
        return {'archivo':a['archivo'],'audio_identico':True,'formato':json.loads(r.stdout)}
    return {'archivo':a['archivo'],'cargable':True}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(check,m['assets']))
scores=[r['ssim_pantalla'] for r in results if 'ssim_pantalla' in r]
report={'estado':'PASS' if min(scores)>=.98 else 'REVISAR','recursos':len(results),'imagenes_sin_perdida':sum(r.get('pixeles_identicos',False) for r in results),'fondos_ilustraciones':len(scores),'ssim_minimo':min(scores),'ssim_promedio':sum(scores)/len(scores),'audio_original':sum(r.get('audio_identico',False) for r in results),'detalle':results}
p=ROOT/'docs/demo_20261010/qa/recursos.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(report,ensure_ascii=False,indent=2))
print({k:v for k,v in report.items() if k!='detalle'})
