from pathlib import Path
import asyncio,json,threading,functools,http.server,subprocess,unicodedata
from PIL import Image
from playwright.async_api import async_playwright
R=Path('/home/gerardo/Desktop/btm/jh');W=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo/Web');O=R/'docs/demo_20261012/qa/web';O.mkdir(exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8769),functools.partial(Quiet,directory=str(W)));threading.Thread(target=server.serve_forever,daemon=True).start()
def norm(t):return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn')
async def ocr(page,name):
 path=O/(name+'.png');await page.screenshot(path=str(path));txt=subprocess.run(['tesseract',str(path),'stdout','-l','eng','tsv'],capture_output=True,text=True,check=True).stdout;words=[]
 for l in txt.splitlines()[1:]:
  f=l.split('\t')
  if len(f)>=12 and f[11].strip():words.append({'text':f[11],'left':int(f[6]),'top':int(f[7]),'w':int(f[8]),'h':int(f[9])})
 if name in ('inicio','cargado'):
  hp=O/'header-ocr.png';Image.open(path).crop((22,22,370,125)).resize((1044,309)).save(hp)
  ht=subprocess.run(['tesseract',str(hp),'stdout','--psm','6','-l','eng'],capture_output=True,text=True,check=True).stdout
  words.extend({'text':w,'left':22,'top':22,'w':0,'h':0,'region':'header_ocr'} for w in ht.split())
 (O/(name+'.json')).write_text(json.dumps(words,ensure_ascii=False,indent=2));return words
async def click_word(page,words,label):
 candidates=[w for w in words if norm(w['text'])==norm(label)]
 assert candidates,('No se encuentra',label,[w['text'] for w in words])
 w=candidates[0];await page.mouse.click(w['left']+w['w']/2,w['top']+w['h']/2)
async def main():
 logs=[];errors=[];http_errors=[];steps=[]
 async with async_playwright() as p:
  browser=await p.chromium.launch(headless=True,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage','--num-raster-threads=1'])
  page=await browser.new_page(viewport={'width':1280,'height':720});page.on('console',lambda m:logs.append(m.type+': '+m.text));page.on('pageerror',lambda e:errors.append(str(e)));page.on('response',lambda r:http_errors.append({'url':r.url,'status':r.status}) if r.status>=400 else None)
  await page.goto('http://127.0.0.1:8769/',wait_until='domcontentloaded')
  for i in range(12):
   await page.wait_for_timeout(3000);words=await ocr(page,'menu')
   if any(norm(w['text'])=='nueva' for w in words):break
  assert any(norm(w['text'])=='nueva' for w in words),logs[-12:]
  steps.append('menú real v0.1.5');await click_word(page,words,'Nueva');await page.wait_for_timeout(1000)
  words=await ocr(page,'nombre');assert any('llamas' in norm(w['text']) for w in words),words
  await page.keyboard.press('Enter');await page.wait_for_timeout(1000)
  for i in range(8):
   words=await ocr(page,'inicio')
   if any(norm(w['text'])=='forja' for w in words) and any('exploraci' in norm(w['text']) for w in words):break
   await page.keyboard.press('Space');await page.wait_for_timeout(600)
  assert any(norm(w['text'])=='forja' for w in words),words;steps.append('nueva partida y Forja real')
  # Controles del pie en el canvas real, no acceso a estados internos.
  await page.mouse.click(765,693);await page.wait_for_timeout(700);words=await ocr(page,'guardar')
  await click_word(page,words,'Ranura');await page.wait_for_timeout(1500);words=await ocr(page,'guardado')
  assert sum('vacia' in norm(w['text']) for w in words)<6,words;steps.append('guardar ranura1')
  await page.keyboard.press('Escape');await page.wait_for_timeout(1300);await page.mouse.click(855,693);await page.wait_for_timeout(700);words=await ocr(page,'cargar')
  await click_word(page,words,'Ranura');await page.wait_for_timeout(800);words=await ocr(page,'carga-confirmacion')
  if any(norm(w['text']).strip('.,:?¡!') in ('si','yes') for w in words):await click_word(page,words,'Sí' if any(norm(w['text'])=='si' for w in words) else 'Yes');await page.wait_for_timeout(900)
  words=await ocr(page,'cargado');assert any(norm(w['text'])=='forja' for w in words),words;steps.append('cargar y regresar a Forja')
  dbs=await page.evaluate('async () => await indexedDB.databases()');assert dbs,dbs
  assert not errors and not http_errors,(errors,http_errors)
  (O/'RESULTADO.json').write_text(json.dumps({'estado':'PASS','pasos':steps,'errores_js':errors,'errores_http':http_errors,'indexeddb':dbs,'nota':'Chromium real, WebAssembly y WebGL por SwiftShader. No certifica todo el recorrido ni equipos físicos Android/Windows.'},ensure_ascii=False,indent=2));print('Web PASS',steps,flush=True)
  (O/'CONSOLE_FINAL.json').write_text(json.dumps(logs,ensure_ascii=False,indent=2));await browser.close()
try:asyncio.run(main())
finally:server.shutdown()
