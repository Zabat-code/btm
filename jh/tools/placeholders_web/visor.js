"use strict";
const data = PLACEHOLDERS;
const $ = (id) => document.getElementById(id);
let map = data.mapas[0];
let nodeId = Object.keys(map.posiciones)[0];
let extra = [];
const directions = {norte: "↑ Norte", sur: "↓ Sur", este: "→ Este", oeste: "← Oeste"};
function option(value, label) {const el=document.createElement("option");el.value=value;el.textContent=label;return el;}
for (const m of data.mapas) $("mapa").append(option(m.id,m.nombre));
for (const [pid,p] of Object.entries(data.personajes).sort((a,b)=>a[1].nombre.localeCompare(b[1].nombre,"es"))) $("personaje").append(option(pid,p.nombre));
function choose(nid) {
  if (!data.nodos[nid]) return;
  if (!map.posiciones[nid]) {
    const next=data.mapas.find(m=>m.posiciones[nid]);
    if (next) {map=next;$("mapa").value=map.id;}
  }
  nodeId=nid;extra=[];$("personaje").value="";render();
}
function renderList() {
  const term=$("buscar").value.trim().toLocaleLowerCase("es");
  const ids=term ? Object.keys(data.nodos).filter(id=>(data.nodos[id].nombre+" "+id).toLocaleLowerCase("es").includes(term)) : Object.keys(map.posiciones);
  $("nodos").replaceChildren();
  for (const id of ids) {
    const n=data.nodos[id];if(!n)continue;
    const button=document.createElement("button");button.type="button";button.textContent=n.nombre;button.setAttribute("aria-pressed",String(id===nodeId));button.addEventListener("click",()=>choose(id));$("nodos").append(button);
  }
}
function renderCast() {
  const node=data.nodos[nodeId];
  const people=[...new Set([...(node.npcs||[]),...extra])];
  $("nombres").textContent=people.map(pid=>data.personajes[pid]?.nombre||pid).join(" · ") || "Este nodo no declara habitantes. Puedes probar un personaje con el selector.";
  $("reparto").replaceChildren();
  for (const pid of people.slice(-4)) {
    const person=data.personajes[pid];if(!person)continue;
    const fig=document.createElement("figure");const img=document.createElement("img");img.src=person.archivo;img.alt=person.nombre+(person.humo ? ", marcador con humo alrededor" : ", marcador provisional");
    const label=document.createElement("figcaption");label.textContent=person.nombre;fig.append(img,label);$("reparto").append(fig);
  }
  if(people.length>4) $("nombres").textContent+=". La escena muestra cuatro a la vez.";
}
function render() {
  const node=data.nodos[nodeId];
  $("region").textContent=map.nombre;
  $("titulo").textContent=node.nombre;
  $("fondo").src=node.archivo;$("fondo").alt="Fondo provisional de "+node.nombre;
  $("nota").textContent=node.nota_autor || node.nota || "";
  $("condicion").textContent=node.requiere ? "Acceso de historia: "+node.requiere : "";
  $("accesos").replaceChildren();
  for (const [dir,id] of Object.entries(node.conexiones||{})) {
    if(!id)continue;
    const button=document.createElement("button");button.type="button";button.textContent=(directions[dir]||dir)+" · "+(data.nodos[id]?.nombre||id);button.disabled=!data.nodos[id];button.addEventListener("click",()=>choose(id));$("accesos").append(button);
  }
  renderList();renderCast();
}
$("mapa").addEventListener("change",()=>{map=data.mapas.find(m=>m.id===$("mapa").value);$("buscar").value="";choose(Object.keys(map.posiciones)[0]);});
$("buscar").addEventListener("input",renderList);
$("personaje").addEventListener("change",()=>{const pid=$("personaje").value;if(pid){extra.push(pid);renderCast();}});
$("limpiar").addEventListener("click",()=>{extra=[];$("personaje").value="";renderCast();});
$("morwena").addEventListener("click",()=>{choose("wyn_base_laboratorio");extra.push("morwena");$("personaje").value="morwena";renderCast();});
$("resumen").textContent=`${data.resumen.mapas} mapas · ${data.resumen.nodos} fondos por nodo · ${data.resumen.personajes} personajes provisionales · solo JH`;
render();
