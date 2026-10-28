from pathlib import Path
import shutil
R=Path('/home/gerardo/Desktop/btm/jh');Q=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/publicacion-web/review/jh-ui-mapa');(Q/'game').mkdir(parents=True,exist_ok=True)
for p in (R/'game').iterdir():
 if p.is_file() and p.suffix in ('.rpy','.py','.json') and not p.name[:2].isdigit() or p.is_file() and p.suffix in ('.rpy','.py','.json') and int(p.name[:2])<95:
  shutil.copy2(p,Q/'game'/p.name)
 elif p.is_dir() and p.name not in ('cache','saves'):
  d=Q/'game'/p.name
  if not d.exists():d.symlink_to(p)
shutil.copy2(R/'tools/interfaz_mapa_revision_20261012/qa.rpy',Q/'game/99_qa_ui_mapa.rpy')
print(Q)

p=Q/'game/screens.rpy';s=p.read_text();s=s.replace('screen choice(items):\n','screen choice(items):\n    if getattr(store, "um_tienda", False):\n        timer 1 repeat True action Function(um_miranda, items)\n',1);s=s.replace('screen say(who, what, dialogue_color="#9da7b5"):\n','screen say(who, what, dialogue_color="#9da7b5"):\n    if getattr(store, "um_tienda", False):\n        timer 1 repeat True action Function(um_miranda)\n',1);p.write_text(s)
