from pathlib import Path
import json,hashlib,shutil,zipfile
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');D=R/'docs/demo_20261012';qa=D/'qa'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
j=json.loads((O/'ENTREGA.json').read_text());assert j['estado']=='PASS'
for p in j['paquetes']:
 assert sha(Path(p['archivo']))==p['sha256']
assert sha(Path(j['fuente']['archivo']))==j['fuente']['sha256']
assert json.loads((qa/'web/RESULTADO.json').read_text())['estado']=='PASS'
assert all(p['resultado'].get('estado')=='PASS' for p in json.loads((qa/'ARRANQUES.json').read_text()))
assert all(p['resultado'].get('estado')=='PASS' for p in json.loads((qa/'HOSPITAL.json').read_text()))
# La prueba de arranque extrajo copias de binarios ya conservados en los paquetes.
cleaned=[]
for name in ('braviestale-demo015-linux','braviestale-demo015-smoke-fuentes','braviestale-demo015-smoke-Linux','braviestale-demo015-smoke-Windows-RPA'):
 p=Path('/tmp')/name
 if not p.exists():continue
 assert not p.is_symlink() and p.parent==Path('/tmp')
 assert list(p.rglob('jh.rpa')) or (p/'game/zz_smoke.rpy').exists()
 size=sum(q.stat().st_size for q in p.rglob('*') if q.is_file() and not q.is_symlink())
 shutil.rmtree(p);cleaned.append({'temporal':str(p),'bytes':size})
rpa=qa/'Windows-jh.rpa'
if rpa.exists():
 win=next(p for p in j['paquetes'] if p['plataforma']=='Windows')
 with zipfile.ZipFile(win['archivo']) as z:
  n=next(n for n in z.namelist() if n.endswith('/game/jh.rpa'))
  with z.open(n) as f:expected=hashlib.file_digest(f,'sha256').hexdigest()
 assert sha(rpa)==expected;size=rpa.stat().st_size;rpa.unlink();cleaned.append({'temporal':str(rpa),'bytes':size,'copia_archivo_verificada':True})
(D/'TEMPORALES_RETIRADOS.json').write_text(json.dumps(cleaned,indent=2))
summary={'estado':'LISTAS','version':'0.1.5','publicado':False,'paquetes':j['paquetes'],'fuentes_optimizadas':j['fuente'],'QA':['lint','622recursos idénticos en cuatro plataformas','integridad CRC/SHA256','firmaAPK compatible','minSDK21/ABIs','arranque con motorLinux distribuido','contenidoWindows RPA en motorLinux','arranque/save/load Chromium real','hospitalLuz/Fuego/corte al cargar','objetos e interfaces nativos'],'limites':['EjecutableWindows no probado en Windows','APK no ejecutado en teléfono físico','Balance y todo el recorrido no certificados'],'originales_y_versiones_anteriores_conservados':True,'organizacion':str(D/'ORGANIZACION.json'),'temporales_bytes_liberados':sum(c['bytes'] for c in cleaned)}
(D/'RESULTADO_FINAL.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));(O/'RESULTADO_VERIFICACION.json').write_text((D/'RESULTADO_FINAL.json').read_text())
text='DEMO0.1.5 LISTA · Windows/Linux/APK/Web.\n\nCarpeta Para-subir: cuatro paquetes, instrucciones y SHA256.\nFuente optimizada sin claves: ZIP en carpeta superior.\nResultados y límites: RESULTADO_VERIFICACION.json.\nCorte: hospital después del asalto de Ciudadela.\nOriginales conservados; no se ha publicado nada.\n'
(O/'LEEME.txt').write_text(text);(D/'ESTADO.txt').write_text(text)
hub=Path('/home/gerardo/Desktop/Braviestale');(hub/'LEEME.txt').write_text('BRAVIESTALE · 12 OCTUBRE2026\n\n01_Juego_JH: maestro.\n02_Demo_actual/Para-subir: demos0.1.5 Windows/Linux/APK/Web listas, instrucciones y SHA256.\n02_Demo_actual: fuente optimizada sin claves y verificación.\n03_Wiki: canon y estado actual.\n04_Revisiones: arte/audio/laboratorio pendientes de revisión.\n05_Historial: demo anterior conservada.\n06_Archivo_BTM: documentos anteriores.\n07_Herramientas: visores/editor.\n\nRutas anteriores conservadas mediante enlaces; firmas en almacenamiento privado. Nada publicado automáticamente.\n')
print('Entrega final PASS; temporales propios retirados:',round(sum(c['bytes'] for c in cleaned)/1e9,2),'GB',flush=True)
