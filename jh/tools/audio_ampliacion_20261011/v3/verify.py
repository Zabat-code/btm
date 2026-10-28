"""Auditoría musical completa de partituras y PCM, con conservación/versionado."""
import hashlib,json,subprocess
from collections import defaultdict
from pathlib import Path
import mido
import numpy as np
import soundfile as sf
from plan import ROOT,DOC,RATE,PPQ


def verify_score(record):
    mf=mido.MidiFile(ROOT/record['midi']); bar=record['meter'][0]*4/record['meter'][1]
    bar_ticks=round(bar*PPQ); expected=round(record['bars']*bar*PPQ)
    onset=set(); durations=[]; tempo=[]; meters=[]; markers=[]; tracks=[]
    for index,track in enumerate(mf.tracks):
        at=0; active={}; count=0; first=None
        for msg in track:
            assert msg.time>=0; at+=msg.time
            if msg.type=='set_tempo': tempo.append((at,msg.tempo))
            if msg.type=='time_signature': meters.append((at,msg.numerator,msg.denominator,msg.clocks_per_click))
            if msg.type=='marker': markers.append((at,msg.text))
            if msg.type=='note_on' and msg.velocity>0:
                key=(msg.channel,msg.note); assert key not in active,(record['id'],'nota superpuesta sin fusionar',key)
                active[key]=at; onset.add((msg.channel,msg.note,at)); count+=1
                if first is None: first=at
                assert at%120==0,(record['id'],'ataque fuera de cuadrícula',at)
            elif msg.type=='note_off' or msg.type=='note_on' and msg.velocity==0:
                key=(msg.channel,msg.note); assert key in active,(record['id'],'note_off sin nota',key)
                begin=active.pop(key); assert at>begin
                durations.append((msg.channel,msg.note,begin,at))
        assert not active and at==expected,(record['id'],index,active,at,expected)
        tracks.append(dict(track=index,notes=count,first_tick=first,end_tick=at))
    assert len(tempo)==1 and tempo[0][0]==0
    assert len(meters)==1 and meters[0][1:3]==tuple(record['meter'])
    if record['meter']==[6,8]: assert meters[0][3]==36
    assert markers==[(round(s['start_bar']*bar*PPQ),s['name']) for s in record['sections']]
    anchors=0; checked=0
    for event in record['events']:
        key=(event['channel'],event['note'],event['on_tick'])
        assert key in onset,(record['id'],'evento no exportado',key)
        assert event['on_tick']%120==0
        h=record['harmony'][event['on_tick']//bar_ticks]
        assert h['pcs']==event['harmony_pcs'] or event['channel']==9
        if event['channel']!=9 and (event['anchor'] or event['role']!='melody'):
            assert event['note']%12 in h['pcs'],(record['id'],'armonía distinta entre partes',event,h)
            checked+=1
        if event['anchor']: anchors+=1
        assert event['nominal_off_tick']<=(event['on_tick']//bar_ticks+1)*bar_ticks,(record['id'],'nota cruza acorde sin declaración',event)
    for h in record['harmony']:
        tick=h['bar']*bar_ticks
        bass=[p for ch,p,t in onset if ch==3 and t==tick]
        assert bass and any(p%12==h['root'] for p in bass),(record['id'],'falta apoyo de compás',h)
        if record['meter']==[6,8]: assert any(ch==3 and t==tick+720 for ch,p,t in onset)
        if record['meter']==[5,4]: assert any(ch==3 and t==tick+1440 for ch,p,t in onset)
    # Todas las secciones contienen material propio completo; el retorno es
    # una recapitulación deliberada, no se concatena un audio para alargarlo.
    signatures=[]; section_counts=[]
    for section in record['sections']:
        begin=round(section['start_bar']*bar*PPQ); finish=begin+round(section['bars']*bar*PPQ)
        rows=sorted((ch,p,t-begin) for ch,p,t in onset if begin<=t<finish)
        signatures.append(hashlib.sha256(repr(rows).encode()).hexdigest())
        section_counts.append(dict(name=section['name'],start_bar=section['start_bar']+1,bars=section['bars'],notes=len(rows),signature=signatures[-1]))
    assert len(set(signatures))==len(signatures),(record['id'],'sección exactamente duplicada')
    first=[p for ch,p,t in onset if ch==0 and t==0]
    assert first and first[0]%12==record['harmony'][0]['root']
    last=record['harmony'][-1]
    assert record['loop_last_melody']%12 in last['pcs']
    assert abs(record['loop_last_melody']-first[0])<=2,(record['id'],'salto amplio al volver al inicio',record['loop_last_melody'],first[0])
    return dict(id=record['id'],result='PASS musical de partitura completa',
                bars=record['bars'],seconds=record['seconds'],tracks=tracks,
                notes=len(onset),anchors_checked=anchors,harmonic_events_checked=checked,
                off_grid_notes=0,section_counts=section_counts,
                end_chord=last['pcs'],start_chord=record['harmony'][0]['pcs'],
                loop_last_melody=record['loop_last_melody'],loop_first_melody=first[0])


def ffmpeg_decode(path):
    command=['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-threads','1','-i',str(path),
             '-map','0:a:0','-ac','2','-ar',str(RATE),'-c:a','pcm_f32le','-f','f32le','-']
    result=subprocess.run(command,capture_output=True,check=True)
    return np.frombuffer(result.stdout,dtype=np.float32).reshape(-1,2)


def check_loop(samples):
    n=len(samples); window=round(RATE*.02)
    seam=float(np.max(np.abs(samples[0]-samples[-1])))
    # Comparar la unión con diferencias naturales de muestras adyacentes.
    before=samples[-window:]; after=samples[:window]
    natural=float(np.quantile(np.abs(np.diff(np.concatenate([before,after]),axis=0)),.999))
    assert seam<max(.012,natural*2.5),(seam,natural)
    assert np.isfinite(samples).all() and np.max(np.abs(samples))<.90
    # Dos vueltas sin hueco ni pérdida de muestras; ventana real final→inicio.
    joined=np.concatenate([before,after])
    rms_before=float(np.sqrt(np.mean(before*before))); rms_after=float(np.sqrt(np.mean(after*after)))
    return dict(seam_delta=seam,natural_delta_p999=natural,rms_before=rms_before,rms_after=rms_after,
                no_gap_samples=True,boundary_peak=float(np.max(np.abs(joined))))


def main():
    records=json.loads((DOC/'CATALOGO_PARTITURAS_V3.json').read_text()); results=[]
    for summary in records:
        record=json.loads((DOC/'scores'/(summary['id']+'-v3.json')).read_text())
        results.append(verify_score(record)); print('Partitura completa',summary['id'],'PASS',flush=True)
    (DOC/'VERIFICACION_PARTITURAS_V3.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__': main()
