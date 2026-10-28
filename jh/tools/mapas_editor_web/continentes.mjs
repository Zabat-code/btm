import {copiar, mapaPorId, mover, moverOIntercambiar, desvincularNodo} from './modelo.mjs';

export const CONTINENTES = [
  {id: 'principal', nombre: 'Aldenbrock · Ciudadela · Extenia', mapas: ['ALD_INICIO', 'ciudad', 'CID_TODO', 'norte', 'sur', 'subsuelo', 'EXT', 'PALACIO', 'ALD_REGRESO']},
  {id: 'islas', nombre: 'Islas costeras · Ballenar · Rovena · Wyndmere', mapas: ['BAL', 'ROV', 'WYN', 'BASE']},
  {id: 'lumensia', nombre: 'Lumensia y reino élfico · Slevferia', mapas: ['LUM', 'SLV']},
  {id: 'quazelia', nombre: 'Quazelia', mapas: ['QAZ']},
  {id: 'perdido', nombre: 'Continente Perdido', mapas: ['FINAL']},
  {id: 'viajes', nombre: 'Barco · viajes', mapas: ['BARCO']},
  {id: 'otros', nombre: 'Otros mapas', mapas: []}
];

const VISTAS = [
  {id: 'CONT_PRINCIPAL', continente: 'principal', nombre: 'Todo el continente · aldea al inicio',
    bloques: [['CID_TODO', 0, 0], ['ALD_INICIO', -6, 7], ['EXT', 0, -12], ['PALACIO', 0, -17]]},
  {id: 'CONT_PRINCIPAL_REGRESO', continente: 'principal', nombre: 'Todo el continente · aldea en ruinas',
    bloques: [['CID_TODO', 0, 0], ['ALD_REGRESO', -6, 7], ['EXT', 0, -12], ['PALACIO', 0, -17]]},
  {id: 'CONT_ISLAS', continente: 'islas', nombre: 'Todas las islas y sus rutas',
    bloques: [['BAL', 0, 0], ['ROV', 9, 0], ['WYN', 18, 0], ['BASE', 20, -3]]},
  {id: 'CONT_LUMENSIA', continente: 'lumensia', nombre: 'Lumensia y Slevferia · portal oculto',
    bloques: [['LUM', 0, 0], ['SLV', 9, 0]]},
  {id: 'CONT_QUAZELIA', continente: 'quazelia', nombre: 'Quazelia · todas las rutas', bloques: [['QAZ', 0, 0]]},
  {id: 'CONT_PERDIDO', continente: 'perdido', nombre: 'Continente Perdido · todas las rutas', bloques: [['FINAL', 0, 0]]}
];

export function continenteDeMapa(mapa) {
  return mapa.continente || CONTINENTES.find(c => c.mapas.includes(mapa.id))?.id || 'otros';
}

// Añade vistas a una copia del borrador, nunca reemplaza posiciones guardadas.
export function asegurarContinentes(datos, originales) {
  for (const mapa of datos.mapas) mapa.continente = continenteDeMapa(mapa);
  const ciudadela = datos.mapas.find(m => m.id === 'CID_TODO');
  if (ciudadela) { ciudadela.general = true; ciudadela.fuentes = ['ciudad', 'norte', 'sur', 'subsuelo']; }
  for (const spec of VISTAS) {
    if (datos.mapas.some(m => m.id === spec.id)) continue;
    const disponibles = spec.bloques.filter(([id]) => datos.mapas.some(m => m.id === id));
    if (!disponibles.length) continue;
    const vista = {id: spec.id, nombre: spec.nombre, grupo: 'Continentes', continente: spec.continente,
      compuesta: true, fuentes: CONTINENTES.find(c => c.id === spec.continente).mapas,
      posiciones: {}, bloques: [], enlaces: []};
    for (const [id, dx, dy] of disponibles) {
      const mapa = mapaPorId(datos, id), grid = copiar(mapa.posiciones);
      // Los borradores antiguos solo movían la vista pequeña. Incorporar sus
      // cambios a la vista de Ciudadela completa sin borrar el trabajo previo.
      if (id === 'CID_TODO' && originales) {
        const originalCompleto = originales.mapas.find(m => m.id === id);
        for (const zona of ['ciudad', 'norte', 'sur', 'subsuelo']) {
          const local = datos.mapas.find(m => m.id === zona), anterior = originales.mapas.find(m => m.id === zona);
          if (!local || !anterior) continue;
          for (const [nid, p] of Object.entries(local.posiciones)) {
            const antes = anterior.posiciones[nid], inicial = originalCompleto?.posiciones[nid];
            if (antes && inicial && JSON.stringify(p) !== JSON.stringify(antes) &&
                JSON.stringify(grid[nid]) === JSON.stringify(inicial))
              grid[nid] = [inicial[0] + p[0] - antes[0], inicial[1] + p[1] - antes[1]];
            else if (!grid[nid]) {
              const anchor = Object.keys(local.posiciones).find(n => grid[n] && anterior.posiciones[n]);
              const offset = anchor ? [grid[anchor][0] - local.posiciones[anchor][0], grid[anchor][1] - local.posiciones[anchor][1]] : [0, 0];
              grid[nid] = [p[0] + offset[0], p[1] + offset[1]];
            }
          }
        }
      }
      for (const [nid, p] of Object.entries(grid))
        if (!vista.posiciones[nid]) vista.posiciones[nid] = [p[0] + dx, p[1] + dy];
      vista.bloques.push({mapa: id, nombre: mapa.nombre, nodos: Object.keys(grid)});
    }
    if (spec.id === 'CONT_LUMENSIA' && vista.posiciones.lum_exterior && vista.posiciones.slv_exterior)
      vista.enlaces.push({id: 'portal_elfico', tipo: 'portal', origen: 'lum_exterior', destino: 'slv_exterior',
        oculto: true, provisional: true, nota: 'Portal oculto hacia Slevferia. Ubicación exacta pendiente; solo propuesta del editor.'});
    datos.mapas.push(vista);
  }
  return datos;
}

export function mapasDelContinente(datos, continente) {
  return datos.mapas.filter(m => continenteDeMapa(m) === continente)
    .sort((a, b) => Number(!!b.compuesta) - Number(!!a.compuesta));
}

export function nodosDelContinente(datos, mapaId) {
  const continente = continenteDeMapa(mapaPorId(datos, mapaId));
  return new Set(mapasDelContinente(datos, continente).flatMap(m => Object.keys(m.posiciones)));
}

// Mantener el desplazamiento en las vistas generales y sus detalles.
// Un conflicto se revierte completo mediante Historial.cambiar.
export function moverConVistas(datos, mapaId, id, x, y) {
  const mapa = mapaPorId(datos, mapaId), anterior = mapa.posiciones[id];
  const dx = x - anterior[0], dy = y - anterior[1];
  mover(datos, mapaId, id, x, y);
  if (!dx && !dy) return;
  for (const otra of datos.mapas) {
    if (otra.id === mapaId || !otra.posiciones[id]) continue;
    const relacionada = mapa.compuesta || mapa.general ? mapa.fuentes.includes(otra.id) ||
      otra.compuesta && otra.continente === mapa.continente : (otra.compuesta || otra.general) && otra.fuentes.includes(mapaId);
    if (relacionada) mover(datos, otra.id, id, otra.posiciones[id][0] + dx, otra.posiciones[id][1] + dy);
  }
}

// Regla de la edición directa: cambiar la posición corta las rutas actuales.
// Un intercambio desplaza ambos nodos; ninguno hereda los caminos del otro.
export function reubicarNodo(datos, mapaId, id, x, y) {
  const mapa = mapaPorId(datos, mapaId), p = mapa.posiciones[id];
  if (p[0] === x && p[1] === y) return null;
  const ocupado = Object.entries(mapa.posiciones).find(([otro, q]) => otro !== id && q[0] === x && q[1] === y);
  if (ocupado) moverOIntercambiar(datos, mapaId, id, x, y);
  else moverConVistas(datos, mapaId, id, x, y);
  desvincularNodo(datos, id);
  if (ocupado) desvincularNodo(datos, ocupado[0]);
  return ocupado?.[0] || null;
}

export function incluirNuevoEnVistas(datos, mapaId, id) {
  const mapa = mapaPorId(datos, mapaId), p = mapa.posiciones[id];
  for (const otra of datos.mapas) {
    if (otra.id === mapaId || otra.posiciones[id]) continue;
    const relacionada = mapa.compuesta ? otra.compuesta && otra.continente === mapa.continente :
      (otra.compuesta || otra.general) && otra.fuentes.includes(mapaId);
    if (!relacionada) continue;
    const anchor = Object.keys(mapa.posiciones).find(n => n !== id && otra.posiciones[n]);
    if (!anchor) continue;
    let q = [otra.posiciones[anchor][0] + p[0] - mapa.posiciones[anchor][0],
      otra.posiciones[anchor][1] + p[1] - mapa.posiciones[anchor][1]];
    const ocupadas = new Set(Object.values(otra.posiciones).map(p => p.join(',')));
    const inicial = [...q]; let radio = 1;
    while (ocupadas.has(q.join(',')) && radio <= 100) q = [inicial[0] + radio++, inicial[1]];
    if (q.some(n => Math.abs(n) > 100)) throw new Error('El nodo queda fuera de la vista general. Elige una posición más cercana.');
    otra.posiciones[id] = q;
    datos.nodos[id].lugares.push(otra.id);
    const bloque = otra.bloques?.find(b => b.mapa === mapaId ||
      datos.mapas.find(m => m.id === b.mapa)?.fuentes?.includes(mapaId));
    if (bloque) bloque.nodos.push(id);
  }
}
