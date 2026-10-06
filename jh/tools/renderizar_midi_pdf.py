#!/usr/bin/env python3
"""Renderiza los 32 MIDI originales a OGG Vorbis para Ren'Py, sin dispositivo de audio.
Python/mido, libfluidsynth, ffmpeg y FluidR3 GM. Respaldos antes de sobrescribir.
"""
from pathlib import Path
import ctypes as c
import ctypes.util
import shutil
import subprocess
import tempfile
import wave
import mido

PROJECT=Path(__file__).resolve().parents[1]
SOURCE=Path('/home/gerardo/Desktop/Braviestale_MIDI')
DEST=PROJECT/'game/audio/music'
BACKUP=PROJECT.parent/'backups/audio-midi-pdf-20261001'
SF=Path('/usr/share/sounds/sf2/FluidR3_GM.sf2')
RATE=44100

def main():
    DEST.mkdir(parents=True,exist_ok=True)
    BACKUP.mkdir(parents=True,exist_ok=True)
    source_dest=PROJECT/'game/docs_audio/sources/midi/pdf_20261001'
    source_dest.mkdir(parents=True,exist_ok=True)
    lib=c.CDLL(ctypes.util.find_library('fluidsynth'))
    def bind(name,args,result):
        f=getattr(lib,name);f.argtypes=args;f.restype=result;return f
    ptr=c.c_void_p;integer=c.c_int
    settings=bind('new_fluid_settings',[],ptr)()
    bind('fluid_settings_setnum',[ptr,c.c_char_p,c.c_double],integer)(settings,b'synth.sample-rate',RATE)
    bind('fluid_settings_setint',[ptr,c.c_char_p,integer],integer)(settings,b'synth.cpu-cores',1)
    new=bind('new_fluid_synth',[ptr],ptr)
    load=bind('fluid_synth_sfload',[ptr,c.c_char_p,integer],integer)
    write=bind('fluid_synth_write_s16',[ptr,integer,ptr,integer,integer,ptr,integer,integer],integer)
    handlers={
       'note_on':(bind('fluid_synth_noteon',[ptr,integer,integer,integer],integer),['note','velocity']),
       'note_off':(bind('fluid_synth_noteoff',[ptr,integer,integer],integer),['note']),
       'program_change':(bind('fluid_synth_program_change',[ptr,integer,integer],integer),['program']),
       'control_change':(bind('fluid_synth_cc',[ptr,integer,integer,integer],integer),['control','value']),
       'pitchwheel':(bind('fluid_synth_pitch_bend',[ptr,integer,integer],integer),['pitch'])}
    delete=bind('delete_fluid_synth',[ptr],None)
    for midi_path in sorted(SOURCE.glob('*.mid')):
        output=DEST/(midi_path.stem+'.ogg')
        if output.exists() and not (BACKUP/output.name).exists():shutil.copy2(output,BACKUP/output.name)
        shutil.copy2(midi_path,source_dest/midi_path.name)
        synth=new(settings)
        assert load(synth,str(SF).encode(),1)>=0
        with tempfile.TemporaryDirectory(prefix='btm-midi-') as temp:
            wav=Path(temp)/'render.wav'
            with wave.open(str(wav),'wb') as w:
                w.setnchannels(2);w.setsampwidth(2);w.setframerate(RATE)
                def render(frames):
                    while frames:
                        count=min(frames,4096);buffer=(c.c_short*(count*2))()
                        assert write(synth,count,buffer,0,2,buffer,1,2)==0
                        w.writeframes(bytes(buffer));frames-=count
                elapsed=0.;frames_done=0
                for msg in mido.MidiFile(midi_path):
                    elapsed+=msg.time;target=round(elapsed*RATE)
                    render(target-frames_done);frames_done=target
                    if msg.type in handlers:
                        f,attrs=handlers[msg.type]
                        args=[getattr(msg,a) for a in attrs]
                        if msg.type=='pitchwheel':args[0]+=8192
                        f(synth,msg.channel,*args)
                # Conserva la cola de la cadencia final para no cortar la reverberación.
                render(2*RATE)
            subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(wav),
                '-af','loudnorm=I=-20:TP=-2:LRA=11','-ar',str(RATE),'-c:a','libvorbis','-q:a','5',
                '-metadata','title='+midi_path.stem,'-metadata','artist=Braviestale',str(output)],check=True)
        delete(synth)
        print('OK',output.name,flush=True)
    bind('delete_fluid_settings',[ptr],None)(settings)
    shutil.copy2(SOURCE/'generar_midis_braviestale.py',source_dest/'generar_midis_braviestale.py')
    shutil.copy2(SOURCE/'CATALOGO.csv',source_dest/'CATALOGO.csv')
    print('32 OGG completos, fuentes MIDI conservadas.',flush=True)

if __name__=='__main__':main()
