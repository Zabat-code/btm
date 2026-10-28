"""MIDI→FluidR3→OGG. Cola envuelta al inicio para loop, mezcla comprobable."""
import ctypes as c
import ctypes.util
import hashlib
import json
import re
import subprocess
import tempfile
import mido
import numpy as np
import soundfile as sf
from specs import ROOT,DOC,ASSETS,SF,RATE


def normalize(source,target,duration=None,integrated=-20):
    args=['ffmpeg','-hide_banner','-nostdin','-loglevel','info','-i',str(source),
          '-af',f'loudnorm=I={integrated}:TP=-3:LRA=11:print_format=json','-f','null','-']
    result=subprocess.run(args,capture_output=True,text=True,check=True)
    stats=json.loads(re.findall(r'\{\s*"input_i".*?\}',result.stderr,re.S)[-1])
    filt=(f'loudnorm=I={integrated}:TP=-3:LRA=11:measured_I={stats["input_i"]}'
          f':measured_TP={stats["input_tp"]}:measured_LRA={stats["input_lra"]}'
          f':measured_thresh={stats["input_thresh"]}:offset={stats["target_offset"]}:linear=true')
    command=['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y','-i',str(source),'-af',filt,'-ar',str(RATE)]
    if duration is not None: command+=['-t',str(duration)]
    command+=['-c:a','libvorbis','-q:a','5','-metadata','artist=Braviestale','-metadata','title='+target.stem,str(target)]
    subprocess.run(command,check=True)


class Synth:
    def __init__(self):
        self.lib=c.CDLL(ctypes.util.find_library('fluidsynth'))
        ptr=c.c_void_p; integer=c.c_int
        def bind(name,args,result):
            fn=getattr(self.lib,name); fn.argtypes=args; fn.restype=result; return fn
        self.bind=bind
        self.settings=bind('new_fluid_settings',[],ptr)()
        bind('fluid_settings_setnum',[ptr,c.c_char_p,c.c_double],integer)(self.settings,b'synth.sample-rate',RATE)
        bind('fluid_settings_setint',[ptr,c.c_char_p,integer],integer)(self.settings,b'synth.cpu-cores',1)
        self.synth=bind('new_fluid_synth',[ptr],ptr)(self.settings)
        assert bind('fluid_synth_sfload',[ptr,c.c_char_p,integer],integer)(self.synth,str(SF).encode(),1)>=0
        self.write=bind('fluid_synth_write_float',[ptr,integer,ptr,integer,integer,ptr,integer,integer],integer)
        self.handlers={
            'note_on':(bind('fluid_synth_noteon',[ptr,integer,integer,integer],integer),['note','velocity']),
            'note_off':(bind('fluid_synth_noteoff',[ptr,integer,integer],integer),['note']),
            'program_change':(bind('fluid_synth_program_change',[ptr,integer,integer],integer),['program']),
            'control_change':(bind('fluid_synth_cc',[ptr,integer,integer,integer],integer),['control','value'])}
        self.delete=bind('delete_fluid_synth',[ptr],None)
        self.delete_settings=bind('delete_fluid_settings',[ptr],None)

    def render(self,count):
        chunks=[]
        while count:
            n=min(8192,count); left=np.zeros(n,dtype=np.float32); right=np.zeros_like(left)
            assert self.write(self.synth,n,left.ctypes.data,0,1,right.ctypes.data,0,1)==0
            chunks.append(np.column_stack([left,right])); count-=n
        return chunks

    def midi(self,path):
        chunks=[]; elapsed=0; rendered=0
        for message in mido.MidiFile(path):
            elapsed+=message.time; target=round(elapsed*RATE)
            chunks.extend(self.render(target-rendered)); rendered=target
            if message.type in self.handlers:
                fn,attrs=self.handlers[message.type]
                fn(self.synth,message.channel,*[getattr(message,a) for a in attrs])
        body=np.concatenate(chunks); tail=np.concatenate(self.render(2*RATE))
        # Reciclar solo la reverberación final; las notas ya han terminado.
        count=min(len(body),len(tail)); body[:count]+=tail[:count]
        # Costura de 5 ms, sin segundos de silencio al final.
        n=round(RATE*.005); delta=body[0]-body[-1]
        body[-n:]+=np.linspace(0,1,n)[:,None]*delta
        self.delete(self.synth); self.delete_settings(self.settings)
        return body


def main():
    destination=ASSETS/'music'; destination.mkdir(parents=True,exist_ok=True)
    records=[]
    for item in json.loads((DOC/'PARTITURAS.json').read_text()):
        output=destination/(item['id']+'-v1.ogg')
        if output.exists(): raise RuntimeError('No sobrescribir: '+str(output))
        samples=Synth().midi(ROOT/item['archivo'])
        with tempfile.TemporaryDirectory(prefix='btm-audio-render-') as tmp:
            raw=__import__('pathlib').Path(tmp)/'original.wav'
            sf.write(raw,samples,RATE,subtype='FLOAT')
            normalize(raw,output,len(samples)/RATE)
        record=dict(item,ogg=str(output.relative_to(ROOT)),sha256=hashlib.sha256(output.read_bytes()).hexdigest())
        records.append(record)
        (DOC/'RENDERES.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
        print('Guardado',output.name,flush=True)


if __name__=='__main__': main()
