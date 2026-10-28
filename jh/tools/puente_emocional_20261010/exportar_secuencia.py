"""Exporta únicamente la revisión del puente; no toca el editor de mapas."""
from pathlib import Path
import ast
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(__file__).parent
OUT = Path('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/escenas-puente')
ASSETS = OUT / 'assets'
ASSETS.mkdir(parents=True, exist_ok=True)
manifest = json.loads((ROOT/'docs/puente_emocional_20261010/revision_2/INTEGRACION.json').read_text())
qa_dir = ROOT/manifest['qa']
qa = json.loads((qa_dir/'resultado.json').read_text())
assert qa['resultado'] == 'PASS' and qa['guardar_cargar_panel']
assert [s['atributo'] for s in manifest['recursos']] == qa['orden']
scenes = []
for scene in manifest['recursos']:
    src = ROOT/scene['destino']
    shutil.copy2(src, ASSETS/src.name)
    scenes.append({'atributo':scene['atributo'], 'numero':scene['numero'],
        'nombre':scene['nombre'], 'arte':src.name})
say_lines = {}
for number, line in enumerate((ROOT/'game/59_secuencia_puente.rpy').read_text().splitlines(), 1):
    match = re.fullmatch(r'\s*(?:(mira|p|dorian)\s+)?(".*")', line)
    if match:
        say_lines[number] = (match[1], ast.literal_eval(match[2]).replace('[player_name!q]','Kael'))
assert len(say_lines) == len(qa['paneles']), (len(say_lines),len(qa['paneles']))
lines = []
for shot in qa['paneles']:
    speaker, text = say_lines[shot['linea']]
    shutil.copy2(qa_dir/shot['archivo'],ASSETS/shot['archivo'])
    lines.append({**shot, 'voz':{'mira':'Mira','p':'Kael','dorian':'Dorian'}.get(speaker,''),'texto':text})
for name in ('secuencia.html','secuencia.css','secuencia.js','style.css','index.html'):
    shutil.copy2(SOURCE/name, OUT/name)
for name in ('battle_boss.ogg','loss_farewell.ogg'):
    shutil.copy2(ROOT/'game/audio/music'/name,ASSETS/name)
for name in ('troll-historia','troll-segunda-batalla','formacion-1-1','formacion-2-2','primer-encuentro'):
    capture = qa_dir/(name+'.png')
    if not capture.exists():
        # Las reglas de formación no cambian en esta revisión de arte y diálogos.
        capture = ROOT/'docs/combate_formacion_20261010/qa'/(name+'.png')
    shutil.copy2(capture,ASSETS/(name+'.png'))
(OUT/'secuencia.json').write_text(json.dumps({'escenas':scenes,'lineas':lines},ensure_ascii=False,indent=2)+'\n')
print('http://127.0.0.1:8765/mapa-borrador/escenas-puente/secuencia.html')
