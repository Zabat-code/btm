from pathlib import Path
import json,markdown,re,hashlib
W=Path('/home/gerardo/Desktop/Braviestale-Wiki');O=Path('/home/gerardo/Desktop/btm/jh/docs/revision_agentes_20261012')
pages=[];targets=[q.name for q in W.glob('*.md')]
for q in [W/'README.md']+sorted(q for q in W.glob('*.md') if q.name!='README.md'):
 text=q.read_text();body=markdown.markdown(text,extensions=['tables','fenced_code'])
 for target in targets:body=body.replace('href="'+target+'"','href="#'+Path(target).stem+'"')
 pages.append(dict(id=q.stem,title=next((l.lstrip('# ') for l in text.splitlines() if l.startswith('# ')),q.stem),text=text,body=body))
t=(W/'index.html').read_text();a=t.index('const pages=')+len('const pages=');z=t.index(';const links=',a);t=t[:a]+json.dumps(pages,ensure_ascii=False).replace('</','<\\/')+t[z:];(W/'index.html').write_text(t)
errs=[]
for q in W.glob('*.md'):
 for ref in re.findall(r'\]\(([^)]+)\)',q.read_text()):
  if ref.startswith(('http:','https:','/','#','mailto:')):continue
  p=W/ref.split('#')[0]
  if not p.exists():errs.append({'pagina':q.name,'enlace':ref})
records=json.loads((W/'fuentes/MANIFIESTO.json').read_text());bad=[x['id'] for x in records if hashlib.sha256((W/x['copia']).read_bytes()).hexdigest()!=x['sha256']]
res={'paginas':len(pages),'fuentes':len(records),'fuentes_alteradas':bad,'enlaces_rotos':errs,'lector_igual_markdown':all(p['text']==(W/(p['id']+'.md')).read_text() for p in json.loads(t[a:t.index(';const links=',a)]))}
(O/'WIKI_VERIFICACION.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));print(json.dumps(res,ensure_ascii=False))
