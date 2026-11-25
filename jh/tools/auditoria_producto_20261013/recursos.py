from pathlib import Path
from PIL import Image
import json
R=Path(__file__).resolve().parents[2]; D=R/'docs/auditoria_producto_20261013'; G=R/'game'
images=[]; errors=[]
for p in sorted((G/'images').rglob('*')):
 if p.suffix.lower() not in ('.png','.webp','.jpg','.jpeg'):continue
 try:
  with Image.open(p) as im:
   im.verify()
  with Image.open(p) as im:
   images.append({'file':str(p.relative_to(G)),'size':list(im.size),'mode':im.mode})
 except Exception as e:errors.append({'file':str(p),'error':str(e)})
crops=[]
RITUAL_CARPETAS=('enemigos','bg','efectos','ui/rituales','sprites/combate/rituales')
def ritual_img(filename):
 for carpeta in RITUAL_CARPETAS:
  candidate=G/'images'/carpeta/filename
  if candidate.is_file():return candidate
 return G/'images/rituales_20261011'/filename
for sub in ['images/rituales_20261011','images/sprites/combate/armas/poses-v2']:
 data=json.loads((G/sub/'recortes.json').read_text())
 for key,row in data.items():
  filename=row['archivo'] if isinstance(row,dict) else key
  rects=row['recortes'] if isinstance(row,dict) else row
  atlas=ritual_img(filename) if sub=='images/rituales_20261011' else G/sub/filename
  with Image.open(atlas) as im:w,h=im.size
  for i,(x,y,cw,ch) in enumerate(rects):
   valid=min(x,y)>=0 and min(cw,ch)>0 and x+cw<=w and y+ch<=h
   crops.append({'file':str(atlas.relative_to(G)),'pose':i,'rect':[x,y,cw,ch],'within_image':valid})
(D/'recursos_integridad.json').write_text(json.dumps({'images':images,'decode_errors':errors,'crops':crops,'note':'Dimensiones y decodificación no certifican anatomía, estilo ni ausencia de partes de otra pose.'},indent=2))
print({'images':len(images),'errors':len(errors),'crops':len(crops),'out_of_bounds':sum(not x['within_image'] for x in crops)},flush=True)
