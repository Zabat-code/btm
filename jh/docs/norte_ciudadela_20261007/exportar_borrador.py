from pathlib import Path
import json, html, textwrap, shutil, re, hashlib
import ctypes as C, ctypes.util
class SvgRenderer:
    def svg2png(self, bytestring, write_to):
        r=C.CDLL(ctypes.util.find_library("rsvg-2")); g=C.CDLL(ctypes.util.find_library("gdk_pixbuf-2.0")); o=C.CDLL(ctypes.util.find_library("gobject-2.0"))
        r.rsvg_handle_new_from_data.argtypes=[C.c_char_p,C.c_size_t,C.c_void_p];r.rsvg_handle_new_from_data.restype=C.c_void_p
        r.rsvg_handle_get_pixbuf.argtypes=[C.c_void_p];r.rsvg_handle_get_pixbuf.restype=C.c_void_p
        g.gdk_pixbuf_savev.argtypes=[C.c_void_p,C.c_char_p,C.c_char_p,C.c_void_p,C.c_void_p,C.c_void_p];g.gdk_pixbuf_savev.restype=C.c_int
        o.g_object_unref.argtypes=[C.c_void_p]
        handle=r.rsvg_handle_new_from_data(bytestring,len(bytestring),None)
        assert handle
        pix=r.rsvg_handle_get_pixbuf(handle); assert pix
        assert g.gdk_pixbuf_savev(pix,str(write_to).encode(),b"png",None,None,None)
        o.g_object_unref(pix);o.g_object_unref(handle)
cairosvg=SvgRenderer()
out=Path('/home/gerardo/Desktop/Mapa-Ciudadela-borrador');out.mkdir(exist_ok=True)
d=json.loads(Path('/tmp/jh-qa-norte/mapa-datos.json').read_text())
notas={
'cueva_dorian_ciudadela':('Dorian · troll','Cueva al final del ramal oeste del bosque. Conserva la misión de Dorian y el troll. El paso subterráneo se abre después de rescatar a Dorian.'),
'cueva_rocas_norte':('Cueva ocre · mineros','Cueva de las Rocas: cámara ocre habilitada por mineros. Conecta con el sendero rocoso, la mina y la galería minera exterior.'),
'bosque_sendero_oeste':('Ramal oeste','Primer tramo al oeste del camino exterior. Sigue hasta las rocas de Adela y la Cueva del Eco.'),
'bosque_adela':('Adela','Segundo tramo del ramal oeste. Adela mantiene su conversación y autorización; la cueva es el tercer nodo.'),
'costa_claro':('Costa · transición','Primer nodo al este: menos bosque y terreno más plano. No se añaden nuevas misiones ni combates.'),
'costa_barranco':('Costa · mirador','Segundo nodo al este, con barranco, bosque y cielo abierto. Bestias voladoras pendientes; la cabaña queda al sur.'),
'costa_cabana':('Historia pendiente','Cabaña bajo el barranco. El pasadizo secreto, el gremio de ladrones, sus dos misiones y la base de operaciones quedan pendientes.'),
'mina_entrada':('Cantera · mina','Desde el fondo de la cantera se entra al oeste a la mina. La cueva de las rocas queda al sur.'),
'mina_tunel_1':('Túnel sencillo','Primer túnel al oeste de la entrada. Galería minera sin combates nuevos.'),
'mina_tunel_2':('Túnel sencillo','Segundo túnel al oeste. Continúa al refugio de mineros.'),
'mina_refugio':('Refugio de mineros','Habitación reciclada del sótano, adaptada a descanso y herramientas de minería.'),
'camino_exterior_ciudadela':('Cruce del bosque','Norte: puerta de Ciudadela. Sur: cueva del refugio. Oeste: Adela y Cueva del Eco. Este: claro costero y barranco.'),
'mirador_montana':('Flores · Rebeca','Acepta la petición de Rebeca para abrir el mirador. Recoge flores y vuelve al muelle.'),
'paso_montanoso':('Patrulla · Irene','Disponible tras cobrar el encargo inicial de goblins. Dos lobos bloquean el paso. Paga: 25 monedas y una poción. Resolverlo abre la cantera.'),
'cantera_norte':('Herramientas · Irene','Disponible tras cobrar la patrulla. Recupera las herramientas de dos goblins. Paga: 35 monedas. El ramal enlaza paso y sendero de las rocas.'),
'fondo_cantera':('Cíclope · Irene','Contrato especial existente trasladado a la montaña. Mantiene sus requisitos y recompensa: 100 monedas y mineral de miasma. Solo se accede al aceptar el contrato.'),
'campamento_escolta':('Escolta · Bastián','Conserva la historia de Ren. Desde el paso gira al este y luego al norte. La ruta de caravana solo se abre con su encargo.'),
'puerta_montanas':('Entrada norte','Se sale desde la muralla. La ladera baja se puede recorrer después de llegar a Ciudadela.'),
'ciudadela_plaza':('Centro de orientación','Norte: muralla y montañas. Sur: avenida y puerta principal al bosque. Oeste: gremio, templo, biblioteca y orfanato. Este: Coliseo, artesanos y botica.'),
'sendero_montana':('Cruce de tres rutas','Oeste: rocas y cueva. Este: mirador. Norte: paso y cantera. Los recorridos siempre conservan estas conexiones.'),
'collado_caravana':('Collado rocoso','Conecta el paso, el fondo de la cantera y la caravana. La entrada a cantera y caravana conserva sus permisos.'),
'desfiladero_norte':('Montaña alta','Primer tramo al norte de la caravana. Roca dominante y sendero ascendente.'),
'cresta_norte':('Montaña alta','Segundo tramo al norte de la caravana. Cresta abierta de roca montañosa.'),
'cruce_cueva_huida':('Entrada de la cueva','Desde el exterior de Karmilla, el camino llega al desvío y sube al norte a la cueva del refugio. Camino Exterior está al norte de esa cueva. Conserva el permiso de los libros de Ysolda.'),
'sendero_karmilla':('Bosque del sur','Se conservan el sendero de Karmilla, los libros de Ysolda, la mantícora y el acceso al puente derrumbado.'),
'sendero_rocas_ciudadela':('Ramal de las rocas','Lobos y goblins entre las rocas. Adela está ahora en el ramal oeste del bosque. La cantera comunica también con el paso, formando un circuito fijo.'),
}
for i in range(1,8):
 notas['subsuelo_tramo_%d'%i]=('Subsuelo · tramo %d'%i,'Uno de siete tramos entre la Cueva del Eco y la cueva de las rocas. Tramos 1–5 de roca natural, que pasa gradualmente de gris azulado a ocre. La intervención humana aparece en 6–7. Combates y botín pendientes.')
notas.update({
 'subsuelo_tramo_5':('Paso bloqueado','Cámara natural profunda de roca ocre. El dragón, su combate y el arma especial quedan pendientes. Un derrumbe cierra el paso norte a la zona minera.'),
 'subsuelo_tramo_6':('Minero · rugidos','Galería minera interior. Un minero escucha rugidos tras las paredes y cree que la mina está embrujada. Su comentario de alivio queda preparado para cuando se abra el paso. El paso sur está bloqueado.'),
 'subsuelo_tramo_7':('Galería minera','Zona trabajada por mineros: suelo nivelado, vigas y lámparas. Comunica con la Cueva de las Rocas.'),
})
for n,v in d['nodos'].items():
 v['nota']=notas.get(n,('Ciudadela','Lugar existente; conserva personajes, servicios y eventos.'))
 v['region']='subsuelo' if n.startswith('subsuelo_tramo_') else 'norte' if n in d['mapas']['norte'] and n not in ('muralla','puerta_montanas') else 'sur' if n in d['mapas']['sur'] and n!='puertas_ciudadela' else 'ciudad'
colors={'norte':('#e4d5b8','#665337'),'ciudad':('#e4dfcf','#6c6453'),'sur':('#d2dcc6','#526446'),'subsuelo':('#d7c9dc','#69516f')}
def svg(region=None):
 nodes=d['nodos'] if region is None else {n:d['nodos'][n] for n in d['mapas'][region]}
 coords={n:v['pos'] for n,v in nodes.items()}
 minx=min(p[0] for p in coords.values()); miny=min(p[1] for p in coords.values())
 maxx=max(p[0] for p in coords.values());maxy=max(p[1] for p in coords.values())
 W=(maxx-minx+1)*190+90;H=(maxy-miny+1)*105+220
 xy={n:(130+(c-minx)*190,160+(r-miny)*105) for n,(c,r) in coords.items()}
 s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Borrador de rutas de Ciudadela"><rect width="100%" height="100%" fill="#f5efe0"/>', '<style>text{font-family:DejaVu Sans,sans-serif}.node{cursor:pointer}.node:hover rect{stroke:#c07f24;stroke-width:4}.node:focus rect{stroke:#c07f24;stroke-width:4} .name{font-size:15px;font-weight:600}.badge{font-size:11px}</style>']
 title={'ciudad':'Ciudadela · plaza central','norte':'Montañas del norte · tres caminos','sur':'Bosque y costa · ramales fijos','subsuelo':'Subsuelo · siete tramos de conexión',None:'Ciudadela y alrededores · borrador'}[region]
 s += [f'<text x="40" y="47" font-size="26" font-weight="700" fill="#362d28">{title}</text>', '<text x="40" y="78" font-size="14" fill="#66594d">Norte ↑ · Sur ↓ · Este → · Oeste ← · Conexiones fijas</text>']
 # Regional bands derived from coordinates, not decorative invented routes.
 for reg in ('norte','ciudad','sur','subsuelo'):
  ys=[xy[n][1] for n,v in nodes.items() if v['region']==reg]
  if not ys:continue
  lo,hi=min(ys)-43,max(ys)+43
  fill,stroke=colors[reg]
  s.append(f'<rect x="28" y="{lo}" width="{W-56}" height="{hi-lo}" rx="18" fill="{fill}" opacity=".38"/>')
 seen=set()
 for n,v in nodes.items():
  for dest in v['conexiones'].values():
   if dest not in xy:continue
   edge=tuple(sorted((n,dest)))
   if edge in seen:continue
   seen.add(edge);x,y=xy[n];a,b=xy[dest]
   condicionados=('fondo_cantera','cantera_norte','paso_montanoso','camino_norte_escolta','campamento_escolta','mirador_montana','cueva_dorian_ciudadela','monasterio_eruditos','orfanato_ciudadela','casa_karmilla_interior','cueva_refugio')
   gate=dest in condicionados or n in condicionados or edge==tuple(sorted(("subsuelo_tramo_5","subsuelo_tramo_6")))
   s.append(f'<path d="M{x} {y} L{a} {b}" stroke="{"#aa7b32" if gate else "#80715c"}" stroke-width="3" fill="none"'+(' stroke-dasharray="6 4"' if gate else '')+'/>')
 for n,v in nodes.items():
  x,y=xy[n];fill,stroke=colors[v['region']]
  if n=='ciudadela_plaza': fill='#e9c985';stroke='#82561b'
  badge=v['nota'][0] if n in notas else ''
  lines=textwrap.wrap(v['nombre'],18)
  s.append(f'<g class="node" data-node="{n}" tabindex="0" role="button" aria-label="{html.escape(v["nombre"])}"><title>{html.escape(v["nota"][1])}</title><rect x="{x-85}" y="{y-34}" width="170" height="68" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
  baseline=y-7*(len(lines)-1)-(6 if badge else 0)
  for i,line in enumerate(lines):s.append(f'<text class="name" x="{x}" y="{baseline+i*17}" text-anchor="middle" fill="#392f28">{html.escape(line)}</text>')
  if badge:s.append(f'<text class="badge" x="{x}" y="{y+24}" text-anchor="middle" fill="#704f2d">{html.escape(badge)}</text>')
  s.append('</g>')
 s += [f'<text x="40" y="{H-56}" font-size="13" fill="#66594d">Línea discontinua: acceso condicionado por un encargo o la historia.</text>',f'<text x="40" y="{H-32}" font-size="13" fill="#66594d">Rutas y fondos en JH · historias y combates nuevos pendientes · 8 octubre 2026 · demos conservadas</text>','</svg>']
 return ''.join(s)
for r in (None,'ciudad','norte','sur','subsuelo'):
 name='mapa-'+(r or 'completo')
 (out/(name+'.svg')).write_text(svg(r))
 cairosvg.svg2png(bytestring=svg(r).encode(),write_to=str(out/(name+'.png')))
svgs={r:svg(None if r=='completo' else r) for r in ('completo','ciudad','norte','sur','subsuelo')}
page='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Braviestale · Borrador de Ciudadela</title><style>*{box-sizing:border-box}body{margin:0;background:#ece3d1;color:#382f29;font:17px/1.5 system-ui}header,main{max-width:1440px;margin:auto;padding:26px}h1{font-size:32px;margin:0}p{max-width:850px}nav{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}button,a{font:inherit}button{border:1px solid #79654b;border-radius:7px;background:#f5efe0;color:#382f29;padding:8px 15px;cursor:pointer}button[aria-pressed=true]{background:#6b5039;color:#fff}article{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:24px;align-items:start}#mapa svg{width:100%;height:auto;display:block}aside{background:#f8f2e5;padding:20px;border:1px solid #b9a789;border-radius:12px;position:sticky;top:20px}aside h2{font-size:22px;margin:0 0 10px}aside h3{font-size:18px}aside p{margin:12px 0}#mapa{background:#f5efe0;border-radius:16px;overflow:hidden}small{font-size:14px}a{color:#68452e}li{margin:9px 0}@media(max-width:820px){article{grid-template-columns:1fr}aside{position:static}header,main{padding:16px}}</style><link rel="stylesheet" href="visor.css"><header><small>BRAVIESTALE · JH · BORRADOR DE RUTAS</small><h1>La plaza orienta. El bosque se abre hacia la costa.</h1><p>La plaza organiza Ciudadela; las montañas quedan al norte y el bosque y la costa al sur. Siete tramos subterráneos conectan la Cueva del Eco con la Cueva de las Rocas y la mina. Pulsa un lugar para ver su fondo y sus accesos.</p><nav aria-label="Vista del mapa"><button data-view="completo" aria-pressed="true">Todo el mapa</button><button data-view="ciudad" aria-pressed="false">Ciudadela</button><button data-view="norte" aria-pressed="false">Montañas del norte</button><button data-view="sur" aria-pressed="false">Bosque del sur</button><button data-view="subsuelo" aria-pressed="false">Subsuelo</button><button id="abrir-galeria" type="button">Galería de fondos</button></nav></header><main><section id="galeria" hidden><h2>Fondos de JH</h2><p>Pulsa una imagen para ampliarla. En el visor usa ← y → para recorrerlas y Esc para cerrar.</p><div class="galeria-toolbar"><label for="alcance-galeria">Mostrar</label><select id="alcance-galeria"><option value="norte">Fondos de las rutas nuevas</option><option value="transicion">Transición de cueva a mina</option><option value="barco">Barco · tres escenarios</option><option value="todos">Todos los fondos</option></select></div><div id="fondos-grid" class="fondos-grid"></div></section><article><div id="mapa"></div><aside aria-live="polite"><h2 id="nombre">Tres rutas del norte</h2><p id="nota">Oeste: rocas y salida del subsuelo. Este: mirador de Rebeca. Norte: paso, cantera, mina y campamento.</p><button id="mini-fondo" class="mini-abrir" type="button" hidden><img class="fondo-mini" alt="" loading="lazy"><span>Ampliar fondo</span></button><h3>Enemigos por entorno</h3><ul><li>Ladera: cuervos y lobos.</li><li>Rocas: lobos y goblins.</li><li>Paso: manadas y cuervos.</li><li>Cantera: goblins; Cíclope como contrato especial.</li></ul><p>La patrulla de Irene abre la cantera. El fondo requiere el contrato del Cíclope. La escolta de Bastián abre el campamento.</p><small>El balance de dificultad aún necesita una partida completa de prueba.</small><p><a href="mapa-completo.png">Abrir imagen completa</a></p></aside></article></main><dialog id="visor" aria-labelledby="visor-titulo"><div class="visor-cabecera"><h2 id="visor-titulo"></h2><button id="visor-cerrar" type="button">Cerrar</button></div><img id="visor-imagen" alt=""><p id="visor-descripcion"></p><div class="visor-controles"><button id="visor-anterior" type="button">← Anterior</button><span id="visor-numero" aria-live="polite"></span><button id="visor-siguiente" type="button">Siguiente →</button><a id="visor-original" target="_blank" rel="noopener">Abrir original</a></div></dialog><script>const MAPAS=__SVGS__;const NODOS=__NODOS__;const mapa=document.querySelector('#mapa');function mostrar(v){mapa.innerHTML=MAPAS[v];document.querySelectorAll('[data-view]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===v)));mapa.querySelectorAll('[data-node]').forEach(n=>{const elegir=()=>{const d=NODOS[n.dataset.node];document.querySelector('#nombre').textContent=d.nombre;document.querySelector('#nota').textContent=d.nota[1]};n.addEventListener('click',elegir);n.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();elegir()}})})}document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>mostrar(b.dataset.view));mostrar('completo');</script><script src="fondos.js"></script><script src="visor.js"></script></html>'''
page=page.replace('__SVGS__',json.dumps(svgs,ensure_ascii=False)).replace('__NODOS__',json.dumps(d['nodos'],ensure_ascii=False))
# Asset paths come from the runtime export. Conditional day backgrounds use
# the explicit daytime branch as fallback, matching the morning QA state.
root=Path('/home/gerardo/Desktop/btm/jh')
fuentes={}
for rp in sorted((root/'game').glob('*.rpy')):
    texto=rp.read_text()
    for m in re.finditer(r'^image (bg_[\w]+) = (.*?)(?=^image |^init |^label |\Z)',texto,re.M|re.S):
        nombre,cuerpo=m.groups()
        ruta=re.search(r'"True", Transform\("([^"\n]+)"',cuerpo)
        if not ruta:ruta=re.search(r'"(images/bg/[^"\n]+)"',cuerpo)
        if ruta:fuentes[nombre]=ruta.group(1)
assets=out/'assets';assets.mkdir(exist_ok=True)
for nid,nodo in d['nodos'].items():
    archivo=nodo.get('bg_archivo') or fuentes.get(nodo['bg'])
    assert archivo and (root/'game'/archivo).exists(), (nid,nodo['bg'],archivo)
    nodo['bg_archivo']=archivo
    alias=nodo['bg']+Path(archivo).suffix
    nodo['bg_preview']='assets/'+alias
    enlace=assets/alias
    destino=(root/'game'/archivo).resolve()
    if not enlace.exists():enlace.symlink_to(destino)
nombres={'bg_norte_bosque_rocas':'Ladera baja · bosque y piedra','bg_norte_senderos':'Franja media · cruce de senderos','bg_montana_cantera':'Fondo de la cantera','bg_norte_ladera_alta':'Collado · pendiente rocosa','bg_norte_campamento':'Caravana · campamento en la ladera','bg_norte_desfiladero':'Montaña alta · desfiladero','bg_norte_cresta':'Montaña alta · cresta'}
nombres.update({"bg_costa_claro":"Costa · claro abierto", "bg_costa_barranco":"Costa · mirador del barranco", "bg_costa_cabana":"Costa · cabaña protegida", "bg_mina_entrada":"Mina · entrada de la cantera", "bg_mina_tunel_1":"Mina · túnel de madera", "bg_mina_tunel_2":"Mina · galería rocosa", "bg_mina_refugio":"Mina · refugio de mineros"})
nombres.update({"bg_combate_cueva":"Cueva natural · roca gris azul", "bg_subsuelo_roca_mixta":"Subsuelo · roca gris con vetas ocres", "bg_subsuelo_roca_ocre":"Subsuelo · roca ocre natural", "bg_cueva_rocas_minera":"Cueva de las Rocas · intervención minera"})
nombres.update({'bg_puerto_ballenar':'Puerto de Ballenar','bg_taberna_ballenar':'Taberna de Ballenar','bg_mercado_ballenar':'Mercado de Ballenar','bg_playa_ballenar':'Playa de Ballenar','bg_cuartel_ballenar':'Cuartel de Ballenar','bg_templo_ballenar':'Templo de Ballenar','bg_sotano_bram':'Sótano de Bram','bg_caleta_rovena':'Caleta de Rovena','bg_bahia_wyndmere':'Bahía de Wyndmere','bg_lumenia':'Lumenia','bg_slevferia':'Slevferia','bg_extenia':'Extenia'})
fondos={}
for nid,nodo in d['nodos'].items():
    bg=nodo['bg']
    if bg not in fondos:fondos[bg]={'id':bg,'src':nodo['bg_preview'],'titulo':nombres.get(bg,nodo['nombre']),'nuevoNorte':bg in nombres or bg.startswith(('bg_costa_','bg_mina_')),'nodos':[]}
    fondos[bg]['nodos'].append(nodo['nombre'])
# Art previews can be reviewed before their chapter becomes playable.
# They do not add nodes or connections to the exported runtime map.
ficha_barco=root/'docs/arte/barco_20261008/FICHAS_Y_PROMPTS.json'
if ficha_barco.exists():
    for recurso in json.loads(ficha_barco.read_text())['recursos']:
        destino=root/recurso['destino']
        assert destino.exists(), destino
        alias=recurso['id']+destino.suffix
        enlace=assets/alias
        if not enlace.exists():enlace.symlink_to(destino.resolve())
        fondos[recurso['id']]={'id':recurso['id'],'src':'assets/'+alias,
            'titulo':recurso['nombre'],'nuevoNorte':False,'coleccion':'barco',
            'nodos':[recurso['funcion']]}
# Include the village and future ports in the art viewer without changing the map.
auditoria=root/'docs/arte/noches_20261008/AUDITORIA_INICIAL.json'
variantes=root/'docs/arte/noches_20261008/VARIANTES_HORARIAS.json'
if auditoria.exists() and variantes.exists():
    todos_nodos=json.loads(auditoria.read_text())['nodos']
    for bg,horas in json.loads(variantes.read_text()).items():
        lugares=list(dict.fromkeys(n['nombre'].replace('[player_name!q]','Kael') for nid,n in todos_nodos.items() if n['bg']==bg and n['nombre']!=nid))
        if bg not in fondos:
            fondos[bg]={'id':bg,'titulo':nombres.get(bg,lugares[0] if lugares else bg),'nuevoNorte':False,'nodos':lugares}
        fondos[bg]['luzConstante']=horas.get('constante',False)
        for clave,hora in (('src','dia'),('srcNoche','noche')):
            destino=(root/'game'/horas[hora]).resolve()
            assert destino.exists(),destino
            alias=bg+('-noche' if hora=='noche' else '')+destino.suffix
            enlace=assets/alias
            if enlace.is_symlink() and enlace.resolve()!=destino:enlace.unlink()
            if not enlace.exists():enlace.symlink_to(destino)
            fondos[bg][clave]='assets/'+alias
    for nodo in d['nodos'].values():
        if nodo['bg'] in fondos:nodo['bg_preview']=fondos[nodo['bg']]['src']
page=page.replace('<option value="todos">','<option value="noches">Todos los escenarios · día y noche</option><option value="todos">')
page=page.replace('</select></div><div id="fondos-grid"','</select><label for="hora-galeria">Luz</label><select id="hora-galeria"><option value="dia">Día</option><option value="noche">Noche</option></select><small id="galeria-resumen" aria-live="polite"></small></div><div id="fondos-grid"')
page=page.replace('<img id="visor-imagen"','<div class="visor-luz"><label for="hora-visor">Comparar luz</label><select id="hora-visor"><option value="dia">Día</option><option value="noche">Noche</option></select><span id="visor-hora" aria-live="polite"></span></div><img id="visor-imagen"')
(out/'fondos.js').write_text('const FONDOS = '+json.dumps(list(fondos.values()),ensure_ascii=False)+';')
# Refresh the embedded node data now that local image URLs are available.
page=re.sub(r'const NODOS=.*?;const mapa=',lambda m:'const NODOS='+json.dumps(d['nodos'],ensure_ascii=False)+';const mapa=',page,flags=re.S)
for archivo,atributo in (('visor.css','href'),('visor.js','src'),('fondos.js','src')):
    version=hashlib.sha256((out/archivo).read_bytes()).hexdigest()[:10]
    page=page.replace(f'{atributo}="{archivo}"',f'{atributo}="{archivo}?v={version}"')
page=page.replace('</nav></header>','<a href="enemigos/" style="padding:8px 15px">Enemigos y bestiario</a></nav></header>')
(out/'index.html').write_text(page)
(out/'mapa-datos.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
doc=Path('/home/gerardo/Desktop/btm/jh/docs/norte_ciudadela_20261007')
for f in out.iterdir():
 if f.is_file():shutil.copy2(f,doc/f.name)
(doc/'assets').mkdir(exist_ok=True)
for f in assets.iterdir():
 target=doc/'assets'/f.name
 if not target.exists():target.symlink_to(f.resolve())
for name in ('RESULTADO.txt','mapa-ciudad-en-motor.png','mapa-norte-en-motor.png'):
 shutil.copy2('/tmp/jh-qa-norte/'+name,doc/name)
shutil.copy2('/tmp/jh-qa-norte/game/zz_qa_norte.rpy',doc/'prueba_aislada.rpy.txt')
print(out)
