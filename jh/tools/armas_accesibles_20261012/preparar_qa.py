from pathlib import Path
import shutil
r=Path('/home/gerardo/Desktop/btm/jh');d=r/'docs/armas_accesibles_20261012/qa/proyecto';g=d/'game';g.mkdir(parents=True,exist_ok=True)
for f in (r/'game').glob('*.rpy'): shutil.copy2(f,g/f.name)
for f in (r/'game').iterdir():
 if f.suffix in ('.rpy','.rpyc') or f.name in ('cache','saves','__pycache__'):continue
 t=g/f.name
 if not t.exists():t.symlink_to(f,target_is_directory=f.is_dir())
shutil.copy2(r/'tools/armas_accesibles_20261012/qa_armas.rpy',g/'zz_qa_armas.rpy')
print(d)
