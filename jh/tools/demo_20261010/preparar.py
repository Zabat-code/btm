"""Copia independiente de demo; nunca modifica recursos del proyecto maestro."""
import ast, concurrent.futures, hashlib, json, re, shutil, textwrap
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = Path('/home/gerardo/Desktop/Braviestale-demo-20261010')
DEST = OUT / 'proyecto'
GAME = DEST / 'game'
GAME.mkdir(parents=True, exist_ok=True)
exclude = {'41_regreso_aldenbrock.rpy', '48_arte_barco.rpy', '60_secta_morwena.rpy', '63_destigio_ciudadela.rpy'}
source = {}
for p in (ROOT/'game').glob('*.rpy'):
    n = int(p.name[:2]) if p.name[:2].isdigit() else 0
    if (n <= 39 or 43 <= n <= 59 or p.name == '60_bosque_costa_mina.rpy' or 89 <= n <= 91) and p.name not in exclude:
        source[p.name] = p.read_text(encoding='utf-8-sig')

# El corte es parte de esta edición: no se puede activar la campaña posterior.
source['46_asalto_ciudadela.rpy'] = source['46_asalto_ciudadela.rpy'].replace('default demo_limite_ciudadela = False', 'default demo_limite_ciudadela = True')
source['00_core.rpy'] = re.sub(r'    if renpy.os.environ.get\("BTM_QA"\).*?\n        jump \w+\n', '', source['00_core.rpy'])
source['90_errores.rpy'] = re.sub(r'    if renpy.os.environ.get\("BTM_QA"\) == "revision":\n        call qa_revision_comprobar_huida\n        return\n', '', source['90_errores.rpy'])
for name in ('00_core.rpy','04_nodos_base.rpy','31_ciudadela_dialogos.rpy'):
    source[name] = re.sub(r'    if campana_activa\(\).*?:\n        jump campana_loop\n', '', source[name])
source['59_ciudadela_autor.rpy'] = re.sub(r'    _ciudadela_autor_ir_anterior = campana_ir\n    def campana_ir\(nodo\):\n        return .*?\n', '', source['59_ciudadela_autor.rpy'])
source['47_asalto_escenas.rpy'] = re.sub(r'    if not demo_limite_ciudadela:\n        \$ campana_preparar_recuperacion\(\)\n        jump campana_loop\n', '', source['47_asalto_escenas.rpy'])
source['47_asalto_escenas.rpy'] = re.sub(r'    if renpy.os.environ.get\("BTM_QA"\) == "asalto":\n        jump qa_asalto_final\n', '', source['47_asalto_escenas.rpy'])
source['47_asalto_escenas.rpy'] = source['47_asalto_escenas.rpy'].replace('    $ renpy.save("demo-end")\n    "Partida guardada."', '    "Partida guardada."\n    $ renpy.save("demo-end")')
source['47_asalto_escenas.rpy'] = source['47_asalto_escenas.rpy'].replace('    centered "BRAVIESTALE\\n\\nFIN DE LA DEMOSTRACIÓN"\n    $ renpy.full_restart()', '    jump demo_cierre_guardado')
source['31_ciudadela_dialogos.rpy'] = re.sub(r'label fin_capitulo_ciudadela:.*?(?=\nlabel )', 'label fin_capitulo_ciudadela:\n    jump asalto_inicio_ciudadela\n', source['31_ciudadela_dialogos.rpy'], flags=re.S)
source['91_integracion_arcos.rpy'] = 'label integrar_arcos_ciudadela:\n    return\n'
source['screens.rpy'] = re.sub(r'    "images/bg/bg_(?:puerto_ballenar|quazelia|continente_olvidado)\.png", 7\.0,\n', '', source['screens.rpy'])
source['37_coliseo_fugitivo.rpy'] = re.sub(r'\nlabel reencuentro_fugitivo_extenia:.*', '', source['37_coliseo_fugitivo.rpy'],flags=re.S)
source['57_eventos_secundarios_v2.rpy'] = re.sub(r'label perrin_lia_encuentro:.*?(?=\nlabel )', '''label perrin_lia_encuentro:
    if perrin_lia_encuentros == 0:
        $ perrin_lia_encuentros += 1
        scene bg_taberna
        perrin "Conseguí fondos. Vamos a viajar y completar el bestiario."
        lia "Él dice investigación. Yo digo vacaciones."
    return
''', source['57_eventos_secundarios_v2.rpy'], flags=re.S)

# Solo arcos personales llamados desde el recorrido incluido.
arcs = {n:t for n,t in source.items() if n[:2] in ('50','51','52','53','54','55','56')}
arc_blocks = {}
for n,t in arcs.items():
    for b in re.split(r'(?=^label )', t, flags=re.M):
        m = re.match(r'label (\w+)', b)
        if m: arc_blocks[m[1]] = (n,b)
text = '\n'.join(t for n,t in source.items() if n not in arcs)
needed = set()
while True:
    found = {label for label in arc_blocks if re.search(r'\b'+label+r'\b',text)} - needed
    if not found: break
    needed.update(found)
    text += '\n'+'\n'.join(arc_blocks[x][1] for x in found)
for n in arcs:
    source[n] = '\n'.join(b for label,(name,b) in arc_blocks.items() if name==n and label in needed)

# Catálogo de las regiones de esta demo y criaturas citadas por sus encuentros.
catalog = json.loads((ROOT/'game/data/enemigos.json').read_text())
catalog['enemigos'] = {k:v for k,v in catalog['enemigos'].items() if v['zona'] in ('aldenbrock','ciudadela','gremio','coliseo')}
t=source['18_enemigos_economia.rpy']
m=re.search(r'^    FORMACIONES_ZONA = \{.*?^    \}',t,re.M|re.S)
forms=ast.literal_eval(m[0].split('=',1)[1].strip())
source['18_enemigos_economia.rpy']=t[:m.start()]+'    FORMACIONES_ZONA = '+repr({k:v for k,v in forms.items() if k in ('aldenbrock','ciudadela','gremio','coliseo')})+t[m.end():]
data = {}
for n in ('enemigos.json','bocetos_iniciales.json','progresion_ff4_jh.json'):
    data['data/'+n] = catalog if n=='enemigos.json' else json.loads((ROOT/'game/data'/n).read_text())
data['images/sprites/composicion_expresiones.json'] = json.loads((ROOT/'game/images/sprites/composicion_expresiones.json').read_text())
# Todas las expresiones finales existen: el fallback de capas antiguas no es necesario.
data['images/sprites/composicion_expresiones.json'] = {pid:{} for pid in data['images/sprites/composicion_expresiones.json']}
source['01_composicion_expresiones.rpy']='''init -5 python:
    import json as _json_gestos
    with renpy.file("images/sprites/composicion_expresiones.json") as f:
        COMPOSICION_GESTOS = _json_gestos.load(f)
    def expresion_compuesta(pid, gesto="neutral"):
        gesto = {"enojada":"enojado", "sorprendida":"sorprendido"}.get(gesto, gesto)
        ruta = "images/sprites/expresiones_corregidas/%s/%s.webp" % (pid, gesto)
        if not renpy.loadable(ruta):
            raise Exception("Falta expresión de la demo: " + ruta)
        return ruta
'''

# Evitar declarar fondos de regiones posteriores desde el selector nocturno.
future = {'bg_puerto_ballenar','bg_taberna_ballenar','bg_mercado_ballenar','bg_playa_ballenar','bg_cuartel_ballenar','bg_templo_ballenar','bg_caleta_rovena','bg_bahia_wyndmere','bg_lumenia','bg_slevferia','bg_extenia','bg_quazelia','bg_quazelia_bunker_entrada','bg_continente_olvidado','bg_combate_final','bg_sotano_bram'}
t = source['89_fondos_horarios.rpy']
start=t.index('    BG_VARIANTES_NOCTURNAS = '); end=t.index('    for _bg_alias',start)
table=ast.literal_eval(t[start:end].split('=',1)[1].strip())
table={k:v for k,v in table.items() if k not in future}
source['89_fondos_horarios.rpy']=t[:start]+'    BG_VARIANTES_NOCTURNAS = '+repr(table)+'\n'+t[end:]

# Declaraciones de arte: quitar únicamente aliases que no usa esta edición.
definitions=[]
for n,t in list(source.items()):
    blocks=re.split(r'(?=^(?:image |define |transform |init |default |label |screen |style ))',t,flags=re.M)
    source[n]=''
    for b in blocks:
        m=re.match(r'image ([\w ]+)\s*=',b)
        if m: definitions.append((n,m[1].strip(),b))
        else: source[n]+=b
text='\n'.join(source.values())+'\n'+json.dumps(data)
# Los nodos forman el nombre del retrato como npc_id + "1".
# Conservar esos aliases aunque no aparezcan en una instrucción show.
npcs_dinamicos=set(ast.literal_eval(re.search(r'^    NODOS_POR_NPC = (\{.*?^    \})',text,re.M|re.S)[1]))
for mapping in re.findall(r'NODOS_POR_NPC\.update\((\{[^{}]*\})\)',text):
    npcs_dinamicos.update(ast.literal_eval(mapping))
npcs_dinamicos.update(re.findall(r'NODOS_POR_NPC\["([^"]+)"\]\s*=',text))
for ids in re.findall(r'for pid in (\([^\n]*\)):\n(?:[^\n]*\n){0,3}?[^\n]*NODOS_POR_NPC\[pid\]',text):
    npcs_dinamicos.update(ast.literal_eval(ids))
for lista in re.findall(r'["\']npcs["\'](?:\])?\s*(?::|=)\s*(\[[^\]\n]*\])',text):
    try:npcs_dinamicos.update(ast.literal_eval(lista))
    except (ValueError,SyntaxError):pass
# Companions/poses are dynamically selected; enemy sprites come from the catalog.
keep=set()
last={a:i for i,(n,a,b) in enumerate(definitions)}
while True:
    added=[]
    for i,(n,a,b) in enumerate(definitions):
        tag=a.split()[0]
        if i in keep or tag in future or last[a]!=i or (tag in table and not table[tag]['existente']): continue
        if (tag.startswith('combate_') or tag in ('prota','mira','dorian','theron','sable','elyra','wren','bram')
            or (tag.endswith('1') and tag[:-1] in npcs_dinamicos)
            or re.search(r'(?<!\w)'+re.escape(a)+r'(?!\w)',text)):
            keep.add(i);added.append(b)
    if not added:break
    text+='\n'+'\n'.join(added)
for i,(n,a,b) in enumerate(definitions):
    if i in keep:source[n]+= '\n'+b

source['00_demo_edicion.rpy']='''# Edición aislada de demostración.
init -40 python:
    def campana_activa():
        return False

init 999 python:
    config.save_directory = "Braviestale-demo-014"
    def demo_fijar_limite():
        store.demo_limite_ciudadela = True
        if getattr(store, "asalto", {}).get("fase") == "terminado":
            renpy.jump("demo_cierre_guardado")
    config.after_load_callbacks.append(demo_fijar_limite)

label demo_cierre_guardado:
    scene bg_barrio_refugiados
    centered "BRAVIESTALE\\n\\nFIN DE LA DEMOSTRACIÓN"
    $ renpy.full_restart()
'''
source['options.rpy']=source['options.rpy'].replace('"0.1.3"','"0.1.4"').replace('Braviestale-demo-20261007-v013','Braviestale-demo-20261010-v014')

text='\n'.join(source.values())+'\n'+json.dumps(data)
paths=set(re.findall(r'(?:images|audio|gui|data)/[^\s\"\'\)\,]+\.(?:png|webp|jpg|jpeg|svg|ogg|opus|mp3|wav|json|ttf|otf)',text))
# Dynamic expression and weapon templates.
for d in ('images/sprites/expresiones_corregidas','images/sprites/combate/armas'):
    paths.update(str(p.relative_to(ROOT/'game')) for p in (ROOT/'game'/d).rglob('*.png'))
for d in ('gui',):
    paths.update(str(p.relative_to(ROOT/'game')) for p in (ROOT/'game'/d).rglob('*') if p.is_file() and p.suffix in ('.png','.ttf','.otf'))
paths={p for p in paths if (ROOT/'game'/p).is_file()}
converted={p:p.rsplit('.',1)[0]+'.webp' for p in paths if p.startswith('images/') and p.endswith('.png')}
def replace(t):
    for a,b in sorted(converted.items(),key=lambda x:-len(x[0])):t=t.replace(a,b)
    t=t.replace('expresiones_corregidas/%s/%s.png','expresiones_corregidas/%s/%s.webp').replace('armas/%s-%s-base-v1.png','armas/%s-%s-base-v1.webp')
    return t
for n,t in source.items():(GAME/n).write_text(replace(t))
(GAME/'options.rpy').write_text((GAME/'options.rpy').read_text().replace('"rpyc", "png"', '"rpyc", "svg", "png"'))
for n,d in data.items():
    p=GAME/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(replace(json.dumps(d,ensure_ascii=False,indent=2)))
p=GAME/'python-packages/datos_enemigos.py';p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/'game'/p.relative_to(GAME),p)
for p in (ROOT/'game/tl').rglob('*.rpy'):
    if 'spanish' in p.parts:
        q=GAME/p.relative_to(ROOT/'game');q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)

codec_file=OUT/'codecs.json'
previous_codecs=json.loads(codec_file.read_text()) if codec_file.exists() else {}
def asset(p):
    src=ROOT/'game'/p; dst=GAME/converted.get(p,p);dst.parent.mkdir(parents=True,exist_ok=True)
    mode='original'
    if p in converted:
        mode='WebP sin pérdida, resolución original'
        lossless_backgrounds={'images/bg/bg_casa_karmilla_interior-acuarela-noche-v1.png','images/bg/bg_costa_barranco-v1.png','images/bg/bg_mina_tunel_2-v1.png','images/bg/bg_norte_senderos-v1.png'}
        if p.startswith(('images/bg/','images/escenas/')) and p not in lossless_backgrounds:
            with Image.open(src) as im:
                opaque='A' not in im.getbands() or im.getchannel('A').getextrema()==(255,255)
                if opaque:
                    mode='WebP calidad 97, resolución original'
                    if not dst.exists() or previous_codecs.get(p)!=mode:im.convert('RGB').save(dst,'WEBP',quality=97,method=4)
        if mode.startswith('WebP sin') and (not dst.exists() or previous_codecs.get(p)!=mode):
            with Image.open(src) as im:im.save(dst,'WEBP',lossless=True,method=4,exact=True)
    elif p not in data:shutil.copy2(src,dst)
    return {'original':p,'archivo':str(dst.relative_to(GAME)),'bytes_original':src.stat().st_size,'bytes_demo':dst.stat().st_size,'modo':mode}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    manifest=list(pool.map(asset,sorted(paths)))
codec_file.write_text(json.dumps({a['original']:a['modo'] for a in manifest},indent=2))
# Eliminar solo archivos obsoletos de esta copia que una preparación previa incluyó.
allowed={a['archivo'] for a in manifest}|set(data)
for folder in ('images','audio','gui','data'):
    for p in (GAME/folder).rglob('*'):
        if p.is_file() and str(p.relative_to(GAME)) not in allowed:p.unlink()
OUT.mkdir(exist_ok=True)
(OUT/'manifiesto-recursos.json').write_text(json.dumps({'source':str(ROOT),'arcos':sorted(needed),'scripts':sorted(source),'assets':manifest},ensure_ascii=False,indent=2))
print(json.dumps({'archivos':len(manifest),'original_MB':sum(a['bytes_original'] for a in manifest)/1e6,'demo_MB':sum(a['bytes_demo'] for a in manifest)/1e6,'proyecto':str(DEST)},indent=2),flush=True)
