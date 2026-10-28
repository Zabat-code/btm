# Ajusta geometría runtime; no reescribe ni retoca las imágenes fuente.
from pathlib import Path
from PIL import Image
import numpy as np,cv2,json,shutil
from scipy.ndimage import label,find_objects,binary_dilation
R=Path(__file__).resolve().parents[2];P=R/'game/images/sprites/combate/armas/poses-v2';f=P/'recortes.json';D=R/'docs/auditoria_producto_20261013'
backup=D/'antes/recortes_armas.json'
if not backup.exists():shutil.copy2(f,backup)
d=json.loads(f.read_text());report=[]
for family in ('corte','punzante','mazas','proyectil'):
 row=d[family];a=np.array(Image.open(P/row['archivo']).getchannel('A'));lab,n=label(a>20);counts=np.bincount(lab.ravel());slices=find_objects(lab)
 ids=[i for i in range(1,len(counts)) if counts[i]>40000]
 assert len(ids)==len(row['recortes']), (family,len(ids))
 two_rows = len(ids)==6
 ids.sort(key=lambda i: (slices[i-1][0].start//640 if two_rows else 0,slices[i-1][1].start))
 crops=[];masks=[]
 for i in ids:
  mask=binary_dilation(lab==i,iterations=3).astype('uint8');yy,xx=np.where(mask);x,y=int(xx.min()),int(yy.min());w,h=int(xx.max()-x+1),int(yy.max()-y+1)
  contours,_=cv2.findContours(mask[y:y+h,x:x+w],cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  c=max(contours,key=cv2.contourArea);poly=cv2.approxPolyDP(c,.6,True).reshape(-1,2).tolist()
  crops.append([x,y,w,h]);masks.append(poly)
 report.append({'family':family,'before':row['recortes'],'after':crops})
 row['recortes']=crops;row['mascaras']=masks
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');(D/'recortes_cambios.json').write_text(json.dumps(report,indent=2))
print('Geometría actualizada:',[r['family'] for r in report])
