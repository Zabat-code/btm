import {DIRECCIONES, OPUESTA, copiar, crearBase, mapaPorId, moverOIntercambiar, direccionEntre,
  conectar, desconectar, aplicarAccesos, crearNodo, eliminarNodo, comprobarMapa,
  empaquetar, importar, Historial, guardarHistorial, abrirHistorial} from './modelo.mjs';
import {CONTINENTES, asegurarContinentes, continenteDeMapa, mapasDelContinente,
  nodosDelContinente, moverConVistas, incluirNuevoEnVistas} from './continentes.mjs';

const $ = id => document.getElementById(id);
const prueba = new URL(location.href).searchParams.get('prueba') === '1';
const CLAVE = prueba ? 'braviestale.editor.nodos.qa.v1' : 'braviestale.editor.nodos.v1';
const ETIQUETAS = {norte: 'Norte ↑', sur: 'Sur ↓', este: 'Este →', oeste: 'Oeste ←'};
const FLECHAS = {norte: '↑', sur: '↓', este: '→', oeste: '←'};
const base = crearBase(REVISION);
let historial = new Historial(base), avisoInicial = 'Selecciona un lugar o arrástralo a una casilla libre.';
try {
  const guardado = localStorage.getItem(CLAVE);
  if (guardado) {
    historial = abrirHistorial(JSON.parse(guardado));
    avisoInicial = 'Tu borrador guardado está abierto.';
  }
} catch (error) {
  avisoInicial = 'No se pudo abrir el borrador guardado. Se muestra el mapa original: ' + error.message;
}
if (prueba) {
  document.querySelector('.eyebrow').textContent = 'BRAVIESTALE · PRUEBA AISLADA';
  avisoInicial = 'Prueba aislada: este borrador se guarda aparte del que usa Gerardo.';
}
let mapaId = new URL(location.href).searchParams.get('mapa') || 'ciudad';
let seleccionado = '', modo = 'mover', origenConexion = null;
let descargaUrl = null;
const fondos = Object.values(base.nodos).filter(n => n.fondo?.dia || n.fondo?.noche)
  .sort((a, b) => a.nombre.localeCompare(b.nombre, 'es'));

function estado(mensaje, error = false) {
  $('estado').textContent = mensaje;
  $('estado').classList.toggle('error', error);
}

function persistir() {
  try {
    localStorage.setItem(CLAVE, JSON.stringify(guardarHistorial(historial)));
    return true;
  } catch {
    return false;
  }
}

function corregirSeleccion() {
  asegurarContinentes(historial.actual, base);
  if (!historial.actual.mapas.some(m => m.id === mapaId)) mapaId = historial.actual.mapas[0].id;
  const mapa = mapaPorId(historial.actual, mapaId);
  if (!mapa.posiciones[seleccionado])
    seleccionado = mapa.posiciones.ciudadela_plaza ? 'ciudadela_plaza' : Object.keys(mapa.posiciones)[0];
}

function cambiar(operacion, mensaje, despues) {
  try {
    const cambio = historial.cambiar(operacion);
    if (despues) despues();
    corregirSeleccion();
    renderizar();
    if (cambio) {
      const guardado = persistir();
      estado(mensaje + (guardado ? ' · Borrador guardado.' : ' · No se pudo guardar en el navegador; exporta un JSON.'), !guardado);
    } else estado('No hay cambios pendientes en esos datos.');
    return true;
  } catch (error) {
    estado(error.message, true);
    return false;
  }
}

function opcion(valor, texto) {
  const el = document.createElement('option');
  el.value = valor; el.textContent = texto; return el;
}

function llenarFondos(select, nodo = null) {
  select.replaceChildren(opcion('', 'Sin fondo · pendiente de arte'));
  if (nodo?.fondo) select.append(opcion('__actual__', 'Conservar el fondo actual'));
  for (const n of fondos) select.append(opcion(n.id, n.nombre + ' · ' + (n.fondo.id || n.id)));
  select.value = nodo?.fondo ? '__actual__' : '';
}

function fondoElegido(valor, anterior = null) {
  if (valor === '__actual__') return copiar(anterior);
  return valor ? copiar(base.nodos[valor].fondo) : null;
}

function recurso(nodo) {
  return nodo.fondo?.[$('luz').value] || nodo.fondo?.dia || nodo.fondo?.noche || null;
}

function instrucciones() {
  $('mapa-canvas').className = 'mode-' + modo;
  for (const m of ['mover', 'conectar', 'desconectar'])
    $('modo-' + m).setAttribute('aria-pressed', String(m === modo));
  const nombre = historial.actual.nodos[origenConexion]?.nombre;
  $('instruccion').textContent = modo === 'mover' ?
    'Mover: arrastra a una casilla libre; sobre otro nodo intercambia los lugares y sus conexiones. Arrastra el fondo para recorrer el mapa.' :
    modo === 'conectar' ? nombre ?
      'Conectar desde «' + nombre + '»: pulsa el destino. Puedes elegir la dirección arriba.' :
      'Conectar: pulsa el nodo de salida y después el nodo de destino.' :
      'Desconectar: pulsa una línea para quitar ese camino. También puedes elegir «Sin conexión» en el panel lateral.';
}

function svgElemento(tipo, attrs) {
  const el = document.createElementNS('http://www.w3.org/2000/svg', tipo);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
}

function renderizarMapa() {
  const datos = historial.actual, mapa = mapaPorId(datos, mapaId);
  const posiciones = Object.values(mapa.posiciones), z = Number($('zoom').value);
  const sx = 222 * z, w = 188 * z, h = 82 * z + 45;
  const sy = Math.max(162 * z, h + 28);
  const minX = Math.min(...posiciones.map(p => p[0])) - 1;
  const minY = Math.min(...posiciones.map(p => p[1])) - 1;
  const maxX = Math.max(...posiciones.map(p => p[0])) + 1;
  const maxY = Math.max(...posiciones.map(p => p[1])) + 1;
  const canvas = $('mapa-canvas');
  canvas.style.width = ((maxX - minX + 1) * sx) + 'px';
  canvas.style.height = ((maxY - minY + 1) * sy) + 'px';
  canvas.style.backgroundSize = sx + 'px ' + sy + 'px';
  canvas.style.backgroundPosition = (-sx / 2) + 'px ' + (-sy / 2) + 'px';
  canvas.replaceChildren();
  const centro = id => {
    const p = mapa.posiciones[id]; return [(p[0] - minX + .5) * sx, (p[1] - minY + .5) * sy];
  };
  for (const bloque of mapa.bloques || []) {
    const puntos = bloque.nodos.filter(id => mapa.posiciones[id]).map(centro);
    if (!puntos.length) continue;
    const frame = document.createElement('div'); frame.className = 'zone-outline';
    const left = Math.min(...puntos.map(p => p[0])) - w / 2 - 12;
    const top = Math.min(...puntos.map(p => p[1])) - h / 2 - 24;
    Object.assign(frame.style, {left: left + 'px', top: top + 'px',
      width: Math.max(...puntos.map(p => p[0])) + w / 2 + 12 - left + 'px',
      height: Math.max(...puntos.map(p => p[1])) + h / 2 + 12 - top + 'px'});
    const titulo = document.createElement('span'); titulo.textContent = bloque.nombre;
    frame.append(titulo); canvas.append(frame);
  }
  const svg = svgElemento('svg', {class: 'routes', width: '100%', height: '100%'});
  const hechos = new Set();
  for (const id of Object.keys(mapa.posiciones)) {
    for (const [dir, destino] of Object.entries(datos.nodos[id].conexiones)) {
      if (!mapa.posiciones[destino]) continue;
      const inversa = datos.nodos[destino].conexiones[OPUESTA[dir]] === id;
      const clave = [id, dir, destino].join('|');
      if (hechos.has(clave)) continue;
      hechos.add(clave);
      if (inversa) hechos.add([destino, OPUESTA[dir], id].join('|'));
      const a = centro(id), b = centro(destino);
      const d = 'M ' + a.join(' ') + ' L ' + b.join(' ');
      const grupo = svgElemento('g', {});
      const camino = svgElemento('path', {d, class: 'route'});
      if (!inversa) camino.setAttribute('stroke-dasharray', '7 5');
      const hit = svgElemento('path', {d, class: 'hit-route', role: 'button', tabindex: '0',
        'aria-label': 'Camino de ' + datos.nodos[id].nombre + ' a ' + datos.nodos[destino].nombre + ' (' + dir + ')'});
      const quitar = () => {
        if (modo !== 'desconectar') {
          estado('Selecciona «Desconectar» para quitar este camino.'); return;
        }
        cambiar(draft => desconectar(draft, id, dir, $('ida-vuelta').checked), 'Camino eliminado.');
      };
      hit.addEventListener('click', quitar);
      hit.addEventListener('keydown', e => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); quitar(); }
      });
      const etiqueta = svgElemento('text', {class: 'route-label', x: (a[0] + b[0]) / 2,
        y: (a[1] + b[1]) / 2 - 4, 'text-anchor': 'middle'});
      etiqueta.textContent = inversa ? '↔' : FLECHAS[dir];
      grupo.append(camino, hit, etiqueta); svg.append(grupo);
    }
  }
  for (const enlace of mapa.enlaces || []) {
    const a = centro(enlace.origen), b = centro(enlace.destino);
    // Pasar el portal por debajo de las zonas para que no cruce sus nodos.
    const filaPortal = Math.max(...Object.keys(mapa.posiciones).map(id => centro(id)[1])) + h / 2 + 30;
    const curvaY = (filaPortal - (a[1] + b[1]) / 8) / .75;
    const path = 'M ' + a.join(' ') + ' C ' + a[0] + ' ' + curvaY + ', ' + b[0] + ' ' + curvaY + ', ' + b.join(' ');
    const linea = svgElemento('path', {d: path, class: 'route portal-route'});
    const hit = svgElemento('path', {d: path, class: 'hit-route', role: 'button', tabindex: '0',
      'aria-label': 'Portal oculto de ' + datos.nodos[enlace.origen].nombre + ' a ' + datos.nodos[enlace.destino].nombre});
    const accionar = () => {
      if (modo !== 'desconectar') { estado(enlace.nota || 'Portal oculto hacia el reino élfico.'); return; }
      cambiar(draft => { mapaPorId(draft, mapaId).enlaces = mapaPorId(draft, mapaId).enlaces.filter(e => e.id !== enlace.id); },
        'Portal quitado del borrador. Puedes recuperarlo con Deshacer.');
    };
    hit.addEventListener('click', accionar);
    hit.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); accionar(); } });
    const label = svgElemento('text', {class: 'route-label portal-label', x: (a[0] + b[0]) / 2,
      y: filaPortal - 8, 'text-anchor': 'middle'});
    label.textContent = 'Portal oculto'; svg.append(linea, hit, label);
  }
  canvas.append(svg);
  for (const [id, p] of Object.entries(mapa.posiciones)) {
    const nodo = datos.nodos[id], button = document.createElement('button'), c = centro(id);
    button.type = 'button'; button.className = 'node'; button.dataset.node = id;
    button.title = nodo.nombre;
    button.setAttribute('aria-label', 'Seleccionar ' + nodo.nombre);
    button.setAttribute('aria-pressed', String(id === seleccionado));
    Object.assign(button.style, {left: c[0] - w / 2 + 'px', top: c[1] - h / 2 + 'px',
      width: w + 'px', height: h + 'px', fontSize: Math.max(12, 17 * z + 2) + 'px'});
    const art = recurso(nodo);
    if (art) {
      const img = document.createElement('img'); img.src = art.miniatura; img.alt = '';
      img.loading = 'lazy'; img.draggable = false; img.style.height = (82 * z) + 'px';
      button.append(img);
    } else {
      const placeholder = document.createElement('span'); placeholder.className = 'empty-art';
      placeholder.textContent = 'Fondo pendiente'; placeholder.style.height = (82 * z) + 'px';
      button.append(placeholder);
    }
    const label = document.createElement('span'); label.textContent = nodo.nombre; button.append(label);
    if (nodo.salvaje || nodo.propuesto) {
      const badge = document.createElement('small'); badge.textContent = nodo.propuesto ? 'Nuevo' : 'Salvaje'; button.append(badge);
    }
    let arrastre = null, suprimirClic = false;
    button.addEventListener('pointerdown', e => {
      if (modo !== 'mover' || e.button !== 0) return;
      arrastre = {x: e.clientX, y: e.clientY, left: parseFloat(button.style.left),
        top: parseFloat(button.style.top), posicion: [...p], movido: false};
      button.setPointerCapture(e.pointerId);
    });
    button.addEventListener('pointermove', e => {
      if (!arrastre) return;
      const dx = e.clientX - arrastre.x, dy = e.clientY - arrastre.y;
      if (Math.abs(dx) + Math.abs(dy) > 5) arrastre.movido = true;
      if (!arrastre.movido) return;
      button.classList.add('dragging');
      button.style.left = arrastre.left + dx + 'px'; button.style.top = arrastre.top + dy + 'px';
    });
    button.addEventListener('pointerup', e => {
      if (!arrastre) return;
      const drag = arrastre; arrastre = null;
      if (!drag.movido) return;
      suprimirClic = true; seleccionado = id;
      const x = drag.posicion[0] + Math.round((e.clientX - drag.x) / sx);
      const y = drag.posicion[1] + Math.round((e.clientY - drag.y) / sy);
      const ocupado = Object.entries(mapa.posiciones).find(([otro, pos]) => otro !== id && pos[0] === x && pos[1] === y);
      const mensaje = ocupado ? 'Intercambiados «' + nodo.nombre + '» y «' + datos.nodos[ocupado[0]].nombre + '», con sus conexiones.' : 'Lugar movido.';
      if (!cambiar(draft => ocupado ? moverOIntercambiar(draft, mapaId, id, x, y) :
        moverConVistas(draft, mapaId, id, x, y), mensaje)) renderizar();
    });
    button.addEventListener('pointercancel', () => { arrastre = null; renderizarMapa(); });
    button.addEventListener('click', () => {
      if (suprimirClic) { suprimirClic = false; return; }
      if (modo === 'conectar') {
        if (!origenConexion) { origenConexion = id; seleccionar(id); return; }
        if (origenConexion === id) { origenConexion = null; instrucciones(); return; }
        try {
          const dir = $('direccion').value === 'auto' ?
            direccionEntre(mapa.posiciones[origenConexion], mapa.posiciones[id]) : $('direccion').value;
          const origen = origenConexion;
          if (cambiar(draft => conectar(draft, origen, dir, id, $('ida-vuelta').checked), 'Camino conectado.')) {
            origenConexion = null; instrucciones();
          }
        } catch (error) { estado(error.message, true); }
      } else seleccionar(id);
    });
    canvas.append(button);
  }
  instrucciones();
}

function seleccionar(id) {
  seleccionado = id;
  for (const el of $('mapa-canvas').querySelectorAll('.node'))
    el.setAttribute('aria-pressed', String(el.dataset.node === id));
  renderizarInspector(); instrucciones();
}

function renderizarInspector() {
  const datos = historial.actual, nodo = datos.nodos[seleccionado];
  const pos = mapaPorId(datos, mapaId).posiciones[seleccionado];
  $('seleccion-titulo').textContent = nodo.nombre;
  const art = recurso(nodo); $('preview').hidden = !art; $('sin-fondo').hidden = !!art;
  if (art) $('preview').src = art.miniatura; else $('preview').removeAttribute('src');
  $('nombre-nodo').value = nodo.nombre; $('identificador').textContent = seleccionado;
  $('pos-x').value = pos[0]; $('pos-y').value = pos[1];
  llenarFondos($('fondo-nodo'), nodo);
  $('salvaje').checked = !!nodo.salvaje; $('nota-nodo').value = nodo.nota || '';
  $('habitantes').textContent = nodo.npcs?.length ? 'Habitantes: ' +
    nodo.npcs.map(id => REVISION.nombres[id] || id).join(', ') : 'Habitantes: pendientes o sin residentes.';
  $('condicion').textContent = nodo.requiere ? 'Condición de historia: ' +
    (typeof nodo.requiere === 'string' ? nodo.requiere : JSON.stringify(nodo.requiere)) : '';
  const portales = datos.mapas.flatMap(m => m.enlaces || []).filter(e => e.origen === seleccionado || e.destino === seleccionado);
  $('portal-nodo').textContent = portales.length ? portales[0].nota : '';
  const campos = $('campos-accesos'); campos.replaceChildren();
  const propios = new Set(Object.keys(mapaPorId(datos, mapaId).posiciones));
  const permitidos = nodosDelContinente(datos, mapaId);
  for (const dir of DIRECCIONES) {
    const label = document.createElement('label'); label.htmlFor = 'acceso-' + dir; label.textContent = ETIQUETAS[dir];
    const select = document.createElement('select'); select.id = 'acceso-' + dir;
    select.append(opcion('', 'Sin conexión'));
    for (const [titulo, enMapa] of [['En esta vista', true], ['Otras zonas del continente', false]]) {
      const grupo = document.createElement('optgroup'); grupo.label = titulo;
      const candidatos = Object.values(datos.nodos).filter(n => n.id !== seleccionado && permitidos.has(n.id) && propios.has(n.id) === enMapa)
        .sort((a, b) => a.nombre.localeCompare(b.nombre, 'es'));
      for (const n of candidatos) grupo.append(opcion(n.id, n.nombre + ' · ' + n.id));
      if (candidatos.length) select.append(grupo);
    }
    const externo = nodo.conexiones[dir];
    if (externo && !permitidos.has(externo)) {
      const traslado = opcion(externo, 'Traslado fuera del continente · ' + datos.nodos[externo].nombre);
      traslado.disabled = true; select.append(traslado);
    }
    select.value = externo || ''; campos.append(label, select);
  }
}

function renderizar() {
  corregirSeleccion();
  const url = new URL(location.href); url.searchParams.set('mapa', mapaId); history.replaceState(null, '', url);
  const continente = continenteDeMapa(mapaPorId(historial.actual, mapaId));
  $('continente').replaceChildren(...CONTINENTES.filter(c => mapasDelContinente(historial.actual, c.id).length)
    .map(c => opcion(c.id, c.nombre)));
  $('continente').value = continente;
  $('region').replaceChildren(...mapasDelContinente(historial.actual, continente).map(m => opcion(m.id, m.nombre)));
  $('region').value = mapaId;
  $('cantidad').textContent = Object.keys(mapaPorId(historial.actual, mapaId).posiciones).length + ' nodos';
  $('deshacer').disabled = !historial.antes.length; $('rehacer').disabled = !historial.despues.length;
  renderizarMapa(); renderizarInspector();
  const avisos = comprobarMapa(historial.actual, mapaId);
  $('revision-titulo').textContent = avisos.length ? 'Revisar caminos (' + avisos.length + ')' : 'Caminos alineados';
  $('avisos').replaceChildren(...(avisos.length ? avisos : ['No hay nodos aislados ni accesos desalineados.']).map(texto => {
    const li = document.createElement('li'); li.textContent = texto; return li;
  }));
}

function centrar() {
  const nodo = Array.from($('mapa-canvas').querySelectorAll('.node')).find(n => n.dataset.node === seleccionado);
  if (!nodo) return;
  const scroll = $('mapa-scroll');
  scroll.scrollLeft = nodo.offsetLeft + nodo.offsetWidth / 2 - scroll.clientWidth / 2;
  scroll.scrollTop = nodo.offsetTop + nodo.offsetHeight / 2 - scroll.clientHeight / 2;
}

function cambiarHistorial(tipo) {
  if (!historial[tipo]()) return;
  origenConexion = null; renderizar(); centrar();
  const guardado = persistir();
  estado((tipo === 'deshacer' ? 'Cambio deshecho.' : 'Cambio recuperado.') +
    (guardado ? ' · Borrador guardado.' : ' · Exporta una copia para conservarlo.'), !guardado);
}

$('region').addEventListener('change', () => {
  mapaId = $('region').value; seleccionado = ''; origenConexion = null;
  const url = new URL(location.href); url.searchParams.set('mapa', mapaId); history.replaceState(null, '', url);
  renderizar(); centrar();
});
$('continente').addEventListener('change', () => {
  mapaId = mapasDelContinente(historial.actual, $('continente').value)[0].id;
  seleccionado = ''; origenConexion = null; renderizar(); centrar();
});
for (const m of ['mover', 'conectar', 'desconectar']) $('modo-' + m).addEventListener('click', () => {
  modo = m; origenConexion = null; instrucciones();
});
$('centrar').addEventListener('click', centrar);
$('luz').addEventListener('change', () => { renderizarMapa(); renderizarInspector(); });
$('zoom').addEventListener('input', () => { renderizarMapa(); centrar(); });
$('deshacer').addEventListener('click', () => cambiarHistorial('deshacer'));
$('rehacer').addEventListener('click', () => cambiarHistorial('rehacer'));
$('datos-nodo').addEventListener('submit', e => {
  e.preventDefault();
  const nombre = $('nombre-nodo').value.trim(), x = Number($('pos-x').value), y = Number($('pos-y').value);
  const fondo = fondoElegido($('fondo-nodo').value, historial.actual.nodos[seleccionado].fondo);
  const salvaje = $('salvaje').checked, nota = $('nota-nodo').value;
  cambiar(draft => {
    moverConVistas(draft, mapaId, seleccionado, x, y);
    Object.assign(draft.nodos[seleccionado], {nombre, fondo, salvaje, nota});
  }, 'Datos actualizados.');
});
$('accesos').addEventListener('submit', e => {
  e.preventDefault();
  const accesos = Object.fromEntries(DIRECCIONES.map(dir => [dir, $('acceso-' + dir).value]));
  cambiar(draft => aplicarAccesos(draft, seleccionado, accesos, $('ida-vuelta').checked), 'Conexiones actualizadas.');
});
$('eliminar').addEventListener('click', () => {
  cambiar(draft => eliminarNodo(draft, seleccionado), 'Nodo eliminado. Puedes recuperarlo con Deshacer.',
    () => { seleccionado = ''; origenConexion = null; });
});

function casillaLibre() {
  const posiciones = mapaPorId(historial.actual, mapaId).posiciones;
  const p = posiciones[seleccionado];
  const usadas = new Set(Object.values(posiciones).map(p => p.join(',')));
  for (let radio = 1; radio < 200; radio++) {
    for (const [dx, dy] of [[radio, 0], [0, radio], [-radio, 0], [0, -radio]]) {
      const q = [p[0] + dx, p[1] + dy];
      if (q.every(n => Math.abs(n) <= 100) && !usadas.has(q.join(','))) return q;
    }
  }
  throw new Error('No hay una casilla próxima libre.');
}
$('nuevo').addEventListener('click', () => {
  $('crear-nodo').reset(); $('crear-error').textContent = '';
  let n = 1, id;
  do { id = 'nuevo_' + mapaId.toLowerCase().replace(/[^a-z0-9_]/g, '_') + '_' + n++; } while (historial.actual.nodos[id]);
  $('crear-id').value = id;
  const p = casillaLibre(); $('crear-x').value = p[0]; $('crear-y').value = p[1];
  llenarFondos($('crear-fondo')); $('crear-dialogo').showModal(); $('crear-nombre').focus();
});
$('cancelar-crear').addEventListener('click', () => $('crear-dialogo').close());
$('crear-nodo').addEventListener('submit', e => {
  e.preventDefault();
  const id = $('crear-id').value, nodo = {id, nombre: $('crear-nombre').value,
    fondo: fondoElegido($('crear-fondo').value), salvaje: $('crear-salvaje').checked,
    nota: 'Lugar propuesto desde el editor local.', etapa: mapaPorId(historial.actual, mapaId).grupo || ''};
  const x = Number($('crear-x').value), y = Number($('crear-y').value);
  if (cambiar(draft => {
    crearNodo(draft, mapaId, nodo, x, y); incluirNuevoEnVistas(draft, mapaId, id);
  }, 'Nuevo nodo creado.', () => { seleccionado = id; })) {
    $('crear-dialogo').close(); centrar();
  } else $('crear-error').textContent = $('estado').textContent;
});

$('guardar').addEventListener('click', () => {
  const guardado = persistir();
  estado(guardado ? 'Borrador guardado a las ' + new Date().toLocaleTimeString('es', {hour: '2-digit', minute: '2-digit'}) + '.' :
    'No se pudo guardar en este navegador. Usa Exportar JSON.', !guardado);
});
$('exportar').addEventListener('click', () => {
  if (descargaUrl) URL.revokeObjectURL(descargaUrl);
  const texto = JSON.stringify(empaquetar(historial.actual), null, 2);
  descargaUrl = URL.createObjectURL(new Blob([texto], {type: 'application/json'}));
  $('descargar-json').href = descargaUrl;
  $('descargar-json').download = 'braviestale-nodos-' + new Date().toISOString().replace(/[:.]/g, '-') + '.json';
  $('exportar-contenido').value = texto;
  $('exportar-resumen').textContent = historial.actual.mapas.length + ' mapas · ' + Object.keys(historial.actual.nodos).length + ' nodos';
  $('exportar-estado').textContent = '';
  $('exportar-dialogo').showModal();
});
$('descargar-json').addEventListener('click', () => { $('exportar-estado').textContent = 'Descarga solicitada.'; });
$('cerrar-exportar').addEventListener('click', () => $('exportar-dialogo').close());
$('copiar-json').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText($('exportar-contenido').value);
    $('exportar-estado').textContent = 'JSON copiado.';
  } catch {
    $('exportar-dialogo').querySelector('details').open = true;
    $('exportar-contenido').focus(); $('exportar-contenido').select();
    $('exportar-estado').textContent = 'Seleccionado para copiar. Pulsa Ctrl+C.';
  }
});
function abrirDatos(datos) {
  const abierto = cambiar(draft => { draft.mapas = datos.mapas; draft.nodos = datos.nodos; }, 'Borrador importado.',
    () => { origenConexion = null; });
  if (abierto) { $('importar-dialogo').close(); centrar(); }
  return abierto;
}
$('importar').addEventListener('click', () => {
  $('importar-contenido').value = ''; $('importar-error').textContent = '';
  $('importar-dialogo').showModal();
});
$('elegir-archivo').addEventListener('click', () => $('archivo').click());
$('cancelar-importar').addEventListener('click', () => $('importar-dialogo').close());
$('pegar-borrador').addEventListener('submit', e => {
  e.preventDefault();
  try {
    const texto = $('importar-contenido').value;
    if (texto.length > 5 * 1024 * 1024) throw new Error('El borrador supera los 5 MB admitidos.');
    if (!abrirDatos(importar(JSON.parse(texto)))) $('importar-error').textContent = $('estado').textContent;
  } catch (error) { $('importar-error').textContent = error.message; }
});
$('archivo').addEventListener('change', async () => {
  const archivo = $('archivo').files[0]; if (!archivo) return;
  try {
    if (archivo.size > 5 * 1024 * 1024) throw new Error('El archivo es demasiado grande. Elige un borrador de menos de 5 MB.');
    const datos = importar(JSON.parse(await archivo.text()));
    abrirDatos(datos);
  } catch (error) { $('importar-error').textContent = error.message; }
  $('archivo').value = '';
});
$('restablecer').addEventListener('click', () => $('restablecer-dialogo').showModal());
$('cancelar-restablecer').addEventListener('click', () => $('restablecer-dialogo').close());
$('confirmar-restablecer').addEventListener('click', () => {
  cambiar(draft => { draft.mapas = copiar(base.mapas); draft.nodos = copiar(base.nodos); },
    'Mapas originales recuperados. Deshacer restaura tu borrador.', () => { origenConexion = null; }); centrar();
  $('restablecer-dialogo').close();
});
document.addEventListener('keydown', e => {
  if (!(e.ctrlKey || e.metaKey) || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || document.querySelector('dialog[open]')) return;
  if (e.key.toLowerCase() === 'z') { e.preventDefault(); cambiarHistorial(e.shiftKey ? 'rehacer' : 'deshacer'); }
  if (e.key.toLowerCase() === 'y') { e.preventDefault(); cambiarHistorial('rehacer'); }
});
let pan = null;
$('mapa-canvas').addEventListener('pointerdown', e => {
  if (e.button !== 0 || e.target.closest('.node') || e.target.closest('.hit-route')) return;
  const scroll = $('mapa-scroll');
  pan = {x: e.clientX, y: e.clientY, left: scroll.scrollLeft, top: scroll.scrollTop};
  $('mapa-canvas').setPointerCapture(e.pointerId);
});
$('mapa-canvas').addEventListener('pointermove', e => {
  if (!pan) return;
  $('mapa-scroll').scrollLeft = pan.left - (e.clientX - pan.x);
  $('mapa-scroll').scrollTop = pan.top - (e.clientY - pan.y);
});
$('mapa-canvas').addEventListener('pointerup', () => { pan = null; });
$('mapa-canvas').addEventListener('pointercancel', () => { pan = null; });
renderizar(); centrar(); estado(avisoInicial);
