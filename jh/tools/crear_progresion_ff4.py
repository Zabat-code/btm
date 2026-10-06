"""Genera las curvas propias de JH a partir de referencias numéricas 2D/PSP.
No copia el código, las magias, los enemigos ni el equilibrio completo de FFIV.
Las tablas de referencia conservan versión y fuente; las adaptaciones son de JH.
"""
import json,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIELDS=['nivel','hp','mp','fue','agi','vit','int','sab']
RAW={
'cecil':[[1,600,10,10,13,10,5,8],[10,763,46,13,15,13,9,13],[20,1022,86,20,16,20,12,17],[30,1362,126,32,21,30,17,21],[40,2085,166,45,26,39,22,26],[50,3151,206,60,31,49,27,31],[60,4262,246,75,36,60,32,36],[70,5475,290,85,41,70,36,41]],
'kain':[[10,190,0,9,11,9,6,12],[20,565,0,18,17,18,7,16],[30,1143,0,29,23,27,8,20],[40,1887,0,41,29,36,9,24],[50,2932,0,55,36,45,10,31],[60,4051,0,64,42,54,11,35],[70,5178,0,73,48,63,12,39]],
'rosa':[[10,150,80,8,8,6,10,18],[20,470,167,16,13,12,12,27],[30,947,245,24,17,18,14,37],[40,1580,334,32,20,24,16,48],[50,2388,419,40,24,30,18,60],[60,3252,502,44,28,38,20,66],[70,4195,586,48,32,42,22,71]],
'edge':[[25,790,60,20,23,17,12,12],[30,1077,80,25,27,21,14,14],[40,1714,120,35,34,27,19,17],[50,2441,160,45,41,34,24,20],[60,3286,200,52,47,41,29,22],[70,4270,240,59,54,47,34,25]],
'palom':[[10,100,50,7,8,5,15,10],[20,358,138,15,11,11,25,12],[30,714,224,20,14,17,35,14],[40,1188,304,22,17,23,45,16],[50,1772,387,24,21,29,55,18],[60,2400,471,28,26,34,65,21],[70,3096,557,33,30,40,75,23]],
}
NAMES={'cecil':'Cecil','kain':'Kain','rosa':'Rosa','edge':'Edge','palom':'Palom'}
SOURCES={k:'https://finalfantasy.fandom.com/wiki/'+v+'_(Final_Fantasy_IV_party_member)' for k,v in NAMES.items()}
# Cada personaje arranca en nivel 1 de JH, independientemente del nivel de entrada de FFIV.
# hp/mp y atributos base responden a la historia de JH, no al estado de un veterano de FFIV.
PROFILES={
'prota':{'ref':{'cecil':1},'hp':80,'mp':18,'hp_scale':.65,'mp_scale':.65,'base':[7,6,6,5,6],'rol':'Portador equilibrado'},
'dorian':{'ref':{'kain':1},'mp_ref':{'cecil':1},'hp':90,'mp':12,'hp_scale':.70,'mp_scale':.45,'base':[8,6,8,3,4],'rol':'Guerrero resistente'},
'mira':{'ref':{'rosa':.5,'palom':.5},'hp':65,'mp':28,'hp_scale':.70,'mp_scale':.75,'base':[4,7,5,8,8],'rol':'Maga equilibrada'},
'wren':{'ref':{'rosa':1},'hp':70,'mp':32,'hp_scale':.65,'mp_scale':.85,'base':[3,6,5,6,9],'rol':'Sanadora'},
'theron':{'ref':{'palom':1},'hp':60,'mp':30,'hp_scale':.70,'mp_scale':.85,'base':[3,6,4,9,6],'rol':'Mago ofensivo'},
'sable':{'ref':{'edge':1},'hp':75,'mp':12,'hp_scale':.75,'mp_scale':.65,'base':[7,9,6,3,3],'rol':'Combatiente veloz'},
'elyra':{'ref':{'edge':.6,'rosa':.4},'hp':75,'mp':20,'hp_scale':.70,'mp_scale':.65,'base':[6,8,6,6,6],'rol':'Exploradora'},
}

def sample(ref,level):
    rows=RAW[ref]; start=rows[0][0]
    lv=start+(min(level,70)-1)*(70-start)/69.0
    for left,right in zip(rows,rows[1:]):
        if lv<=right[0]:
            t=(lv-left[0])/(right[0]-left[0]); return [left[i]+(right[i]-left[i])*t for i in range(1,8)]
    return rows[-1][1:]

def delta(refs,level):
    out=[0.0]*7
    for ref,weight in refs.items():
        cur=sample(ref,level); begin=sample(ref,1)
        for i in range(7):out[i]+=weight*(cur[i]-begin[i])
        if level>70:
            last=sample(ref,70);prev=sample(ref,60)
            for i in range(7):out[i]+=weight*(last[i]-prev[i])/10.0*(level-70)*.7
    return out

def build():
    curves={}
    for pid,p in PROFILES.items():
        rows=[]
        for lv in range(1,101):
            d=delta(p['ref'],lv);md=delta(p.get('mp_ref',p['ref']),lv)
            vals=[max(1,min(100,round(base+d[i+2]*.9))) for i,base in enumerate(p['base'])]
            fue,agi,vit,intel,sab=vals
            row={'nivel':lv,'hp':min(9999,round(p['hp']+d[0]*p['hp_scale'])),'mp':min(999,round(p['mp']+md[1]*p['mp_scale'])),'fue':fue,'agi':agi,'vit':vit,'int':intel,'sab':sab,
                 'def':min(100,round(3+ (vit-p['base'][2])*.70 + (2 if pid=='dorian' else 0))),
                 'per':min(100,round(5+(agi-p['base'][1])*.6 + (3 if pid=='elyra' else 1 if pid=='sable' else 0))),
                 'vol':min(100,round(5+(sab-p['base'][4])*.75 + (2 if pid in ('dorian','wren') else 0))),
                 'sue':min(100,4+(lv-1)//4),'car':min(100,5+(lv-1)//5)}
            rows.append(row)
        curves[pid]=rows
    return {'version':1,'referencia':'FFIV juego principal 2D/PSP; puntos publicados como datos extraídos de PSP. No es un volcado completo del juego.','fuentes':SOURCES,'columnas_referencia':FIELDS,'referencias':RAW,'perfiles':PROFILES,'adaptacion':'Interpolación de puntos de referencia; nivel inicial remapeado a 1; HP/PM reescalados; atributos propios; después de 70 extensión determinista, sin pérdidas aleatorias de stats.','curvas':curves}

if __name__=='__main__':
    db=build();target=ROOT/'game/data/progresion_ff4_jh.json';target.write_text(json.dumps(db,ensure_ascii=False,indent=2)+'\n')
    with (ROOT/'tools/progresion_jh.csv').open('w',newline='') as f:
        keys=['personaje']+list(db['curvas']['prota'][0]);w=csv.DictWriter(f,keys);w.writeheader()
        for pid,rows in db['curvas'].items():
            for row in rows:w.writerow({'personaje':pid,**row})
    print('Curvas JH: siete personajes, niveles 1–100. Referencias y adaptación conservadas en JSON.')
