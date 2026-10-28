"""Registra, valida y conserva los PNG de esta revisión limitada a 32 enemigos.

No genera ni transforma imágenes. No modifica sprites, encuentros ni demos.
"""
from pathlib import Path
import hashlib
import json
import shutil
import sys
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FICHAS = HERE / 'FICHAS_Y_PROMPTS.json'
GEN = HERE / 'GENERACIONES.json'

def escribir(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def inspeccionar(path):
    with Image.open(path) as img:
        img.load()
        assert img.format == 'PNG' and 'A' in img.getbands(), path
        alpha = img.getchannel('A')
        extremos = alpha.getextrema()
        assert extremos[0] == 0 and extremos[1] >= 150, (path, extremos)
        return {'resolucion': list(img.size), 'alpha': list(extremos),
                'bbox_alpha': list(alpha.getbbox()), 'bytes': path.stat().st_size,
                'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

fichas = json.loads(FICHAS.read_text())
byid = {r['id']: r for r in fichas['recursos']}
gen = json.loads(GEN.read_text())
cmd = sys.argv[1]
if cmd == 'registrar':
    for job in json.loads(sys.argv[2]):
        assert job['id'] in byid
        src = Path(job['original'])
        assert src.is_relative_to(Path('/home/gerardo/.codex/generated_images'))
        meta = inspeccionar(src)
        old = gen.get(job['id'], {})
        if old.get('original') != str(src):
            if old:
                byid[job['id']].setdefault('intentos_previos', []).append(old)
            gen[job['id']] = {'original': str(src), 'validacion': meta, 'qa_visual': False}
        else:
            old['validacion'] = meta
        byid[job['id']]['estado'] = 'generado_por_revisar'
    escribir(GEN, gen)
    escribir(FICHAS, fichas)
    print(f'{len(gen)}/{len(byid)} dibujos registrados')
elif cmd == 'revisar':
    for eid in json.loads(sys.argv[2]):
        assert eid in gen
        gen[eid]['qa_visual'] = True
        gen[eid]['revision_visual'] = 'PNG visto sobre fondo claro en el visor: figura completa, identidad y trazo de lápiz simples.'
        byid[eid]['estado'] = 'revisado'
    escribir(GEN, gen)
    escribir(FICHAS, fichas)
    print(f'{sum(bool(g.get("qa_visual")) for g in gen.values())}/{len(byid)} dibujos revisados')
elif cmd == 'integrar':
    assert set(gen) == set(byid), 'Todavía faltan dibujos'
    assert all(g.get('qa_visual') for g in gen.values()), 'Todavía falta revisión visual'
    original = json.loads((HERE / 'FICHAS_CATALOGO_ANTES.json').read_text())
    catalogo_path = HERE.parent / 'FICHAS_Y_PROMPTS.json'
    catalogo = json.loads(catalogo_path.read_text())
    original_byid = {r['id']: r for r in original['recursos']}
    for r in catalogo['recursos']:
        if r['id'] not in byid:
            assert r == original_byid[r['id']], 'Cambió un enemigo fuera de la revisión'
    destinos = []
    for ficha in fichas['recursos']:
        item = gen[ficha['id']]
        src = Path(item['original'])
        dst = ROOT / ficha['destino']
        meta = inspeccionar(src)
        if dst.exists():
            assert hashlib.sha256(dst.read_bytes()).hexdigest() == meta['sha256'], dst
        destinos.append((ficha, item, src, dst, meta))
    for ficha, item, src, dst, meta in destinos:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(src, dst)
        ficha['estado'] = 'integrado'
        ficha['original_generado'] = str(src)
        ficha['validacion'] = meta
    for r in catalogo['recursos']:
        if r['id'] not in byid:
            continue
        ficha = byid[r['id']]
        r['boceto_anterior'] = original_byid[r['id']].get('boceto')
        r['boceto'] = ficha['destino']
        r['boceto_estado'] = 'integrado'
        r['boceto_estilo'] = 'simple_inicial'
        r['boceto_validacion'] = ficha['validacion']
        r['boceto_original_generado'] = ficha['original_generado']
        r['boceto_prompt'] = ficha['prompt']
        r['boceto_referencias'] = ficha['referencias']
        r['revision_boceto'] = gen[r['id']].get('revision_visual', 'Muestra de Goblin Ratero aprobada por Gerardo')
        r['ficha_boceto_simple'] = str(FICHAS.relative_to(ROOT))
    escribir(FICHAS, fichas)
    escribir(catalogo_path, catalogo)
    registro = {'version': 1, 'fecha': '2026-10-08',
                'alcance': fichas['alcance'],
                'bocetos': {r['id']: r['destino'].removeprefix('game/') for r in fichas['recursos']},
                'alias': {'goblin': 'goblin_ratero', 'lobo': 'lobo_ceniza', 'troll': 'troll_bosque',
                         'asalto_sabueso': 'sabueso_brasas', 'asalto_serpiente': 'serpiente_mareal',
                         'asalto_coloso': 'coloso_raiz', 'asalto_grifo': 'grifo_tormenta',
                         'asalto_grifo_avanzada': 'grifo_tormenta', 'asalto_dragon': 'dragon_ceniza'}}
    escribir(ROOT / 'game/data/bocetos_iniciales.json', registro)
    for ficha in fichas['recursos']:
        gen[ficha['id']]['original'] = str(ROOT / ficha['destino'])
    escribir(GEN, gen)
    sprites = sum(r['sprite_estado'] in ('integrado', 'reutilizado') for r in catalogo['recursos'])
    bocetos = sum(r['boceto_estado'] == 'integrado' for r in catalogo['recursos'])
    (HERE.parent / 'ESTADO.md').write_text(
        '# Producción de 120 enemigos\n\n'
        f'{sprites}/120 sprites guardados; {bocetos}/120 bocetos guardados.\n\n'
        'Revisión específica completada: 32 dibujos sencillos de aldea y Ciudadela, incluidos bosque, gremio, Coliseo y asalto. '
        'Entrega: [bocetos_simples_20261008/ENTREGA.md](bocetos_simples_20261008/ENTREGA.md). '
        'La producción general de los 120 enemigos y la revisión del escritorio siguen pausadas. '
        'Las demos actuales se conservan.\n')
    print(f'{len(byid)} bocetos simples integrados. Catálogo: {sprites} sprites y {bocetos} bocetos.')
elif cmd == 'conservacion':
    hashes = json.loads((HERE / 'CONSERVACION_ANTES.json').read_text())
    for relative, sha in hashes.items():
        assert hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == sha, relative
    print(f'{len(hashes)} imágenes anteriores conservadas intactas')
else:
    raise SystemExit('Comando desconocido: ' + cmd)
