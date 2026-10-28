"""Prototipos procedurales originales de efectos y ambientes, sin grabaciones ajenas."""
import hashlib
import json
import tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter,sosfilt
from specs import ROOT,DOC,ASSETS,RATE,SFX,AMBIENCE
from renderizar import normalize


def band(x,lo,hi):
    return sosfilt(butter(2,[lo,hi],btype='bandpass',fs=RATE,output='sos'),x)


def tone(t,first,last=None):
    frequencies=np.full(len(t),float(first)) if last is None else np.linspace(first,last,len(t))
    return np.sin(2*np.pi*np.cumsum(frequencies)/RATE)


def envelope(t,attack=.014,decay=3):
    return np.minimum(1,t/attack)*np.exp(-decay*t)*np.minimum(1,(t[-1]-t)/.05)


def pulse(t,at,frequency=140,level=1,noise=None):
    elapsed=t-at; active=elapsed>=0
    e=np.where(active,np.exp(-np.maximum(0,elapsed)*19),0)
    wave=np.sin(2*np.pi*frequency*np.maximum(0,elapsed))*e
    if noise is not None: wave+=noise*.3*e
    return wave*level


def effect(key):
    duration={'dragon_roar':3.0,'dragon_breath':2.4,'bridge_collapse':3.2,'defib_charge':1.7,'resurrection_magic':2.4,'aircraft_start':3.0,'hatch_open':1.2,'ship_rope':1.3}.get(key,1.25 if key.startswith('status') or key in {'ice_cast','healing_water','drain_vital','combo_link'} else .8)
    t=np.arange(round(duration*RATE))/RATE
    rng=np.random.default_rng(int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],'big'))
    white=rng.normal(0,1,len(t)); mid=band(white,180,2200); low=band(white,35,450)
    e=envelope(t,decay=3.2)
    if key=='bow_release':
        x=(tone(t,240,95)*.48+tone(t,480,190)*.15+mid*.35)*envelope(t,.002,14)
    elif key in {'arrow_hit','fist_hit','stone_impact','combo_impact'}:
        f={'arrow_hit':190,'fist_hit':96,'stone_impact':62,'combo_impact':76}[key]
        x=(tone(t,f*1.7,f)*.65+mid*.5+low*.4)*envelope(t,.002,10)
        if key in {'stone_impact','combo_impact'}: x+=pulse(t,.14,f*.7,.25,mid)
    elif key=='ice_cast':
        x=np.zeros_like(t)
        for i,f in enumerate([1340,1778,2311,2894]): x+=pulse(t,i*.11,f,.23,mid)
        x+=band(white,1700,4500)*envelope(t,.03,4)*.18
    elif key=='lightning_cast':
        x=(mid*.6+tone(t,165,68)*.4)*envelope(t,.003,8)
        for at in [.09,.17,.31]: x+=pulse(t,at,220,.25,mid)
    elif key in {'healing_water','resurrection_magic','combo_link','status_haste','status_shield'}:
        frequencies={'healing_water':[392,494,587],'resurrection_magic':[262,330,392,523],'combo_link':[294,440,588],'status_haste':[440,554,659],'status_shield':[196,294,392]}[key]
        x=np.zeros_like(t)
        for i,f in enumerate(frequencies):
            at=i*duration*.17; elapsed=t-at
            env=np.where(elapsed>=0,np.minimum(1,np.maximum(0,elapsed)/.07)*np.exp(-np.maximum(0,elapsed)*2.8),0)
            x+=(tone(t,f)+.18*tone(t,f*2))*.24*env
        if key=='healing_water': x+=mid*.13*e
    elif key=='status_poison':
        x=(tone(t,110,85)*.35+mid*.28)*e
        for i in range(4): x+=pulse(t,i*.21,370-i*40,.22,mid)
    elif key=='status_confusion':
        x=(tone(t,470,330)+tone(t,479,341))*.22*envelope(t,.04,2.5)*(1+.3*np.sin(2*np.pi*7*t))
    elif key=='drain_vital':
        x=(tone(t,520,160)*.4+tone(t,260,80)*.18+mid*.1)*envelope(t,.09,2.2)
    elif key=='defib_charge':
        x=(tone(t,120,660)*.35+tone(t,240,1320)*.07)*(t/duration)**.8
        x*=np.minimum(1,t/.08)*np.minimum(1,(duration-t)/.08)
    elif key=='defib_discharge':
        x=(tone(t,120,55)*.42+mid*.45)*envelope(t,.002,11)+pulse(t,.18,660,.13)
    elif key=='injector_use':
        x=pulse(t,.03,560,.5,mid)+mid*.17*np.exp(-((t-.27)/.12)**2)
    elif key in {'dragon_roar','dragon_breath'}:
        if key=='dragon_roar':
            phase=2*np.pi*np.cumsum(np.linspace(93,47,len(t)))/RATE
            voice=sum(np.sin(phase*h)/h**1.4 for h in range(1,9))
            x=np.tanh(voice*1.4)*.48+band(white,140,900)*.38
            x*=envelope(t,.20,.7)*(1+.17*np.sin(2*np.pi*5*t))
        else: x=(low*.7+mid*.3+tone(t,72)*.1)*envelope(t,.15,.95)
    elif key=='goblin_call':
        x=(tone(t,560,280)+tone(t,840,420)*.22)*envelope(t,.04,4)*(1+.25*np.sin(2*np.pi*18*t))
    elif key in {'bat_flutter','spider_scuttle'}:
        x=np.zeros_like(t)
        for i in range(7 if key=='spider_scuttle' else 5):
            if key=='spider_scuttle': x+=pulse(t,i*.08,900,.12,mid)
            else: x+=mid*.28*np.exp(-((t-i*.13)/.025)**2)
    elif key in {'bridge_crack','bridge_collapse'}:
        x=np.zeros_like(t)
        for i,at in enumerate([.03,.19,.45] if key=='bridge_crack' else [.01,.17,.39,.68,1.09,1.47,1.83,2.11]):
            x+=pulse(t,at,175/(1+i*.17),.45/(1+i*.15),mid)
        if key=='bridge_collapse': x+=low*.8*envelope(t,.12,1.1)
    elif key=='aircraft_start':
        x=(tone(t,32,84)*.45+tone(t,64,168)*.18+low*.15)*np.minimum(1,t/.7)
        x*=np.minimum(1,(duration-t)/.3)
    elif key=='hatch_open':
        x=pulse(t,.03,175,.38,mid)+mid*.25*np.exp(-((t-.5)/.3)**2)+pulse(t,.98,105,.24,mid)
    elif key=='ship_rope':
        x=band(white,600,2300)*.28*np.exp(-((t-.55)/.32)**2)+tone(t,190,105)*.12*e
    else: raise ValueError(key)
    # Cola limpia, pico limitado, estéreo leve sin inversión de fase.
    x*=np.minimum(1,t/.003)*np.minimum(1,(duration-t)/.045)
    right=x*.96+np.roll(x,round(RATE*.003))*.04
    stereo=np.column_stack([x,right]); stereo[:round(RATE*.003),1]=x[:round(RATE*.003)]
    peak=np.max(np.abs(stereo)); stereo*=10**(-9/20)/max(peak,1e-9)
    return stereo


def periodic_noise(rng,count,lo,hi):
    frequencies=np.fft.rfftfreq(count,1/RATE)
    amplitude=np.where((frequencies>=lo)&(frequencies<=hi),1/np.maximum(frequencies,lo)**.4,0)
    spectrum=(rng.normal(size=len(frequencies))+1j*rng.normal(size=len(frequencies)))*amplitude
    x=np.fft.irfft(spectrum,n=count); x/=max(np.std(x),1e-9)
    return x


def ambience(key):
    duration=60; t=np.arange(duration*RATE)/RATE; n=len(t)
    rng=np.random.default_rng(int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],'big'))
    wind=periodic_noise(rng,n,40,1250); foam=periodic_noise(rng,n,650,3000)
    slow=(.5+.5*np.sin(2*np.pi*5*t/duration))**2
    if key=='harbor_waves': x=wind*(.18+.24*slow)+foam*.05*slow
    elif key=='mountain_wind': x=wind*(.2+.14*np.sin(2*np.pi*3*t/duration)**2)
    elif key=='cavern_air': x=periodic_noise(rng,n,28,310)*.19+tone(t,43)*.025+wind*.025
    elif key=='ship_hull':
        x=wind*(.17+.15*slow)+foam*.025
        for at in [11,31,49]: x+=pulse(t,at,115,.08,wind)
    elif key=='aircraft_cabin': x=tone(t,72)*.16+tone(t,144)*.045+wind*.05
    elif key=='quazelia_hum': x=tone(t,120)*.07+tone(t,180)*.045+wind*.035
    else: raise ValueError(key)
    right=np.roll(x,int(RATE*.009))*.1+x*.9
    stereo=np.column_stack([x,right]); count=round(RATE*.005)
    stereo[-count:]+=np.linspace(0,1,count)[:,None]*(stereo[0]-stereo[-1])
    return stereo


def main():
    records=[]
    for category,items in [('sfx',SFX),('ambience',AMBIENCE)]:
        folder=ASSETS/category; folder.mkdir(parents=True,exist_ok=True)
        for key,title,purpose in items:
            path=folder/(key+'-v1'+('.wav' if category=='sfx' else '.ogg'))
            if path.exists(): raise RuntimeError('No sobrescribir: '+str(path))
            samples=effect(key) if category=='sfx' else ambience(key)
            if category=='sfx': sf.write(path,samples,RATE,subtype='PCM_16')
            else:
                with tempfile.TemporaryDirectory(prefix='btm-ambience-') as tmp:
                    raw=Path(tmp)/'ambiente.wav'; sf.write(raw,samples,RATE,subtype='FLOAT')
                    normalize(raw,path,len(samples)/RATE,integrated=-30)
            records.append(dict(id=key,titulo=title,uso=purpose,categoria=category,archivo=str(path.relative_to(ROOT)),segundos=len(samples)/RATE,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),origen='Sintesis procedural original; prototipo para escucha'))
            (DOC/'EFECTOS.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
            print('Guardado',path.name,flush=True)


if __name__=='__main__': main()
