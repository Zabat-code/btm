import json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
p=root/'docs/arte/ciudades_20261011/FICHAS_Y_PROMPTS.json'
fs=json.loads(p.read_text())
for i,f in enumerate(fs):
    original=f.setdefault('prompt_base',f['prompt'])
    extra=''
    if i>=40: extra+=' Strictly no banners, no hanging flag-shaped textiles, no coats of arms.'
    if i>=17 and f['id'].endswith('_exterior'):
        if i<27: extra+=' IMPORTANT: camera is outside the settlement in wild terrain, town only far behind; NO dock, quay, harbor promenade or large urban buildings in foreground.'
        else: extra+=' IMPORTANT: wild terrain outside town, town only far behind; NO urban quay or big foreground buildings.'
    f['prompt']=original+extra
p.write_text(json.dumps(fs,ensure_ascii=False,indent=2)+'\n')
