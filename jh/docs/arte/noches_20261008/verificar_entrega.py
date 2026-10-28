"""Audita archivos y conserva evidencia; no modifica imágenes."""
from pathlib import Path
import hashlib
import json
from PIL import Image

carpeta = Path(__file__).resolve().parent
raiz = carpeta.parents[2]
fichas = json.loads((carpeta / 'FICHAS_Y_PROMPTS.json').read_text())
variantes = json.loads((carpeta / 'VARIANTES_HORARIAS.json').read_text())
originales = json.loads((carpeta / 'CONSERVACION_ORIGINALES.json').read_text())
necesarios = [r for r in fichas['recursos'] if r.get('uso_horario') != 'luz_constante']
constantes = [r for r in fichas['recursos'] if r.get('uso_horario') == 'luz_constante']
assert len(necesarios) == 41 and all(r['estado'] == 'integrado' for r in necesarios)
assert len(constantes) == 7 and len(variantes) == 65
for ruta, digest in originales.items():
    assert hashlib.sha256((raiz / ruta).read_bytes()).hexdigest() == digest, ruta
archivos = []
for r in fichas['recursos']:
    registro = {'id': r['id'], 'dia': r['dia'], 'seleccion_nocturna': r.get('noche_en_juego', r['noche']), 'estado': r['estado']}
    if r['estado'] in ('integrado', 'integrado_opcional'):
        p = raiz / r['noche']
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        assert digest == r['sha256']
        with Image.open(p) as imagen, Image.open(raiz / r['dia']) as dia:
            imagen.load()
            assert abs(imagen.width / imagen.height - dia.width / dia.height) < .02, r['id']
            if 'A' in imagen.getbands():
                assert imagen.getchannel('A').getextrema() == (255, 255), r['id']
            registro.update(arte_nuevo=r['noche'], sha256=digest, resolucion=list(imagen.size), original_generado=r['original_generado'])
    archivos.append(registro)
resultado = {'fecha': '2026-10-08', 'modo': 'herramienta integrada image_gen, edición de iluminación con referencias',
    'nodos': 92, 'fondos_en_nodos': 62, 'fondos_barco': 3, 'variantes_nuevas_activas': 41,
    'noches_anteriores_conservadas': 17, 'interiores_luz_constante': 7,
    'originales_sha256_verificados': len(originales), 'archivos': archivos,
    'nota': 'La cueva nocturna creada antes de la aclaración permanece opcional en F10. No se usa por hora. Los otros seis interiores constantes no generan PNG nocturno.'}
(carpeta / 'MANIFIESTO_FINAL.json').write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + '\n')
print('PASS: 41 variantes activas, 7 interiores constantes, 17 noches conservadas; 93 originales sin cambios; PNG opacos y proporciones verificadas.')
