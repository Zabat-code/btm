from pathlib import Path
import json,hashlib,subprocess
from PIL import Image
import numpy as np
from skimage.metrics import structural_similarity
R=Path('/home/gerardo/Desktop/btm/jh');OUT=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');D=R/'docs/demo_20261012';m=json.loads((OUT/'manifiesto-recursos.json').read_text());results=[]
for i,a in enumerate(m['assets']):
 s=R/'game'/a['original'];d=OUT/'proyecto/game'/a['archivo'];assert hashlib.sha256(s.read_bytes()).hexdigest()==a['sha256_fuente'];assert hashlib.sha256(d.read_bytes()).hexdigest()==a['sha256_demo']
 row={'archivo':a['archivo'],'bytes':d.stat().st_size}
 if a['archivo'].startswith('images/') and d.suffix=='.webp':
  with Image.open(s) as si,Image.open(d) as di:
   if a['modo'].startswith('WebP sin pérdida') and si.size==di.size:
    assert np.array_equal(np.asarray(si.convert('RGBA')),np.asarray(di.convert('RGBA'))),a['archivo'];row['pixeles_originales']=True
   else:
    # Comparación al tamaño de presentación: fondos1280x720, combate altura540.
    size=(1280,720) if a['original'].startswith(('images/bg/','images/escenas/')) else (int(si.width*540/si.height),540)
    aa=np.asarray(si.convert('RGBA').resize(size,Image.Resampling.LANCZOS));bb=np.asarray(di.convert('RGBA').resize(size,Image.Resampling.LANCZOS))
    score=float(structural_similarity(aa,bb,channel_axis=2,data_range=255));row['ssim_presentacion']=score
    if score<.98:row['revisar_calidad']=True
    row['original']=si.size;row['demo']=di.size
 elif a['archivo'].startswith('audio/'):
  assert s.read_bytes()==d.read_bytes();row['audio_original']=True
  probe=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,channels,sample_rate','-of','json',str(d)],capture_output=True,text=True,check=True);row['formato']=json.loads(probe.stdout)
 results.append(row)
 if i%70==0:print('Verificados',i,'/',len(m['assets']),flush=True)
summary={'estado':'REVISAR' if any(r.get('revisar_calidad') for r in results) else 'PASS','recursos':len(results),'originales_jh_intactos':True,'bytes_demo':sum(r['bytes'] for r in results),'ssim_minimo':min((r['ssim_presentacion'] for r in results if 'ssim_presentacion' in r),default=1),'imagenes_pixeles_originales':sum(r.get('pixeles_originales',False) for r in results),'audio_original':sum(r.get('audio_original',False) for r in results),'detalle':results}
(D/'RECURSOS_VERIFICADOS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in summary.items() if k!='detalle'},ensure_ascii=False))
