from pathlib import Path
import asyncio,json,threading,functools,http.server,time
from playwright.async_api import async_playwright
R=Path('/home/gerardo/Desktop/btm/jh');W=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo/Web');O=R/'docs/demo_20261012/qa/web';O.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):
  self.send_header('Cache-Control','no-cache');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',8769),functools.partial(Quiet,directory=str(W)));threading.Thread(target=server.serve_forever,daemon=True).start()
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(headless=True,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage','--remote-debugging-port=9339','--num-raster-threads=1'])
  page=await browser.new_page(viewport={'width':1280,'height':720});logs=[];errors=[];requests=[]
  page.on('console',lambda msg:logs.append(msg.type+': '+msg.text));page.on('pageerror',lambda e:errors.append(str(e)));page.on('response',lambda resp:requests.append({'url':resp.url,'status':resp.status}) if resp.status>=400 else None)
  await page.goto('http://127.0.0.1:8769/',wait_until='domcontentloaded')
  await page.screenshot(path=str(O/'01-pagina.png'))
  (O/'DOM.txt').write_text(await page.locator('body').inner_text())
  # Guardar estado mientras se carga; las interacciones se basarán en esa vista.
  for i in range(18):
   await page.wait_for_timeout(10000)
   if i in (1,5,11,17):
    await page.screenshot(path=str(O/('carga-%02d.png'%i)))
    (O/'DOM.txt').write_text(await page.locator('body').inner_text())
    (O/'CONSOLE.json').write_text(json.dumps({'errores':errors,'console':logs[-100:],'http_errores':requests},ensure_ascii=False,indent=2))
   if 'Launching game' in await page.locator('body').inner_text():break
  await page.screenshot(path=str(O/'02-estado.png'))
  (O/'ESTADO.json').write_text(json.dumps({'url':page.url,'texto':await page.locator('body').inner_text(),'errores':errors,'http_errores':requests},ensure_ascii=False,indent=2));print('Estado web preparado para inspección',flush=True)
  # Mantener vivo el navegador y servidor para continuar tras inspeccionar.
  while True:await asyncio.sleep(15)
asyncio.run(main())
