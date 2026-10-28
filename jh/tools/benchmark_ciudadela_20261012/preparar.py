from pathlib import Path
import shutil,json,hashlib
r=Path('/home/gerardo/Desktop/btm/jh');q=Path('/tmp/btm-benchmark-ciudadela-20261012')
(q/'game').mkdir(parents=True,exist_ok=True);m={}
for p in (r/'game').iterdir():
 if p.is_file() and p.suffix in ('.rpy','.py','.json') and '_qa_' not in p.name and not p.name.startswith(('95_qa','96_qa','97_regresion')):
  shutil.copy2(p,q/'game'/p.name);m[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
 elif p.is_dir() and p.name not in ('cache','saves'):
  t=q/'game'/p.name
  if not t.exists():t.symlink_to(p)
shutil.copy2(r/'tools/benchmark_ciudadela_20261012/bots.rpy',q/'game/99_qa_benchmark.rpy')
(r/'docs/benchmark_ciudadela_20261012/fuentes.json').write_text(json.dumps(m,indent=2))
print(q)
