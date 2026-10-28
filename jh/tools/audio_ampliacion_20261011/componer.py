"""Composiciones nuevas: formas A/B/A'/puente, motivos y orquestaciones regionales."""
import importlib.util
import json
import random
import mido
from specs import ROOT, DOC, MUSIC, PPQ

origin=ROOT/'game/docs_audio/sources/midi/pdf_20261001/generar_midis_braviestale.py'
module_spec=importlib.util.spec_from_file_location('partitura_anterior', origin)
original=importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(original)  # Solo reutiliza Part; no llama main/save.
Part=original.Part


def pitch(s,degree,octave=60):
    return octave+s['root']+12*(degree//7)+s['scale'][degree%7]


def compose(s):
    rng=random.Random(s['id'])
    bar=s['meter'][0]*4/s['meter'][1]
    bars=s.get('bars',32); end=round(bars*bar*PPQ)
    style=s['style']; rock=style in {'dragon','miasma'}
    quiet=style in {'cove','garden','veil','flight','cave','sect','ruins'}
    a,b,c,d=s['programs']
    lead=Part('Motivo principal',0,a,82 if not quiet else 70,55)
    accompaniment=Part('Pulso y armonia',1,b,66,35)
    counter=Part('Respuesta',2,c,62,88)
    bass=Part('Fundamento',3,d,74,64)
    pad=Part('Sostenido',4,48 if style not in {'circuits','flight','veil','sect','miasma'} else 89,47,69)
    drums=Part('Percusion',9,None,66,64)
    parts=[lead,accompaniment,counter,bass,pad,drums]
    chords=s['chords']
    for n in range(bars):
        section=min(3,n//(bars//4)); at=n*bar
        shift=0 if section in {0,2} else 2 if section==1 else 4
        degree=chords[(n+shift)%len(chords)]
        harmony=[pitch(s,degree+i,48) for i in (0,2,4)]
        # Posiciones diferentes por familia, sin arpegio continuo obligatorio.
        if style in {'cave','sect','ruins'}:
            positions=[(0,0),(bar*.6,2)] if n%2==0 else [(bar*.3,1)]
        elif style=='frontier':
            positions=[(0,0),(.75,2),(1.5,1),(2,0),(2.75,2),(3.5,1)]
        elif style=='circuits':
            positions=[(0,0),(.5,2),(1.25,1),(2,2),(2.5,1),(3.25,2)]
        elif rock:
            positions=[(j*.5, [0,2,0,1,0,2,1,2][j%8]) for j in range(int(bar*2))]
        else:
            pattern=[0,2,1,2,0,1] if bar==3 else [0,1,2,1,0,2,1,2]
            positions=[(j*.5,pattern[j%len(pattern)]) for j in range(int(bar*2)) if not (quiet and j%3==2)]
        for offset,k in positions:
            # No acumular acordes densos en celesta/glockenspiel.
            vel=(49 if quiet else 60 if not rock else 69)+rng.randrange(-4,5)
            if rock and b==30 and offset in {0,2}:
                for h in [harmony[0]-12,harmony[2]-12]: accompaniment.note(h,at+offset,.7,vel)
            else: accompaniment.note(harmony[k],at+offset,min(.65,bar-offset),vel)
        bass.note(pitch(s,degree,36),at,bar*(.92 if quiet else .46),56 if quiet else 72)
        if not quiet or style in {'cove','flight'}:
            bass.note(pitch(s,degree+4,36),at+bar/2,bar*.45,53 if quiet else 64)
        # Aire entre frases: pad no toca en cada compás de todas las piezas.
        if rock or n%4 in {0,2}:
            for h in harmony[:2]: pad.note(h,at,bar*.9,36 if quiet else 42)
        if rock:
            for beat in range(4):
                drums.note(36 if beat%2==0 else 38,at+beat,.12,91 if beat%2==0 else 80)
            for j in range(8): drums.note(42,at+j*.5,.09,46+(j%2==0)*12)
            if style=='miasma':
                for offset in [0,1.5,3]: drums.note(47,at+offset,.14,67)
            if n%8==7:
                for j,p in enumerate([50,47,45]): drums.note(p,at+3+j*.25,.15,64+j*5)
        elif style=='frontier':
            drums.note(36,at,.12,42)
            drums.note(38,at+2,.12,32)
            if n%2: drums.note(76,at+3.5,.08,25)
        elif style in {'port','bay','sea','circuits'}:
            drums.note(64,at,.12,42 if style!='circuits' else 29)
            drums.note(76 if style!='sea' else 61,at+bar/2,.10,34)
            if style=='bay': drums.note(69,at+bar-.5,.10,31)
    # Frases de cuatro compases, con respiración y desarrollo del motivo.
    phrase_span=4*bar
    for group in range(bars//4):
        section=min(3,(group*4)//(bars//4)); start=group*phrase_span
        motif=list(s['motif']); rhythm=list(s['rhythm'])
        if section==1:
            motif=[v+2 for v in motif[3:]+motif[:3]]
            rhythm=rhythm[3:]+rhythm[:3]
        elif section==2:
            motif=[v+(1 if i in {2,7} else 0) for i,v in enumerate(motif)]
        elif section==3:
            motif=motif[::2]; rhythm=rhythm[::2]
        total=sum(rhythm); occupied=phrase_span*(.83 if rock else .73 if not quiet else .64)
        scale=occupied/total; tick=start
        melody=counter if section==1 and group%2 else lead
        for i,(degree,length) in enumerate(zip(motif,rhythm)):
            duration=length*scale
            strong=(tick-start)%bar<.15
            if strong:
                chord_index=int(tick//bar)%len(chords)
                allowed=[chords[chord_index]+j for j in (0,2,4)]
                degree=min(allowed,key=lambda x:abs(x-degree))
            melody.note(pitch(s,degree),tick,duration*(.91 if not rock else .82),
                        (75 if rock else 57 if quiet else 68)+rng.randrange(-5,6))
            # Contracanto sostenido en A', no duplicado nota por nota.
            if section==2 and i%4==0 and duration>.4:
                counter.note(pitch(s,degree-2),tick+.08,duration*.8,44 if quiet else 52)
            tick+=duration
        if section in {1,3}:
            response_start=start+phrase_span*.81
            for i,degree in enumerate([4,2,0] if section==1 else [1,4]):
                counter.note(pitch(s,degree,60),response_start+i*bar*.18,bar*.15,48)
    conductor=mido.MidiTrack([
        mido.MetaMessage('track_name',name=s['title']),
        mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s['bpm'])),
        mido.MetaMessage('time_signature',numerator=s['meter'][0],denominator=s['meter'][1]),
        mido.MetaMessage('text',text='Braviestale: composicion original para revision; no integrada')])
    last=0
    for i,name in enumerate(['A','B','A prima','Puente y retorno']):
        at=round(i*(bars//4)*bar*PPQ)
        conductor.append(mido.MetaMessage('marker',text=name,time=at-last)); last=at
    conductor.append(mido.MetaMessage('end_of_track',time=end-last))
    midi=mido.MidiFile(type=1,ticks_per_beat=PPQ)
    midi.tracks=[conductor]+[p.export(end) for p in parts]
    target=DOC/'midi'/(s['id']+'-v1.mid')
    midi.save(target)
    assert abs(midi.length-bars*bar*60/s['bpm'])<.01
    return dict(id=s['id'],bpm=s['bpm'],compas=list(s['meter']),compases=bars,
                segundos=round(midi.length,6),programas=s['programs'],archivo=str(target.relative_to(ROOT)))


def main():
    (DOC/'midi').mkdir(parents=True,exist_ok=True)
    records=[compose(s) for s in MUSIC]
    (DOC/'PARTITURAS.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(records)} composiciones originales; {sum(x["segundos"] for x in records)/60:.1f} minutos')


if __name__=='__main__': main()
