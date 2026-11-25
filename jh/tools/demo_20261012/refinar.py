from pathlib import Path
import json,re,hashlib
from PIL import Image
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');G=O/'proyecto/game';m=json.loads((O/'manifiesto-recursos.json').read_text());removed=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# Solo los dos temas V3 que pertenecen al recorrido.
p=G/'76_audio_regiones_v3.rpy';t=p.read_text();t=re.sub(r'^define audio\.(?!cavern_depths\b|battle_dragon\b).*\n','',t,flags=re.M);p.write_text(t)
for row in list(m['assets']):
 if row['original'].startswith('audio/ampliacion_20261011/music/v3/') and not any('/'+x+'-v3.ogg' in row['original'] for x in ('cavern_depths','battle_dragon')):
  src=R/'game'/row['original'];dst=G/row['archivo'];assert sha(src)==row['sha256_fuente'] and sha(dst)==row['sha256_demo'];dst.unlink();removed.append(row);m['assets'].remove(row)
# Fondos teatrales/casino declarados en código: conservar su referencia exacta.
for rel in ('images/bg/ciudades_20261011/nuevo_bal_1-dia-v1.png','images/bg/ciudades_20261011/nuevo_cont_principal_4-dia-v1.png'):
 src=R/'game'/rel;dst=G/(rel[:-4]+'.webp');dst.parent.mkdir(parents=True,exist_ok=True)
 with Image.open(src) as im:sz=im.size;im=im.convert('RGB');im.thumbnail((1440,810),Image.Resampling.LANCZOS);im.save(dst,'WEBP',quality=96,method=6);ds=im.size
 m['assets'].append({'original':rel,'archivo':str(dst.relative_to(G)),'bytes_original':src.stat().st_size,'bytes_demo':dst.stat().st_size,'sha256_fuente':sha(src),'sha256_demo':sha(dst),'modo':'WebP Q96, dependencia declarada','tamano_original':sz,'tamano_demo':ds})
# Regreso aldeano fuera del corte: mantener los sprites originales, sin marcadores.
p=G/'68_aldea_habitantes.rpy';t=p.read_text();t=re.sub(r'renpy.image\(_pid\+"1",ConditionSwitch\(.*?predict_all=False\)\)', 'renpy.image(_pid+"1",_original)',t,flags=re.S);p.write_text(t)
p=G/'00_demo_edicion.rpy';p.write_text(p.read_text().replace('init -1000 python:','init -999 python:').replace('init 1000 python:','init 999 python:'))
for row in m['assets']:
 rel=row['original'];dst=G/row['archivo'];src=R/'game'/rel
 if rel.startswith('images/bestiario/') and dst.suffix=='.webp':
  with Image.open(src) as im:
   sz=im.size;im.thumbnail((760,1024),Image.Resampling.LANCZOS);im.save(dst,'WEBP',quality=96,method=6,exact=True);ds=im.size
  row.update(bytes_demo=dst.stat().st_size,sha256_demo=sha(dst),modo='WebP Q96, boceto máximo760x1024',tamano_original=sz,tamano_demo=ds)
 elif (rel.startswith('images/rituales_20261011/') or rel.startswith('images/bg/')) and ('primordial-' in rel or '/sombra-bosque-' in rel or '/sombra-cuevas-' in rel or '/sombra-continente-' in rel):
  with Image.open(src) as im:
   sz=im.size;im.convert('RGB').save(dst,'WEBP',quality=96,method=6)
  row.update(bytes_demo=dst.stat().st_size,sha256_demo=sha(dst),modo='WebP Q96, fondo ritual resolución original',tamano_original=sz,tamano_demo=sz)
m['total_bytes']=sum(a['bytes_demo'] for a in m['assets']);m['source_bytes']=sum(a['bytes_original'] for a in m['assets']);m['ajuste_omision_v3']=[x['original'] for x in removed];(O/'manifiesto-recursos.json').write_text(json.dumps(m,ensure_ascii=False,indent=2));(R/'docs/demo_20261012/REFINADO.json').write_text(json.dumps({'recursos':len(m['assets']),'bytes_demo':m['total_bytes'],'excluidos_v3_posteriores':m['ajuste_omision_v3']},ensure_ascii=False,indent=2));print('Refinado',m['total_bytes']/1e6,'MB',flush=True)
