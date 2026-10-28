"""Exportación local separada: no abre, recarga ni modifica el editor del autor."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/puente_emocional_20261010"
OUT = Path("/home/gerardo/Desktop/Mapa-Ciudadela-borrador/escenas-puente")
ASSETS = OUT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
for name in ("index.html", "style.css", "visor.js", "qa-captura.html"):
    shutil.copy2(Path(__file__).with_name(name), OUT / name)
for name in ("comic-v1.png", "escena-v1.png", "escena-v2.png"):
    shutil.copy2(DOC / "arte" / name, ASSETS / name)
for name in ("dialogo-actual.png", "dialogo-grande-mira.png", "dialogo-grande-kael.png"):
    shutil.copy2(DOC / "qa" / name, ASSETS / name)
QA = ROOT / "docs/dialogos_grandes_20261010/qa"
for name in ("mira", "kael"):
    shutil.copy2(QA / ("duo-" + name + ".png"), ASSETS / ("dialogo-aplicado-" + name + ".png"))
for name in ("mira", "dorian", "theron", "kael"):
    shutil.copy2(QA / ("trio-" + name + ".png"), ASSETS / ("trio-" + name + ".png"))
GEOMETRIA = ROOT / "docs/dialogos_geometria_20261010/qa"
for name in ("mira", "dorian", "theron", "kael"):
    shutil.copy2(GEOMETRIA / ("trio-" + name + ".png"), ASSETS / ("trio-geometria-" + name + ".png"))
for name in ("battle_boss.ogg", "loss_farewell.ogg", "inn_home.ogg"):
    shutil.copy2(ROOT / "game/audio/music" / name, ASSETS / name)
shutil.copy2(ROOT / "game/audio/ambience/amb_lluvia_suave-v1.ogg", ASSETS / "amb_lluvia_suave-v1.ogg")
shutil.copy2(ROOT / "game/audio/ambience/gotera_karmilla-v1.ogg", ASSETS / "gotera_karmilla-v1.ogg")
print("http://127.0.0.1:8765/mapa-borrador/escenas-puente/")
