import json
from pathlib import Path
root = Path(__file__).resolve().parents[2]
doc = root / 'docs/arte/ciudades_20261011'
fichas = json.loads((doc / 'FICHAS_Y_PROMPTS.json').read_text())
generadas = json.loads((doc / 'GENERADAS.json').read_text())
f = next((x for x in fichas if x['id'] + ':dia' not in generadas), None)
if f and f['region'] == 'EXT':
    f['prompt'] += ' Image 2 is the Extenia region reference: use its squared fortified massing and restrained slate/iron palette, adapted to THIS scene, not its harbor.'
    f['referencias'] = f['referencias'] + [str(root / 'game/images/bg/ciudades_20261011/ext_muelle-dia-v2.png')]
if f and f['region'] == 'QAZ':
    f['prompt'] += ' IMPORTANT: Quazelia is technologically advanced, distinctly NOT a medieval stone city. Use softly painted modular smooth white surfaces, rounded clean doorways, integrated turquoise spiritual circuit channels and copper fittings. No gothic arches, stacked stone blocks, medieval lanterns, candles, iron armor, castle towers, heraldry, computer UI lettering or excessive neon. Apply image 1 watercolor rendering technique ONLY. Image 2 establishes Quazelia materials, palette and spiritual circuit design; adapt them to THIS scene without copying its apothecary props.'
    f['referencias'] = f['referencias'] + [str(root / 'game/images/bg/ciudades_20261011/qaz_boticaria-dia-v1.png')]
print(json.dumps(f, ensure_ascii=False))
