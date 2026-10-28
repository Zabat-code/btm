"""Usa el contenedor de QA ya autorizado, sin cambiar guardadas ni pantallas de JH."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
OUT = Path("/tmp/jh-ciudadela-interfaz-20261010")
GAME = OUT / "game"
GAME.mkdir(parents=True, exist_ok=True)
# Apartar las herramientas de la revisión anterior, incluidas sus callbacks de carga.
anterior = OUT / "herramientas-revision-ciudadela"
anterior.mkdir(exist_ok=True)
for name in ("99_propuesta.rpy", "99_qa_ciudadela.rpy", "99_revision_inicio.rpy"):
    for ext in ("", "c"):
        source = GAME / (name + ext)
        if source.exists():
            shutil.move(str(source), str(anterior / source.name))
for source in (ROOT / "game").glob("*.rpy"):
    shutil.copy2(source, GAME / source.name)
for name in ("images", "gui", "audio", "data", "libs", "tools"):
    source, link = ROOT / "game" / name, GAME / name
    if source.exists() and not link.exists():
        link.symlink_to(source, target_is_directory=True)
for name in ("python-packages", "tl"):
    shutil.copytree(ROOT / "game" / name, GAME / name, dirs_exist_ok=True)
shutil.copy2(Path(__file__).with_name("qa_puente.rpy"), GAME / "99_qa_puente.rpy")
(GAME / "99_revision_inicio.rpy").write_text(
    'init 999 python:\n'
    '    config.label_overrides["start"] = "qa_puente_emocional"\n'
    '    config.label_overrides["_main_menu"] = "qa_puente_saltar_menu"\n')
print(OUT)
