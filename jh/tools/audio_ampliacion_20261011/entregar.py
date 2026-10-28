"""Verifica audio decodificado y prepara reproductor separado; no integra al juego."""
import hashlib
import html
import json
import re
import shutil
import subprocess
from pathlib import Path
import mido
import numpy as np
import soundfile as sf
from specs import ROOT,DOC,ASSETS,RATE,MUSIC,SFX,AMBIENCE


def meter(path):
    completed=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','info','-i',str(path),
                              '-af','loudnorm=I=-20:TP=-3:LRA=11:print_format=json','-f','null','-'],
                             capture_output=True,text=True,check=True)
    return json.loads(re.findall(r'\{\s*"input_i".*?\}',completed.stderr,re.S)[-1])


def validate(record):
    path=ROOT/record['archivo']; samples,rate=sf.read(path,always_2d=True)
    assert rate==RATE and samples.shape[1]==2,(path,rate,samples.shape)
    assert len(samples)>0 and np.isfinite(samples).all(),path
    peak=np.max(np.abs(samples)); rms=np.sqrt(np.mean(samples*samples))
    assert .00005<rms and peak<.82,(path,rms,peak)
    duration=len(samples)/rate
    assert abs(duration-record['segundos'])<.05,(path,duration,record['segundos'])
    seam=float(np.max(np.abs(samples[0]-samples[-1])))
    if record['loop']: assert seam<.02,(path,'costura',seam)
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest==record['sha256'],path
    info=sf.info(path)
    checks=dict(id=record['id'],categoria=record['categoria'],archivo=record['archivo'],bytes=path.stat().st_size,
                duracion=round(duration,4),formato=info.format,subtipo=info.subtype,
                pico_dbfs=round(20*np.log10(peak),3),rms_dbfs=round(20*np.log10(rms),3),
                diferencia_costura=round(seam,7),sha256=digest)
    if record['categoria'] in {'music','ambience'}:
        stats=meter(path); integrated=float(stats['input_i']); true_peak=float(stats['input_tp'])
        desired=-20 if record['categoria']=='music' else -30
        assert abs(integrated-desired)<1.5,(path,'lufs',integrated)
        assert true_peak<-1.9,(path,'true_peak',true_peak)
        checks.update(lufs=integrated,pico_real_db=true_peak,rango_loudness=float(stats['input_lra']))
    return checks


def main():
    music=json.loads((DOC/'RENDERES.json').read_text())
    fx=json.loads((DOC/'EFECTOS.json').read_text())
    assert len(music)==len(MUSIC) and len(fx)==len(SFX)+len(AMBIENCE)
    specs={s['id']:s for s in MUSIC}; records=[]
    for r in music:
        spec=specs[r['id']]
        records.append(dict(id=r['id'],titulo=spec['title'],categoria='music',archivo=r['ogg'],
                            segundos=r['segundos'],sha256=r['sha256'],loop=True,uso=spec['purpose'],
                            fuente_midi=r['archivo'],origen='Composicion MIDI original; render local FluidR3 GM',
                            estado='maqueta instrumental para escucha; no integrada'))
    for r in fx:
        records.append(dict(r,loop=r['categoria']=='ambience',estado='prototipo procedural para escucha; no integrado'))
    checks=[]
    for r in records:
        checks.append(validate(r)); print('Verificado',r['id'],flush=True)
    assert len({r['sha256'] for r in records})==len(records),'Audios repetidos'
    # Verificar pistas MIDI y pares note_on/off de todas las nuevas canciones.
    for r in music:
        mf=mido.MidiFile(ROOT/r['archivo']); active={}
        for message in mido.merge_tracks(mf.tracks):
            if message.type not in {'note_on','note_off'}: continue
            key=(message.channel,message.note)
            if message.type=='note_on' and message.velocity>0: active[key]=active.get(key,0)+1
            else:
                assert active.get(key,0)>0,('note_off huerfano',r['id'],key)
                active[key]-=1
        assert not any(active.values()),('notas colgadas',r['id'])
    audit=json.loads((DOC/'AUDITORIA.json').read_text())
    own_fix=json.loads((DOC/'CORRECCION_AUDIO_EXISTENTE.json').read_text()) if (DOC/'CORRECCION_AUDIO_EXISTENTE.json').exists() else None
    expected=dict(audit['referencias_codigo_sha256'])
    if own_fix: expected[own_fix['archivo']]=own_fix['despues_sha256']
    # Nunca restaurar una modificación ajena: solo señalar diferencias concurrentes.
    concurrent=[p for p,sha in expected.items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=sha]
    originals_changed=[r['archivo'] for r in audit['archivos'] if not (ROOT/r['archivo']).is_file() or hashlib.sha256((ROOT/r['archivo']).read_bytes()).hexdigest()!=r['sha256']]
    report=dict(musica=len(music),efectos=len(SFX),ambientes=len(AMBIENCE),minutos_musica=round(sum(r['segundos'] for r in music)/60,2),
                bytes_totales=sum(x['bytes'] for x in checks),verificaciones=checks,
                audios_originales_modificados=originals_changed,archivos_codigo_con_cambios_concurrentes=concurrent,
                correccion_audio_existente=own_fix,
                escucha_perceptual='Pendiente del autor; métricas/partituras no sustituyen escucha.',
                renpy='Sin registro ni activación. Prueba de reproducción en contexto pendiente de integración.',
                resultado='PASS de archivos, mezcla, duración, bucles, notas MIDI y ausencia de duplicados.')
    (DOC/'VERIFICACION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    (DOC/'MANIFIESTO.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    gallery=Path('/home/gerardo/Desktop/Braviestale-Audio-revision-20261011')
    gallery.mkdir(exist_ok=True)
    link=gallery/'audio'
    if link.is_symlink(): assert link.resolve()==ASSETS
    elif link.exists(): raise RuntimeError('No sobrescribir carpeta ajena: '+str(link))
    else: link.symlink_to(ASSETS,target_is_directory=True)
    target=gallery/'index.html'
    if target.exists(): assert 'braviestale-audio-ampliacion-20261011' in target.read_text()
    pieces=['<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
            '<meta name="generator" content="braviestale-audio-ampliacion-20261011"><title>Braviestale · escuchar audio nuevo</title>',
            '<style>body{margin:0;background:#181d26;color:#eee;font:16px system-ui}main{max-width:1100px;margin:auto;padding:24px}a{color:#f0d394}nav{display:flex;gap:18px;flex-wrap:wrap}article{border:1px solid #48535f;border-radius:10px;margin:18px 0;padding:18px}h3{margin-top:0}small{color:#b9c6d6}audio{width:100%;margin:12px 0}.nota{background:#303936;padding:16px;border-left:4px solid #b9d6ab}button{background:#465263;color:white;border:0;border-radius:5px;padding:9px;font:inherit}@media(max-width:600px){main{padding:14px}}</style>',
            '<main><h1>Braviestale · música y efectos para escuchar</h1>',
            f'<p>{len(music)} canciones · {len(SFX)} efectos · {len(AMBIENCE)} ambientes · {report["minutos_musica"]} minutos de música nueva.</p>',
            '<p class="nota">Maquetas instrumentales originales y prototipos de efectos. No están activos en el juego. Música MIDI renderizada con FluidR3 GM; efectos/ambientes sintetizados. Escúchalos para decidir timbres y carácter antes de integrarlos. El puente conserva silencio, lluvia suave y gotera cada 90 segundos.</p>',
            '<nav><a href="#music">Canciones</a><a href="#ambience">Ambientes</a><a href="#sfx">Efectos</a><button id="stop">Detener todo</button></nav>']
    for category,title in [('music','Canciones'),('ambience','Ambientes'),('sfx','Efectos')]:
        pieces.append(f'<section id="{category}"><h2>{title}</h2>')
        for r in (x for x in records if x['categoria']==category):
            file=ROOT/r['archivo']; uri='audio/'+str(file.relative_to(ASSETS))
            pieces.extend([f'<article><h3>{html.escape(r["titulo"])}</h3><small>{r["id"]} · {r["segundos"]:.1f} s · '+('Bucle' if r['loop'] else 'Una vez')+'</small>',
                '<p>'+html.escape(r['uso'])+'</p>',f'<audio controls preload="none" src="{uri}"></audio>',
                f'<a href="{uri}" download>Descargar audio</a></article>'])
        pieces.append('</section>')
    pieces.append('<script>const players=[...document.querySelectorAll("audio")];players.forEach(p=>p.addEventListener("play",()=>players.forEach(q=>{if(q!==p)q.pause()})));document.querySelector("#stop").onclick=()=>players.forEach(p=>p.pause());</script></main></html>')
    target.write_text('\n'.join(pieces),encoding='utf-8')
    shutil.copy2(ROOT/'game/docs_audio/FLUIDR3_GM_CREDITOS_LICENCIA.txt',DOC/'FLUIDR3_GM_CREDITOS_LICENCIA.txt')
    summary=(f'Braviestale · audio nuevo para revisión, 11 octubre 2026.\n\n'
             f'{len(music)} composiciones originales, {len(SFX)} SFX y {len(AMBIENCE)} ambientes.\n'
             f'{report["minutos_musica"]} minutos de música; {report["bytes_totales"]/1048576:.2f} MiB de audio.\n'
             'Música: OGG Vorbis estéreo 44,1 kHz, aproximadamente -20 LUFS.\n'
             'Ambientes: OGG, aproximadamente -30 LUFS. SFX: PCM16 WAV, pico -9 dBFS.\n'
             'Fuentes: partituras MIDI originales con cuatro secciones y arreglos diferentes.\n'
             'Banco: FluidR3 GM, misma base que la banda sonora previa; licencia adjunta.\n'
             'Efectos: síntesis procedural propia, sin grabaciones externas.\n\n'
             'Verificación técnica aprobada. Escucha del autor y prueba RenPy en contexto pendientes.\n'
             'Canciones/SFX nuevos sin registro ni activación. Combate, viajes y demos no editados por esta tarea.\n'+
             ('Selector de SFX existente corregido: seis elementos españoles mapean a claves inglesas del catálogo.\n' if own_fix else '')+
             f'Reproductor: {target}\n'
             'Auditoría: AUDITORIA.json. Recursos/propuestas: MANIFIESTO.json. Métricas: VERIFICACION.json.\n')
    (DOC/'ENTREGA.txt').write_text(summary)
    (gallery/'LEEME.txt').write_text(summary)
    print(json.dumps({k:report[k] for k in ['musica','efectos','ambientes','minutos_musica','bytes_totales','audios_originales_modificados','archivos_codigo_con_cambios_concurrentes']},ensure_ascii=False))


if __name__=='__main__': main()
