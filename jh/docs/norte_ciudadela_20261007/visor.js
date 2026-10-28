const catalogoFondos = FONDOS;
const articuloMapa = document.querySelector('main article');
const galeria = document.querySelector('#galeria');
const dialogoVisor = document.querySelector('#visor');
let listaVisor = catalogoFondos;
let indiceVisor = 0;
let horaFondo = 'dia';
let nodoSeleccionado = 'ciudadela_plaza';
function rutaFondo(fondo){return horaFondo==='noche' && fondo.srcNoche ? fondo.srcNoche : fondo.src}
function textoHora(fondo){return fondo.luzConstante ? 'Interior · luz constante' : horaFondo==='noche' && fondo.srcNoche ? 'Noche' : 'Día'}
function cambiarHora(hora){
 horaFondo=hora;
 document.querySelector('#hora-galeria').value=hora;
 document.querySelector('#hora-visor').value=hora;
 pintarGaleria();fondoDelNodo(nodoSeleccionado);
 if(dialogoVisor.open)pintarVisor();
}
function pintarVisor(){
 const fondo=listaVisor[indiceVisor];
 document.querySelector('#visor-titulo').textContent=fondo.titulo;
 const imagen=document.querySelector('#visor-imagen');imagen.src=rutaFondo(fondo);imagen.alt=fondo.titulo+' · '+textoHora(fondo);
 document.querySelector('#visor-hora').textContent=textoHora(fondo);
 document.querySelector('#visor-descripcion').textContent=fondo.nodos.join(' · ');
 document.querySelector('#visor-numero').textContent=`${indiceVisor+1} / ${listaVisor.length}`;
 document.querySelector('#visor-original').href=rutaFondo(fondo);
}
function abrirVisor(id, lista=catalogoFondos){
 listaVisor=lista;indiceVisor=Math.max(0,lista.findIndex(f=>f.id===id));pintarVisor();dialogoVisor.showModal();
}
function recorrerVisor(delta){indiceVisor=(indiceVisor+delta+listaVisor.length)%listaVisor.length;pintarVisor()}
function fondoDelNodo(id){
 nodoSeleccionado=id;
 const nodo=NODOS[id];const fondo=catalogoFondos.find(f=>f.id===nodo.bg);
 if(!fondo)return;
 const boton=document.querySelector('#mini-fondo');boton.hidden=false;
 const imagen=boton.querySelector('img');imagen.src=rutaFondo(fondo);imagen.alt=`Fondo de ${nodo.nombre} · ${textoHora(fondo)}`;
 boton.querySelector('span').textContent='Ampliar fondo de este lugar';boton.onclick=()=>abrirVisor(fondo.id);
}
function pintarGaleria(){
 const alcance=document.querySelector('#alcance-galeria').value;
 const secuencia=['bg_combate_cueva','bg_subsuelo_roca_mixta','bg_subsuelo_roca_ocre','bg_mina_tunel_2','bg_mina_tunel_1','bg_cueva_rocas_minera'];
 const lista=alcance==='transicion' ? secuencia.map(id=>catalogoFondos.find(f=>f.id===id)).filter(Boolean) : catalogoFondos.filter(f=>alcance==='barco' ? f.coleccion==='barco' : alcance==='noches' ? Boolean(f.srcNoche) : alcance!=='norte'||f.nuevoNorte);
 document.querySelector('#galeria-resumen').textContent=`${lista.length} fondos · ${horaFondo==='noche'?'noche':'día'}`;
 const contenedor=document.querySelector('#fondos-grid');contenedor.replaceChildren();
 for(const fondo of lista){
  const boton=document.createElement('button');boton.className='fondo-card';boton.type='button';boton.setAttribute('aria-label','Ampliar: '+fondo.titulo);
  const imagen=document.createElement('img');imagen.src=rutaFondo(fondo);imagen.alt=fondo.titulo+' · '+textoHora(fondo);imagen.loading='lazy';imagen.decoding='async';
  const titulo=document.createElement('strong');titulo.textContent=fondo.titulo;
  const ubicacion=document.createElement('small');ubicacion.textContent=fondo.nodos.join(' · ');
  boton.append(imagen,titulo,ubicacion);boton.onclick=()=>abrirVisor(fondo.id,lista);contenedor.append(boton);
 }
}
document.querySelector('#abrir-galeria').onclick=()=>{articuloMapa.hidden=true;galeria.hidden=false;pintarGaleria()};
document.querySelector('#alcance-galeria').onchange=pintarGaleria;
document.querySelector('#hora-galeria').onchange=e=>cambiarHora(e.target.value);
document.querySelector('#hora-visor').onchange=e=>cambiarHora(e.target.value);
document.querySelectorAll('[data-view]').forEach(b=>b.addEventListener('click',()=>{articuloMapa.hidden=false;galeria.hidden=true}));
mapa.addEventListener('click',e=>{const nodo=e.target.closest('[data-node]');if(nodo)fondoDelNodo(nodo.dataset.node)});
mapa.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){const nodo=e.target.closest('[data-node]');if(nodo)fondoDelNodo(nodo.dataset.node)}});
document.querySelector('#visor-cerrar').onclick=()=>dialogoVisor.close();
document.querySelector('#visor-anterior').onclick=()=>recorrerVisor(-1);
document.querySelector('#visor-siguiente').onclick=()=>recorrerVisor(1);
dialogoVisor.addEventListener('click',e=>{if(e.target===dialogoVisor)dialogoVisor.close()});
dialogoVisor.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){e.preventDefault();recorrerVisor(-1)}else if(e.key==='ArrowRight'){e.preventDefault();recorrerVisor(1)}});
fondoDelNodo('ciudadela_plaza');
const coleccionInicial=new URLSearchParams(window.location.search).get('galeria');
if(['barco','noches'].includes(coleccionInicial)){
 document.querySelector('#alcance-galeria').value=coleccionInicial;
 if(coleccionInicial==='noches')cambiarHora('noche');
 document.querySelector('#abrir-galeria').click();
}
