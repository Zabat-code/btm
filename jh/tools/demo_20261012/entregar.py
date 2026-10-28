from pathlib import Path
import json,zipfile,hashlib,shutil,subprocess,os
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');D=R/'docs/demo_20261012/qa';P=O/'proyecto';out=O/'Para-subir';out.mkdir(exist_ok=True)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
rep=json.loads((D/'PAQUETES.json').read_text());deliver=[]
for item in rep['paquetes']:
 if item['plataforma']=='Web':continue
 src=Path(item['archivo']);dest=out/(('Braviestale-demo-20261012-v015-android.apk') if item['plataforma']=='Android' else src.name)
 assert not dest.exists();shutil.copy2(src,dest);assert sha(dest)==item['sha256'];deliver.append(dict(item,archivo=str(dest)))
web=out/'Braviestale-demo-20261012-v015-web.zip'
with zipfile.ZipFile(web,'w') as z:
 for p in sorted((O/'Web').rglob('*')):
  if p.is_file():z.write(p,str(p.relative_to(O/'Web')),compress_type=zipfile.ZIP_STORED if p.suffix.lower() in ('.webp','.ogg','.opus','.png','.jpg','.jpeg','.zip') else zipfile.ZIP_DEFLATED,compresslevel=6)
with zipfile.ZipFile(web) as z:assert z.testzip() is None and 'index.html' in z.namelist() and not any('.keystore' in n for n in z.namelist())
deliver.append({'plataforma':'Web','archivo':str(web),'bytes':web.stat().st_size,'sha256':sha(web),'estado':'PASS','recursos_verificados':622,'arranque_guardar_cargar_navegador':True})
source=O/'Braviestale-demo-20261012-v015-fuentes-optimizadas.zip';codepaths={}
with zipfile.ZipFile(source,'w') as z:
 for p in sorted(P.rglob('*')):
  rel=p.relative_to(P)
  if not p.is_file() or p.is_symlink() or any(v in rel.parts for v in ('cache','saves','__pycache__')) or p.suffix in ('.keystore','.rpyc','.pyc','.rpyb') or p.name in ('log.txt','traceback.txt','errors.txt'):continue
  assert not any('secret' in v.lower() for v in rel.parts)
  z.write(p,'Braviestale-demo-0.1.5-fuentes/'+str(rel),compress_type=zipfile.ZIP_STORED if p.suffix.lower() in ('.webp','.ogg','.opus','.png','.jpg','.jpeg') else zipfile.ZIP_DEFLATED,compresslevel=6)
  codepaths[str(rel)]=sha(p)
 z.writestr('Braviestale-demo-0.1.5-fuentes/LEEME.txt','Fuente optimizada de Braviestale demo0.1.5. Abrir con RenPy8.5.3. Mantiene corte hasta hospital. Android requiere RAPT/JDK21 y las claves de firma del autor, conservadas por separado. No incluye SDK, claves ni partidas.\n')
with zipfile.ZipFile(source) as z:assert z.testzip() is None and not any(n.endswith('.keystore') or '/saves/' in n for n in z.namelist())
(O/'CODIGO_FUENTES_SHA256.json').write_text(json.dumps(codepaths,indent=2))
for p in [source]+[Path(d['archivo']) for d in deliver]:p.with_name(p.name+'.sha256').write_text(sha(p)+'  '+p.name+'\n')
readme='''BRAVIESTALE · DEMO0.1.5 · 12 OCTUBRE2026

Cuatro paquetes listos para subir. No se ha publicado ninguno.
Recorrido: Aldenbrock, huida/puente, Ciudadela y rutas, asalto y hospital final.
Incluye interfaces por Don en combate y diálogo, magia/combos/armas/estados recientes, estimulante y batería con desfibrilador, examen/manual y auxilio de Karmilla actualizados.

Windows: extraer el ZIP completo y ejecutar Braviestale.exe.
Linux x86_64: extraer TAR.BZ2 en Linux y ejecutar Braviestale.sh. Conservar permisos; no recomprimir en Windows.
Android: APK firmado, paquete org.braviestale.demo, versión0.1.5; minAndroid5.0/API21 declarado. ARM64, ARMv7 y x86_64. No necesita RenPy instalado. Instalar desde el APK mediante el instalador del dispositivo.
Web: subir el contenido completo del ZIP web a un alojamiento de archivos estáticos, con index.html en la raíz; en itch.io marcar juegoHTML. Servir por HTTP/HTTPS, no abrir mediante file://. La primera carga descarga motor y recursos iniciales; otros fondos/músicas se descargan durante el juego. Los guardados del navegador son locales al sitio y pueden perderse si se borran sus datos.

Verificado:622recursos iguales en las cuatro versiones, CRC/SHA256, exclusión de claves/herramientas/partidas, firma y manifestAPK, arranque con motorLinux propio, contenidoWindows archivado en motorLinux, navegadorChromium real y guardar/cargar. HospitalLuz/Fuego y corte al cargar probados nativamente. Animaciones/estados/objetos/interfaz tienen pruebas aisladas.
Límite: no se ejecutó el .exe en Windows ni el APK en teléfono físico (no disponibles). No es certificación de todo el recorrido ni balance de dificultad. Las pruebas asistidas de batallas evalúan flujo, no balance.

OriginalesJH y demos anteriores conservados. Fuente optimizada sin claves disponible en carpeta superior. Las clavesAndroid permanecen privadas, fuera de las entregas. SHA256 de cada paquete en sus archivos.sha256.
'''
(out/'LEEME.txt').write_text(readme)
(O/'ENTREGA.json').write_text(json.dumps({'estado':'PASS','version':'0.1.5','corte':'hospital posterior al asalto de Ciudadela','paquetes':deliver,'fuente':{'archivo':str(source),'bytes':source.stat().st_size,'sha256':sha(source),'sin_claves':True}},ensure_ascii=False,indent=2));(R/'docs/demo_20261012/ENTREGA_PAQUETES.json').write_text((O/'ENTREGA.json').read_text())
print(json.dumps({'paquetes':[(d['plataforma'],round(d['bytes']/1e6,1)) for d in deliver],'fuentes_MB':round(source.stat().st_size/1e6,1)},ensure_ascii=False),flush=True)
