"""Audita archivos vigentes y selector real; no ejecuta/modifica el juego."""
import ast
import hashlib
import json
import re
import textwrap
from types import SimpleNamespace
import numpy as np
import soundfile as sf
import mido
from specs import ROOT, DOC, MUSIC, SFX, AMBIENCE


def main():
    DOC.mkdir(parents=True, exist_ok=True)
    code = (ROOT/'game/00_audio.rpy').read_text()
    tree = ast.parse(textwrap.dedent(code.split('init -30 python:\n',1)[1].split('\n# Global confirmation',1)[0]))
    values = {}
    for n in tree.body:
        if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
            try: values[n.targets[0].id] = ast.literal_eval(n.value)
            except (TypeError,ValueError): pass
    alder=next(n for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='ALDENBROCK_AUDIO_NODES')
    values['ALDENBROCK_AUDIO_NODES']=set(ast.literal_eval(alder.value.args[0]))
    # Mismos alias que el código, para evaluar únicamente su selector puro.
    values['AUDIO_MUSIC'].update(forest=values['AUDIO_MUSIC']['gray_forest'])
    values.update(store=SimpleNamespace(bloque='mañana'), NODOS={})
    fn = next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_world_audio_for_node')
    exec(compile(ast.Module(body=[fn],type_ignores=[]),'selector_audio_actual','exec'), values)
    ids=['puerto_ballenar','caleta_rovena','bahia_wyndmere','lumenia','slevferia','extenia','qaz_plaza','barco_proa','qaz_hangar']
    probes = {n:values['_world_audio_for_node'](n) for n in ids}
    sources=ROOT/'game/docs_audio/sources/midi/pdf_20261001'
    inventory=[]
    for path in sorted((ROOT/'game/audio').rglob('*')):
        if path.suffix.lower() not in {'.ogg','.wav','.mp3'}: continue
        if 'ampliacion_20261011' in path.parts: continue
        samples,rate=sf.read(path,always_2d=True)
        midi=sources/(path.stem+'.mid')
        stats=dict(archivo=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),segundos=round(len(samples)/rate,3),rate=rate,canales=samples.shape[1],pico_dbfs=round(20*np.log10(max(1e-12,np.max(np.abs(samples)))),2),rms_dbfs=round(20*np.log10(max(1e-12,np.sqrt(np.mean(samples*samples)))),2))
        if midi.is_file():
            mf=mido.MidiFile(midi)
            stats['midi']={'programas_gm_0':[m.program for t in mf.tracks for m in t if m.type=='program_change'],'tempo_bpm':[round(mido.tempo2bpm(m.tempo),2) for t in mf.tracks for m in t if m.type=='set_tempo'],'compas':[(m.numerator,m.denominator) for t in mf.tracks for m in t if m.type=='time_signature'],'notas':sum(m.type=='note_on' and m.velocity>0 for t in mf.tracks for m in t)}
        inventory.append(stats)
    refs={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'game/00_audio.rpy',ROOT/'game/09_combate.rpy',ROOT/'game/59_audio_puente_emocional.rpy',ROOT/'game/67_campana_viajes.rpy']}
    calls=[]
    for p in sorted((ROOT/'game').glob('*.rpy')):
        if re.match(r'(95|98|99)',p.name): continue
        for no,line in enumerate(p.read_text().splitlines(),1):
            if any(v in line for v in ['audio_sfx(', 'audio_magic(', 'audio_weapon_attack(', 'audio_weapon_hit(', 'audio_scene_start(', 'play sound ']):
                calls.append({'archivo':str(p.relative_to(ROOT)),'linea':no,'codigo':line.strip()})
    result={'registrados':{k:len(values[k])-(1 if k=='AUDIO_MUSIC' else 0) for k in ['AUDIO_MUSIC','AUDIO_SFX','AUDIO_AMBIENCE']},'archivos':inventory,'selector_actual_pruebas':probes,'referencias_codigo_sha256':refs,'llamadas':calls,'alcance':'Archivos y código actuales; análisis de MIDI/mezcla, no escucha perceptual ni recorrido integral en RenPy. Sin cambios de integración.','hallazgos':['Siete plazas posteriores sin tema propio en selector actual.','Cue de avión y barco no seleccionado por localización en 00_audio.rpy.','Arco y mano limpia caen al efecto de espada.','Luz ofensiva y cura comparten firma; hielo no tiene clave propia.','Estados/combo/enemigos carecen de firmas específicas para las nuevas mecánicas.','Mantener silencio/lluvia suave y gotera de Karmilla cada 90 segundos; no reemplazar con música ni trueno.'],'produccion':{'musica':MUSIC,'sfx':SFX,'ambientes':AMBIENCE}}
    (DOC/'AUDITORIA.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'musica_registrada':result['registrados']['AUDIO_MUSIC'],'archivos_existentes':len(inventory),'temas_nuevos':len(MUSIC),'efectos_nuevos':len(SFX),'ambientes_nuevos':len(AMBIENCE)},ensure_ascii=False))


if __name__=='__main__': main()
