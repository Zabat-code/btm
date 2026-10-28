from pathlib import Path
import shutil
src=Path('/home/gerardo/Desktop/btm/jh/game');dst=Path('/tmp/jh-combos-qa-20261012/game');dst.mkdir(parents=True,exist_ok=True)
for p in src.iterdir():
 t=dst/p.name
 if p.is_dir():
  if p.name in ('cache','saves'):continue
  if p.name in ('data','tl'):
   if t.exists():shutil.rmtree(t)
   shutil.copytree(p,t)
  elif not t.exists():t.symlink_to(p,target_is_directory=True)
 elif p.suffix!='.rpyc':shutil.copy2(p,t)
for p in dst.glob('*.rpyc'):p.unlink()
shutil.copy2('/home/gerardo/Desktop/btm/jh/docs/combos_estrategicos_20261012/qa.rpy.txt',dst/'zz_qa_combos.rpy')
