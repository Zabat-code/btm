"""Entrega de fondos para revisión; no toca scripts ni datos del juego."""
import hashlib
import html
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / 'docs/arte/ciudades_20261011'
DEST = Path('/home/gerardo/Desktop/Braviestale-BG-revision')
REGIONES = {'BAL': 'Puerto Ballenar', 'ROV': 'Caleta Rovena',
            'WYN': 'Bahía Wyndmere', 'LUM': 'Lumensia',
            'SLV': 'Slevferia', 'EXT': 'Extenia', 'QAZ': 'Quazelia'}


def main():
    fichas = json.loads((DOC / 'FICHAS_Y_PROMPTS.json').read_text())
    manifest = json.loads((DOC / 'GENERADAS.json').read_text())
    errores, medidas = [], {}
    for key, record in manifest.items():
        path = ROOT / record['archivo']
        if not path.is_file():
            errores.append(key + ': falta archivo')
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            size = list(image.size)
        medidas[key] = size
        if digest != record['sha256'] or size != record['tamano']:
            errores.append(key + ': archivo difiere del registro')
    faltantes = [f['id'] + ':' + v for f in fichas
                 for v in ('dia', 'noche') if v == 'dia' or f['archivo_noche']
                 if f['id'] + ':' + v not in manifest]
    estado = dict(fondos_dia=sum(k.endswith(':dia') for k in manifest),
                  noches=sum(k.endswith(':noche') for k in manifest),
                  noches_previstas=sum(bool(f['archivo_noche']) for f in fichas),
                  correcciones=sum(len(r.get('historial', [])) for r in manifest.values()),
                  faltantes=faltantes, errores=errores,
                  integracion='pendiente de revisión del autor',
                  alcance='solo fondos; no modificar otras áreas del juego')
    (DOC / 'VERIFICACION_ENTREGA.json').write_text(json.dumps(estado, ensure_ascii=False, indent=2) + '\n')
    if errores:
        raise RuntimeError(errores)
    DEST.mkdir(exist_ok=True)
    enlace = DEST / 'fondos'
    objetivo = ROOT / 'game/images/bg/ciudades_20261011'
    if enlace.is_symlink():
        if enlace.resolve() != objetivo:
            raise RuntimeError('Enlace de fondos existente apunta a otro destino')
    elif enlace.exists():
        raise RuntimeError('La carpeta fondos ya existe: no sobrescribirla')
    else:
        enlace.symlink_to(objetivo, target_is_directory=True)
    partes = ['<!doctype html><html lang="es"><meta charset="utf-8">'
              '<meta name="viewport" content="width=device-width,initial-scale=1">'
              '<title>Braviestale · revisión de fondos</title><style>'
              'body{margin:0;background:#171a23;color:#eee;font:16px system-ui} '
              'header,main{max-width:1500px;margin:auto;padding:24px} '
              'nav{display:flex;flex-wrap:wrap;gap:14px}a{color:#f0dba3} '
              'article{margin:32px 0;border-top:1px solid #565a65;padding-top:16px} '
              '.par{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px} '
              'figure{margin:0}img{display:block;width:100%;height:auto;background:#252936} '
              'figcaption,small{color:#bac2d2}h3{margin-bottom:6px} '
              '.nota{background:#393328;padding:16px;border-left:4px solid #d2b375} '
              '@media(max-width:700px){.par{grid-template-columns:1fr}header,main{padding:14px}}'
              '</style><header><h1>Braviestale · fondos para revisión</h1>']
    partes.append(f'<p>{estado["fondos_dia"]} fondos de día/interiores · '
                  f'{estado["noches"]}/{estado["noches_previstas"]} noches · '
                  f'{estado["correcciones"]} revisiones conservando originales.</p>')
    partes.append('<p class="nota">Extenia: pendiente contrastar con la inspiración estadounidense '
                  'y revisar materiales/suelos. Quazelia: futurista. Slevferia: muy mística. '
                  'Esta tanda queda para tu revisión antes de integrarla. Los nodos propuestos '
                  'no crean rutas ni misiones nuevas.</p><nav>')
    partes.extend(f'<a href="#{reg}">{name}</a>' for reg, name in REGIONES.items())
    partes.append('</nav><p>Pulsa una imagen para verla en tamaño original. '
                  'El identificador permite indicar exactamente cuál quieres corregir.</p></header><main>')
    for reg, name in REGIONES.items():
        partes.append(f'<section id="{reg}"><h2>{name}</h2>')
        for f in (x for x in fichas if x['region'] == reg):
            nombre, nid = html.escape(f['nombre']), html.escape(f['id'])
            etiqueta = 'Nodo existente' if f['existente_en_juego'] else 'Nodo propuesto · solo arte para revisión'
            partes.append(f'<article><h3>{nombre}</h3><small>{nid} · {etiqueta}</small><div class="par">')
            for variante, titulo in [('dia', 'Interior · luz constante' if f['constante'] else 'Día'), ('noche', 'Noche')]:
                rec = manifest.get(f['id'] + ':' + variante)
                if not rec:
                    continue
                uri = 'fondos/' + html.escape(Path(rec['archivo']).name, quote=True)
                partes.append(f'<figure><a href="{uri}" target="_blank"><img src="{uri}" '
                              f'loading="lazy" alt="{nombre} · {titulo}"></a><figcaption>{titulo}'
                              f' · {html.escape(Path(rec["archivo"]).name)}</figcaption></figure>')
            partes.append('</div></article>')
        partes.append('</section>')
    partes.append('</main></html>')
    (DEST / 'index.html').write_text('\n'.join(partes), encoding='utf-8')
    (DOC / 'ESTADO_PAUSA.txt').write_text(
        f'Tanda actual para revisión de Gerardo, 11 de octubre de 2026.\n'
        f'{estado["fondos_dia"]} fondos de día/interiores, {estado["noches"]} de '
        f'{estado["noches_previstas"]} noches y {estado["correcciones"]} correcciones guardados.\n'
        'Integración pendiente de revisión del autor. Alcance: solo fondos y registros.\n'
        'No modificar otras áreas del juego: hay otros agentes trabajando.\n'
        'Galería: /home/gerardo/Desktop/Braviestale-BG-revision/index.html\n')
    print(json.dumps(estado, ensure_ascii=False))


if __name__ == '__main__':
    main()
