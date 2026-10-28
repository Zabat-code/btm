const vistas = [
  {id:'sin-don', nombre:'Antes del don', corto:'Sin don', detalle:'Marco sencillo, sin adornos en los extremos.', color:'#a69a84', claro:'#e0d8c8'},
  {id:'sombra', nombre:'Don de Sombra · Ónix', corto:'Sombra', detalle:'Ónix oscuro con aristas claras y reflejos de plata.', color:'#535f72', claro:'#c3cfdf'},
  {id:'fuego', nombre:'Don de Fuego · Rubí', corto:'Fuego', detalle:'Rubí rojo y filigrana del mismo mineral.', color:'#a84048', claro:'#f1b2b3'},
  {id:'luz', nombre:'Don de Luz · Diamante', corto:'Luz', detalle:'Diamante claro con facetas blancas y borde de plata.', color:'#c4d9e4', claro:'#ffffff'},
  {id:'agua', nombre:'Don de Agua · Zafiro', corto:'Agua', detalle:'Propuesta: zafiro azul con reflejos claros.', color:'#517fbd', claro:'#bcddff'},
  {id:'tierra', nombre:'Don de Tierra · Ámbar', corto:'Tierra', detalle:'Propuesta: ámbar de tonos tierra y miel.', color:'#bd9457', claro:'#f5d7a1'},
  {id:'aire', nombre:'Don de Aire · Aguamarina', corto:'Aire', detalle:'Propuesta: aguamarina de tonos suaves y transparentes.', color:'#73b8bc', claro:'#dcfaff'}
];
const $ = id => document.getElementById(id);
let indice = 0;
for (const [i,v] of vistas.entries()) {
  const boton = document.createElement('button');
  boton.type = 'button';boton.dataset.indice = i;boton.setAttribute('aria-pressed','false');
  const muestra = document.createElement('i');muestra.style.background = v.color;muestra.setAttribute('aria-hidden','true');
  boton.append(muestra,document.createTextNode(v.corto));boton.addEventListener('click',()=>seleccionar(i));$('dones').append(boton);
  const tarjeta = document.createElement('button');tarjeta.type='button';tarjeta.setAttribute('aria-label','Ver '+v.nombre);
  const img = document.createElement('img');img.src=v.id+'.png';img.alt=v.nombre;img.width=1280;img.height=720;img.loading='lazy';
  const nombre=document.createElement('span');nombre.textContent=v.nombre;
  tarjeta.append(img,nombre);tarjeta.addEventListener('click',()=>{seleccionar(i);$('dones').scrollIntoView({block:'start'});});$('galeria').append(tarjeta);
}
function seleccionar(i,actualizar=true){
  indice=(i+vistas.length)%vistas.length;const v=vistas[indice];
  document.documentElement.style.setProperty('--acento',v.color);document.documentElement.style.setProperty('--claro',v.claro);
  $('numero').textContent=String(indice+1).padStart(2,'0')+' / 07';$('titulo').textContent=v.nombre;$('detalle').textContent=v.detalle;
  $('imagen').src=v.id+'.png';$('imagen').alt='Interfaz de combate: '+v.nombre;$('nombre-corto').textContent=v.corto;
  $('descarga').href=v.id+'.png';$('descarga').download='Braviestale-interfaz-'+v.id+'.png';
  $('imagen-zoom').src=v.id+'.png';$('imagen-zoom').alt='Vista ampliada: '+v.nombre;$('zoom-titulo').textContent=v.nombre;
  for(const b of $('dones').children)b.setAttribute('aria-pressed',String(Number(b.dataset.indice)===indice));
  if(actualizar)history.replaceState(null,'','#'+v.id);
}
function abrir(){$('zoom').showModal();}
$('ampliar').addEventListener('click',abrir);$('abrir-imagen').addEventListener('click',abrir);$('cerrar').addEventListener('click',()=>$('zoom').close());
$('anterior').addEventListener('click',()=>seleccionar(indice-1));$('siguiente').addEventListener('click',()=>seleccionar(indice+1));
$('zoom').addEventListener('click',e=>{if(e.target===$('zoom'))$('zoom').close();});
$('ver-todas').addEventListener('click',()=>{const abierto=$('galeria').hidden;$('galeria').hidden=!abierto;$('ver-todas').setAttribute('aria-expanded',String(abierto));$('ver-todas').textContent=abierto?'Ocultar galería ↑':'Ver las siete juntas ↓';});
document.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();seleccionar(indice+(e.key==='ArrowRight'?1:-1));}});
window.addEventListener('hashchange',()=>seleccionar(Math.max(0,vistas.findIndex(v=>v.id===location.hash.slice(1))),false));
seleccionar(Math.max(0,vistas.findIndex(v=>v.id===location.hash.slice(1))),false);
