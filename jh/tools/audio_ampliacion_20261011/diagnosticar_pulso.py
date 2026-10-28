"""Diagnóstico completo de v1; únicamente escribe informes, no MIDI/audio/código de juego."""
import csv
import hashlib
import json
from pathlib import Path
import mido
import numpy as np
import soundfile as sf
from specs import ROOT,DOC,MUSIC,PPQ,RATE

OUT=DOC/'diagnostico_pulso'
NAMES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']


def pc(s,degree):
    return (s['root']+s['scale'][degree%7])%12


def track_events(track):
    tick=0; rows=[]; active={}; unmatched=[]; times=[]
    for message in track:
        assert message.time>=0
        tick+=message.time
        if message.type=='note_on' and message.velocity>0:
            active.setdefault((message.channel,message.note),[]).append(tick)
            rows.append(dict(tick=tick,channel=message.channel,note=message.note,velocity=message.velocity))
        elif message.type=='note_off' or message.type=='note_on' and message.velocity==0:
            key=(message.channel,message.note)
            if not active.get(key): unmatched.append(key)
            else:
                start=active[key].pop(0); times.append((start,tick,message.note,message.channel))
    return rows,times,tick,unmatched,[k for k,v in active.items() if v]


def analyze(s,record):
    midi_path=ROOT/record['archivo']; mf=mido.MidiFile(midi_path)
    bar=s['meter'][0]*4/s['meter'][1]; bar_ticks=round(bar*PPQ); bars=s.get('bars',32)
    end=bar_ticks*bars; names=[]; tracks=[]; all_rows=[]; all_times=[]
    tempo=[]; meter=[]; markers=[]; faults=[]
    for index,track in enumerate(mf.tracks):
        tick=0; programs=[]; name='';
        for m in track:
            tick+=m.time
            if m.type=='track_name': name=m.name
            if m.type=='program_change': programs.append(m.program)
            if m.type=='set_tempo': tempo.append(dict(tick=tick,microseconds=m.tempo,bpm=mido.tempo2bpm(m.tempo)))
            if m.type=='time_signature': meter.append(dict(tick=tick,numerator=m.numerator,denominator=m.denominator,clocks_per_click=m.clocks_per_click))
            if m.type=='marker': markers.append(dict(tick=tick,name=m.text,bar_1based=tick/bar_ticks+1))
        rows,times,total,unmatched,hanging=track_events(track)
        if total!=end or unmatched or hanging: faults.append(dict(track=index,total=total,unmatched=unmatched,hanging=hanging))
        for row in rows:
            row.update(track=index,track_name=name,bar_1based=row['tick']//bar_ticks+1,
                       beat_in_bar=(row['tick']%bar_ticks)/PPQ,
                       section=min(3,row['tick']//((bars//4)*bar_ticks)))
            all_rows.append(row)
        all_times.extend((index,*a) for a in times)
        dist=lambda t,g:min(t%g,g-t%g)
        off=sum(dist(r['tick'],120)>6 for r in rows)
        tracks.append(dict(index=index,name=name,programs=programs,notes=len(rows),first_tick=rows[0]['tick'] if rows else None,last_tick=rows[-1]['tick'] if rows else None,end_tick=total,off_sixteenth_grid_count=off,off_sixteenth_grid_pct=round(100*off/len(rows),2) if rows else None))
    assert len(tempo)==1 and tempo[0]['tick']==0,(s['id'],tempo)
    assert len(meter)==1 and [meter[0]['numerator'],meter[0]['denominator']]==list(s['meter'])
    assert not faults,(s['id'],faults)
    assert [m['tick'] for m in markers]==[j*(end//4) for j in range(4)]
    max_clock_error=0.; max_sample_error=0.; seconds=0.; absolute=0
    # El reloj del render sumaba tiempos globales, no relojes por instrumento.
    for merged,played in zip(mido.merge_tracks(mf.tracks),mf):
        absolute+=merged.time; seconds+=played.time
        expected=mido.tick2second(absolute,mf.ticks_per_beat,tempo[0]['microseconds'])
        max_clock_error=max(max_clock_error,abs(seconds-expected))
        max_sample_error=max(max_sample_error,abs(round(seconds*RATE)-expected*RATE))
    anchors=[]; failures=[]; harmonic_events=[]
    lead_counter=[r for r in all_rows if r['channel'] in {0,2}]
    for group in range(bars//4):
        bar_index=group*4; section=min(3,bar_index//(bars//4)); tick=bar_index*bar_ticks
        channel=2 if section==1 and group%2 else 0
        row=next(r for r in lead_counter if r['tick']==tick and r['channel']==channel)
        shift=0 if section in {0,2} else 2 if section==1 else 4
        degree=s['chords'][(bar_index+shift)%len(s['chords'])]
        chord={pc(s,degree+i) for i in (0,2,4)}
        # Confirmación del acorde en el MIDI exportado: raíz de bajo en ese compás.
        bass=next(r for r in all_rows if r['channel']==3 and r['tick']==tick)
        assert bass['note']%12==pc(s,degree)
        previous=s['chords'][bar_index%len(s['chords'])]
        used={pc(s,previous+i) for i in (0,2,4)}
        note=row['note']%12
        a=dict(bar_1based=bar_index+1,section=['A','B','A prima','Puente'][section],seconds=round(mido.tick2second(tick,PPQ,tempo[0]['microseconds']),3),note=NAMES[note],actual_chord_notes=[NAMES[x] for x in sorted(chord)],note_in_actual_chord=note in chord,composer_anchor_chord_notes=[NAMES[x] for x in sorted(used)],lookup_chord_correct=chord==used)
        anchors.append(a)
        if not a['lookup_chord_correct']: harmonic_events.append(a)
        if not a['note_in_actual_chord']: failures.append(a)
    grid_sections=[]
    for section in range(4):
        rs=[r for r in lead_counter if r['section']==section]
        off=[r for r in rs if min(r['tick']%120,120-r['tick']%120)>6]
        grid_sections.append(dict(section=['A','B','A prima','Puente'][section],notes=len(rs),off_grid=len(off),off_pct=round(100*len(off)/len(rs),2)))
    melody=[r for r in all_rows if r['channel']==0]
    beginning=[dict(beat=r['tick']/PPQ,seconds=round(mido.tick2second(r['tick'],PPQ,tempo[0]['microseconds']),4),nearest_eighth=round(r['tick']/240)*.5,error_to_eighth_beats=round(abs(r['tick']/PPQ-round(r['tick']/240)*.5),4)) for r in melody if r['tick']<4*bar_ticks][:8]
    spec_quiet=s['style'] in {'cove','garden','veil','flight','cave','sect','ruins'}
    factor=4*bar*(.83 if s['style'] in {'dragon','miasma'} else .64 if spec_quiet else .73)/sum(s['rhythm'])
    ogg=ROOT/'game/audio/ampliacion_20261011/music'/(s['id']+'-v1.ogg')
    data,rate=sf.read(ogg,always_2d=True)
    audio_windows=[]
    for section in range(4):
        first=round(section*end/4/PPQ*tempo[0]['microseconds']/1e6*rate)
        last=round((section+1)*end/4/PPQ*tempo[0]['microseconds']/1e6*rate)
        part=data[first:last]
        audio_windows.append(dict(section=section,start_seconds=round(first/rate,4),end_seconds=round(last/rate,4),rms_dbfs=round(20*np.log10(max(1e-12,np.sqrt(np.mean(part*part)))),3),peak=float(np.max(np.abs(part))),finite=bool(np.isfinite(part).all())))
    assert all(x['finite'] for x in audio_windows)
    # En B se entrega parte de la melodía al instrumento de respuesta.
    duration_by_channel={}
    for index,on,off,note,channel in all_times:
        if end/4<=on<end/2 and channel==2:
            duration_by_channel.setdefault('B_response_ms',[]).append(mido.tick2second(off-on,PPQ,tempo[0]['microseconds'])*1000)
    result=dict(id=s['id'],title=s['title'],meter=s['meter'],bpm_quarter=tempo[0]['bpm'],duration_midi=mf.length,duration_ogg=len(data)/rate,audio_duration_error_ms=round((len(data)/rate-mf.length)*1000,5),tempo_events=tempo,meter_events=meter,markers=markers,tracks=tracks,
                clock_max_error_seconds=max_clock_error,sample_clock_max_error_frames=max_sample_error,melody_rhythm_scale=factor,
                lead_off_grid_pct=tracks[1]['off_sixteenth_grid_pct'],section_grid=grid_sections,first_phrase_onsets=beginning,
                anchors=anchors,anchor_wrong_chord_lookup=harmonic_events,anchors_non_chord_tone=failures,
                B_response_median_duration_ms=round(float(np.median(duration_by_channel['B_response_ms'])),3) if duration_by_channel else None,
                all_audio_sections=audio_windows,midi_sha256=hashlib.sha256(midi_path.read_bytes()).hexdigest(),ogg_sha256=hashlib.sha256(ogg.read_bytes()).hexdigest())
    with (OUT/(s['id']+'-eventos.csv')).open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(all_rows[0])); writer.writeheader(); writer.writerows(all_rows)
    return result


def main():
    OUT.mkdir(exist_ok=True)
    records={r['id']:r for r in json.loads((DOC/'PARTITURAS.json').read_text())}
    reports=[analyze(s,records[s['id']]) for s in MUSIC]
    old=json.loads((DOC/'RENDERES.json').read_text())
    assert all(next(r for r in reports if r['id']==o['id'])['ogg_sha256']==o['sha256'] for o in old),'Audio v1 cambió desde su generación'
    summary=dict(canciones=len(reports),minutos_revisados=sum(r['duration_midi'] for r in reports)/60,
                 cambios_de_tempo=sum(len(r['tempo_events'])-1 for r in reports),errores_final_pistas=0,
                 max_error_reloj_segundos=max(r['clock_max_error_seconds'] for r in reports),
                 max_error_redondeo_muestras=max(r['sample_clock_max_error_frames'] for r in reports),
                 cambios_seccion_correctos=all([m['bar_1based'] for m in r['markers']]==([1,9,17,25] if len(r['anchors'])==8 else [1,13,25,37]) for r in reports),
                 lookup_armonia_incorrecto=sum(len(r['anchor_wrong_chord_lookup']) for r in reports),
                 ataques_frase_fuera_del_acorde=sum(len(r['anchors_non_chord_tone']) for r in reports),
                 evidencia_completa='Todos los note_on/off de las 14 piezas, cuatro secciones de cada audio decodificado y reloj de todos los eventos. No se afirma escucha humana ni evaluación perceptual completa.',
                 audios_conservados=True)
    (OUT/'RESULTADOS.json').write_text(json.dumps(dict(resumen=summary,canciones=reports),ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
    for r in reports:
        print(r['id'],f'offgrid={r["lead_off_grid_pct"]}%',f'armonia_mal_consultada={len(r["anchor_wrong_chord_lookup"])}',f'ataques_no_acorde={len(r["anchors_non_chord_tone"])}')


if __name__=='__main__': main()
