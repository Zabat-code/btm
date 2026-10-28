from pathlib import Path
import shutil
R=Path('/home/gerardo/Desktop/btm/jh')
Q=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/publicacion-web/review/jh-f10')
(Q/'game').mkdir(parents=True,exist_ok=True)
for p in (R/'game').iterdir():
 if p.is_file() and p.suffix in ('.rpy','.py','.json') and '_qa_' not in p.name and not p.name.startswith(('95_qa','96_qa','97_regresion')):
  shutil.copy2(p,Q/'game'/p.name)
 elif p.is_dir() and p.name not in ('cache','saves'):
  d=Q/'game'/p.name
  if not d.exists():d.symlink_to(p)
shutil.copy2(R/'tools/f10_recorrido_20261012/qa.rpy',Q/'game/99_qa_f10.rpy')
print(Q)
