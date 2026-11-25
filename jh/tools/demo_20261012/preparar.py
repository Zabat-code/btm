"""Edición independiente: recursos necesarios, optimización y fuentes verificables."""
from pathlib import Path
import json,re,hashlib,shutil,ast,time
from PIL import Image
R=Path('/home/gerardo/Desktop/btm/jh');S=R/'game';OUT=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');P=OUT/'proyecto';G=P/'game';G.mkdir(parents=True,exist_ok=True)
D=R/'docs/demo_20261012';D.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source={p.name:p.read_text(encoding='utf-8-sig') for p in S.glob('*.rpy') if not re.match(r'^(?:9[5-9]_).*',p.name)}
# Mantener las extensiones jugables recientes y sus dependencias; herramientas no.
source['01_composicion_expresiones.rpy']='''init -5 python:
    COMPOSICION_GESTOS = {pid:{} for pid in ("mira","dorian","bram","sable","theron","wren","elyra")}
    def expresion_compuesta(pid, gesto="neutral"):
        gesto={"enojada":"enojado","sorprendida":"sorprendido"}.get(gesto,gesto)
        ruta="images/sprites/expresiones_corregidas/%s/%s.webp"%(pid,gesto)
        if not renpy.loadable(ruta):raise Exception("Falta expresión: "+ruta)
        return ruta
'''
for name,t in list(source.items()):
 t=re.sub(r'(?m)^([ ]*)if renpy.os.environ.get\("BTM_QA"\).*?:\n(?:\1    .*\n)+','',t)
 source[name]=t
# No instalar la producción general ni nuevas canciones posteriores a hospital.
t=source['76_audio_regiones_v3.rpy'];a=t.index('    AUDIO_V3_TEMAS = (');z=t.index('    for _audio_v3_key',a);t=t[:a]+"    AUDIO_V3_TEMAS = ('cavern_depths','battle_dragon')\n"+t[z:];a=t.index('    AUDIO_V3_REGIONES = {');z=t.index('    AUDIO_V3_CUEVAS',a);t=t[:a]+'    AUDIO_V3_REGIONES = {}\n'+t[z:];t=t.replace('return "battle_miasma"','return "battle_boss"');source['76_audio_regiones_v3.rpy']=t
source['screens.rpy']=re.sub(r'    if renpy.os.environ.get\("BTM_QA"\).*?:\n        timer .*\n','',source['screens.rpy'])
source['00_demo_edicion.rpy']='''# Corte permanente de esta edición; espacio de guardado propio.
init -999 python:
    config.developer=False
    config.save_directory="Braviestale-demo-015"
    config.image_cache_size_mb=96 if renpy.mobile or renpy.emscripten else 160
    config.predict_statements=12
init 999 python:
    config.developer=False
    def demo_limitar():
        store.demo_limite_ciudadela=True
    config.after_default_callbacks.append(demo_limitar)
    config.after_load_callbacks.append(demo_limitar)
    # La continuación se conserva como dependencia de sistemas, fuera del recorrido.
    def campana_activa():return False
label demo_cierre_guardado:
    scene bg_barrio_refugiados
    centered "BRAVIESTALE\\n\\nFIN DE LA DEMOSTRACIÓN"
    $ renpy.full_restart()
'''
source['46_asalto_ciudadela.rpy']=source['46_asalto_ciudadela.rpy'].replace('default demo_limite_ciudadela = False','default demo_limite_ciudadela = True')
source['47_asalto_escenas.rpy']=source['47_asalto_escenas.rpy'].replace('    centered "BRAVIESTALE\\n\\nFIN DE LA DEMOSTRACIÓN"\n    $ renpy.full_restart()','    jump demo_cierre_guardado')
# Un guardado del hospital vuelve al cierre, nunca a la campaña posterior.
source['00_demo_edicion.rpy']+='''init 999 python:
    def demo_carga_cierre():
        if getattr(store,"asalto",{}).get("fase")=="terminado":renpy.jump("demo_cierre_guardado")
    config.after_load_callbacks.append(demo_carga_cierre)
'''
source['options.rpy']=source['options.rpy'].replace('"0.1.3"','"0.1.5"').replace('Braviestale-demo-20261007-v013','Braviestale-demo-20261012-v015')
# Enemigos anteriores + norte/galerías. Las estadísticas se conservan para hooks;
# el arte de fauna de otros continentes no pertenece a este recorrido.
data={str(p.relative_to(S)):json.loads(p.read_text()) for p in (S/'data').glob('*.json')}
pre_text='\n'.join(t for n,t in source.items() if (int(n[:2]) if n[:2].isdigit() else 0)<=60 or n=='77_gremio_ladrones.rpy')
allowed_ids={eid for eid,d in data['data/enemigos.json']['enemigos'].items() if d.get('zona') in ('aldenbrock','ciudadela','gremio','coliseo','montanas_ciudadela')}
allowed_ids.update(re.findall(r'crear_enemigo_db\([\"\']([^\"\']+)',pre_text))
allowed_ids.update(('cabra_pizarra','lince_cristal','buitre_risco','armadillo_ferrico','murcielago_eco','arana_aguja','escarabajo_cuarzo','dragon_falla'))
post=data['data/enemigos_postdemo.json'];post['arte']={eid:info for eid,info in post['arte'].items() if eid in allowed_ids}
# Mantener base de recursos de la demo previa como referencia de cobertura.
prior=json.loads(Path('/home/gerardo/Desktop/Braviestale-demo-20261010/manifiesto-recursos.json').read_text())
paths={x['original'] for x in prior['assets'] if (S/x['original']).is_file()}
text='\n'.join(source.values())
pattern=r'(?:images|audio|gui|data)/[^\s\"\'\)\,]+\.(?:png|webp|jpg|jpeg|svg|ogg|opus|mp3|wav|json|ttf|otf)'
paths.update(re.findall(pattern,text))
# Recursos declarados mediante metadatos dinámicos.
for name in ('data/historias_postdemo.json','data/bocetos_iniciales.json'):
 paths.update(x.removeprefix('game/') for x in re.findall(r'(?:game/)?'+pattern,json.dumps(data[name])))
paths.update(x.removeprefix('game/') for x in re.findall(r'(?:game/)?'+pattern,json.dumps(post['arte'])))
for folder in ('gui','images/sprites/expresiones_corregidas','images/sprites/combate/armas','images/sprites/expresiones_kael','images/rituales_20261011','images/estados_iconos_20261012','images/combos_20261012'):
 paths.update(str(p.relative_to(S)) for p in (S/folder).rglob('*') if p.is_file() and p.suffix in ('.png','.webp','.jpg','.json','.ttf','.otf','.LICENSE'))
# Los atlas de rituales ya no están junto a recortes.json: se localizan por clave.
ritual_crops=json.loads((S/'images/rituales_20261011/recortes.json').read_text())
for nombre in ritual_crops:
 for carpeta in ('enemigos','bg','efectos','ui/rituales','sprites/combate/rituales'):
  rel='images/'+carpeta+'/'+nombre
  if (S/rel).is_file(): paths.add(rel)
paths.update('audio/ampliacion_20261011/music/v3/'+key+'-v3.ogg' for key in ('cavern_depths','battle_dragon'))
paths.update(data)
paths={x for x in paths if (S/x).is_file()}
paths={x for x in paths if not x.startswith(('images/dev_placeholders/','images/design_refs/','images/bg/ciudades_20261011/','images/bg/avion_20261011'))}
converted={x:x[:-4]+'.webp' for x in paths if x.startswith('images/') and x.endswith('.png')}
def replace(t):
 # También cambia nombres de atlas/plantillas, conservando GUI PNG del motor.
 t=t.replace('.png','.webp')
 t=re.sub(r'gui/([^\"\'\s]+)\.webp',r'gui/\1.png',t)
 return t
for n,t in source.items():(G/n).write_text(replace(t))
# El catálogo de recortes tiene coordenadas absolutas: no redimensionar atlas.
for rel,obj in data.items():
 p=G/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(replace(json.dumps(obj,ensure_ascii=False,indent=2)))
for p in (S/'python-packages').glob('*.py'):
 q=G/p.relative_to(S);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for p in (S/'tl/spanish').rglob('*.rpy'):
 q=G/p.relative_to(S);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
manifest=[]
for i,rel in enumerate(sorted(paths)):
 src=S/rel;dst=G/converted.get(rel,rel);dst.parent.mkdir(parents=True,exist_ok=True)
 mode='original';size=None;original_size=None
 if rel in data:pass
 elif rel in converted:
  with Image.open(src) as im:
   original_size=im.size;atlas=rel.startswith(('images/rituales_20261011/','images/combos_20261012/'))
   opaque='A' not in im.getbands() or im.getchannel('A').getextrema()==(255,255)
   if opaque and rel.startswith('images/bg/'):
    im=im.convert('RGB');im.thumbnail((1440,810),Image.Resampling.LANCZOS);im.save(dst,'WEBP',quality=96,method=6);mode='WebP Q96, BG máximo1440x810'
   elif opaque and rel.startswith('images/escenas/'):
    im.convert('RGB').save(dst,'WEBP',quality=98,method=6);mode='WebP Q98, ilustración original'
   else:
    if not atlas and rel.startswith(('images/sprites/combate/','images/enemigos/')):im.thumbnail((1024,1024),Image.Resampling.LANCZOS)
    elif not atlas and rel.startswith('images/ui/'):im.thumbnail((128,128),Image.Resampling.LANCZOS)
    im.save(dst,'WEBP',lossless=True,exact=True,method=6);mode='WebP sin pérdida'+(' al tamaño de combate' if im.size!=original_size else ', resolución original')
   size=im.size
 elif rel.startswith('images/rituales_20261011/') and rel.endswith('.json'):dst.write_text(replace(src.read_text()))
 else:shutil.copy2(src,dst)
 manifest.append({'original':rel,'archivo':str(dst.relative_to(G)),'bytes_original':src.stat().st_size,'bytes_demo':dst.stat().st_size,'sha256_fuente':sha(src),'sha256_demo':sha(dst),'modo':mode,'tamano_original':original_size,'tamano_demo':size})
 if i%30==0:print('Recursos',i,'/',len(paths),flush=True)
# Configuración/firma Android: no se imprimen contenidos de llaves.
old=Path('/home/gerardo/Desktop/Braviestale-demo-20261010/proyecto')
for n in ('android.keystore','bundle.keystore'):shutil.copy2(old/n,P/n)
a=json.loads((old/'android.json').read_text());a['version']='0.1.5';a['numeric_version']=15;(P/'android.json').write_text(json.dumps(a,indent=2))
summary={'source':str(R),'snapshot_sha256':{n:sha(S/n) for n in source if (S/n).exists()},'scripts':sorted(source),'enemigos_arte':sorted(post['arte']),'assets':manifest,'total_bytes':sum(x['bytes_demo'] for x in manifest),'source_bytes':sum(x['bytes_original'] for x in manifest),'nota':'Código de dependencias conservado; corte de demo permanente. Sin herramientas, masters, revisiones ni arte de fauna posterior.'}
(OUT/'manifiesto-recursos.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));(D/'PREPARACION.json').write_text(json.dumps({k:v for k,v in summary.items() if k!='assets'},ensure_ascii=False,indent=2));print('Preparado:',len(manifest),'recursos',summary['total_bytes']/1e6,'MB',flush=True)
