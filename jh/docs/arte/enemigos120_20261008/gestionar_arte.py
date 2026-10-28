"""Persistencia y verificación del arte. No genera ni modifica bitmaps."""
from pathlib import Path
import hashlib, json, shutil, sys
from PIL import Image

ROOT=Path(__file__).resolve().parents[3]
FICHA=Path(__file__).with_name('FICHAS_Y_PROMPTS.json')
data=json.loads(FICHA.read_text())
byid={r['id']:r for r in data['recursos']}

def guardar():
    FICHA.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    sprites=sum(r['sprite_estado'] in ('integrado','reutilizado') for r in data['recursos'])
    bocetos=sum(r['boceto_estado']=='integrado' for r in data['recursos'])
    FICHA.with_name('ESTADO.md').write_text(
        '# Producción de 120 enemigos\n\n'
        f'{sprites}/120 sprites revisados y guardados; {bocetos}/120 bocetos dibujados revisados y guardados.\n\n'
        'Los fondos nocturnos ya están completos. Primero se termina este catálogo y su comprobación en JH; después se revisa el contenido adicional del escritorio.\n\n'
        'Fichas, fuentes, referencias, prompts y validación: [FICHAS_Y_PROMPTS.json](FICHAS_Y_PROMPTS.json). '
        'Visor local: http://127.0.0.1:8765/mapa-borrador/enemigos/. '
        'Las demos actuales no se modifican.\n')

def inspeccionar(p):
    with Image.open(p) as im:
        im.load()
        assert 'A' in im.getbands(), 'Falta transparencia: '+str(p)
        alpha=im.getchannel('A')
        minimo,maximo=alpha.getextrema()
        assert minimo==0 and maximo>=150, 'Alpha inválido: '+str(p)
        return {'resolucion':list(im.size),'alpha':[minimo,maximo],
            'bbox_alpha':list(alpha.getbbox()),'bytes':p.stat().st_size,
            'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

def prompt_sprite(r):
    refs=r['maestros']+([r['diseno_referencia']] if r['diseno_referencia'] else [])
    texto=('Use case: stylized-concept. Asset type: ONE production full-body battle enemy sprite for Braviestale, real transparent PNG. '
      'Images 1 and 2 are APPROVED Mira and Kael PAINTERLY ANIME FINISH masters only: preserve their refined hand-painted brush texture, restrained shading, line detail and material treatment. Do not copy their faces or clothing onto a monster. '
      + ('Image 3 is the SPECIFIC IDENTITY reference; preserve its recognizable species/face/material details as specified below. ' if r['diseno_referencia'] else '')
      + 'Create an original dark fantasy RPG design with strong readable silhouette, expressive anatomy, believable joints, beautiful material detail and the exact project finish. No copying existing anime franchise characters. '
      'Isolated single creature or rival, full body including every foot, claw, horn, tail and wingtip; generous transparent margins on ALL sides, nothing clipped. Three-quarter combat-ready stance oriented toward screen RIGHT. '
      'The pose must feel ready to act while still working as a stable idle sprite. Soft neutral scene-independent lighting, coherent shadows within the body. '
      'Genuinely transparent empty background: no black rectangle, white page, painted checkerboard, halo, fog, scenery, ground plane, cast shadow, text, UI, labels, logos, faction insignia, added banners or random weapons. '
      'Do NOT inherit any brown/gray atmospheric glow from the style-reference images. Outside the creature silhouette every pixel must be fully transparent, alpha=0, except narrow natural antialiasing at the actual body edge. Clean cutout with ABSOLUTELY NO soft cloudy airbrush backdrop or ambient shadow around the body. '
      'One coherent design, no sheet, collage, alternative views, extra characters, unrelated anatomy or photorealism. '
      'Enemy: '+r['nombre']+'. Region: '+r['region']+'. Specific complete design: '+r['descripcion_visual'])
    return texto,refs

def prompt_boceto(r):
    refs=[r['sprite']]+r['maestros']
    texto=('Use case: style-transfer. Asset type: ONE genuinely hand-drawn bestiary illustration on real transparent PNG for Kael’s field journal in Braviestale. '
      'Image 1 is the EXACT FINISHED ENEMY IDENTITY TARGET. Images 2 and 3 are the approved game character/creature drawing finish masters, only for careful anatomy and detail. '
      'Redraw the exact creature in image 1 as an observational graphite and dark sepia dip-pen SKETCH: visible irregular ink contours, light construction strokes, finely spaced crosshatching and dry pencil shading. '
      'It must look like a patient traveler actually drew it, with line weight and small deliberate imperfections. Clear face, limbs, materials, fur/scales/feathers and equipment; preserve the exact identity, silhouette, limb counts, pose and accessories from image 1. '
      'This is a drawing with LIGHT OPEN INTERIORS, not a solid silhouette, not grayscale/colorized painting, not a photographic filter and not a filled black cutout. Dark warm brown lines legible on parchment supplied by the game. '
      'One full creature centered with generous empty transparent margins, all feet/tail/horns/wings visible; no cropping. Square illustration composition if the full body permits. '
      'Transparent in the empty background AND in open spaces between strokes; no baked parchment, white paper, checkerboard, scenery, border, callouts, name, handwriting, labels or UI. No invented emblems. '
      'Enemy: '+r['nombre']+'. Identity notes: '+r['descripcion_visual'])
    return texto,refs

cmd=sys.argv[1]
if cmd=='ajustar':
    jobs=json.loads(sys.argv[2])
    for j in jobs:
        r=byid[j['id']]
        for k,v in j['campos'].items():
            assert k in ('diseno_referencia','sprite_estado','motivo_nuevo_sprite','region','nota_kael','fuente_canon','orientacion')
            if k in ('diseno_referencia','sprite_estado'):
                assert r['sprite_estado'] not in ('integrado','reutilizado'),r['id']
            r[k]=v
    guardar()
    print('Fichas ajustadas: '+', '.join(j['id'] for j in jobs))
elif cmd=='revisar':
    jobs=json.loads(sys.argv[2])
    for j in jobs:
        r=byid[j['id']]
        r['descripcion_visual']=j['descripcion']
        r['referencia_revisada']=True
        r['revision_diseno']=j.get('revision','Diseño visual y maestros revisados')
        if r['sprite_estado']=='por_revisar':
            r['sprite_validacion']=inspeccionar(ROOT/r['sprite'])
            r['sprite_estado']='reutilizado'
            r['revision_sprite']=r['revision_diseno']
    guardar()
    print('Referencias revisadas: '+', '.join(j['id'] for j in jobs))
elif cmd=='preparar':
    jobs=json.loads(sys.argv[2]); lote=[]
    for j in jobs:
        r=byid[j['id']]; tipo=j['tipo']
        assert tipo in ('sprite','boceto')
        assert r['maestros_revisados'] and r['referencia_revisada'] and r['descripcion_visual'],r['id']
        if tipo=='sprite':
            assert r['sprite_estado']=='pendiente',r['id']
            prompt,refs=prompt_sprite(r)
        else:
            assert r['sprite_estado'] in ('integrado','reutilizado') and r['boceto_estado']=='pendiente',r['id']
            prompt,refs=prompt_boceto(r)
        assert all((ROOT/p).exists() for p in refs),r['id']
        r[tipo+'_prompt']=prompt; r[tipo+'_referencias']=refs
        lote.append({'id':r['id'],'tipo':tipo,'prompt':prompt,'referencias':refs})
    guardar();print(json.dumps(lote,ensure_ascii=False))
elif cmd=='reparar':
    jobs=json.loads(sys.argv[2]); lote=[]
    for j in jobs:
        r=byid[j['id']]; tipo=j['tipo']; src=Path(j['original'])
        assert tipo in ('sprite','boceto') and r[tipo+'_estado']=='pendiente'
        assert src.is_relative_to(Path('/home/gerardo/.codex/generated_images')) and src.exists()
        r.setdefault('intentos_descartados',[]).append({'tipo':tipo,'original':str(src),'motivo':j['motivo'],'validacion':inspeccionar(src),'prompt':r[tipo+'_prompt'],'referencias':r[tipo+'_referencias']})
        prompt=('Edit this EXACT existing Braviestale creature illustration. Remove ONLY the entire soft gray/brown/black atmospheric halo, fog, background glow and cast shadow around it. Keep the creature itself pixel-faithful in identity, colors, fine painterly anime brushwork, pose, eyes, anatomy, every limb and accessory. Do not redesign, repaint as a new creature, crop or add anything. Deliver a clean transparent PNG cutout: outside the actual creature silhouette ALL pixels alpha=0 except a narrow antialiased edge. Absolutely no cloudy airbrush background, ground or shadow. Preserve whole canvas and all creature tips. '+r['descripcion_visual'])
        refs=[str(src)]; r[tipo+'_prompt']=prompt; r[tipo+'_referencias']=refs
        lote.append({'id':r['id'],'tipo':tipo,'prompt':prompt,'referencias':refs})
    guardar(); print(json.dumps(lote,ensure_ascii=False))
elif cmd=='integrar':
    jobs=json.loads(sys.argv[2]); comprobados=[]
    for j in jobs:
        r=byid[j['id']]; tipo=j['tipo']; src=Path(j['original'])
        assert tipo in ('sprite','boceto') and r[tipo+'_estado']=='pendiente',r['id']
        assert r[tipo+'_prompt'] and src.is_relative_to(Path('/home/gerardo/.codex/generated_images'))
        meta=inspeccionar(src)
        dst=ROOT/(r['destino_sprite'] if tipo=='sprite' else r['boceto'])
        assert not dst.exists(),dst
        comprobados.append((j,r,tipo,src,dst,meta))
    for j,r,tipo,src,dst,meta in comprobados:
        dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
        r[tipo+'_estado']='integrado';r[tipo+'_validacion']=meta
        r[tipo+'_original_generado']=str(src);r['revision_'+tipo]=j['revision']
        if tipo=='sprite':
            r['sprite']=r['destino_sprite']
    guardar();print('Integrados: '+', '.join(j['id']+'/'+j['tipo'] for j in jobs))
elif cmd=='estado':
    sprites=[r for r in data['recursos'] if r['sprite_estado'] in ('integrado','reutilizado')]
    nuevos=[r for r in sprites if r['sprite_estado']=='integrado']
    bocetos=[r for r in data['recursos'] if r['boceto_estado']=='integrado']
    print(f'{len(sprites)}/120 sprites listos ({len(nuevos)} generados, {len(sprites)-len(nuevos)} conservados); {len(bocetos)}/120 bocetos dibujados')
elif cmd=='listar':
    ids=json.loads(sys.argv[2]);print(json.dumps([byid[x] for x in ids],ensure_ascii=False))
elif cmd=='pendientes':
    print(json.dumps([{'id':r['id'],'nombre':r['nombre'],'sprite':r['sprite_estado'],
      'boceto':r['boceto_estado'],'ref':r['diseno_referencia'],'descripcion':r['descripcion_visual']}
      for r in data['recursos'] if r['sprite_estado'] not in ('integrado','reutilizado') or r['boceto_estado']!='integrado'],ensure_ascii=False))
else:
    raise SystemExit('Comando desconocido')
