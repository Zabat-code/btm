"use strict";
const BASE = "/mapa-borrador";
const $ = (id) => document.getElementById(id);
const page = document.body.dataset.page;
const norm = (text) => String(text || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
const el = (tag, cls, text) => { const item = document.createElement(tag); if (cls) item.className = cls; if (text !== undefined) item.textContent = text; return item; };
const picture = (asset, alt, thumb = true) => {
  const image = el("img"); image.alt = alt; image.loading = "lazy"; image.decoding = "async";
  if (asset) image.src = thumb ? asset.miniatura : asset.original;
  return image;
};
let modalEntries = [], modalIndex = 0, modalVariant = 0;
const dialog = $("ampliacion");

function openArt(entries, index, variant = 0) {
  modalEntries = entries; modalIndex = index; modalVariant = variant;
  drawModal(); if (!dialog.open) dialog.showModal();
}
function drawModal() {
  const item = modalEntries[modalIndex], variants = item.variantes.filter((v) => v.recurso);
  modalVariant = Math.min(modalVariant, variants.length - 1);
  const variant = variants[modalVariant];
  $("dialogo-titulo").textContent = item.nombre;
  $("dialogo-nota").textContent = item.nota || "";
  $("dialogo-grupo").textContent = item.grupo || "";
  $("dialogo-variantes").replaceChildren();
  variants.forEach((v, i) => { const option = el("option", "", v.nombre); option.value = i; $("dialogo-variantes").append(option); });
  $("dialogo-variantes").value = modalVariant;
  $("dialogo-imagen").replaceChildren();
  if (variant) {
    $("dialogo-imagen").append(picture(variant.recurso, item.nombre + " · " + variant.nombre, false));
    $("dialogo-archivo").textContent = variant.recurso.archivo;
    $("dialogo-original").href = variant.recurso.original;
    $("dialogo-original").hidden = false;
    $("dialogo-tamano").textContent = variant.recurso.tamano.join(" × ") + " px";
    $("dialogo-estado").textContent = variant.estado || item.estado || "";
  } else {
    $("dialogo-imagen").append(el("p", "placeholder", "Este recurso todavía no tiene imagen."));
    $("dialogo-archivo").textContent = ""; $("dialogo-original").hidden = true;
    $("dialogo-tamano").textContent = ""; $("dialogo-estado").textContent = "Pendiente";
  }
  $("dialogo-contador").textContent = (modalIndex + 1) + " / " + modalEntries.length;
  $("dialogo-anterior").disabled = modalEntries.length < 2; $("dialogo-siguiente").disabled = modalEntries.length < 2;
  $("dialogo-imagen").dataset.fondo = $("fondo-transparencia").value;
}
$("cerrar-dialogo").addEventListener("click", () => dialog.close());
$("dialogo-variantes").addEventListener("change", () => { modalVariant = Number($("dialogo-variantes").value); drawModal(); });
$("dialogo-anterior").addEventListener("click", () => moveModal(-1));
$("dialogo-siguiente").addEventListener("click", () => moveModal(1));
$("fondo-transparencia").addEventListener("change", () => { $("dialogo-imagen").dataset.fondo = $("fondo-transparencia").value; });
function moveModal(delta) {
  const previous = modalEntries[modalIndex].variantes.filter((v) => v.recurso)[modalVariant];
  modalIndex = (modalIndex + delta + modalEntries.length) % modalEntries.length;
  const next = modalEntries[modalIndex].variantes.filter((v) => v.recurso);
  const sameName = next.findIndex((v) => v.nombre === previous?.nombre);
  const sameType = next.findIndex((v) => v.tipo === previous?.tipo);
  modalVariant = Math.max(0, sameName >= 0 ? sameName : sameType); drawModal();
}
dialog.addEventListener("click", (event) => { if (event.target === dialog) { const r = dialog.getBoundingClientRect(); if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) dialog.close(); } });
document.addEventListener("keydown", (event) => { if (!dialog.open || /SELECT|INPUT/.test(event.target.tagName)) return; if (event.key === "ArrowLeft") moveModal(-1); if (event.key === "ArrowRight") moveModal(1); });

if (page === "mapas") initMaps(); else initGallery();

function initMaps() {
  let current = new URLSearchParams(location.search).get("mapa") || "ciudad";
  if (!REVISION.mapas.some((m) => m.id === current)) current = "ciudad";
  let selected = null, light = "dia", zoom = .85;
  const mapById = Object.fromEntries(REVISION.mapas.map((m) => [m.id, m]));
  const sections = [...new Set(REVISION.mapas.map((m) => m.grupo))];
  $("resumen").textContent = REVISION.mapas.length + " mapas · " + Object.keys(REVISION.nodos).length + " lugares";
  sections.forEach((section) => {
    $("lista-mapas").append(el("h2", "", section));
    REVISION.mapas.filter((m) => m.grupo === section).forEach((m) => {
      const b = el("button", "", m.nombre); b.type = "button"; b.dataset.map = m.id; b.append(el("small", "", String(Object.keys(m.posiciones).length)));
      b.addEventListener("click", () => selectMap(m.id)); $("lista-mapas").append(b);
    });
  });
  function selectMap(id, node) {
    current = id; selected = node || (id === "ciudad" ? "ciudadela_plaza" : Object.keys(mapById[id].posiciones)[0]);
    const query = new URLSearchParams(location.search); query.set("mapa", current);
    history.replaceState(null, "", "?" + query.toString());
    $("busqueda-nodos").value = ""; $("resultados-nodos").replaceChildren();
    drawMap(); drawDetails(); $("mapa-scroll").scrollTo(0, 0);
  }
  function drawMap() {
    const map = mapById[current], grid = map.posiciones;
    $("mapa-titulo").textContent = map.nombre; $("mapa-cantidad").textContent = Object.keys(grid).length + " nodos";
    document.querySelectorAll("[data-map]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.map === current));
    const points = Object.values(grid), minX = Math.min(...points.map((p) => p[0])), minY = Math.min(...points.map((p) => p[1]));
    const maxX = Math.max(...points.map((p) => p[0])), maxY = Math.max(...points.map((p) => p[1]));
    const stepX = 222 * zoom, stepY = 158 * zoom, w = 192 * zoom, h = 128 * zoom, pad = 25;
    const width = (maxX - minX) * stepX + w + pad * 2, height = (maxY - minY) * stepY + h + pad * 2;
    const positions = Object.fromEntries(Object.entries(grid).map(([id, p]) => [id, [pad + (p[0] - minX) * stepX, pad + (p[1] - minY) * stepY]]));
    const canvas = $("mapa-canvas"); canvas.replaceChildren(); canvas.style.width = width + "px"; canvas.style.height = height + "px";
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg"); svg.classList.add("map-lines"); svg.setAttribute("width", width); svg.setAttribute("height", height);
    const seen = new Set();
    Object.keys(grid).forEach((id) => {
      Object.values(REVISION.nodos[id].conexiones).forEach((dest) => {
        if (!positions[dest]) return;
        const key = [id, dest].sort().join("::"); if (seen.has(key)) return; seen.add(key);
        const a = positions[id], b = positions[dest], line = document.createElementNS(svg.namespaceURI, "line");
        for (const [key, value] of Object.entries({x1: a[0] + w / 2, y1: a[1] + h / 2, x2: b[0] + w / 2, y2: b[1] + h / 2, stroke: "#927562", "stroke-width": 3})) line.setAttribute(key, value);
        if (/subsuelo_tramo_[56]/.test(id) && /subsuelo_tramo_[56]/.test(dest)) line.setAttribute("stroke-dasharray", "7 5");
        svg.append(line);
      });
    });
    canvas.append(svg);
    Object.keys(grid).forEach((id) => {
      const data = REVISION.nodos[id], p = positions[id], button = el("button", "node"); button.type = "button"; button.dataset.node = id;
      button.setAttribute("aria-label", data.nombre); button.setAttribute("aria-pressed", selected === id);
      Object.assign(button.style, {left: p[0] + "px", top: p[1] + "px", width: w + "px", height: h + "px", fontSize: (17 * zoom) + "px"});
      const image = picture(data.fondo[light], data.nombre); image.style.height = (77 * zoom) + "px"; button.append(image, el("span", "", data.nombre));
      if (data.salvaje) button.append(el("small", "wild", "Salvaje"));
      button.addEventListener("click", () => { selected = id; document.querySelectorAll(".node").forEach((b) => b.setAttribute("aria-pressed", b.dataset.node === id)); drawDetails(); }); canvas.append(button);
    });
    $("zoom").value = zoom; $("zoom-valor").textContent = Math.round(zoom * 100) + "%";
  }
  function artEntries() {
    return Object.keys(mapById[current].posiciones).map((id) => {
      const n = REVISION.nodos[id], variants = [{nombre: "Día", tipo: "bg", recurso: n.fondo.dia}];
      if (n.fondo.noche && !n.fondo.constante && n.fondo.noche.original !== n.fondo.dia?.original) variants.push({nombre: "Noche", tipo: "bg", recurso: n.fondo.noche});
      return {id, nombre: n.nombre, grupo: mapById[current].nombre, nota: n.nota, variantes: variants};
    });
  }
  function drawDetails() {
    const n = REVISION.nodos[selected]; if (!n) return;
    $("lugar-titulo").textContent = n.nombre;
    $("lugar-bg").replaceChildren(picture(n.fondo[light], n.nombre)); $("lugar-nota").textContent = n.nota || "";
    $("lugar-nota").hidden = !n.nota;
    $("lugar-meta").textContent = [n.servicio ? "Servicio: " + n.servicio : null, n.salvaje ? "Zona salvaje" : null, n.nivel && n.salvaje ? "Nivel orientativo: " + n.nivel : null, n.fondo.constante ? "Luz constante" : null, n.fondo.sin_noche ? "Sin variante nocturna propia" : null].filter(Boolean).join(" · ");
    $("lugar-conexiones").replaceChildren();
    Object.entries(n.conexiones).forEach(([dir, dest]) => {
      const d = REVISION.nodos[dest], b = el("button"); b.append(el("strong", "", dir[0].toUpperCase() + dir.slice(1)), document.createTextNode(d ? d.nombre : dest));
      if (!mapById[current].posiciones[dest]) b.append(el("span", "", " ↗ otro mapa"));
      b.disabled = !d?.lugares.length;
      b.addEventListener("click", () => {
        if (mapById[current].posiciones[dest]) { selected = dest; drawMap(); drawDetails(); const node = document.querySelector('[data-node="' + dest + '"]'); node?.scrollIntoView({block: "nearest", inline: "nearest"}); }
        else { const target = d.lugares.find((id) => id !== "CID_TODO") || d.lugares[0]; selectMap(target, dest); }
      }); $("lugar-conexiones").append(b);
    });
    if (!Object.keys(n.conexiones).length) $("lugar-conexiones").append(el("p", "", "Sin conexiones cardinales."));
    const reqs = {"mapa_base_secta":"Encontrar el mapa de la secta", "secta_disfraz":"Preparar el disfraz", "barco_operativo":"Barco disponible", "palacio_acceso":"Conseguir acceso al palacio", "palacio_guardia_resuelta":"Resolver el control de guardia", "destigio_registros":"Encontrar los registros de Destigio", "rey_derrotado":"Superar el enfrentamiento del rey"};
    $("lugar-condicion").textContent = n.requiere ? "Acceso: " + (reqs[n.requiere] || n.requiere.replaceAll("_", " ")) + "." : selected === "subsuelo_tramo_5" || selected === "subsuelo_tramo_6" ? "El paso entre 5 y 6 está cerrado hasta vencer al dragón." : "";
    $("lugar-condicion").hidden = !$("lugar-condicion").textContent;
  }
  $("ampliar-bg").addEventListener("click", () => { const entries = artEntries(); const index = entries.findIndex((e) => e.id === selected); openArt(entries, index, light === "noche" && entries[index].variantes.length > 1 ? 1 : 0); });
  $("recorrer-bg").addEventListener("click", () => { const entries = artEntries(); openArt(entries, 0, light === "noche" && entries[0].variantes.length > 1 ? 1 : 0); });
  document.querySelectorAll("[data-luz]").forEach((b) => b.addEventListener("click", () => {
    light = b.dataset.luz; document.querySelectorAll("[data-luz]").forEach((x) => x.setAttribute("aria-pressed", x.dataset.luz === light)); drawMap(); drawDetails();
  }));
  $("zoom").addEventListener("input", () => { zoom = Number($("zoom").value); drawMap(); });
  $("ajustar-mapa").addEventListener("click", () => {
    const p = Object.values(mapById[current].posiciones), columns = Math.max(...p.map((p) => p[0])) - Math.min(...p.map((p) => p[0])) + 1;
    zoom = Math.max(.45, Math.min(1.2, ($("mapa-scroll").clientWidth - 50) / (columns * 222 - 30))); drawMap();
  });
  $("busqueda-nodos").addEventListener("input", () => {
    const q = norm($("busqueda-nodos").value); $("resultados-nodos").replaceChildren(); if (!q) return;
    const matches = Object.values(REVISION.nodos).filter((n) => norm(n.nombre).includes(q));
    matches.slice(0, 10).forEach((n) => {
      const b = el("button", "", n.nombre); b.append(el("small", "", mapById[n.lugares[0]]?.nombre || "")); b.addEventListener("click", () => selectMap(n.lugares.find((x) => x !== "CID_TODO") || n.lugares[0], n.id)); $("resultados-nodos").append(b);
    });
    if (!matches.length) $("resultados-nodos").append(el("p", "meta", "No hay lugares con ese nombre."));
  });
  selectMap(current);
}

function initGallery() {
  const all = REVISION[page]; let filtered = [], number = 0, type = "sprite";
  const perPage = page === "combate" ? 18 : 18;
  const titles = {enemigos: "Enemigos y bestiario", npc: "Personajes y NPC", combate: "Kael y Sable · combate"};
  document.title = "Braviestale · " + titles[page];
  $("resumen").textContent = page === "enemigos" ? all.filter((e) => e.variantes.some((v) => v.tipo === "sprite")).length + " sprites · catálogo de " + all.length : all.length + (page === "npc" ? " dibujos de personajes" : " sprites de combate");
  [...new Set(all.map((e) => e.grupo))].sort((a, b) => a.localeCompare(b, "es")).forEach((group) => { const option = el("option", "", group); option.value = group; $("filtro-grupo").append(option); });
  if (page !== "enemigos") $("tipo-recurso-campo").hidden = true;
  if (page !== "combate") $("tipo-combate-campo").hidden = true;
  const initial = new URLSearchParams(location.search);
  if (initial.has("estado") && [...$("filtro-estado").options].some((o) => o.value === initial.get("estado"))) $("filtro-estado").value = initial.get("estado");
  if (initial.has("buscar")) $("busqueda").value = initial.get("buscar");
  function chooseVariant(item) { return item.variantes.find((v) => v.tipo === type) || item.variantes[0]; }
  function update(reset = true) {
    if (reset) number = 0;
    const q = norm($("busqueda").value), group = $("filtro-grupo").value, status = $("filtro-estado").value, combatType = $("tipo-combate").value;
    type = $("tipo-recurso").value;
    const matchesStatus = (e) => !status || (status === "disponible" ? e.variantes.some((v) => v.tipo === type) : status === "historia" ? e.historia : status === "nuevo" ? e.nuevo || e.variantes.some((v) => v.tipo === type && v.estado === "Pendiente de integrar") : status === "pendiente" ? !e.variantes.some((v) => v.tipo === type) : e.variantes.some((v) => v.tipo === type && v.estado === "Pendiente de integrar"));
    filtered = all.filter((e) => (!q || norm([e.nombre, e.nota, ...(e.alias || [])].join(" ")).includes(q)) && (!group || e.grupo === group) && (!combatType || e.tipo === combatType) && matchesStatus(e));
    const pages = Math.max(1, Math.ceil(filtered.length / perPage)); number = Math.max(0, Math.min(number, pages - 1));
    $("galeria").replaceChildren(); $("galeria").dataset.fondo = $("filtro-fondo").value;
    filtered.slice(number * perPage, (number + 1) * perPage).forEach((item) => {
      const variant = chooseVariant(item), card = el("article", "card"), button = el("button"); button.type = "button"; button.setAttribute("aria-label", "Ampliar " + item.nombre);
      const art = el("div", "art" + (type === "boceto" ? " paper" : ""));
      const exact = item.variantes.find((v) => v.tipo === type);
      if (exact?.recurso) art.append(picture(exact.recurso, item.nombre));
      else if (page !== "enemigos" && variant?.recurso) art.append(picture(variant.recurso, item.nombre));
      else art.append(el("p", "placeholder", type === "boceto" ? "Boceto pendiente" : "Sprite pendiente"));
      const body = el("div", "card-body"); body.append(el("h2", "", item.nombre), el("div", "group", item.grupo));
      const statusText = type === "boceto" && exact ? exact.estado || "Boceto existente" : item.estado;
      body.append(el("span", "badge" + (statusText.includes("Pendiente") || statusText.includes("Sin ") ? " pending" : ""), statusText));
      button.append(art, body); button.addEventListener("click", () => { const variantIndex = Math.max(0, item.variantes.findIndex((v) => v.tipo === type)); openArt(filtered, filtered.indexOf(item), variantIndex); }); card.append(button); $("galeria").append(card);
    });
    $("galeria-vacia").hidden = filtered.length > 0;
    $("contador-resultados").textContent = filtered.length + " resultados";
    $("paginacion-contador").textContent = "Página " + (number + 1) + " de " + pages;
    $("pagina-anterior").disabled = number === 0; $("pagina-siguiente").disabled = number === pages - 1;
  }
  for (const id of ["busqueda", "filtro-grupo", "filtro-estado", "tipo-recurso", "tipo-combate"]) $(id).addEventListener(id === "busqueda" ? "input" : "change", () => update());
  $("filtro-fondo").addEventListener("change", () => { $("galeria").dataset.fondo = $("filtro-fondo").value; $("fondo-transparencia").value = $("filtro-fondo").value; });
  $("pagina-anterior").addEventListener("click", () => { number--; update(false); $("galeria").scrollIntoView({block:"start"}); });
  $("pagina-siguiente").addEventListener("click", () => { number++; update(false); $("galeria").scrollIntoView({block:"start"}); });
  update();
}
