"""Publicar SOLO las maquetas verificadas y su historial en el visor local.

No registra canciones en Ren'Py. No elimina ni sobrescribe audio/MIDI.
Ejecutar después de render.py: requiere los catorce resultados completos.
"""
import hashlib
import html
import json
import os
from pathlib import Path
import sys

import numpy as np
import soundfile as sf

from plan import ROOT, DOC, RATE, PIECES
from verify import verify_score, ffmpeg_decode, check_loop

BASE = ROOT / 'docs/audio_ampliacion_20261011'
PLAYER = Path('/home/gerardo/Desktop/Braviestale-Audio-revision-20261011')
PREFIX = 'game/audio/ampliacion_20261011/'
LABELS = {'A':'Presentación', 'B':'Respuesta', 'C':'Contraste', 'Avar':'Variación A',
          'Bvar':'Variación B', 'D':'Desarrollo', 'Solo':'Segundo timbre',
          'Return':'Retorno', 'Link':'Enlace al inicio'}


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def url(path):
    assert path.startswith(PREFIX)
    return 'audio/' + path[len(PREFIX):]


def time_label(seconds):
    seconds = round(seconds)
    return f'{seconds // 60}:{seconds % 60:02d}'


def main():
    os.nice(19)
    if hasattr(os, 'sched_getaffinity'):
        os.sched_setaffinity(0, {max(os.sched_getaffinity(0))})
    version_state = read(BASE/'ESTADO_VERSIONES.json') if (BASE/'ESTADO_VERSIONES.json').exists() else {}
    integrada = bool(version_state.get('integrada'))
    renders = {r['id']:r for r in read(DOC/'RENDERES_V3.json')}
    previous = {r['id']:r for r in read(BASE/'v2/RENDERES_V2.json')}
    originals = read(BASE/'v2/version_previa/MANIFIESTO.json')
    old = {r['id']:r for r in originals}
    old_scores = {r['id']:r for r in read(BASE/'v2/version_previa/PARTITURAS.json')}
    assert len(renders) == 14 and set(renders) == {s['id'] for s in PIECES}
    assert (PLAYER/'audio').resolve() == ROOT/'game/audio/ampliacion_20261011'
    assert 'braviestale-audio-ampliacion-20261011' in (PLAYER/'index.html').read_text()

    conservation = []
    for row in read(BASE/'v2/CONSERVACION_V1.json'):
        path = Path(row.get('copia',row['original']))
        assert digest(path) == row['sha256'], ('V1 alterada',str(path))
        conservation.append({'file':str(path), 'sha256':row['sha256'], 'result':'intacta'})
    # Los efectos/ambientes originales del encargo también se mantienen.
    for r in originals:
        if r['categoria'] != 'music':
            assert digest(ROOT/r['archivo']) == r['sha256']
            conservation.append({'file':r['archivo'],'sha256':r['sha256'],'result':'intacta'})
    for r in previous.values():
        for key,hashkey in [('file','sha256'),('midi','midi_sha256'),('master','master_sha256')]:
            assert digest(ROOT/r[key]) == r[hashkey], ('V2 alterada',r[key])
            conservation.append({'file':r[key],'sha256':r[hashkey],'result':'intacta'})
    game_baseline = []
    for r in read(BASE/'AUDITORIA.json')['archivos']:
        same = digest(ROOT/r['archivo']) == r['sha256']
        game_baseline.append({'file':r['archivo'],'baseline_sha256':r['sha256'],
                              'current_sha256':digest(ROOT/r['archivo']),'unchanged':same})
    # Avisar de una diferencia concurrente sin atribuirla a este encargo.
    changed = [r['file'] for r in game_baseline if not r['unchanged']]

    preview_dir = ROOT/'game/audio/ampliacion_20261011/revision/v3'
    preview_dir.mkdir(parents=True,exist_ok=True)
    final_checks = []
    catalog = []
    for spec in PIECES:
        identifier = spec['id']; r = renders[identifier]; prior = previous[identifier]
        score = read(DOC/'scores'/(identifier+'-v3.json'))
        assert digest(ROOT/r['file']) == r['sha256']
        assert digest(ROOT/r['midi']) == r['midi_sha256']
        assert digest(ROOT/r['master']) == r['master_sha256']
        musical = verify_score(score)
        # Releer TODO el OGG final, no confiar sólo en el resultado del render.
        pcm = ffmpeg_decode(ROOT/r['file'])
        assert len(pcm) == r['frames'] and np.isfinite(pcm).all()
        loop = check_loop(pcm)
        beat = spec['meter'][0]*4/spec['meter'][1]
        bar_seconds = beat*60/spec['bpm']
        section_review = []
        for section in r['sections_audio']:
            begin = round(section['start']*RATE)
            finish = min(len(pcm),round(section['end']*RATE))
            block = pcm[begin:finish]
            assert len(block) and np.max(np.abs(block)) < .9
            assert np.sqrt(np.mean(block*block)) > .0001
            section_review.append({'name':section['name'],'start':section['start'],
                                   'end':section['end'],'all_samples_checked':len(block)})
        # Prueba audible: dos compases del final + dos del principio del
        # MISMO archivo decodificado, sin fundido ni modificar la unión.
        n = round(2*bar_seconds*RATE)
        preview = preview_dir/(identifier+'-union-v3.wav')
        if not preview.exists():
            sf.write(preview,np.concatenate([pcm[-n:],pcm[:n]]),RATE,subtype='PCM_16')
        final_checks.append({'id':identifier,'full_pcm_frames':len(pcm),
                             'score':musical,'sections':section_review,'loop':loop,
                             'preview':str(preview.relative_to(ROOT)),
                             'preview_sha256':digest(preview)})
        catalog.append({'id':identifier,'titulo':r['title'],'categoria':'music',
                        'archivo':r['file'],'segundos':r['seconds'],'sha256':r['sha256'],
                        'loop':True,'uso':r['culture'],'fuente_midi':r['midi'],
                        'origen':'Composición MIDI original; render local FluidR3 GM',
                        'estado':'V3 aplicada en JH; versiones anteriores conservadas' if integrada else 'maqueta v3 corregida para revisión; no integrada',
                        'version':3,'integrada_jh':integrada,'historial':[
                            {'version':1,'archivo':old[identifier]['archivo'],
                             'segundos':old[identifier]['segundos'],'sha256':old[identifier]['sha256']},
                            {'version':2,'archivo':prior['file'],'segundos':prior['seconds'],
                             'sha256':prior['sha256'],'estado':'intermedia conservada; anterior a revisión final del registro'}],
                        'union':str(preview.relative_to(ROOT)),
                        'secciones':r['sections_audio'],'compas':spec['meter'],
                        'bpm_negras':spec['bpm'],'compases':score['bars']})
        print('Revisión completa para publicación:',identifier,flush=True)

    manifest = catalog + [r for r in originals if r['categoria'] != 'music']
    write(DOC/'CONSERVACION_VERSIONES.json',conservation)
    write(DOC/'COMPARACION_AUDIO_PREEXISTENTE.json',game_baseline)
    write(DOC/'VERIFICACION_FINAL.json',final_checks)
    write(DOC/'CATALOGO_V3.json',catalog)
    write(BASE/'MANIFIESTO.json',manifest)
    write(BASE/'ESTADO_VERSIONES.json',{
        'version_actual':3,'integrada':integrada,'integracion':version_state.get('integracion'), 'catalogo':'v3/CATALOGO_V3.json',
        'verificacion':'v3/VERIFICACION_FINAL.json','generador':'tools/audio_ampliacion_20261011/v3',
        'historico_v1':['PARTITURAS.json','RENDERES.json','VERIFICACION.json','midi/','v2/version_previa/'],
        'historico_v2':'v2/','audios':['music/*-v1.ogg','music/v2/*-v2.ogg','music/v3/*-v3.ogg'],
        'otros_audios_cambiados_desde_auditoria':changed})

    esc = html.escape
    cards = []
    for r in catalog:
        old_score = old_scores[r['id']]
        intermediate = read(BASE/'v2/scores'/(r['id']+'-v2.json'))
        data = [{'v':3,'src':url(r['archivo']),'s':r['segundos'],
                 't':r['titulo'],'d':r['uso'],'m':r['compas'],'bpm':r['bpm_negras'],'bars':r['compases']},
                {'v':2,'src':url(previous[r['id']]['file']),'s':previous[r['id']]['seconds'],
                 't':intermediate['title'],'d':intermediate['culture'],'m':intermediate['meter'],
                 'bpm':intermediate['bpm_quarter'],'bars':intermediate['bars']},
                {'v':1,'src':url(old[r['id']]['archivo']),'s':old[r['id']]['segundos'],
                 't':old[r['id']]['titulo'],'d':old[r['id']]['uso'],'m':old_score['compas'],
                 'bpm':old_score['bpm'],'bars':old_score['compases']}]
        buttons = ''.join(f'<button type="button" class="seek" data-time="{s["start"]:.6f}">{esc(LABELS[s["name"]])} · {time_label(s["start"])}</button>' for s in r['secciones'])
        cards.append(f'''<article class="song" data-id="{r['id']}" data-versions='{esc(json.dumps(data))}'>
<h3>{esc(r['titulo'])}</h3><p class="meta">V3 · {time_label(r['segundos'])} · {r['compas'][0]}/{r['compas'][1]} · ♩ = {r['bpm_negras']} · {r['compases']} compases</p>
<p class="description">{esc(r['uso'])}</p><div class="controls"><label>Versión <select aria-label="Versión de {esc(r['titulo'])}"><option value="3">V3 corregida</option><option value="2">V2 intermedia conservada</option><option value="1">V1 original conservada</option></select></label><label><input type="checkbox" class="loop" checked> Repetir bucle</label></div>
<p><button type="button" class="load-play">Cargar y escuchar</button></p><audio class="main-audio" controls preload="none" loop data-src="{url(r['archivo'])}"></audio><p class="play-state" aria-live="polite">Carga esta canción para activar los controles.</p>
<div class="sections">{buttons}</div><p><a class="download" href="{url(r['archivo'])}" download>Descargar esta versión</a></p>
<details><summary>Escuchar unión final → inicio · V3</summary><p>Dos compases finales seguidos de los dos iniciales; sin fundido añadido.</p><audio controls preload="none" src="{url(r['union'])}"></audio></details>
</article>''')
    extras = []
    for category,label in [('ambience','Ambientes conservados'),('sfx','Efectos conservados')]:
        rows = []
        for r in manifest:
            if r['categoria'] != category: continue
            rows.append(f'<article><h3>{esc(r["titulo"])}</h3><small>V1 · {r["segundos"]:.1f} s</small><p>{esc(r["uso"])}</p><audio controls preload="none" src="{url(r["archivo"])}"></audio><a href="{url(r["archivo"])}" download>Descargar</a></article>')
        extras.append(f'<section id="{category}"><h2>{label}</h2>'+''.join(rows)+'</section>')
    total_minutes = sum(r['segundos'] for r in catalog)/60
    estado_visibilidad = 'V3 aplicada en JH por autorización del autor; V1 y V2 conservadas.' if integrada else 'No están integradas en el juego.'
    header = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="generator" content="braviestale-audio-ampliacion-20261011"><title>Braviestale · música corregida V3</title>
<style>body{{margin:0;background:#161d28;color:#edf1f8;font:16px/1.5 system-ui}}main{{max-width:1100px;margin:auto;padding:24px}}h1{{line-height:1.15}}a{{color:#f0d394}}nav,.controls,.sections{{display:flex;gap:12px;flex-wrap:wrap}}article{{border:1px solid #48566a;border-radius:12px;margin:20px 0;padding:20px;background:#1e2734}}h3{{margin:0}}small,.meta{{color:#bbcada}}audio{{width:100%;margin:12px 0}}.nota{{background:#29372f;padding:16px;border-left:4px solid #b9d6ab}}button,select{{background:#3c4d64;color:white;border:1px solid #8291a3;border-radius:6px;padding:8px;font:inherit}}button:disabled{{opacity:.4}}.sections button{{font-size:14px}}.play-state{{font-size:14px;min-height:1.5em;color:#b9d6ab}}summary{{cursor:pointer}}@media(max-width:600px){{main{{padding:12px}}article{{padding:14px}}}}</style></head><body><main>
<h1>Braviestale · música corregida</h1><p>14 canciones V3 · {total_minutes:.2f} minutos · versiones V1 y V2 conservadas.</p>
<p class="nota">Composiciones originales. Pulso compartido, frases sin estirar, armonía común entre pistas y cierre por grado conjunto. {estado_visibilidad} Los 28 efectos y 6 ambientes conservan sus versiones anteriores.</p>
<p>Pulsa «Cargar y escuchar» o una sección. Sólo se carga la canción elegida, completa, para mostrar la duración exacta y permitir saltos. El selector permite comparar versiones; sólo suena un audio a la vez. Las secciones corresponden a V3.</p>
<nav><a href="#music">Canciones</a><a href="#ambience">Ambientes</a><a href="#sfx">Efectos</a><a href="INFORME_CAMBIOS_V3.txt">Informe y duraciones</a><button type="button" id="stop">Detener todo</button></nav><section id="music"><h2>Canciones · V3</h2>'''
    script = '''<script>
const players=[...document.querySelectorAll('audio')];
players.forEach(p=>p.addEventListener('play',()=>players.forEach(q=>{if(q!==p)q.pause()})));
document.querySelector('#stop').onclick=()=>players.forEach(p=>p.pause());
const fmt=s=>{const n=Math.round(s);return Math.floor(n/60)+':'+String(n%60).padStart(2,'0');};
document.querySelectorAll('.song').forEach(card=>{
 const versions=JSON.parse(card.dataset.versions), audio=card.querySelector('.main-audio'), select=card.querySelector('select'), state=card.querySelector('.play-state');
 let objectUrl=null, loading=null;
 const load=()=>{
  if(audio.readyState>=1&&objectUrl)return Promise.resolve();
  if(loading)return loading;
  select.disabled=true;state.textContent='Cargando la canción completa…';
  loading=fetch(audio.dataset.src).then(r=>{if(!r.ok)throw new Error('audio no disponible');return r.blob();}).then(blob=>new Promise((resolve,reject)=>{
   objectUrl=URL.createObjectURL(blob);
   audio.addEventListener('loadedmetadata',resolve,{once:true});
   audio.addEventListener('error',reject,{once:true});
   audio.src=objectUrl;audio.load();
  })).finally(()=>{loading=null;select.disabled=false;});return loading;
 };
 const start=async position=>{try{await load();audio.currentTime=position;await audio.play();}catch(e){state.textContent='No se pudo cargar o reproducir. Inténtalo desde el enlace local.';}};
 card.querySelector('.load-play').onclick=()=>start(audio.currentTime||0);
select.onchange=()=>{const v=versions.find(v=>v.v===Number(select.value));audio.pause();audio.removeAttribute('src');audio.load();if(objectUrl)URL.revokeObjectURL(objectUrl);objectUrl=null;audio.dataset.src=v.src;card.querySelector('h3').textContent=v.t;card.querySelector('.description').textContent=v.d;card.querySelector('.meta').textContent='V'+v.v+' · '+fmt(v.s)+' · '+v.m.join('/')+' · ♩ = '+v.bpm+' · '+v.bars+' compases';card.querySelector('.download').href=v.src;card.querySelectorAll('.seek').forEach(b=>b.disabled=v.v!==3);state.textContent='Carga esta versión para escuchar.';};
 card.querySelector('.loop').onchange=e=>audio.loop=e.target.checked;
 card.querySelectorAll('.seek').forEach(button=>button.onclick=()=>start(Number(button.dataset.time)));
 audio.ontimeupdate=()=>state.textContent=fmt(audio.currentTime)+' / '+(Number.isFinite(audio.duration)?fmt(audio.duration):'—')+(audio.loop?' · bucle activado':'');
 audio.onerror=()=>state.textContent='No se pudo cargar el audio. Abre este visor desde su enlace local.';
});</script></main></body></html>'''
    (PLAYER/'index.html').write_text(header+''.join(cards)+'</section>'+''.join(extras)+script)
    write(PLAYER/'catalogo-v3.json',catalog)

    lines = [
        'BRAVIESTALE — CORRECCIÓN MUSICAL V3 — 12 octubre 2026 UTC',
        '14 canciones completas. '+('V3 aplicada en JH; integración documentada en integracion_20261012/ENTREGA.txt.' if integrada else 'Para revisión, sin integración al juego.'), '',
        'CAUSA REAL DE V1',
        'No había deriva del reloj MIDI. Las melodías se estiraban/comprimían por porcentajes de frase, mientras el acompañamiento seguía su cuadrícula. Además, 51 de 120 comienzos de frase consultaban una armonía diferente de la que sonaba; 28 notas ancla quedaban fuera del acorde real.',
        'Respuestas colocadas en porcentajes arbitrarios y pads de ataque lento con notas breves contribuían a la sensación de instrumentos extraviados. El OGG de Secta perdía 1472 muestras al decodificar; es una discontinuidad distinta del problema compositivo. El diagnóstico previo conserva todos los datos.', '',
        'QUÉ CAMBIÓ',
        'V2: reescritura de las 14 partituras. Un tempo y un plan armónico por canción alimentan TODAS las voces. Células rítmicas explícitas, sin escalado de duración; ataques en cuadrícula de corcheas/semicorcheas. Articulación separada del pulso.',
        '6/8 tiene apoyo 3+3; 3/4 tiene apoyo de vals; 5/4 tiene apoyo 3+2. Entradas de segunda voz por frases de cuatro compases y cambios en límites de compás. Los timbres lentos sólo sostienen; melodías y respuestas usan ataques definidos.',
        'Entre cinco y nueve secciones: presentación, respuesta, contraste menos denso, variaciones, desarrollo/segundo timbre cuando corresponde, retorno y enlace. No se ha concatenado o repetido un clip para rellenar cuatro minutos. Las recapitulaciones y algunas repeticiones internas son deliberadas; no se promete ausencia total de repetición musical.',
        'V3: al revisar el cierre se detectó que doce melodías resolvían con un salto de registro de 10/11 semitonos. Se baja la última nota de esas doce una octava. Ahora las catorce resuelven por 1/2 semitonos; Secta y Miasma ya tenían vecina frigia correcta. Todo el resto del material y las velocidades se conserva idéntico a V2.',
        'Mezcla: ganancia constante, sin normalización dinámica durante la canción. Cola y reverberación periódicas para el bucle. Máster FLAC24 y OGG Vorbis Q5 estéreo, 44,1 kHz. Se eliminó el recorte temporal del encoder que coincidía con la pérdida de muestras de V1; no se atribuye la causa interna del codec sin evidencia.', '',
        'IDENTIDAD Y FUENTES',
        'Slevferia es el hogar élfico canónico según docs/arte/BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md y la wiki de regiones. No se halló una región llamada «Ocelfo»: la asociación es una inferencia de transcripción pendiente de confirmación, no canon nuevo.',
        'El Prelude de Final Fantasy I es la referencia conceptual indicada por el autor: textura de arpa/arpegios, no copia de melodía, armonía ni grabación. No se descargó ni usó una grabación ajena.',
        'Extenia: nombre confirmado; jazz clásico contenido con piano, clarinete, contrabajo y trompeta apagada, pulso recto/riguroso. No se inventa un período histórico concreto.',
        'Islas: tools/historias_ciudades/nombres_regionales.json documenta ROV=España, WYN=Francia y BAL=Europa costera/tradición ibérica. Es un perfil de nombres, NO una confirmación completa de la geografía cultural. Se usan como indicios: guitarra española en Rovena, acordeón/vals en Wyndmere y guitarras costeras ibéricas en Ballenar. El país preciso de Ballenar sigue sin estar documentado; no se asigna uno por suposición.',
        'Las progresiones y motivos están escritos por canción. Sólo Continente Olvidado incluye una breve transformación de dos compases del motivo propio Hogar; no se reutiliza constantemente la progresión principal del juego.',
        'La investigación externa con Brave no pudo completarse: la navegación de búsqueda fue rechazada por la política del navegador. No se eludió ese rechazo; la composición usa las fuentes locales y las referencias del autor.', '',
        'DURACIONES / FORMA / PULSO',
    ]
    for r in catalog:
        lines.append(f'{r["titulo"]}: {time_label(r["segundos"])} ({r["segundos"]:.3f} s); {r["compases"]} compases; {r["compas"][0]}/{r["compas"][1]}; negra={r["bpm_negras"]}.')
        lines.append('  '+ ' → '.join(LABELS[s['name']] for s in r['secciones']))
    lines += ['',f'Total: {total_minutes:.2f} minutos; rango 3:43–4:07.', '',
              'VERIFICACIÓN COMPLETA Y LÍMITES',
              'Se recorren las 14 partituras de principio a fin: 1400 compases, 23898 ataques MIDI y 3181 anclajes melódicos. Un único tempo, compás y reloj; todas las pistas terminan en el mismo tick; 0 ataques fuera de cuadrícula y 0 diferencias de acorde en los eventos estructurales auditados.',
              'Se revisan tonalidad de anclajes, células rítmicas, entradas de voces, agrupación del bajo, secciones y cadencias. Las notas de paso melódicas no tienen que pertenecer al acorde; no se confunde consonancia de todos los sonidos con coherencia armónica.',
              'Se decodifican y comprueban los 55.16 minutos completos, además de todos los bloques de sección: muestras finitas, niveles, ausencia de huecos añadidos y número EXACTO de frames esperado. Se vuelve a leer el OGG final antes de publicar. Picos y LUFS constan por canción en RENDERES_V3.json.',
              'La unión se verifica tanto musicalmente (acorde final, tónica inicial, resolución por grado conjunto) como en el PCM (salto entre muestras comparado con diferencias naturales). El visor ofrece catorce muestras de dos compases finales unidos a dos iniciales sin fundido para escucharla.',
              'Prueba del reproductor en Brave: el servidor general 8765 ignoraba Range (respondía 200), causando duración estimada incorrecta y salto fallido. El acceso a un servidor nuevo en 8768 fue rechazado por la política del navegador; ese servidor se detuvo y no se usa. Se conserva el origen autorizado 8765: el visor descarga COMPLETA sólo la canción elegida a un Blob local antes de activar controles y saltos. No se modifica el servidor de mapas ni se elude el rechazo del puerto nuevo.',
              'Esto es revisión de partitura completa y análisis del audio completo, no una afirmación de escucha humana de cada minuto. La valoración artística por el autor y la escucha/prueba dentro de RenPy quedan pendientes. Un archivo técnicamente correcto no certifica por sí solo que el arreglo le guste al autor.', '',
              'CONSERVACIÓN / ALCANCE',
              f'{len(conservation)} archivos previos y respaldos comprobados mediante SHA-256: V1 intacta, V2 intacta, 28 SFX y 6 ambientes intactos. No se borró ninguna versión.',
              f'{len(game_baseline)-len(changed)} de {len(game_baseline)} audios preexistentes coinciden con la auditoría previa. Diferencias concurrentes: '+(', '.join(changed) if changed else 'ninguna.'),
              'V1 conserva nombres y rutas originales *-v1. V2 queda en music/v2, y V3 en music/v3. Partituras, másteres, renderes y generadores se conservan por versión. Los catálogos V1 históricos quedan explícitamente marcados en ESTADO_VERSIONES.json; MANIFIESTO.json y el reproductor apuntan a V3 e incluyen historial.',
              'Un solo worker, nice 19 y afinidad a un núcleo; FFmpeg hereda la prioridad. '+('La integración posterior autorizada en JH se documenta por separado en integracion_20261012/ENTREGA.txt; no se reconstruyeron demos.' if integrada else 'No se modificaron scripts de combate, escenas, mapas ni registro de música para integrar estas maquetas. No se reconstruyeron demos.'), '',
              'ARCHIVOS DE REFERENCIA',
              'tools/audio_ampliacion_20261011/v3/{plan,compose,verify,render,publish}.py. player_server.py conserva la propuesta descartada; no se necesita ni se ejecuta.',
              'docs/audio_ampliacion_20261011/v3/{CATALOGO_V3,RENDERES_V3,VERIFICACION_FINAL,CONSERVACION_VERSIONES,COMPARACION_AUDIO_PREEXISTENTE}.json',
              'docs/audio_ampliacion_20261011/ESTADO_VERSIONES.json',
              'Reproductor: http://127.0.0.1:8765/audio-revision-20261011/',
              'Banco de instrumentos: FluidR3 GM. Licencia: game/docs_audio/FLUIDR3_GM_CREDITOS_LICENCIA.txt.',
              'Los previews de unión son material de revisión, no nuevos temas del juego.']
    report = '\n'.join(lines)+'\n'
    (DOC/'INFORME_CAMBIOS_V3.txt').write_text(report)
    (PLAYER/'INFORME_CAMBIOS_V3.txt').write_text(report)
    (BASE/'ENTREGA.txt').write_text(report)
    readme = ('Braviestale — música corregida V3 para revisar.\n14 canciones, '+f'{total_minutes:.2f} minutos.\n'
              'V1 y V2 conservadas; selector por canción, saltos de sección y muestra final→inicio.\n' +
              ('V3 integrada en JH. SFX y ambientes sin cambios.\n' if integrada else 'No integrada en el juego. SFX y ambientes sin cambios.\n') +
              'Informe: INFORME_CAMBIOS_V3.txt\nReproductor: http://127.0.0.1:8765/audio-revision-20261011/\n'
              'Sólo se carga la canción seleccionada, completa, antes de permitir saltos y mostrar su duración.\n')
    (PLAYER/'LEEME.txt').write_text(readme)
    print('Visor/catálogo publicados: V3, 14 canciones; ninguna versión borrada.',flush=True)


if __name__ == '__main__':
    main()
