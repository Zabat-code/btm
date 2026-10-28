from pathlib import Path
import shutil, hashlib, json
r=Path('/home/gerardo/Desktop/btm/jh'); q=Path('/tmp/btm-dificultad-aldea-20261012')
(q/'game').mkdir(parents=True,exist_ok=True)
manifest={}
for p in (r/'game').iterdir():
 if p.is_file() and p.suffix in ('.rpy','.py','.json') and '_qa_' not in p.name and not p.name.startswith(('95_qa','96_qa','97_regresion')):
  shutil.copy2(p,q/'game'/p.name); manifest[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
 elif p.is_dir() and p.name not in ('cache','saves'):
  dest=q/'game'/p.name
  if not dest.exists(): dest.symlink_to(p)
shutil.copy2(r/'tools/dificultad_aldea_20261012/qa.rpy',q/'game/99_qa_dificultad.rpy')
(r/'docs/dificultad_aldea_20261012/fuentes.json').write_text(json.dumps(manifest,indent=2))
print(q)
