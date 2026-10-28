"""Copia aislada para comprobar la formación y la información de combate."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
OUT = Path('/tmp/jh-combate-formacion-20261010')
GAME = OUT / 'game'
GAME.mkdir(parents=True, exist_ok=True)
(ROOT / 'docs/combate_formacion_20261010/qa').mkdir(parents=True, exist_ok=True)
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
shutil.copy2(Path(__file__).with_name('qa_formacion.rpy'), GAME / '99_qa_formacion.rpy')
print(OUT)
