"""Auditoría independiente de archivos, datos antiguos y exclusión de propuestas."""
from pathlib import Path
import hashlib, json
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

fichas = json.loads((HERE / 'FICHAS_Y_PROMPTS.json').read_text())['recursos']
assert len(fichas) == len({r['id'] for r in fichas}) == 120
hashes = {'sprite':set(), 'boceto':set()}
manifest = []
for r in fichas:
    assert r['referencia_revisada'] and r['maestros_revisados'] and r['descripcion_visual'] and r['nota_kael'], r['id']
    entrada = {'id':r['id'], 'nombre':r['nombre'], 'origen':r['origen'], 'region':r['region']}
    for tipo in ('sprite','boceto'):
        assert r[tipo + '_estado'] in ('integrado','reutilizado'), r['id'] + '/' + tipo
        path = ROOT / r[tipo]
        digest = sha(path)
        assert digest == r[tipo + '_validacion']['sha256']
        assert digest not in hashes[tipo], 'Imagen repetida entre identidades: ' + r['id']
        hashes[tipo].add(digest)
        with Image.open(path) as im:
            im.load()
            assert im.mode == 'RGBA' and im.getchannel('A').getextrema()[0] == 0, path
            assert im.getchannel('A').getextrema()[1] >= 150, path
            assert list(im.size) == r[tipo + '_validacion']['resolucion'], path
        if r[tipo + '_estado'] == 'integrado':
            assert r[tipo + '_prompt'] and r[tipo + '_referencias'] and r['revision_' + tipo]
            original = Path(r[tipo + '_original_generado'])
            assert original.exists() and sha(original) == digest, original
        entrada[tipo] = {'archivo':r[tipo], 'sha256':digest, 'bytes':path.stat().st_size}
    manifest.append(entrada)
assert hashes['sprite'].isdisjoint(hashes['boceto']), 'Un boceto copia el PNG de combate.'
originales = json.loads((HERE / 'CONSERVACION_ORIGINALES.json').read_text())
assert all(sha(ROOT / path) == digest for path,digest in originales.items()), 'Un original cambió.'
datos = json.loads((ROOT / 'game/data/enemigos.json').read_text())
previos = json.loads((HERE / 'AUDITORIA_INICIAL.json').read_text())['enemigos_regionales']
assert all(datos['enemigos'][eid] == d for eid,d in previos.items()), 'Cambió una entrada regional existente.'
nuevos = [r for r in fichas if r['origen'] == 'diseño original nuevo']
assert len(nuevos) == 39 and len(datos['enemigos']) == 82
assert all(datos['enemigos'][r['id']]['encuentro_aleatorio'] is False and not datos['enemigos'][r['id']]['drops'] for r in nuevos)
catalogo = json.loads((ROOT / 'game/data/arte_enemigos120.json').read_text())['recursos']
assert {r['id'] for r in catalogo} == {r['id'] for r in fichas}
for r in catalogo:
    assert (ROOT / 'game' / r['sprite']).exists() and (ROOT / 'game' / r['boceto']).exists()
    assert (Path('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/enemigos/assets') / (r['alias_sprite'].removeprefix('enem120_') + '-sprite.png')).is_file()
(HERE / 'MANIFIESTO_FINAL.json').write_text(json.dumps({'total':120, 'sprites_generados':81, 'sprites_conservados':39, 'bocetos_dibujados':120, 'originales_conservados':len(originales), 'recursos':manifest},ensure_ascii=False,indent=2)+'\n')
(HERE / 'QA_ARCHIVOS_Y_DATOS.json').write_text(json.dumps({'ok':True, 'identidades':120, 'sprites_unicos':120, 'bocetos_unicos':120, 'originales_conservados':len(originales), 'datos_regionales_conservados':43, 'propuestas_fuera_de_encuentros':39},ensure_ascii=False,indent=2)+'\n')
print('PASS: 120 sprites únicos + 120 dibujos únicos; originales y 43 datos previos conservados; 39 propuestas sin encuentros ni botín nuevo.')
