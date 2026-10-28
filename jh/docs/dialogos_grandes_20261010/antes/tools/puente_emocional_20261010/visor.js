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
  if (!["comic", "escena", "dialogos"].includes(name)) name = "comic";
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
  actual: ["dialogo-actual.png", "Encuadre actual: ambos personajes a cuerpo completo.", "Diálogo de Mira con el tamaño actual de los personajes."],
  mira: ["dialogo-grande-mira.png", "Propuesta: escala aproximadamente doble. Cabezas completas y ambos rostros visibles.", "Mira y Kael ampliados desde el ombligo, con el diálogo de Mira visible."],
  kael: ["dialogo-grande-kael.png", "Habla Kael; Mira sigue visible con el mismo encuadre.", "Mira y Kael ampliados, con Kael hablando."]
};
all("[data-dialogue]").forEach(button => button.addEventListener("click", () => {
  const [file, caption, alt] = dialogues[button.dataset.dialogue];
  $("#dialogue-image").src = "assets/" + file;
  $("#dialogue-image").alt = alt;
  $("#dialogue-caption").textContent = caption;
  $("#enlarge-dialogue").dataset.enlarge = "assets/" + file;
  choose("[data-dialogue]", "data-dialogue", button.dataset.dialogue);
}));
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
  rain: {ambience: "amb_lluvia_suave-v1.ogg", ambientVolume: .30, label: "Solo lluvia leve; continúa el silencio musical."},
  shelter: {music: "inn_home.ogg", volume: .28, ambience: "amb_lluvia_suave-v1.ogg", ambientVolume: .16, label: "Karmilla abre la puerta: vuelve el tema de refugio, con lluvia más baja."}
};
function stop() {
  for (const player of [$("#music"), $("#ambience")]) {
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
}));
$("#stop-audio").addEventListener("click", () => {stop(); $("#audio-status").textContent = "Sin sonido. Selecciona un momento.";});
window.addEventListener("pagehide", stop);
