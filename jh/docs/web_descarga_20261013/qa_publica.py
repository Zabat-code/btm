import asyncio,json,subprocess,time,requests
from pathlib import Path
from playwright.async_api import async_playwright
O=Path('/home/gerardo/Desktop/btm/jh/docs/web_descarga_20261013');U='https://zabat-code.github.io/Braviestale-demo/jugar/'
async def main():
 for i in range(30):
  r=requests.get(U+'index.html?verify=8m13',timeout=20)
  if r.status_code==200 and 'game.zip.8m.part' in r.text:break
  print('Esperando publicación',i,flush=True);await asyncio.sleep(5)
 else:raise RuntimeError('Pages no actualizado')
 async with async_playwright() as p:
  c=await p.chromium.launch_persistent_context('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/qa-publico-chromium-v016',headless=True,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage','--num-raster-threads=1'],viewport={'width':1280,'height':720})
  g=await c.new_page();errors=[];parts=[];logs=[]
  g.on('console',lambda m:logs.append(m.text))
  g.on('requestfailed',lambda r:print('FALLO',r.url,r.failure,flush=True))
  g.on('pageerror',lambda e:errors.append(str(e)))
  c.on('request',lambda r:parts.append(r.url) if 'game.zip.part' in r.url else None)
  async def ready(name):
   for i in range(90):
    await g.wait_for_timeout(2000)
    if i%10==0:print(name,'esperando motor',i,await g.locator('#statusTextDiv').inner_text(),flush=True)
    if i%3:continue
    f=O/(name+'.png');await g.screenshot(path=str(f))
    t=subprocess.run(['tesseract',str(f),'stdout','--psm','11'],capture_output=True,text=True).stdout
    if 'Nueva' in t:return
    
    if 'No se pudo completar' in t:
     (O/'FALLO_RED.json').write_text(json.dumps({'logs':logs,'errores':errors,'partes':parts},indent=2));raise AssertionError(t)
   raise AssertionError('motor no arrancó')
  await g.goto(U+'?transporte=8m13',wait_until='domcontentloaded');await ready('inicio-corregido')
  count=len(parts);assert not errors,errors
  stored_parts=await g.evaluate("async()=>{const c=await caches.open('braviestale-download-70693f7aa97839a393a86719b71409f074cf08d6d6fc9b2bcd78529e19d65e14');return (await c.keys()).filter(r=>r.url.includes('game.zip.8m.part')).length}");assert stored_parts==26,stored_parts
  cache_keys=await g.evaluate('caches.keys()');assert any(k.startswith('braviestale-download-70693') for k in cache_keys),cache_keys
  await g.reload(wait_until='domcontentloaded');await ready('recarga-partes-guardadas')
  assert len(parts)==count,(count,len(parts))
  (O/'PUBLICO.json').write_text(json.dumps({'estado':'PASS','arranque':True,'recarga_sin_redescargar_partes':True,'peticiones_partes_iniciales':count,'errores_js':errors,'caches':cache_keys,'partes_guardadas_verificadas':stored_parts},indent=2));print('PASS motor real y recarga sin descargar partes',flush=True)
  await c.close()
asyncio.run(main())
