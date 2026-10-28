"""Un worker de baja prioridad. Render dry+cola circular+reverb periódica; v1 intacta."""
import ctypes as c
import hashlib,json,os,re,subprocess,sys,tempfile
from pathlib import Path
import mido
import numpy as np
import soundfile as sf
from plan import ROOT,DOC,ASSETS,RATE
from verify import verify_score,ffmpeg_decode,check_loop

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from renderizar import Synth


def loudness(path):
    run=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','info','-threads','1','-i',str(path),
                        '-filter_threads','1','-af','loudnorm=I=-20:TP=-3.5:LRA=11:print_format=json','-f','null','-'],
                       capture_output=True,text=True,check=True)
    return json.loads(re.findall(r'\{\s*"input_i".*?\}',run.stderr,re.S)[-1])


def synthesize(midi_path):
    synth=Synth()
    # La reverberación de la entrega se aplica después como filtro periódico.
    for name in ['fluid_synth_set_reverb_on','fluid_synth_set_chorus_on']:
        if hasattr(synth.lib,name): synth.bind(name,[c.c_void_p,c.c_int,c.c_int],c.c_int)(synth.synth,0,0)
    chunks=[]; elapsed=0.; frames=0
    for message in mido.MidiFile(midi_path):
        elapsed+=message.time; target=round(elapsed*RATE)
        chunks.extend(synth.render(target-frames)); frames=target
        if message.type in synth.handlers:
            fn,attrs=synth.handlers[message.type]
            fn(synth.synth,message.channel,*[getattr(message,a) for a in attrs])
    body=np.concatenate(chunks); tail=np.concatenate(synth.render(8*RATE))
    synth.delete(synth.synth); synth.delete_settings(synth.settings)
    n=min(len(body),len(tail)); body[:n]+=tail[:n]
    # Delays cortos y de ganancia moderada; circularidad real, sin recortar
    # el final ni forzar primer/último sample mediante una rampa.
    wet=body.copy()
    for seconds,gain in [(.043,.10),(.079,.07),(.131,.05),(.211,.035),(.307,.02)]:
        wet+=np.roll(body,round(seconds*RATE),axis=0)*gain
    return wet


def render_record(score):
    score_check=verify_score(score)
    identifier=score['id']; final=ASSETS/(identifier+'-v2.ogg')
    master=DOC/'masters'/(identifier+'-v2.flac')
    if final.exists() or master.exists(): raise RuntimeError('No sobrescribir versión existente: '+identifier)
    samples=synthesize(ROOT/score['midi']); expected=round(score['seconds']*RATE)
    assert len(samples)==expected,(identifier,len(samples),expected)
    with tempfile.TemporaryDirectory(prefix='btm-audio-v2-') as tmp:
        raw=Path(tmp)/'composicion.wav'; sf.write(raw,samples,RATE,subtype='FLOAT')
        measured=loudness(raw)
        gain_db=min(-20-float(measured['input_i']),-3.5-float(measured['input_tp']))
        samples*=10**(gain_db/20)
        seam=check_loop(samples)
        sf.write(master,samples,RATE,subtype='PCM_24')
        # El encoder recibe exactamente los frames del máster. Sin -t ni
        # loudnorm dinámico que altere el flujo a mitad del bucle.
        subprocess.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-threads','1','-i',str(master),
                        '-c:a','libvorbis','-q:a','5','-metadata','artist=Braviestale',
                        '-metadata','title='+score['title']+' v2',str(final)],check=True)
    decoded=ffmpeg_decode(final)
    assert len(decoded)==expected,(identifier,'OGG perdió/añadió muestras',len(decoded),expected)
    ogg_loop=check_loop(decoded)
    mix=loudness(final)
    assert abs(float(mix['input_i'])+20)<2.5,(identifier,mix)
    assert float(mix['input_tp'])<=-2.3,(identifier,mix)
    sections=[]
    for section in score['sections']:
        beat=score['meter'][0]*4/score['meter'][1]
        begin=round(section['start_bar']*beat*60/score['bpm_quarter']*RATE)
        finish=round((section['start_bar']+section['bars'])*beat*60/score['bpm_quarter']*RATE)
        block=decoded[begin:finish]
        assert len(block)>0 and np.isfinite(block).all()
        rms=float(np.sqrt(np.mean(block*block)))
        assert rms>.0001
        sections.append(dict(name=section['name'],start=begin/RATE,end=finish/RATE,
                             rms_dbfs=20*np.log10(rms),peak=float(np.max(np.abs(block)))))
    result=dict(id=identifier,title=score['title'],version=2,seconds=len(decoded)/RATE,
                file=str(final.relative_to(ROOT)),sha256=hashlib.sha256(final.read_bytes()).hexdigest(),
                master=str(master.relative_to(ROOT)),master_sha256=hashlib.sha256(master.read_bytes()).hexdigest(),
                midi=score['midi'],midi_sha256=score['midi_sha256'],gain_db=gain_db,loudness=mix,
                frames=expected,loop_master=seam,loop_ogg=ogg_loop,sections_audio=sections,
                musical_score=score_check,culture=score['culture'],status='corregida para revisión; sin integrar')
    (DOC/'renders'/(identifier+'-v2.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('Render completo y bucle verificado:',identifier,round(result['seconds'],2),'s',flush=True)
    return result


def main():
    # Todo hijo FFmpeg hereda nice/afinidad. Un solo render a la vez.
    os.nice(19)
    if hasattr(os,'sched_getaffinity'): os.sched_setaffinity(0,{max(os.sched_getaffinity(0))})
    for p in [ASSETS,DOC/'masters',DOC/'renders']: p.mkdir(parents=True,exist_ok=True)
    entries=json.loads((DOC/'CATALOGO_PARTITURAS_V2.json').read_text())
    # Las islas quedan al final para dar tiempo a confirmar sus referencias.
    entries.sort(key=lambda r:r['id'] in {'ballenar_port','rovena_tide','wyndmere_bay'})
    records=[]
    for entry in entries:
        existing=DOC/'renders'/(entry['id']+'-v2.json')
        if existing.exists():
            r=json.loads(existing.read_text()); assert hashlib.sha256((ROOT/r['file']).read_bytes()).hexdigest()==r['sha256']
            records.append(r); continue
        score=json.loads((DOC/'scores'/(entry['id']+'-v2.json')).read_text())
        records.append(render_record(score))
        (DOC/'RENDERES_V2.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    print('Tanda v2 terminada:',len(records),'canciones',flush=True)


if __name__=='__main__': main()
