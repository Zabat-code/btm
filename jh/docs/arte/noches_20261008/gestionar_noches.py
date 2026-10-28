"""Fichas e integración de PNG seleccionados; no genera ni modifica imágenes."""
from pathlib import Path
import json, sys, shutil, hashlib, pprint
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
FICHA = Path(__file__).with_name('FICHAS_Y_PROMPTS.json')
COMMON = (
    'Use case: lighting-weather. Asset type: Braviestale production background, '
    "one opaque full-frame PNG, preserve the DAY TARGET's native aspect ratio. "
    'Image 1 is the DAY EDIT TARGET of this exact place. Image 2 is the APPROVED '
    'watercolor/anime finish master ONLY; copy no city, architecture or heraldry from it. '
    'Image 3 is an existing painted NIGHT exposure reference ONLY, not a location to copy. '
    'Convert image 1 to natural painted nighttime while preserving its exact camera, '
    'perspective, crop, scale, geometry, paths, silhouette, architecture, furniture and '
    'object positions. Do not redesign or rearrange the location. Retain its watercolor '
    'brushwork and clear character/dialogue staging space. Remove direct sunshine and '
    'sun-cast shadows; use restrained cool ambient fill and coherent local warm light '
    'from lamps, candles, hearths or crystals ALREADY PRESENT, not an overall blue filter. '
    'Keep the scene clearly readable at night, including the foreground. Do not add '
    'people, enemies, new flags/emblems, buildings, extra furnishings, modern lighting, '
    'text, UI, weapons, extra roads, dramatic weather, digital grain, photorealism, '
    'collages or transparency. Preserve symbols already painted in the target without '
    'inventing new heraldry. Specific location and permitted night details: '
)

def save(data):
    FICHA.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')

data=json.loads(FICHA.read_text())
byid={r['id']:r for r in data['recursos']}
command=sys.argv[1]
if command=='preparar':
    descriptions=json.loads(sys.argv[2])
    batch=[]
    for alias,description in descriptions.items():
        r=byid[alias]
        assert r['estado']=='pendiente', alias
        r['descripcion_visual']=description
        r['prompt']=COMMON+description
        r['estado_previo']='Target diurno, maestro y referencia nocturna revisados; descripción concreta y prompt completos'
        batch.append(r)
    save(data)
    print(json.dumps(batch,ensure_ascii=False))
elif command=='integrar':
    jobs=json.loads(sys.argv[2])
    for job in jobs:
        r=byid[job['id']]
        assert r['estado']=='pendiente' and r['prompt'],r['id']
        src=Path(job['original']); dst=ROOT/r['noche']
        assert src.is_relative_to(Path('/home/gerardo/.codex/generated_images')) and src.exists(),src
        assert not dst.exists(),dst
        with Image.open(src) as im:
            im.load()
            if 'A' in im.getbands():assert im.getchannel('A').getextrema()==(255,255)
            r['resolucion_real']=list(im.size)
        shutil.copy2(src,dst)
        r.update(estado='integrado',original_generado=str(src),revision_visual=job['revision'],sha256=hashlib.sha256(dst.read_bytes()).hexdigest())
    save(data)
    print('Integrados: '+', '.join(j['id'] for j in jobs))
elif command=='pendientes':
    pending=[r for r in data['recursos'] if r['estado']=='pendiente']
    print(json.dumps(pending[:int(sys.argv[2])],ensure_ascii=False))
elif command=='estado':
    done=[r for r in data['recursos'] if r['estado']=='integrado']
    needed=[r for r in data['recursos'] if r.get('uso_horario')!='luz_constante']
    constant=[r for r in data['recursos'] if r.get('uso_horario')=='luz_constante']
    print(f'{len(done)}/{len(needed)} fondos nocturnos integrados; {len(constant)} fondos subterráneos con luz constante')
elif command=='registrar':
    audit=json.loads(FICHA.with_name('AUDITORIA_INICIAL.json').read_text())
    pairs={}
    for alias,f in audit['fondos'].items():
        night=next((p for p in f['archivos'] if 'noche' in p),None)
        day=next((p for p in reversed(f['archivos']) if 'noche' not in p),None)
        if night and day:pairs[alias]={'dia':day,'noche':night,'existente':True}
    for r in data['recursos']:
        if r.get('uso_horario')=='luz_constante':
            dia=r['dia'].removeprefix('game/')
            pairs[r['id']]={'dia':dia,'noche':dia,'existente':False,'constante':True}
        elif r['estado']=='integrado':
            pairs[r['id']]={'dia':r['dia'].removeprefix('game/'),'noche':r['noche'].removeprefix('game/'),'existente':False}
    literal=pprint.pformat(pairs,sort_dicts=True,width=110)
    FICHA.with_name('VARIANTES_HORARIAS.json').write_text(json.dumps(pairs,ensure_ascii=False,indent=2)+'\n')
    code='# Fondos nocturnos de JH: conservar diseño diurno y selección por tanda.\ninit 750 python:\n'
    code+='    BG_VARIANTES_NOCTURNAS = '+literal.replace('\n','\n    ')+'\n'
    code+='''    for _bg_alias, _bg_rutas in BG_VARIANTES_NOCTURNAS.items():
        if not _bg_rutas['existente']:
            if _bg_rutas.get('constante'):
                renpy.image(_bg_alias, Transform(_bg_rutas['dia'], xysize=(1280,720)))
            else:
                renpy.image(_bg_alias, ConditionSwitch(
                    "bloque == 'noche'", Transform(_bg_rutas['noche'], xysize=(1280,720)),
                    "True", Transform(_bg_rutas['dia'], xysize=(1280,720))))

    def fondo_luz_constante_activo():
        """El reloj exterior no cambia la iluminación de minas y galerías."""
        return any(BG_VARIANTES_NOCTURNAS.get(tag, {}).get('constante', False)
            for tag in renpy.get_showing_tags(layer='master'))

    def fondo_nocturno_pintado_activo():
        """Evita oscurecer otra vez un fondo que ya tiene iluminación nocturna."""
        for tag in renpy.get_showing_tags(layer='master'):
            if tag not in BG_VARIANTES_NOCTURNAS:
                continue
            if tag == 'bg_casa_karmilla_interior':
                if getattr(store, 'karmilla_tanda', None) == 'cena':
                    return True
            else:
                return True
        return False
'''
    (ROOT/'game/89_fondos_horarios.rpy').write_text(code)
    print(f'{len(pairs)} fondos con selección nocturna, incluidos los existentes')
else:
    raise SystemExit('Comando desconocido')
