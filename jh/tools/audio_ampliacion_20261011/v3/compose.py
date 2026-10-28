"""Compositor v3: cuadrícula explícita, plan armónico único y desarrollo de frases."""
import hashlib,json,math,random
from pathlib import Path
import mido
from plan import ROOT,DOC,PPQ,PIECES,CELLS

NOTE_ROOTS={'C':0,'C#':1,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11}
QUALITIES={'maj7':[0,4,7,11],'m7':[0,3,7,10],'7':[0,4,7,10],
           '6':[0,4,7,9],'m6':[0,3,7,9],'dim7':[0,3,6,9],
           '':[0,4,7],'m':[0,3,7]}


def scale_pitch(s,degree,octave=60):
    return octave+s['root']+12*(degree//7)+s['scale'][degree%7]


def chord(s,symbol):
    if isinstance(symbol,str):
        root=symbol[:2] if len(symbol)>1 and symbol[1] in '#b' else symbol[:1]
        intervals=QUALITIES[symbol[len(root):]]
        notes=[48+NOTE_ROOTS[root]+i for i in intervals]
        return {'symbol':symbol,'root':NOTE_ROOTS[root], 'notes':notes,'pcs':sorted({n%12 for n in notes})}
    notes=[scale_pitch(s,symbol+i,48) for i in (0,2,4)]
    return {'symbol':symbol,'root':notes[0]%12,'notes':notes,'pcs':sorted({n%12 for n in notes})}


def harmony_plan(s):
    timeline=[]; sections=[]; number=0
    for label,count in s['form']:
        start=number
        base={'A':'A','Avar':'A','B':'B','Bvar':'B','C':'C','D':'D','Solo':'D','Return':'A','Link':'B'}[label]
        for local in range(count):
            pattern=base+'2' if base+'2' in s['harmonies'] and local>=8 else base
            if label=='Return' and 'A2' in s['harmonies']:
                pattern='A2' if local<8 else 'A'
            symbol=s['harmonies'][pattern][local%8]
            if label=='Link' and local>=count-8:
                pos=local-(count-8)
                if s['style']=='jazz': symbol=['Cm7','F7','Dm7','G7','Cm7','F7','F7','F7'][pos]
                elif s['style'] in {'sect','miasma'}: symbol=[3,5,2,0,3,1,1,1][pos]
                else: symbol=[3,1,5,2,1,4,4,4][pos]
            h=chord(s,symbol)
            timeline.append(dict(bar=number,section=label,local_bar=local,section_bars=count,**h))
            number+=1
        sections.append(dict(name=label,start_bar=start,bars=count))
    return timeline,sections


class Part:
    def __init__(self,name,channel,program,volume,pan):
        self.channel=channel; self.rows=[]
        self.events=[(0,-3,mido.MetaMessage('track_name',name=name))]
        if program is not None: self.events.append((0,-2,mido.Message('program_change',channel=channel,program=program)))
        for control,value in [(7,volume),(10,pan),(11,100),(64,0),(91,0),(93,0)]:
            self.events.append((0,-1,mido.Message('control_change',channel=channel,control=control,value=value)))

    def expression(self,at,value):
        self.events.append((round(at*PPQ),-1,mido.Message('control_change',channel=self.channel,control=11,value=int(value))))

    def note(self,pitch,start,duration,velocity,role='',harm=None,anchor=False,gate_ticks=18):
        on=round(start*PPQ); nominal_off=round((start+duration)*PPQ)
        assert abs(on-start*PPQ)<1e-6 and abs(nominal_off-(start+duration)*PPQ)<1e-6
        off=max(on+1,nominal_off-gate_ticks)
        assert 0<=pitch<=127 and 0<velocity<128
        self.events.extend([(on,1,mido.Message('note_on',channel=self.channel,note=int(pitch),velocity=int(velocity))),
                            (off,0,mido.Message('note_off',channel=self.channel,note=int(pitch),velocity=0))])
        self.rows.append(dict(channel=self.channel,note=int(pitch),on_tick=on,off_tick=off,nominal_off_tick=nominal_off,
                             velocity=int(velocity),role=role,anchor=anchor,harmony_pcs=harm or []))

    def export(self,end):
        events=[]; active={}
        for at,priority,m in sorted(self.events,key=lambda a:(a[0],a[1])):
            assert at<=end
            if m.type=='note_on':
                key=m.note; n=active.get(key,0); active[key]=n+1
                if n: continue
            elif m.type=='note_off':
                key=m.note; n=active.get(key,0)-1; assert n>=0; active[key]=n
                if n: continue
            events.append((at,m))
        assert not any(active.values())
        track=mido.MidiTrack(); last=0
        for at,m in events: track.append(m.copy(time=at-last)); last=at
        track.append(mido.MetaMessage('end_of_track',time=end-last))
        return track


def nearest_chord(target,h,low=55,high=86,previous=None):
    candidates=[n for n in range(low,high+1) if n%12 in h['pcs']]
    return min(candidates,key=lambda n:abs(n-target)+(.12*abs(n-previous) if previous is not None else 0))


def voicing(h,bar):
    notes=[]
    for n in h['notes']:
        while n<48: n+=12
        while n>68: n-=12
        notes.append(n)
    notes=sorted(set(notes))
    if bar%4==2 and len(notes)>2: notes[0]+=12; notes.sort()
    return notes


def compose(s):
    rng=random.Random(s['id']+'-v2')
    timeline,sections=harmony_plan(s)
    bar=s['meter'][0]*4/s['meter'][1]; bars=len(timeline); end=round(bars*bar*PPQ)
    a,b,c,d,e=s['programs']; style=s['style']; rock=style in {'dragon','miasma'}
    quiet=style in {'cove','garden','veil','flight','cave','sect','ruins'}
    lead=Part('Melodia definida',0,a,76 if quiet else 84,55)
    arp=Part('Armonia y pulso',1,b,60 if quiet else 66,37)
    reply=Part('Respuesta articulada',2,c,61 if quiet else 67,86)
    bass=Part('Bajo / apoyo de compas',3,d,64 if quiet else 76,64)
    pad=Part('Textura sostenida',4,e,40 if quiet else 48,72)
    drums=Part('Percusion metrica',9,None,56 if quiet else 75,64)
    parts=[lead,arp,reply,bass,pad,drums]; previous=None
    for h in timeline:
        n=h['bar']; local=h['local_bar']; section=h['section']; at=n*bar
        sparse=section=='C'; voiced=voicing(h,n)
        density=.75 if sparse else 1
        expression=80 if sparse else 96 if section in {'Avar','Bvar','Return','Solo'} else 88
        for p in [lead,arp,reply,pad]: p.expression(at,expression)
        # Un solo plan de armonía alimenta todas las partes.
        if style=='jazz':
            comp=[(0,.7),(1.5,.4),(2,.7),(3.5,.4)] if not sparse else [(0,1.4),(2,.8)]
            for offset,duration in comp:
                for note in voiced[1:]+[voiced[0]+12]: arp.note(note,at+offset,duration,44+(offset==0)*6,role='comp',harm=h['pcs'])
        elif style in {'cave','sect','ruins'}:
            positions=[0,3] if bar==5 else [0,2] if bar==4 else [0,2]
            if sparse: positions=positions[:1]
            for j,offset in enumerate(positions):
                arp.note(voiced[j%len(voiced)],at+offset,.5,41 if quiet else 55,role='pulse',harm=h['pcs'])
        elif rock:
            for step in range(8):
                offset=step*.5
                note=voiced[[0,2,1,2,0,1,2,1][step]%len(voiced)]
                arp.note(note-12,at+offset,.5,64+(step in {0,4})*8,role='rhythm',harm=h['pcs'],gate_ticks=48)
                if step in {0,4}: arp.note(voiced[-1]-12,at+offset,.5,55,role='power',harm=h['pcs'],gate_ticks=48)
        else:
            if s['meter']==(6,8): accents={0:8,3:5}; pattern=[0,1,2,0,2,1]
            elif s['meter']==(3,4): accents={0:8,2:2,4:2}; pattern=[0,2,1,2,0,1]
            else: accents={0:8,4:4}; pattern=[0,2,1,2,0,1,2,1]
            for j in range(int(bar*2)):
                if sparse and j%2: continue
                # Slevferia conserva textura de arpegio, con inversiones y
                # dirección propia: no usa notas del Prelude ajeno.
                k=pattern[j%len(pattern)]
                if style=='veil' and local//4%2: k=len(voiced)-1-k
                note=voiced[k]
                if style in {'veil','circuits'} and j>=3: note+=12 if local%4==2 else 0
                arp.note(note,at+j*.5,.5,42+accents.get(j,0)+rng.randrange(-2,3),role='arpeggio',harm=h['pcs'])
        root=36+h['root']
        if style=='jazz':
            walk=[root,nearest_chord(root+4,h,36,52),nearest_chord(root+7,h,36,52),nearest_chord(root+10,h,36,52)]
            for j,note in enumerate(walk): bass.note(note,at+j,1,53+(j==0)*8,role='walking',harm=h['pcs'])
        elif s['meter']==(6,8):
            bass.note(root,at,1.5,49 if quiet else 63,role='bass',harm=h['pcs'])
            bass.note(nearest_chord(root+7,h,36,52),at+1.5,1.5,45 if quiet else 56,role='bass',harm=h['pcs'])
        elif s['meter']==(3,4):
            bass.note(root,at,2,46,role='bass',harm=h['pcs'])
            if not sparse: bass.note(nearest_chord(root+7,h,36,52),at+2,1,40,role='bass',harm=h['pcs'])
        elif s['meter']==(5,4):
            bass.note(root,at,3,46,role='bass_3',harm=h['pcs'])
            bass.note(nearest_chord(root+7,h,36,52),at+3,2,40,role='bass_2',harm=h['pcs'])
        else:
            bass.note(root,at,2,65 if rock else 47,role='bass',harm=h['pcs'])
            bass.note(nearest_chord(root+7,h,36,52),at+2,2,59 if rock else 43,role='bass',harm=h['pcs'])
        if n%2==0 or section in {'C','Return','Link'}:
            for note in voiced[:2]: pad.note(note-12,at,bar,31 if quiet else 38,role='sustain',harm=h['pcs'],gate_ticks=120)
        if rock:
            for j in range(4): drums.note(36 if j%2==0 else 38,at+j,.25,86 if j%2==0 else 74,role='drum',gate_ticks=0)
            for j in range(8): drums.note(42,at+j*.5,.25,40+(j%2==0)*10,role='drum',gate_ticks=0)
            if style=='miasma':
                for j in [0,1.5,3]: drums.note(47,at+j,.25,51,role='drum',gate_ticks=0)
            if local%8==7 and section not in {'C','Link'}:
                for j,pitch in enumerate([50,47,45]): drums.note(pitch,at+3+j*.25,.25,55+j*4,role='fill',gate_ticks=0)
        elif style=='jazz':
            for j in range(4): drums.note(51,at+j,.25,26+(j in {1,3})*3,role='ride',gate_ticks=0)
            for j in [1,3]: drums.note(38,at+j,.25,19,role='soft_snare',gate_ticks=0)
            drums.note(36,at,.25,27,role='kick',gate_ticks=0)
        elif style in {'port','bay','sea','circuits'} and not sparse:
            for j in ([0,1.5] if bar==3 else [0,2]): drums.note(64,at+j,.25,30 if quiet else 39,role='hand_drum',gate_ticks=0)
            if style=='bay': drums.note(76,at+2.5,.25,27,role='wood',gate_ticks=0)
        elif style=='cave' and local%4==0:
            for j in [0,3]: drums.note(45,at+j,.25,23,role='group_3_2',gate_ticks=0)
        # La segunda voz recibe frases completas, siempre con ataque definido.
        voice=reply if section in {'B','Bvar','Solo'} and (local//4)%2 else lead
        cell=CELLS[tuple(s['meter'])][local%4]
        if section=='Avar': cell=CELLS[tuple(s['meter'])][(local+1)%4]
        if section=='Bvar': cell=CELLS[tuple(s['meter'])][(local+2)%4]
        if sparse: cell=[(0,bar-1)] if local%2==0 else [(bar/2,.5)]
        if section=='Link' and local>=h['section_bars']-4:
            cell=[(0,bar-.5)]
        for j,(offset,duration) in enumerate(cell):
            index=(local*2+j)%len(s['motif'])
            degree=s['motif'][index]
            if section in {'B','Bvar','Solo'}: degree=s['motif'][(index+3)%len(s['motif'])]+(1 if j==1 else 0)
            if section in {'C','D'}: degree=s['motif'][(-index-1)%len(s['motif'])]-1
            if section=='Avar' and j==2: degree+=1
            target=scale_pitch(s,degree)
            anchor=(offset==0 or offset==int(offset))
            if section=='Link' and local==h['section_bars']-1:
                target=scale_pitch(s,1,60) if style in {'sect','miasma'} else scale_pitch(s,6,48)
                anchor=True
            if n==0 and j==0: target=scale_pitch(s,0)
            note=nearest_chord(target,h,55,84,previous) if anchor else target
            while note<55: note+=12
            while note>84: note-=12
            # Cita transformada del motivo propio Hogar: solo dos compases.
            if style=='ruins' and section=='C' and local in {4,5}:
                own_home_inversion=[0,-3,-5,-4,-3,-1,0]
                note=nearest_chord(scale_pitch(s,own_home_inversion[(local+j)%7]),h,55,80,previous)
                anchor=True
            velocity=(54 if quiet else 76 if rock else 65)+(4 if j==0 else 0)+rng.randrange(-2,3)
            voice.note(note,at+offset,duration,velocity,role='melody',harm=h['pcs'],anchor=anchor)
            previous=note
        # Respuesta breve al final de una frase, en figura explícita y sin
        # desplazarla a porcentajes arbitrarios de la duración del compás.
        if section in {'Avar','Return','D'} and local%4==1 and not (section=='Link'):
            offset=bar-.5
            target=nearest_chord(scale_pitch(s,s['motif'][(local+2)%len(s['motif'])]),h,60,86)
            reply.note(target,at+offset,.5,44,role='reply',harm=h['pcs'],anchor=True)
    conductor=mido.MidiTrack([mido.MetaMessage('track_name',name=s['title']+' v3'),
        mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s['bpm'])),
        mido.MetaMessage('time_signature',numerator=s['meter'][0],denominator=s['meter'][1],clocks_per_click=36 if s['meter']==(6,8) else 24),
        mido.MetaMessage('text',text='Composicion original Braviestale v3; tempo en negras; no integrada')])
    last=0
    for section in sections:
        tick=round(section['start_bar']*bar*PPQ)
        conductor.append(mido.MetaMessage('marker',text=section['name'],time=tick-last)); last=tick
    conductor.append(mido.MetaMessage('end_of_track',time=end-last))
    mf=mido.MidiFile(type=1,ticks_per_beat=PPQ)
    mf.tracks=[conductor]+[part.export(end) for part in parts]
    output=DOC/'midi'/(s['id']+'-v3.mid'); output.parent.mkdir(exist_ok=True)
    if output.exists(): raise RuntimeError('No sobrescribir '+str(output))
    mf.save(output)
    events=[r for p in parts for r in p.rows]
    record=dict(id=s['id'],title=s['title'],bpm_quarter=s['bpm'],meter=s['meter'],bars=bars,seconds=mf.length,
                midi=str(output.relative_to(ROOT)),midi_sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
                sections=sections,harmony=timeline,events=events,programs=s['programs'],culture=s['culture'],
                loop_end_chord=timeline[-1]['pcs'],loop_start_chord=timeline[0]['pcs'],loop_last_melody=previous)
    (DOC/'scores'/(s['id']+'-v3.json')).write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    return {k:v for k,v in record.items() if k not in {'events','harmony'}}


def main():
    DOC.mkdir(exist_ok=True); (DOC/'scores').mkdir(exist_ok=True); (DOC/'midi').mkdir(exist_ok=True)
    records=[]
    for spec in PIECES:
        records.append(compose(spec)); print('Compuesta',spec['id'],round(records[-1]['seconds'],2),'s',flush=True)
    (DOC/'CATALOGO_PARTITURAS_V3.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__': main()
