export const DIRECCIONES = ['norte', 'sur', 'este', 'oeste'];
export const OPUESTA = {norte: 'sur', sur: 'norte', este: 'oeste', oeste: 'este'};
export const copiar = value => JSON.parse(JSON.stringify(value));

export function validar(datos) {
  if (!datos || !Array.isArray(datos.mapas) || !datos.mapas.length ||
      !datos.nodos || typeof datos.nodos !== 'object' || Array.isArray(datos.nodos))
    throw new Error('Este archivo no contiene un borrador de mapas válido.');
  if (datos.mapas.length > 100 || Object.keys(datos.nodos).length > 3000)
    throw new Error('El borrador supera el tamaño admitido.');
  const ids = new Set();
  for (const mapa of datos.mapas) {
    if (typeof mapa.id !== 'string' || ids.has(mapa.id) || !mapa.posiciones ||
        typeof mapa.posiciones !== 'object' || Array.isArray(mapa.posiciones) ||
        !Object.keys(mapa.posiciones).length || typeof mapa.nombre !== 'string')
      throw new Error('Hay un mapa repetido, vacío o sin nombre.');
    ids.add(mapa.id);
    for (const [id, p] of Object.entries(mapa.posiciones)) {
      if (!Object.hasOwn(datos.nodos, id) || !Array.isArray(p) || p.length !== 2 ||
          !p.every(n => Number.isInteger(n) && Math.abs(n) <= 100))
        throw new Error('Hay una posición inválida en «' + mapa.nombre + '».');
    }
  }
  for (const [id, nodo] of Object.entries(datos.nodos)) {
    if (!/^[a-zA-Z][a-zA-Z0-9_]*$/.test(id) || nodo.id !== id ||
        typeof nodo.nombre !== 'string' || !nodo.nombre.trim() || nodo.nombre.length > 100 ||
        !nodo.conexiones || typeof nodo.conexiones !== 'object' || Array.isArray(nodo.conexiones))
      throw new Error('Hay un nodo sin identificador o nombre válido.');
    for (const [direccion, destino] of Object.entries(nodo.conexiones)) {
      if (!DIRECCIONES.includes(direccion) || typeof destino !== 'string' ||
          !Object.hasOwn(datos.nodos, destino) || destino === id)
        throw new Error('Acceso inválido en «' + nodo.nombre + '».');
    }
    for (const recurso of [nodo.fondo?.dia, nodo.fondo?.noche]) {
      if (recurso && ![recurso.original, recurso.miniatura].every(url =>
          typeof url === 'string' && url.startsWith('/mapa-borrador/') &&
          !url.includes('..') && !url.includes('\\')))
        throw new Error('El fondo debe proceder de los recursos del visor local.');
    }
  }
  return datos;
}

export function crearBase(revision) {
  return validar(copiar({mapas: revision.mapas, nodos: revision.nodos}));
}

export function mapaPorId(datos, id) {
  const mapa = datos.mapas.find(m => m.id === id);
  if (!mapa) throw new Error('El mapa ya no existe.');
  return mapa;
}

export function mover(datos, mapaId, id, x, y) {
  const mapa = mapaPorId(datos, mapaId);
  if (!mapa.posiciones[id]) throw new Error('Este nodo no pertenece al mapa.');
  if (![x, y].every(n => Number.isInteger(n) && Math.abs(n) <= 100))
    throw new Error('Usa coordenadas enteras entre −100 y 100.');
  const ocupado = Object.entries(mapa.posiciones).find(([otro, p]) =>
    otro !== id && p[0] === x && p[1] === y);
  if (ocupado) throw new Error('Esa casilla la ocupa «' + datos.nodos[ocupado[0]].nombre + '».');
  mapa.posiciones[id] = [x, y];
}

export function direccionEntre(origen, destino) {
  const dx = destino[0] - origen[0], dy = destino[1] - origen[1];
  if (dx && !dy) return dx > 0 ? 'este' : 'oeste';
  if (dy && !dx) return dy > 0 ? 'sur' : 'norte';
  throw new Error('Para una dirección automática, sitúa los nodos en la misma fila o columna. También puedes elegir una dirección.');
}

export function desconectar(datos, origen, direccion, vuelta = true) {
  const nodo = datos.nodos[origen], destino = nodo.conexiones[direccion];
  if (!destino) return;
  delete nodo.conexiones[direccion];
  if (vuelta && datos.nodos[destino]?.conexiones[OPUESTA[direccion]] === origen)
    delete datos.nodos[destino].conexiones[OPUESTA[direccion]];
}

export function conectar(datos, origen, direccion, destino, vuelta = true) {
  if (!DIRECCIONES.includes(direccion) || !datos.nodos[origen] || !datos.nodos[destino] || origen === destino)
    throw new Error('Elige dos nodos distintos y una dirección.');
  const inversa = OPUESTA[direccion], anterior = datos.nodos[origen].conexiones[direccion];
  const regreso = datos.nodos[destino].conexiones[inversa];
  if (vuelta && regreso && regreso !== origen)
    throw new Error('«' + datos.nodos[destino].nombre + '» ya usa su acceso ' + inversa +
      ' hacia «' + datos.nodos[regreso].nombre + '». Desconecta ese camino primero.');
  if (anterior !== destino) desconectar(datos, origen, direccion, vuelta);
  datos.nodos[origen].conexiones[direccion] = destino;
  if (vuelta) datos.nodos[destino].conexiones[inversa] = origen;
}

export function aplicarAccesos(datos, origen, accesos, vuelta = true) {
  const cambiados = DIRECCIONES.filter(dir =>
    (datos.nodos[origen].conexiones[dir] || '') !== (accesos[dir] || ''));
  for (const dir of cambiados) desconectar(datos, origen, dir, vuelta);
  for (const dir of cambiados)
    if (accesos[dir]) conectar(datos, origen, dir, accesos[dir], vuelta);
}

export function crearNodo(datos, mapaId, nodo, x, y) {
  if (!/^[a-zA-Z][a-zA-Z0-9_]*$/.test(nodo.id) || datos.nodos[nodo.id])
    throw new Error('El identificador debe ser único: letras, números y guiones bajos.');
  if (!nodo.nombre.trim()) throw new Error('Escribe el nombre del lugar.');
  datos.nodos[nodo.id] = copiar({...nodo, nombre: nodo.nombre.trim(), conexiones: {},
    npcs: [], lugares: [mapaId], propuesto: true});
  mapaPorId(datos, mapaId).posiciones[nodo.id] = [x, y];
  mover(datos, mapaId, nodo.id, x, y);
}

export function eliminarNodo(datos, id) {
  for (const mapa of datos.mapas)
    if (mapa.posiciones[id] && Object.keys(mapa.posiciones).length === 1)
      throw new Error('Conserva al menos un nodo en cada mapa.');
  for (const nodo of Object.values(datos.nodos))
    for (const [dir, destino] of Object.entries(nodo.conexiones))
      if (destino === id) delete nodo.conexiones[dir];
  for (const mapa of datos.mapas) delete mapa.posiciones[id];
  delete datos.nodos[id];
}

export function comprobarMapa(datos, mapaId) {
  const mapa = mapaPorId(datos, mapaId), mensajes = [], ocupadas = new Map();
  for (const [id, p] of Object.entries(mapa.posiciones)) {
    const nodo = datos.nodos[id], clave = p.join(',');
    if (ocupadas.has(clave)) mensajes.push('«' + nodo.nombre + '» comparte casilla con «' + datos.nodos[ocupadas.get(clave)].nombre + '».');
    ocupadas.set(clave, id);
    if (!Object.keys(nodo.conexiones).length) mensajes.push('«' + nodo.nombre + '» está aislado.');
    for (const [dir, destino] of Object.entries(nodo.conexiones)) {
      const q = mapa.posiciones[destino];
      if (!q) continue;
      const alineado = dir === 'norte' ? q[0] === p[0] && q[1] < p[1] :
        dir === 'sur' ? q[0] === p[0] && q[1] > p[1] :
        dir === 'este' ? q[1] === p[1] && q[0] > p[0] : q[1] === p[1] && q[0] < p[0];
      if (!alineado) mensajes.push('El acceso ' + dir + ' de «' + nodo.nombre + '» hacia «' + datos.nodos[destino].nombre + '» no coincide con su posición.');
    }
  }
  return mensajes;
}

export function empaquetar(datos) {
  return {formato: 'braviestale-borrador-nodos', version: 1,
    guardado: new Date().toISOString(), datos: copiar(datos)};
}

export function importar(archivo) {
  if (archivo?.formato !== 'braviestale-borrador-nodos' || archivo.version !== 1)
    throw new Error('Elige un JSON exportado desde este editor.');
  return validar(copiar(archivo.datos));
}

export class Historial {
  constructor(datos) { this.actual = copiar(datos); this.antes = []; this.despues = []; }
  cambiar(operacion) {
    const siguiente = copiar(this.actual);
    operacion(siguiente);
    validar(siguiente);
    if (JSON.stringify(siguiente) === JSON.stringify(this.actual)) return false;
    this.antes.push(this.actual);
    if (this.antes.length > 40) this.antes.shift();
    this.actual = siguiente; this.despues = [];
    return true;
  }
  deshacer() {
    if (!this.antes.length) return false;
    this.despues.push(this.actual); this.actual = this.antes.pop(); return true;
  }
  rehacer() {
    if (!this.despues.length) return false;
    this.antes.push(this.actual); this.actual = this.despues.pop(); return true;
  }
}

export function guardarHistorial(historial, maximo = 1500000) {
  const archivo = empaquetar(historial.actual);
  archivo.recuperacion = {antes: copiar(historial.antes.slice(-8)), despues: copiar(historial.despues.slice(-8))};
  const r = archivo.recuperacion;
  while (JSON.stringify(archivo).length > maximo && (r.antes.length || r.despues.length)) {
    (r.antes.length >= r.despues.length ? r.antes : r.despues).shift();
  }
  return archivo;
}

export function abrirHistorial(archivo) {
  const historial = new Historial(importar(archivo));
  try {
    const r = archivo.recuperacion;
    if (r && Array.isArray(r.antes) && Array.isArray(r.despues)) {
      const antes = r.antes.slice(-8).map(d => copiar(validar(d)));
      const despues = r.despues.slice(-8).map(d => copiar(validar(d)));
      historial.antes = antes; historial.despues = despues;
    }
  } catch { /* Un respaldo inválido no invalida el borrador principal. */ }
  return historial;
}
