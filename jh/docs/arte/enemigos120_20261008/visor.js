"use strict";
const q=s=>document.querySelector(s);
const normal=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const datos=CATALOGO.recursos;
let visibles=[],actual=0;
const dialog=q('#detalle');
q('#avance').textContent=`${CATALOGO.sprites}/120 sprites terminados · ${CATALOGO.bocetos}/120 bocetos dibujados`;
for(const region of [...new Set(datos.map(r=>r.region))].sort()){
  const option=document.createElement('option');option.value=region;option.textContent=region;q('#region').append(option);
}
function pintar(){
  const buscar=normal(q('#buscar').value.trim()),region=q('#region').value,modo=q('#modo').value;
  visibles=datos.filter(r=>(!buscar||normal(r.nombre).includes(buscar))&&(!region||r.region===region)&&(!q('#listos').checked||r[modo]));
  const grid=q('#catalogo');grid.replaceChildren();
  visibles.forEach((r,i)=>{
    const card=document.createElement('button');card.type='button';card.className='card';card.setAttribute('aria-label','Ver '+r.nombre);
    const lamina=document.createElement('div');lamina.className='lamina '+modo;
    if(r[modo]){const img=document.createElement('img');img.src=r[modo];img.alt=r.nombre;img.loading='lazy';img.decoding='async';lamina.append(img);}else{const span=document.createElement('span');span.textContent='En preparación';lamina.append(span);}
    const info=document.createElement('span');info.className='info';const nombre=document.createElement('strong');nombre.textContent=r.nombre;const region=document.createElement('small');region.textContent=r.region;info.append(nombre,region);card.append(lamina,info);card.onclick=()=>abrir(i);grid.append(card);
  });
  q('#resumen').textContent=`${visibles.length} fichas visibles`;q('#vacio').hidden=visibles.length>0;
}
function imagen(tipo,r){
  const img=q('#'+tipo),enlace=q('#original-'+tipo);img.hidden=!r[tipo];q('#'+tipo+'-pendiente').hidden=!!r[tipo];enlace.hidden=!r[tipo];
  if(r[tipo]){img.src=r[tipo];img.alt=(tipo==='boceto'?'Boceto de ':'Sprite de ')+r.nombre;enlace.href=r[tipo];}else{img.removeAttribute('src');enlace.removeAttribute('href');}
}
function abrir(i){
  if(!visibles.length)return;actual=(i+visibles.length)%visibles.length;const r=visibles[actual];q('#nombre').textContent=r.nombre;q('#entorno').textContent=r.region;imagen('sprite',r);imagen('boceto',r);
  q('#nota').textContent=r.nota||'El dibujo conserva los detalles observados de esta criatura.';
  q('#posicion').textContent=`${actual+1} de ${visibles.length}`;history.replaceState(null,'','#'+encodeURIComponent(r.id));if(!dialog.open)dialog.showModal();
}
q('#filtros').onsubmit=e=>e.preventDefault();['#buscar','#region','#modo','#listos'].forEach(s=>q(s).addEventListener('input',pintar));
q('#cerrar').onclick=()=>dialog.close();q('#anterior').onclick=()=>abrir(actual-1);q('#siguiente').onclick=()=>abrir(actual+1);
dialog.addEventListener('close',()=>history.replaceState(null,'',location.pathname+location.search));
dialog.addEventListener('click',e=>{if(e.target===dialog){const b=dialog.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dialog.close();}});
document.addEventListener('keydown',e=>{if(!dialog.open||['INPUT','SELECT'].includes(document.activeElement.tagName))return;if(e.key==='ArrowLeft'){e.preventDefault();abrir(actual-1);}if(e.key==='ArrowRight'){e.preventDefault();abrir(actual+1);}});
pintar();
if(location.hash){const id=decodeURIComponent(location.hash.slice(1));let i=visibles.findIndex(r=>r.id===id);if(i<0){q('#listos').checked=false;pintar();i=visibles.findIndex(r=>r.id===id);}if(i>=0)abrir(i);}
