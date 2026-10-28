"""Prepara solo la copia temporal de QA; conserva los resultados anteriores."""
from datetime import datetime
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
OUT = Path('/tmp/jh-ciudadela-interfaz-20261010')
GAME = OUT / 'game'
GAME.mkdir(parents=True, exist_ok=True)
QA = ROOT / 'docs/dialogos_geometria_20261010/qa'
QA.mkdir(parents=True, exist_ok=True)
if any(QA.iterdir()):
    previous = QA.parent / ('qa-anterior-' + datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
    previous.mkdir()
    for source in QA.iterdir():
        shutil.move(str(source), str(previous / source.name))
park = OUT / 'qa-antes-geometria'
park.mkdir(exist_ok=True)
for name in ('99_propuesta.rpy', '99_qa_ciudadela.rpy', '99_revision_inicio.rpy', '99_qa_puente.rpy', '99_qa_dialogos_grandes.rpy'):
    for suffix in ('', 'c'):
        source = GAME / (name + suffix)
        if source.exists():
            shutil.move(str(source), str(park / source.name))
for source in (ROOT / 'game').glob('*.rpy'):
    shutil.copy2(source, GAME / source.name)
for name in ('images', 'gui', 'audio', 'data', 'libs', 'tools'):
    source, link = ROOT / 'game' / name, GAME / name
    if source.exists() and not link.exists():
        link.symlink_to(source, target_is_directory=True)
for name in ('python-packages', 'tl'):
    source = ROOT / 'game' / name
    if source.exists():
        shutil.copytree(source, GAME / name, dirs_exist_ok=True)
shutil.copy2(Path(__file__).with_name('qa_geometria.rpy'), GAME / '99_qa_geometria.rpy')
print(OUT)
