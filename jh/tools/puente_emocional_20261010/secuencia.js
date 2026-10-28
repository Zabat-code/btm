"use strict";
const $=s=>document.querySelector(s);
let data, index=0, sound=false, phase=null;
const phases={distraccion:["battle_boss.ogg",.48,"Batalla · distracción"],caida:[null,0,"Silencio · el puente cede"],duelo:["loss_farewell.ogg",.36,"Música de pérdida"],huida:[null,0,"Silencio · huida"]};
async function audio(){
  const cue=data.lineas[index].audio, player=$("#sequence-music");
  $("#audio-label").textContent=phases[cue][2]+(sound?"":" · sonido desactivado");
  if(!sound){player.pause();phase=null;return;}
  if(phase===cue)return;
  phase=cue;player.pause();
  const [file,volume]=phases[cue];
  if(file){player.src="assets/"+file;player.volume=volume;try{await player.play();}catch{$("#audio-label").textContent="Pulsa de nuevo para activar el sonido";phase=null;}}
}
function show(next){
  index=Math.max(0,Math.min(data.lineas.length-1,next));
  const line=data.lineas[index],shot=data.escenas.find(s=>s.atributo===line.escena);
  $("#scene-image").src="assets/"+line.archivo+"?v=puente-acuarela-2";
  $("#scene-image").alt=(line.voz?line.voz+": ":"")+line.texto;
  $("#position").textContent=`Diálogo ${index+1} de ${data.lineas.length}`;
  $("#scene-title").textContent=shot.numero+" · "+shot.nombre;
  $("#previous").disabled=index===0;$("#next").disabled=index===data.lineas.length-1;
  $("#frame").disabled=index===data.lineas.length-1;
  document.querySelectorAll("#shots button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.shot===line.escena)));
  history.replaceState(null,"",`#${index+1}`);audio();
}
$("#previous").onclick=()=>show(index-1);$("#next").onclick=()=>show(index+1);$("#frame").onclick=()=>show(index+1);
$("#sound").onclick=()=>{sound=!sound;$("#sound").setAttribute("aria-pressed",String(sound));$("#sound").textContent=sound?"Silenciar":"Activar sonido";audio();};
document.addEventListener("keydown",e=>{if(!data||$("#zoom").open||["INPUT","TEXTAREA","SELECT"].includes(e.target.tagName))return;if(e.key==="ArrowRight"||e.key===" "){e.preventDefault();show(index+1);}if(e.key==="ArrowLeft"){e.preventDefault();show(index-1);}});
$("#enlarge").onclick=()=>{const shot=data.escenas.find(s=>s.atributo===data.lineas[index].escena);$("#zoom-image").src="assets/"+shot.arte;$("#zoom-image").alt=shot.nombre;$("#download-image").href="assets/"+shot.arte;$("#zoom").showModal();};
$("#close-zoom").onclick=()=>$("#zoom").close();$("#zoom").onclick=e=>{if(e.target===$("#zoom"))$("#zoom").close();};
document.querySelectorAll("[data-combat]").forEach(b=>b.onclick=()=>{$("#combat-image").src="assets/"+b.dataset.combat+".png?v=puente-acuarela-2";$("#combat-image").alt=b.textContent;document.querySelectorAll("[data-combat]").forEach(o=>{o.setAttribute("aria-pressed",String(o===b));o.classList.toggle("selected",o===b);});});
window.addEventListener("pagehide",()=>$("#sequence-music").pause());
fetch("secuencia.json?v=puente-acuarela-2").then(r=>{if(!r.ok)throw Error(r.status);return r.json();}).then(d=>{data=d;for(const shot of d.escenas){const b=document.createElement("button");b.type="button";b.dataset.shot=shot.atributo;b.setAttribute("aria-pressed","false");const img=document.createElement("img");img.src="assets/"+shot.arte;img.alt="";const name=document.createElement("span");name.textContent=shot.numero+" · "+shot.nombre;b.append(img,name);b.onclick=()=>show(d.lineas.findIndex(l=>l.escena===shot.atributo));$("#shots").append(b);}show(Number(location.hash.slice(1)||1)-1);}).catch(()=>{$("#position").textContent="No se pudo cargar la secuencia";});
