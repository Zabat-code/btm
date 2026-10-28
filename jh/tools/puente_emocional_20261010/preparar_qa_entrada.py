"""Prepara la copia temporal; no exporta ni toca las pestañas del autor."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
OUT = Path('/tmp/jh-ciudadela-interfaz-20261010')
GAME = OUT / 'game'
GAME.mkdir(parents=True, exist_ok=True)
(ROOT / 'docs/dialogos_entrada_20261010/qa').mkdir(parents=True, exist_ok=True)
park = OUT / 'qa-antes-entrada'
park.mkdir(exist_ok=True)
for name in ('99_propuesta', '99_qa_ciudadela', '99_revision_inicio', '99_qa_puente', '99_qa_dialogos_grandes', '99_qa_geometria'):
    for suffix in ('.rpy', '.rpyc'):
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
shutil.copy2(Path(__file__).with_name('qa_entrada.rpy'), GAME / '99_qa_entrada.rpy')
print(OUT)
