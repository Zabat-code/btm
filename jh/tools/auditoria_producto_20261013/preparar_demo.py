from pathlib import Path
import shutil,json,re,hashlib
from PIL import Image
R=Path(__file__).resolve().parents[2];S=R/'game';B=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012');O=B/'demo-auditoria-v017';P=O/'proyecto';G=P/'game';D=R/'docs/auditoria_producto_20261013';base=B/'demo-v017'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def convert(t):return re.sub(r'gui/([^\"\'\s]+)\.webp',r'gui/\1.png',t.replace('.png','.webp'))
assert not P.exists(), 'La instantánea ya existe; no sobrescribirla.'
shutil.copytree(base/'proyecto',P,symlinks=True,ignore=shutil.ignore_patterns('cache','saves','*.rpyc','*.rpyb','*.pyc','__pycache__','log.txt','traceback.txt','errors.txt'))
manifest=json.loads((base/'manifiesto-recursos.json').read_text());resources={x['original']:x for x in manifest['assets']};sources={}
for p in sorted(S.glob('*.rpy')):
 if re.match(r'9[5-9]_',p.name) or p.name in ('01_composicion_expresiones.rpy','options.rpy'):continue
 t=p.read_text(encoding='utf-8-sig')
 if p.name=='76_audio_regiones_v3.rpy':continue # catálogo recortado de la demo, ya verificado
 if p.name=='68_aldea_habitantes.rpy':continue # sprites originales de regreso, fuera del recorrido
 if p.name in ('00_core.rpy','90_errores.rpy'):t=re.sub('    if renpy\\.os\\.environ\\.get\\("BTM_QA"\\) == "[^\\"]+":\\n(?:        [^\\n]*\\n)+','',t)
 if p.name=='46_asalto_ciudadela.rpy':t=t.replace('default demo_limite_ciudadela = False','default demo_limite_ciudadela = True')
 if p.name=='47_asalto_escenas.rpy':t=re.sub(r'    centered "BRAVIESTALE.*?    \$ renpy.full_restart\(\)', '    jump demo_cierre_guardado', t, count=1, flags=re.S)
 if p.name=='screens.rpy':
  marker='    if config.developer and renpy.has_screen("dev_herramientas"):'
  if marker in t:
   a=t.index(marker,t.index('screen main_menu():'));b=t.index('    on "show"',a);t=t[:a]+t[b:]
 (G/p.name).write_text(convert(t));sources[p.name]={'fuente':sha(p),'demo':sha(G/p.name)}
for p in (S/'python-packages').glob('*.py'):shutil.copy2(p,G/'python-packages'/p.name)
for p in (S/'data').glob('*.json'):
 data=json.loads(p.read_text())
 if p.name=='enemigos_postdemo.json':
  old=json.loads((G/'data'/p.name).read_text());allowed=set(old['arte']);data['arte']={k:v for k,v in data['arte'].items() if k in allowed}
 (G/'data'/p.name).write_text(convert(json.dumps(data,ensure_ascii=False,indent=2)))
paths=set(resources)
text='\n'.join(p.read_text() for p in G.glob('*.rpy'))
paths.update(re.findall(r'(?:images|audio)/[^\s\"\'\),]+\.(?:png|webp|ogg|opus|json)',text))
# Al convertir rutas, preferir fuente PNG que corresponde a la WebP de distribución.
paths={rel[:-5]+'.png' if rel.endswith('.webp') and (S/(rel[:-5]+'.png')).exists() else rel for rel in paths}
paths.update(str(p.relative_to(S)) for p in (S/'images/rituales_20261011').glob('*.json'))
paths.add('images/sprites/combate/armas/poses-v2/recortes.json')
for eid in json.loads((S/'data/bocetos_iniciales.json').read_text())['bocetos']:
 import unicodedata
 eid=''.join(c for c in unicodedata.normalize('NFD',eid) if not unicodedata.combining(c));rel='images/bestiario/bocetos120/'+eid+'-boceto-v1.png'
 if (S/rel).is_file():paths.add(rel)
for rel in sorted(paths):
 src=S/rel
 if not src.is_file():continue
 dst=G/(rel[:-4]+'.webp' if rel.startswith('images/') and rel.endswith('.png') else rel);dst.parent.mkdir(parents=True,exist_ok=True)
 previous=resources.get(rel);hs=sha(src)
 if previous and hs==previous['sha256_fuente'] and dst.is_file() and sha(dst)==previous['sha256_demo']:continue
 mode='original';size=None
 if rel.startswith('data/'):
  pass # contenido filtrado ya escrito
 elif rel.endswith('.json'):dst.write_text(convert(src.read_text()));mode='metadatos, rutas de distribución'
 elif rel.endswith('.png') and rel.startswith('images/'):
  with Image.open(src) as im:
   size=im.size
   # Atlas: resolución exacta siempre. Las coordenadas dependen de ella.
   im.save(dst,'WEBP',lossless=True,exact=True,method=6)
  mode='WebP sin pérdida, resolución original'
 else:shutil.copy2(src,dst)
 resources[rel]={'original':rel,'archivo':str(dst.relative_to(G)),'bytes_original':src.stat().st_size,'bytes_demo':dst.stat().st_size,'sha256_fuente':hs,'sha256_demo':sha(dst),'modo':mode,'tamano_original':size,'tamano_demo':size}
for rel,row in resources.items():
 dst=G/row['archivo']
 row.update(sha256_demo=sha(dst),bytes_demo=dst.stat().st_size)
p=G/'options.rpy';t=p.read_text();t=re.sub(r'config.version\s*=\s*"[^"]+"','config.version = "0.1.7"',t);t=t.replace('v016','v017').replace('v015','v017');p.write_text(t)
a=json.loads((P/'android.json').read_text());a.update(version='0.1.7',numeric_version=17);(P/'android.json').write_text(json.dumps(a,indent=2))
manifest.update(assets=list(resources.values()),snapshot_sha256={p.name:sha(p) for p in S.glob('*.rpy')},total_bytes=sum(x['bytes_demo'] for x in resources.values()))
(O/'manifiesto-recursos.json').write_text(json.dumps(manifest,indent=2));(D/'SINCRONIZACION.json').write_text(json.dumps(sources,indent=2));(D/'DEMO_CANDIDATA.json').write_text(json.dumps({'version':'0.1.7','proyecto':str(P),'assets':len(resources),'scripts':len(sources),'publicada':False},indent=2));print('Candidata independiente:',len(sources),'scripts',len(resources),'recursos',flush=True)
