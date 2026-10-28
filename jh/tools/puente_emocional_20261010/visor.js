"use strict";
const $ = (selector) => document.querySelector(selector);
const all = (selector) => [...document.querySelectorAll(selector)];
let expression = 0, transitionTimer;
function choose(selector, attribute, value) {
  all(selector).forEach(button => {
    const selected = button.getAttribute(attribute) === String(value);
    button.classList.toggle("selected", selected);
    button.setAttribute("aria-pressed", String(selected));
  });
}
function view(name, updateHash = true) {
  if (!["comic", "escena", "dialogos", "trio"].includes(name)) name = "comic";
  all(".view").forEach(section => section.hidden = section.id !== name);
  choose("[data-view]", "data-view", name);
  if (updateHash) {
    history.replaceState(null, "", "#" + name);
    $(".tabs").scrollIntoView({block:"start"});
  }
}
all("[data-view]").forEach(button => button.addEventListener("click", () => view(button.dataset.view)));
view(location.hash.slice(1), false);
function changeExpression(value) {
  expression = Number(value);
  $(".scene-stage").classList.toggle("changed", !!expression);
  $(".scene-stage").classList.toggle("kael", !!expression);
  $("#scene-name").textContent = expression ? "Kael" : "Mira";
  $("#scene-line").textContent = expression ? "Mira…" : "Podemos bajar. Tiene que haber un camino.";
  $("#scene-first").setAttribute("aria-hidden", String(!!expression));
  $("#scene-second").setAttribute("aria-hidden", String(!expression));
  $("#enlarge-scene").dataset.enlarge = expression ? "assets/escena-v2.png" : "assets/escena-v1.png";
  choose("[data-expression]", "data-expression", expression);
}
all("[data-expression]").forEach(button => button.addEventListener("click", () => { clearTimeout(transitionTimer); changeExpression(button.dataset.expression); }));
$("#transition").addEventListener("click", () => {
  clearTimeout(transitionTimer); changeExpression(0);
  transitionTimer = setTimeout(() => changeExpression(1), 1300);
});
const dialogues = {
  actual: ["dialogo-actual.png", "Tamaño anterior: ambos personajes a cuerpo completo.", "Diálogo de Mira con el tamaño anterior de los personajes."],
  mira: ["dialogo-aplicado-mira.png", "Tamaño aplicado: cabezas completas y ambos rostros visibles.", "Mira y Kael ampliados desde el ombligo, con el diálogo de Mira visible."],
  kael: ["dialogo-aplicado-kael.png", "Habla Kael; Mira sigue visible con el mismo encuadre.", "Mira y Kael ampliados, con Kael hablando."]
};
all("[data-dialogue]").forEach(button => button.addEventListener("click", () => {
  const [file, caption, alt] = dialogues[button.dataset.dialogue];
  $("#dialogue-image").src = "assets/" + file;
  $("#dialogue-image").alt = alt;
  $("#dialogue-caption").textContent = caption;
  $("#enlarge-dialogue").dataset.enlarge = "assets/" + file;
  choose("[data-dialogue]", "data-dialogue", button.dataset.dialogue);
}));
const trios = {
  mira: "Mira al frente, sin cambiar los centros del grupo.",
  dorian: "Dorian al frente; Mira y Theron conservan su sitio detrás.",
  theron: "Theron al frente; Mira y Dorian conservan su sitio detrás.",
  kael: "Habla Kael; los tres centros de la izquierda permanecen en el mismo lugar."
};
all("[data-trio]").forEach(button => button.addEventListener("click", () => {
  const speaker = button.dataset.trio, file = "assets/trio-geometria-" + speaker + ".png";
  $("#trio-image").src = file;
  $("#trio-image").alt = trios[speaker];
  $("#trio-caption").textContent = trios[speaker];
  $("#enlarge-trio").dataset.enlarge = file;
  choose("[data-trio]", "data-trio", speaker);
}));
$("#toggle-guides").addEventListener("click", () => {
  const visible = $("#trio-guides").hasAttribute("hidden");
  $("#trio-guides").toggleAttribute("hidden", !visible);
  $("#toggle-guides").setAttribute("aria-pressed", String(visible));
  $("#toggle-guides").textContent = visible ? "Ocultar puntos y mitad" : "Ver puntos y mitad";
});
all("[data-enlarge]").forEach(button => button.addEventListener("click", () => {
  $("#zoom-image").src = button.dataset.enlarge;
  $("#zoom-image").alt = button.dataset.alt;
  $("#download-image").href = button.dataset.enlarge;
  $("#zoom").showModal();
}));
$("#close-zoom").addEventListener("click", () => $("#zoom").close());
$("#zoom").addEventListener("click", event => { if (event.target === $("#zoom")) $("#zoom").close(); });

const cues = {
  battle: {music: "battle_boss.ogg", volume: .48, label: "Batalla: permanece mientras Dorian distrae al troll."},
  fall: {label: "Silencio breve: el puente se rompe bajo Dorian."},
  grief: {music: "loss_farewell.ogg", volume: .36, label: "Pérdida: Mira llora; Kael la sostiene."},
  escape: {label: "Silencio musical hasta encontrar a Karmilla, también en los cuervos del camino."},
  rain: {ambience: "amb_lluvia_suave-v1.ogg", ambientVolume: .14, label: "Solo lluvia más suave; continúa el silencio musical."},
  shelter: {ambience: "amb_lluvia_suave-v1.ogg", ambientVolume: .10, drip: true, label: "En casa de Karmilla: lluvia tenue y una gota cada 90 segundos, sin música ni truenos."}
};
let dripTimer;
async function playDrip() {
  const player = $("#drip");
  player.src = "assets/gotera_karmilla-v1.ogg"; player.volume = .18;
  try { await player.play(); }
  catch { $("#audio-status").textContent = "El navegador no pudo iniciar la gota. Vuelve a pulsar."; }
}
function stop() {
  clearInterval(dripTimer);
  for (const player of [$("#music"), $("#ambience"), $("#drip")]) {
    player.pause(); player.removeAttribute("src"); player.load();
  }
  choose("[data-cue]", "data-cue", "");
}
all("[data-cue]").forEach(button => button.addEventListener("click", async () => {
  stop(); const cue = cues[button.dataset.cue];
  choose("[data-cue]", "data-cue", button.dataset.cue);
  $("#audio-status").textContent = cue.label;
  const promises = [];
  for (const [selector, file, volume] of [["#music", cue.music, cue.volume], ["#ambience", cue.ambience, cue.ambientVolume]]) {
    if (!file) continue;
    const player = $(selector); player.src = "assets/" + file; player.volume = volume;
    promises.push(player.play());
  }
  const results = await Promise.allSettled(promises);
  if (results.some(result => result.status === "rejected")) $("#audio-status").textContent = "El navegador no pudo iniciar el sonido. Vuelve a pulsar el momento.";
  else if (cue.drip) dripTimer = setInterval(playDrip, 90000);
}));
$("#hear-drip").addEventListener("click", playDrip);
$("#stop-audio").addEventListener("click", () => {stop(); $("#audio-status").textContent = "Sin sonido. Selecciona un momento.";});
window.addEventListener("pagehide", stop);
