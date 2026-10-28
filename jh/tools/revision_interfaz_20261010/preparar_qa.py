"""Proyecto Ren'Py aislado para el mapa y siete propuestas de HUD."""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = Path('/tmp/jh-ciudadela-interfaz-20261010')
game = OUT / 'game'
game.mkdir(parents=True, exist_ok=True)
for source in (ROOT / 'game').glob('*.rpy'):
    shutil.copy2(source, game / source.name)
for name in ('images', 'gui', 'audio', 'data', 'libs', 'tools'):
    source = ROOT / 'game' / name
    link = game / name
    if source.exists() and not link.exists():
        link.symlink_to(source, target_is_directory=True)
for name in ('python-packages', 'tl'):
    shutil.copytree(ROOT / 'game' / name, game / name, dirs_exist_ok=True)
for name in ('propuesta.rpy', 'qa_ciudadela.rpy'):
    shutil.copy2(Path(__file__).with_name(name), game / ('99_' + name))
shutil.copy2('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', game / 'propuesta_serif.ttf')
label = 'qa_ciudadela_autor' if '--mapa' in sys.argv else 'qa_propuesta_interfaz'
(game / '99_revision_inicio.rpy').write_text(
    'init 999 python:\n'
    '    config.label_overrides["start"] = "%s"\n'
    '    config.label_overrides["_main_menu"] = "qa_revision_saltar_menu"\n' % label)
print(OUT)
