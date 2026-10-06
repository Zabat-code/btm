#!/usr/bin/env python3
"""Maquetas originales basadas en Generador MIDI Braviestale - DeepSeek.pdf.
Requiere mido. Ejecutar este archivo vuelve a generar los 32 MIDI y el catálogo.
480 PPQ; GM; pistas independientes; silencios, respuestas y variantes de motivos.
"""
from pathlib import Path
import csv
import math
import mido

OUT = Path(__file__).resolve().parent
PPQ = 480
GM = dict(nylon=24, steel=25, electric=29, bass=32, ebass=33,
          violin=40, cello=42, harp=46, strings=48, flute=73)
# nombre, BPM negra, compás, tonalidad/modo, motivo, carácter, forma, armonía
PIECES = [
('main_theme',96,(4,4),'G','hogar','warm', [('Intro',4),('A',16),('B',16),("A prima",16),('Puente',8),('Cierre',4)], 'G D Em C|C G Am D|G D Em C|Em C G D|G C D G'),
('aldenbrock_day',84,(4,4),'G','hogar','warm',[('A',16),('B',16)],'G C G D|Em C Am D'),
('aldenbrock_night',66,(4,4),'G','hogar','night',[('A',16),('B',16)],'G Em C D|Em C G D'),
('bram_memory',60,(4,4),'Em','recuerdo','sad',[('Objetos',8),('Recuerdo',8),('Respuesta',8),('Cierre esperanzado',8)],'Em C G D|Em C Am B|Em C G D|Em C D G'),
('gray_forest',78,(4,4),'Ddor','viaje','forest',[('A',16),('B',16)],'Dm C G Dm|Dm G C Dm'),
('guild_irene',104,(4,4),'C','hogar','guild',[('A',16),('B',16)],'C G Am F|F C Dm G'),
('citadel_day',108,(4,4),'D','viaje','city',[('A',16),('B',16),('C',8),('A prima',16)],'D G A D|Bm G Em A|G A G A|D G A D'),
('inn_home',108,(6,8),'G','hogar','inn',[('A',16),('B',16)],'G C G D|Em C D G'),
('library_theron',72,(4,4),'Edor','recuerdo','library',[('Bloque 1',8),('Bloque 2',8),('Bloque 3',8),('Respuesta',8)],'Em A Em D|Em D A Em|Em A D Em|A D Em Em'),
('monastery_records',64,(4,4),'Dm','recuerdo','temple',[('Sereno',24),('Suspension',4),('Cierre',4)],'Dm Bb F C|A A Asus4 A|Dm Bb A Dm'),
('temple_shelter',58,(4,4),'C','hogar','temple',[('A',16),('Am',12),('Cierre',4)],'C F Am G|Am F C G|F G C C'),
('bridge_boundary',70,(4,4),'Dm','viaje','tense',[('Observacion',8),('Tension',8),('Retirada',8)],'Dm Bb Dm A|Dm A Bb A|Bb A Dm Dm'),
('battle_folk',132,(4,4),'Ddor','viaje','battle',[('Intro',2),('A',16),('B',16),('A prima',16),('Puente',8),('Retorno',8)],'Dm C G Dm|F C G Dm|Dm C G Dm|Bb C Dm G|Dm C G Dm'),
('battle_unknown',132,(4,4),'Ddor','viaje','unknown',[('A',16),('B',16),('A prima',16),('Puente',8),('Retorno',8)],'Dm C G Dm|F C G Dm|Dm C G Dm|Bb C Dm G|Dm C G Dm'),
('battle_boss',140,(4,4),'Dm','viaje','boss',[('Intro',4),('A',16),('B',16),('C',8),('A prima',16),('D',8)],'Dm Bb C A|F C G Dm|Bb C Dm G|Dm Bb C A|Dm Bb A Dm'),
('coliseum_duel',148,(4,4),'Ador','viaje','duel',[('Intro',2),('A',32),('Respuesta',16),('Retorno',16)],'Am G D Am|C G D Am|Am G D Am'),
('wren_treatment',68,(4,4),'Am','recuerdo','care',[('Preocupacion',16),('Medicina preparada',16)],'Am F C G|C F G C'),
('mira_water',96,(6,8),'D','hogar','water',[('A',16),('B',16)],'D G A D|Bm G A D'),
('dorian_learning',112,(4,4),'D','viaje','training',[('Impulso',16),('Pausa',8),('Respuesta',16),('Cierre',8)],'D G A D|Bm G Em A|D G A D|Bm G A D'),
('sable_stillness',76,(4,4),'Dm','viaje','still',[('Motivo',8),('Respuesta',16),('Reposos',8)],'Dm Bb F A|Dm C Bb A|Dm Bb A Dm'),
('elyra_old_home',62,(4,4),'Em','recuerdo','sad',[('Objetos y silencio',8),('Recuerdos',16),('Respuesta',8)],'Em C G D|Em Am C B|Em C D G'),
('romance_quiet',64,(4,4),'C','hogar','romance',[('Intro',4),('A',12),('Frase compartida',16),('Cierre',4)],'C Am F G|C Am Dm G|Am F C G|F G C C'),
('loss_farewell',54,(4,4),'Am','recuerdo','loss',[('Ausencia',8),('Recuerdo',16),('Cadencia',8)],'Am F C E|Am F Dm E|F Dm E Am'),
]
MOTIFS = {'hogar':[62,67,71,69,67,64,62], 'viaje':[62,65,69,67,64,65,62], 'recuerdo':[64,69,72,71,69,67,64]}
# Escalas usadas para llevar el motivo al centro tonal de cada escena.
SCALES={'G':(7,[0,2,4,5,7,9,11]),'C':(0,[0,2,4,5,7,9,11]),'D':(2,[0,2,4,5,7,9,11]),'E':(4,[0,2,4,5,7,9,11]),'A':(9,[0,2,4,5,7,9,11]),'Em':(4,[0,2,3,5,7,8,10]),'Am':(9,[0,2,3,5,7,8,10]),'Dm':(2,[0,2,3,5,7,8,10]),'Ddor':(2,[0,2,3,5,7,9,10]),'Edor':(4,[0,2,3,5,7,9,10]),'Ador':(9,[0,2,3,5,7,9,10])}
ROOTS={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11,'Bb':10}
CATALOG=[]

class Part:
    def __init__(self,name,channel,program=None,volume=85,pan=64):
        self.channel=channel
        self.events=[(0,-3,mido.MetaMessage('track_name',name=name))]
        if program is not None:
            self.events.append((0,-2,mido.Message('program_change',channel=channel,program=program)))
        for control,value in [(7,volume),(10,pan),(91,28)]:
            self.events.append((0,-1,mido.Message('control_change',channel=channel,control=control,value=value)))
    def note(self,pitch,start,duration,velocity):
        end=round((start+duration)*PPQ);start=round(start*PPQ)
        end=max(start+1,end-6)
        self.events.extend([(start,1,mido.Message('note_on',channel=self.channel,note=int(pitch),velocity=max(1,min(127,int(velocity))))),(end,0,mido.Message('note_off',channel=self.channel,note=int(pitch),velocity=0))])
    def export(self,end):
        # Une notas superpuestas del mismo tono; evita que un note_off corte otra voz.
        merged=[];active={}
        for tick,priority,msg in sorted(self.events,key=lambda e:(e[0],e[1])):
            if msg.type=='note_on':
                count=active.get(msg.note,0);active[msg.note]=count+1
                if count: continue
            elif msg.type=='note_off':
                count=active.get(msg.note,0)-1;active[msg.note]=count
                if count: continue
            merged.append((tick,msg))
        track=mido.MidiTrack();last=0
        for tick,msg in merged:
            track.append(msg.copy(time=tick-last));last=tick
        track.append(mido.MetaMessage('end_of_track',time=end-last))
        return track

def chord(symbol):
    root='Bb' if symbol.startswith('Bb') else symbol[0]
    quality=symbol[len(root):];r=48+ROOTS[root]
    intervals=[0,5,7] if quality=='sus4' else [0,3,7] if quality=='m' else [0,4,7]
    return r,[r+i for i in intervals]

def quantize(note,key):
    root,intervals=SCALES[key];allowed={(root+i)%12 for i in intervals}
    return min((n for n in range(note-2,note+3) if n%12 in allowed),key=lambda n:(abs(n-note),n))

def save(name,bpm,ts,key,parts,markers,bars):
    end=round(bars*ts[0]*4/ts[1]*PPQ)
    midi=mido.MidiFile(type=1,ticks_per_beat=PPQ)
    conductor=mido.MidiTrack()
    conductor.extend([mido.MetaMessage('track_name',name='Tempo, forma y tonalidad'),mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm)),mido.MetaMessage('time_signature',numerator=ts[0],denominator=ts[1],clocks_per_click=36 if ts==(6,8) else 24),mido.MetaMessage('key_signature',key={'Ddor':'C','Edor':'D','Ador':'G'}.get(key,key)),mido.MetaMessage('text',text=f'Braviestale - {name}; modo {key}; maqueta basada en el PDF')])
    last=0
    for tick,label in markers+[(end,'Fin')]:
        conductor.append(mido.MetaMessage('marker',text=label,time=tick-last));last=tick
    conductor.append(mido.MetaMessage('end_of_track'))
    midi.tracks=[conductor]+[p.export(end) for p in parts]
    midi.save(OUT/(name+'.mid'))
    CATALOG.append(dict(archivo=name+'.mid',bpm=bpm,compas=f'{ts[0]}/{ts[1]}',tonalidad=key,compases=bars,segundos=round(midi.length,2),pistas=len(midi.tracks)-1))

def compose(spec):
    name,bpm,ts,key,motif,style,sections,harmony=spec
    bar=ts[0]*4/ts[1];rock=style in {'battle','unknown','boss','duel'}
    quiet=style in {'sad','loss','still','night','temple','romance','care','library','tense'}
    lead_inst='violin' if rock or style in {'sad','loss','still','training','city','romance'} else 'flute'
    pluck_inst='steel' if rock or style=='training' else 'harp' if style in {'water','temple'} else 'nylon'
    lead=Part('Melodia - '+lead_inst,0,GM[lead_inst],88,52)
    response=Part('Respuesta - '+('flute' if lead_inst=='violin' else 'violin'),1,GM['flute' if lead_inst=='violin' else 'violin'],68,78)
    pluck=Part('Acompanamiento - '+pluck_inst,2,GM[pluck_inst],76,42)
    bass=Part('Bajo',3,GM['ebass' if rock else 'bass'],85,64)
    electric=Part('Guitarra electrica - acentos',4,GM['electric'],59,88)
    strings=Part('Cuerdas graves',5,GM['cello' if quiet else 'strings'],55,68)
    drums=Part('Bateria folk rock' if rock else 'Percusion de mano',9,None,78,64)
    parts=[lead,response,pluck,bass,strings]+([electric,drums] if rock else [drums] if style in {'guild','city','inn','forest','training'} else [])
    progressions=[p.split() for p in harmony.split('|')];harm_index=0;global_bar=0;markers=[]
    # Motivos de la guía, trasladados desde sus escalas originales.
    origin={'hogar':7,'viaje':2,'recuerdo':9}[motif]
    shift=SCALES[key][0]-origin
    if shift>6:shift-=12
    if shift<-6:shift+=12
    base=[quantize(n+shift,key) for n in MOTIFS[motif]]
    for section_index,(label,count) in enumerate(sections):
        markers.append((int(global_bar*bar*PPQ),label))
        intro=label=='Intro'
        progression=progressions[min(harm_index,len(progressions)-1)]
        if not intro: harm_index+=1
        for local_bar in range(count):
            start=(global_bar+local_bar)*bar
            symbol=progression[local_bar%len(progression)];root,voicing=chord(symbol)
            closing=label.startswith('Cierre') and local_bar==count-1
            # Arpegio en corcheas; en combate alterna rasgueo y notas interiores.
            steps=int(bar*2)
            if closing:
                for pitch in voicing:pluck.note(pitch,start,bar,52 if quiet else 70)
            else:
                for step in range(steps):
                    at=start+step*.5
                    velocity=(48 if quiet else 70 if rock else 56)+(5 if step%2==0 else -3)
                    if rock and step%4==0:
                        for pitch in voicing:pluck.note(pitch,at,.42,velocity)
                    else:
                        pattern=[0,1,2,1,0,2]
                        pitch=voicing[pattern[step%6]]
                        if style in {'sad','loss','still','tense'} and step%4==3:continue
                        pluck.note(pitch,at,.46,velocity)
            if not intro or rock:
                bass.note(root-24,start,bar/2,78 if rock else 49 if quiet else 64)
                if style not in {'loss','still','tense'}:
                    bass.note(root-17,start+bar/2,bar/2,74 if rock else 53)
            if rock or (quiet and local_bar%4==0 and not intro):
                for pitch in (voicing[:2] if rock else [root]):strings.note(pitch-12,start,bar*(1 if rock else min(2,count-local_bar)),43 if quiet else 48)
            # Frases de cuatro compases: motivo, variación, respuesta y respiración.
            phrase=local_bar%4;active=not intro and not (style=='loss' and phrase in {0,3})
            if active:
                sequence=base[:4] if phrase==0 else base[4:]+[base[0]] if phrase==1 else [base[2],base[1],base[3],base[4]] if phrase==2 else [base[4],base[5],base[6]]
                if section_index%2:sequence=[quantize(p+(2 if phrase==2 else 0),key) for p in sequence]
                if rock and style!='unknown':
                    melody=[p for n in sequence for p in (n,quantize(n+2,key))];step=bar/len(melody)
                else:melody=sequence;step=bar/len(melody)
                if quiet and phrase==3:melody=melody[-2:];step=bar/2
                for i,pitch in enumerate(melody):
                    if style=='unknown' and i%2:continue
                    if closing:pitch=quantize(root+12,key)
                    lead.note(pitch,start+i*step,step*.88,86 if rock else 57 if quiet else 70)
                if phrase==3 or (style=='romance' and phrase==2):
                    for i,pitch in enumerate([base[2],base[4],base[6]]):
                        response.note(pitch,start+i*bar/3,bar/3*.85,58 if quiet else 69)
            if rock:
                for beat in range(4):
                    drums.note(36 if beat%2==0 else 38,start+beat,.18,98 if beat%2==0 else 90)
                    if local_bar%4==3 and beat==3:
                        for i,pitch in enumerate([50,47]):drums.note(pitch,start+3+i*.5,.2,83+i*5)
                for step in range(8):drums.note(42,start+step*.5,.18,61 if step%2 else 72)
                if local_bar==0:drums.note(49,start,.6,80)
                if local_bar%4 in {0,2}:
                    for pitch in [root-12,root-5]:electric.note(pitch,start,.75,69)
            elif drums in parts:
                for at in [0,bar/2]:drums.note(64 if style!='city' else 36,start+at,.18,45 if style=='inn' else 57)
        global_bar+=count
    save(name,bpm,ts,key,parts,markers,global_bar)

def signals():
    for name,bpm,key,bars,notes in [
        ('victory_sting',132,'D',4,[74,78,81,86]),
        ('defeat_sting',66,'Dm',3,[74,72,70,69]),
        ('rest_sting',72,'G',3,[62,67,71,67])]:
        part=Part('Senal - '+name,0,GM['violin' if name!='rest_sting' else 'nylon'])
        pad=Part('Cadencia',1,GM['strings' if name!='rest_sting' else 'harp'],62)
        total=bars*4
        for i,p in enumerate(notes):part.note(p,i*(total-4)/4,(total-4)/4,72 if name=='victory_sting' else 55)
        symbol={'D':'D','Dm':'Dm','G':'G'}[key];r,c=chord(symbol)
        for p in c:pad.note(p,total-4,4,57)
        save(name,bpm,(4,4),key,[part,pad],[(0,'Senal'),((total-4)*PPQ,'Cadencia')],bars)
    for element,key,instrument in [('fire','A','flute'),('water','D','harp'),('earth','G','cello'),('air','E','flute'),('light','C','violin'),('shadow','Am','cello')]:
        root=60+SCALES[key][0]
        degrees=[0,3 if key=='Am' else 4,2,0]
        part=Part('Don '+element,0,GM[instrument],83)
        pad=Part('Revelacion - arpa',1,GM['harp'],65)
        for offset,start,duration in zip(degrees,[0,4,6,8],[1,2,2,4]):part.note(root+offset,start,duration,76)
        for p in [root,root+(3 if key=='Am' else 4),root+7]:pad.note(p,12,4,61)
        save('gift_'+element,84,(4,4),key,[part,pad],[(0,'Nota aislada'),(4*PPQ,'Respuesta'),(12*PPQ,'Don revelado')],4)

def main():
    for spec in PIECES:compose(spec)
    signals()
    with (OUT/'CATALOGO.csv').open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=list(CATALOG[0]));writer.writeheader();writer.writerows(CATALOG)
    print(f'{len(CATALOG)} MIDI creados en {OUT}')

if __name__=='__main__':main()
