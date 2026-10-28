"""Integra únicamente un catálogo completo y revisado; no procesa imágenes."""
from pathlib import Path
import hashlib, json, shutil, sys, unicodedata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def clave_archivo(eid):
    return ''.join(c for c in unicodedata.normalize('NFD', eid) if unicodedata.category(c) != 'Mn')

def exportar():
    fichas = json.loads((HERE / 'FICHAS_Y_PROMPTS.json').read_text())['recursos']
    assert len(fichas) == len({r['id'] for r in fichas}) == 120
    registros = []
    for r in fichas:
        assert r['sprite_estado'] in ('integrado', 'reutilizado') and r['boceto_estado'] == 'integrado', r['id']
        for tipo in ('sprite', 'boceto'):
            p = ROOT / r[tipo]
            assert p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == r[tipo + '_validacion']['sha256'], p
        registros.append({
            'id': r['id'], 'nombre': r['nombre'], 'region': r['region'],
            'sprite': r['sprite'].removeprefix('game/'),
            'boceto': r['boceto'].removeprefix('game/'),
            'alias_sprite': 'enem120_' + clave_archivo(r['id']),
            'orientacion': r['orientacion'], 'nota_kael': r['nota_kael'],
            'origen': r['origen'], 'jefe': r['jefe'],
        })
    datos_path = ROOT / 'game/data/enemigos.json'
    datos = json.loads(datos_path.read_text())
    auditoria = json.loads((HERE / 'AUDITORIA_INICIAL.json').read_text())
    originales = auditoria['enemigos_regionales']
    assert all(datos['enemigos'].get(eid) == d for eid, d in originales.items()), 'Datos existentes cambiaron: revisar antes de exportar.'
    nuevos = [r for r in fichas if r['origen'] == 'diseño original nuevo']
    assert len(nuevos) == 39
    por_id = {r['id']: r for r in registros}
    # Valores preliminares para pruebas en JH. No aparecen en rutas ni formaciones.
    for r in nuevos:
        datos['enemigos'][r['id']] = {
            'nombre': r['nombre'], 'zona': r['region'], 'job': r['job'],
            'elemento': r['elemento'], 'arma': 'manolimpia',
            'nivel': r['nivel'], 'jefe': r['jefe'], 'encuentro_aleatorio': False,
            'sprite': por_id[r['id']]['alias_sprite'], 'afin': {}, 'drops': [],
        }
    sys.path.insert(0, str(ROOT / 'game/python-packages'))
    from datos_enemigos import validar_catalogo
    validar_catalogo(datos)
    archivos_codigo = ['game/09_combate.rpy', 'game/11_mochila.rpy', 'game/28_revision_jugabilidad.rpy', 'game/99_dev_herramientas.rpy']
    respaldo = HERE / 'CODIGO_ANTES_DE_INTEGRAR.json'
    if not respaldo.exists():
        respaldo.write_text(json.dumps({p:(ROOT / p).read_text() for p in archivos_codigo},ensure_ascii=False,indent=2)+'\n')
    (ROOT / 'game/data/arte_enemigos120.json').write_text(json.dumps({'version': 1, 'recursos': registros}, ensure_ascii=False, indent=2) + '\n')
    datos_path.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + '\n')
    shutil.copy2(HERE / 'catalogo_arte.rpy.txt', ROOT / 'game/90_catalogo_arte_enemigos.rpy')
    hud_path = ROOT / 'game/09_combate.rpy'
    hud = hud_path.read_text()
    if 'add imagen_combate(e.img,' in hud:
        hud = hud.replace('add imagen_combate(e.img,', 'add imagen_combate(sprite_rival_combate(e),', 1)
        hud_path.write_text(hud)
    escala_path = ROOT / 'game/28_revision_jugabilidad.rpy'
    escala = escala_path.read_text()
    escala = escala.replace('if img == "troll1":', 'if img in ("troll1", "enem120_troll_bosque", "enem120_troll_rocas"):')
    escala_path.write_text(escala)
    diario_path = ROOT / 'game/11_mochila.rpy'
    diario = diario_path.read_text().replace('"sí" if bestiario_descubiertos.get(_bid)', '"sí" if avistado_catalogo_bestiario(_bid)').replace('str(bestiario_derrotados.get(_bid, 0))', 'str(derrotas_catalogo_bestiario(_bid))')
    diario_path.write_text(diario)
    dev_path = ROOT / 'game/99_dev_herramientas.rpy'
    dev = dev_path.read_text()
    ancla = '                textbutton "Battle Lab · enemigos y duelos de Gorrak / Sable"'
    if 'Show("dev_catalogo_enemigos")' not in dev:
        assert dev.count(ancla) == 1
        dev = dev.replace(ancla, '                textbutton "Catálogo de 120 enemigos · sprite y boceto" action [Hide("dev_herramientas"), Show("dev_catalogo_enemigos")]\n' + ancla)
        dev_path.write_text(dev)
    print('120 identidades integradas; 39 propuestas fuera de encuentros aleatorios; 43 entradas anteriores conservadas.')

if __name__ == '__main__':
    exportar()
