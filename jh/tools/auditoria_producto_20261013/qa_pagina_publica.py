from pathlib import Path
import asyncio,json,subprocess,unicodedata,hashlib
from playwright.async_api import async_playwright
from PIL import Image
BASE='https://zabat-code.github.io/Braviestale-demo/'
OUT=Path('/home/gerardo/Desktop/btm/jh/docs/auditoria_producto_20261013/qa/pagina-publica');OUT.mkdir(exist_ok=True)
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
async def ocr(page,name):
 p=OUT/(name+'.png');await page.screenshot(path=str(p),timeout=120000)
 data=subprocess.run(['tesseract',str(p),'stdout','-l','eng','--psm','11','tsv'],capture_output=True,text=True,check=True).stdout
 words=[]
 for line in data.splitlines()[1:]:
  f=line.split('\t')
  if len(f)>=12 and f[11].strip():words.append({'text':f[11],'x':int(f[6])+int(f[8])/2,'y':int(f[7])+int(f[9])/2})
 if name in ('forja-web','cargado-web','volver-web'):
  hp=OUT/'cabecera-ocr.png';Image.open(p).crop((22,22,450,104)).resize((1284,246)).save(hp)
  header=subprocess.run(['tesseract',str(hp),'stdout','--psm','6','-l','eng'],capture_output=True,text=True,check=True).stdout
  words.extend({'text':w,'x':22,'y':22} for w in header.split())
 return words
async def clickword(page,words,needle):
 target=next(w for w in words if norm(w['text'])==norm(needle))
 await page.mouse.click(target['x'],target['y'])
async def main():
 errors=[];bad=[];steps=[];part_hashes={};part_tasks=[]
 host=json.loads(Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/publicacion-auditoria-v017/docs/jugar/hosting-chunks.json').read_text())
 expected_parts={p['url']:p['sha256'] for p in host['parts']}
 async def check_part(response):
  name=response.url.split('/')[-1].split('?')[0]
  if name not in expected_parts:return
  data=await response.body();digest=hashlib.sha256(data).hexdigest();assert digest==expected_parts[name],name
  part_hashes[name]=digest
 async with async_playwright() as p:
  ctx=await p.chromium.launch_persistent_context('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/qa-publico-chromium-auditoria-v017',headless=True,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage','--num-raster-threads=1'],viewport={'width':1366,'height':900},reduced_motion='reduce')
  page=await ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('response',lambda r:bad.append({'url':r.url,'status':r.status}) if r.status>=400 else None)
  await page.goto(BASE+'?revision=017',wait_until='networkidle',timeout=60000)
  assert '0.1.7' in await page.locator('#descargar').inner_text()
  await page.locator('#language-toggle').click();assert await page.locator('html').get_attribute('lang')=='en'
  await page.locator('#language-toggle').click();assert await page.locator('html').get_attribute('lang')=='es';steps.append('idiomas ES/EN')
  before=await page.locator('[data-character]:visible').first.get_attribute('data-character')
  await page.locator('#characters-next').hover();await page.wait_for_timeout(700)
  after=await page.locator('[data-character]:visible').first.get_attribute('data-character');assert before!=after
  await page.mouse.move(10,10);steps.append('personajes por hover')
  await page.locator('#escenas').scroll_into_view_if_needed()
  initial=await page.locator('#escenas').get_attribute('data-scene')
  await page.locator('[data-scene-card][data-position="next"] button').click()
  assert await page.locator('#escenas').get_attribute('data-scene')!=initial
  await page.locator('[data-scene-card][data-position="active"] button').click()
  assert await page.locator('#lightbox').evaluate('(d)=>d.open')
  src=await page.locator('#lightbox-image').get_attribute('src');await page.keyboard.press('ArrowRight')
  assert await page.locator('#lightbox-image').get_attribute('src')!=src
  await page.keyboard.press('Escape');assert not await page.locator('#lightbox').evaluate('(d)=>d.open');steps.append('carrusel y ampliación')
  await page.locator('#audio-toggle').click();await page.wait_for_timeout(400)
  assert await page.locator('#ambient-audio').evaluate('(a)=>!a.paused')
  await page.locator('#pause-audio').click();assert await page.locator('#ambient-audio').evaluate('(a)=>a.paused');steps.append('música y pausa')
  for name in ('manual.html','guia.html'):
   doc=await ctx.new_page();response=await doc.goto(BASE+name,wait_until='networkidle');assert response.status==200
   assert await doc.locator('main').inner_text();await doc.close()
  steps.append('manual y guía')
  await page.locator('#jugar').scroll_into_view_if_needed();await page.locator('#start-game').click()
  assert await page.locator('#game-frame').get_attribute('src')=='jugar/'
  assert await page.locator('#start-game').is_disabled() and await page.locator('#fullscreen-game').is_enabled()
  await page.locator('#fullscreen-game').click();await page.wait_for_timeout(500)
  assert await page.evaluate('!!document.fullscreenElement') or 'pestaña' in await page.locator('#web-status').inner_text()
  steps.append('lanzamiento y pantalla completa');await page.close()
  mobile=await ctx.new_page();await mobile.set_viewport_size({'width':390,'height':844});await mobile.goto(BASE,wait_until='networkidle')
  assert await mobile.locator('[data-character]:visible').count()==1
  assert await mobile.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
  await mobile.screenshot(path=str(OUT/'movil.png'));await mobile.close();steps.append('móvil sin desborde')
  game=await ctx.new_page();await game.set_viewport_size({'width':1280,'height':720});game.on('pageerror',lambda e:(errors.append(str(e)),print('ERROR WEB',str(e),flush=True)))
  game.on('response',lambda r:bad.append({'url':r.url,'status':r.status}) if r.status>=400 else None)
  await game.goto(BASE+'jugar/',wait_until='domcontentloaded',timeout=60000)
  for i in range(240):
   await game.wait_for_timeout(3000);words=await ocr(game,'menu-web')
   if any(norm(w['text'])=='nueva' for w in words):break
   if i%10==0:print('Esperando motor web',i,await game.locator('#statusTextDiv').inner_text(),flush=True)
  assert any(norm(w['text'])=='nueva' for w in words),words
  cached=await game.evaluate("""async(identity)=>{const c=await caches.open('braviestale-download-'+identity);const out={};for(const req of await c.keys()){const data=await (await c.match(req)).arrayBuffer();const digest=await crypto.subtle.digest('SHA-256',data);out[new URL(req.url).pathname.split('/').pop()]=Array.from(new Uint8Array(digest)).map(n=>n.toString(16).padStart(2,'0')).join('');}return out;}""",host['game_zip_sha256'])
  assert all(cached.get(k)==v for k,v in expected_parts.items()), (len(cached),len(expected_parts))
  part_hashes={k:cached[k] for k in expected_parts}
  steps.append('motor WebAssembly inicia y todas las partes SHA256 verificadas');print('Motor inicia',flush=True)
  await clickword(game,words,'Nueva');await game.wait_for_timeout(1200)
  words=await ocr(game,'nombre-web');assert any('llamas' in norm(w['text']) for w in words)
  await game.keyboard.press('Enter');await game.wait_for_timeout(1000)
  for i in range(12):
   words=await ocr(game,'forja-web')
   if any(norm(w['text'])=='forja' for w in words) and any('exploraci' in norm(w['text']) for w in words):break
   await game.keyboard.press('Space');await game.wait_for_timeout(600)
  assert any(norm(w['text'])=='forja' for w in words),words
  await game.mouse.click(765,693);await game.wait_for_timeout(800);words=await ocr(game,'guardar-web')
  await clickword(game,words,'Ranura');await game.wait_for_timeout(2200);await ocr(game,'guardado-web')
  await game.keyboard.press('Escape');await game.wait_for_timeout(1000);words=await ocr(game,'volver-web')
  await game.mouse.click(855,693);await game.wait_for_timeout(800);words=await ocr(game,'cargar-web')
  await clickword(game,words,'Ranura');await game.wait_for_timeout(1000);words=await ocr(game,'confirmar-web')
  if any(norm(w['text']).strip('.,:?¡!') in ('si','yes') for w in words):await clickword(game,words,'Sí' if any(norm(w['text'])=='si' for w in words) else 'Yes');await game.wait_for_timeout(1000)
  words=await ocr(game,'cargado-web');assert any(norm(w['text'])=='forja' for w in words)
  assert await game.evaluate('async()=>await indexedDB.databases()');steps.append('nueva partida, guardar y cargar')
  assert not errors and not bad,(errors,bad)
  OUT.joinpath('RESULTADO.json').write_text(json.dumps({'estado':'PASS','pasos':steps,'errores_js':errors,'errores_http':bad,'partes_sha256':part_hashes,'limites':'Chromium anónimo en el sitio público; no certificar todo el recorrido ni dispositivos físicos.'},ensure_ascii=False,indent=2))
  print('PASS',steps,flush=True);await ctx.close()
asyncio.run(main())
