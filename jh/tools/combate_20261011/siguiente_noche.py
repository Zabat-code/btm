import json
from pathlib import Path
root = Path(__file__).resolve().parents[2]
doc = root / 'docs/arte/ciudades_20261011'
fichas = json.loads((doc / 'FICHAS_Y_PROMPTS.json').read_text())
generadas = json.loads((doc / 'GENERADAS.json').read_text())
f = next((x for x in fichas if x['archivo_noche'] and x['id'] + ':noche' not in generadas), None)
if f:
    f = {k: f[k] for k in ('id', 'nombre', 'archivo', 'archivo_noche', 'tipo', 'region')}
    f['referencias'] = [str(root / f['archivo'])]
    f['prompt'] = ('Edit the attached DAY background into a NIGHT variant of exactly the same place: ' + f['nombre'] + '. '
        'Preserve the camera, framing, horizon, every building shape, pathway, rock, tree, prop and object position, and the clear foreground. '
        'Keep every existing flag and its exact emblem, colors and position; do not add, remove or invent any flags, coats of arms or symbols. '
        'Change ONLY time-of-day lighting: deep charcoal-indigo night sky, sparse subtle stars, gentle believable moonlight, restrained warm amber light from lamps or occupied windows that already exist. '
        'Retain readable painted shadows and enough soft illumination on the central lower walking ground for sprites, while clearly looking like night rather than blue-filter daytime. '
        'If there is water, change its reflections to moonlight and existing local lights. Natural wilderness must remain wilderness: no added lamps, buildings, paving or fixtures. '
        'Preserve EXACTLY the broad soft watercolor-anime brushwork and simplified detail of the reference. No photographic realism, gritty texture, grain, added people, creatures, UI, lettering, borders or collage. Single complete wide 16:9 scene.')
    if f['region'] == 'SLV':
        f['prompt'] += (' Preserve any existing white-turquoise spiritual tree glow, sacred inlays and subtle mystical illumination; '
                        'do not replace their spiritual light with ordinary lantern light or add new structures.')
    if f['region'] == 'QAZ':
        f['prompt'] += (' Preserve the futuristic architecture and the existing subtle turquoise spiritual circuits; '
                        'their light remains visible at night, restrained rather than a neon city.')
print(json.dumps(f, ensure_ascii=False))
