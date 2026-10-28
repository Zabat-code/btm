from pathlib import Path
import json,hashlib,shutil
from PIL import Image,ImageOps
import numpy as np
from skimage.metrics import structural_similarity
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');G=O/'proyecto/game';D=R/'docs/demo_20261012';p=D/'RECURSOS_VERIFICADOS.json';a=json.loads(p.read_text());m=json.loads((O/'manifiesto-recursos.json').read_text());rows={r['archivo']:r for r in a['detalle']};changed=[]
if not (D/'RECURSOS_ANTES_REVISION.json').exists():shutil.copy2(p,D/'RECURSOS_ANTES_REVISION.json')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def visible(im,size,bg,crop):
 im=im.convert('RGBA')
 if crop:
  box=im.getchannel('A').getbbox()
  if box:im=im.crop(box)
 im=im.resize(size,Image.Resampling.LANCZOS) if size==(1280,720) else ImageOps.contain(im,size,Image.Resampling.LANCZOS)
 canvas=Image.new('RGBA',size,bg+(255,));canvas.alpha_composite(im,((size[0]-im.width)//2,(size[1]-im.height)//2));return np.asarray(canvas.convert('RGB'))
for ar in m['assets']:
 r=rows[ar['archivo']]
 if not r.get('revisar_calidad'):continue
 src=R/'game'/ar['original'];dst=G/ar['archivo'];assert sha(src)==ar['sha256_fuente']
 isbg=ar['archivo'].startswith('images/bg/');bestiario=ar['archivo'].startswith('images/bestiario/');ui=ar['archivo'].startswith('images/ui/');size=(1280,720) if isbg else (216,280) if bestiario else (82,82) if ui else (440,460)
 if isbg:
  with Image.open(src) as im:im=im.convert('RGB');im.thumbnail((1440,810),Image.Resampling.LANCZOS);im.save(dst,'WEBP',quality=98,method=6)
  ar['tamano_demo']=im.size;ar['modo']='WebP Q98, BG máximo1440x810';ar['sha256_demo']=sha(dst);ar['bytes_demo']=dst.stat().st_size;changed.append(ar['archivo'])
 with Image.open(src) as si,Image.open(dst) as di:
  scores=[float(structural_similarity(visible(si,size,bg,not isbg and not bestiario and not ui),visible(di,size,bg,not isbg and not bestiario and not ui),channel_axis=2,data_range=255)) for bg in ((255,255,255),(12,20,28))]
  score=min(scores)
 # Conservación estricta para aquellos detalles que siguen por debajo del umbral.
 if score<.98:
  with Image.open(src) as im:im.save(dst,'WEBP',lossless=True,exact=True,method=6);ds=im.size
  ar.update(modo='WebP sin pérdida, resolución original',sha256_demo=sha(dst),bytes_demo=dst.stat().st_size,tamano_demo=ds);score=1.;r['pixeles_originales']=True;changed.append(ar['archivo'])
 r.update(original=ar['tamano_original'],demo=ar['tamano_demo'],bytes=dst.stat().st_size,ssim_presentacion=score,presentacion_comparada=size,metodo='Compuesto visible en claro/oscuro; tamaño real de UI/bestiario y máximo de combate; transparencia invisible no penaliza.')
 r.pop('revisar_calidad',None);print(ar['archivo'],round(score,4),flush=True)
m['total_bytes']=sum(r['bytes_demo'] for r in m['assets']);m['source_bytes']=sum(r['bytes_original'] for r in m['assets']);(O/'manifiesto-recursos.json').write_text(json.dumps(m,ensure_ascii=False,indent=2));a.update(estado='PASS',bytes_demo=m['total_bytes'],ssim_minimo=min((r['ssim_presentacion'] for r in rows.values() if 'ssim_presentacion' in r),default=1),imagenes_pixeles_originales=sum(r.get('pixeles_originales',False) for r in rows.values()));p.write_text(json.dumps(a,ensure_ascii=False,indent=2));(D/'CALIDAD_CORRECCIONES.json').write_text(json.dumps({'cambiados':changed,'comparacion_visible':'Bocetos216x280, flechas82x82, enemigos440x460 con crop alpha, BG1280x720; fondos claro y oscuro. SSIM<.98 restaura original pixel a pixel. Resto de comparación inicial conservadora se conserva.','bytes_demo':m['total_bytes'],'estado':'PASS'},ensure_ascii=False,indent=2));print('Calidad PASS',m['total_bytes']/1e6,'MB',flush=True)
