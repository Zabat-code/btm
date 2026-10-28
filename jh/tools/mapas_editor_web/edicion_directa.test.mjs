import {test} from 'node:test';
import assert from 'node:assert/strict';
import {copiar, validar, conectar, crearNodo, copiarNodo, vecinosDeMapa, alternarCamino,
  Historial, guardarHistorial, abrirHistorial, empaquetar, importar} from './modelo.mjs';
import {asegurarContinentes, reubicarNodo, incluirNuevoEnVistas} from './continentes.mjs';

function fixture() {
  const posiciones = {plaza: [0, 0], gremio: [-1, 0], orfa: [0, 1], templo: [-1, 1], biblioteca: [-1, -1]};
  const base = {mapas: [
    {id: 'ciudad', nombre: 'Ciudad', posiciones},
    {id: 'CID_TODO', nombre: 'Ciudad y bosque', posiciones: {...copiar(posiciones), bosque: [0, 2]}},
    {id: 'EXT', nombre: 'Extenia', posiciones: {extenia: [0, 0], ext_taberna: [1, 0]}}
  ], nodos: Object.fromEntries([...Object.keys(posiciones), 'bosque', 'extenia', 'ext_taberna'].map(id => [id,
    {id, nombre: id, conexiones: {}, npcs: ['npc_' + id], nota: 'Nota de ' + id,
      salvaje: id === 'bosque', requiere: {mision: 'permiso_' + id},
      fondo: {dia: {original: '/mapa-borrador/revision-assets/' + id + '.png', miniatura: '/mapa-borrador/revision-miniaturas/' + id + '.jpg'}}}]))};
  for (const [a, dir, b] of [['plaza', 'oeste', 'gremio'], ['plaza', 'sur', 'orfa'],
    ['gremio', 'norte', 'biblioteca'], ['gremio', 'sur', 'templo'], ['templo', 'este', 'orfa'], ['extenia', 'este', 'ext_taberna']])
    conectar(base, a, dir, b);
  return asegurarContinentes(copiar(validar(base)), base);
}

test('mover desconecta todas las salidas, entradas de una vía y portales, y deshacer las recupera', () => {
  const d = fixture(); d.nodos.ext_taberna.conexiones.norte = 'orfa';
  d.mapas.find(m => m.compuesta).enlaces.push({id: 'secreto', tipo: 'portal', origen: 'orfa', destino: 'plaza'});
  const original = copiar(d), h = new Historial(d);
  h.cambiar(d => reubicarNodo(d, 'ciudad', 'orfa', 1, 1));
  assert.deepEqual(h.actual.nodos.orfa.conexiones, {});
  for (const n of Object.values(h.actual.nodos)) assert.equal(Object.values(n.conexiones).includes('orfa'), false);
  assert.equal(h.actual.mapas.some(m => m.enlaces?.some(e => e.id === 'secreto')), false);
  for (const campo of ['nombre', 'fondo', 'npcs', 'requiere', 'nota']) assert.deepEqual(h.actual.nodos.orfa[campo], original.nodos.orfa[campo]);
  for (const id of ['ciudad', 'CID_TODO']) assert.deepEqual(h.actual.mapas.find(m => m.id === id).posiciones.orfa, [1, 1]);
  const abierto = abrirHistorial(guardarHistorial(h)); abierto.deshacer(); assert.deepEqual(abierto.actual, original);
});

test('intercambiar posiciones desconecta ambos lugares sin alterar otras rutas ni sus datos', () => {
  const d = fixture(), original = copiar(d);
  reubicarNodo(d, 'ciudad', 'orfa', -1, 0);
  const ciudad = d.mapas.find(m => m.id === 'ciudad');
  assert.deepEqual(ciudad.posiciones.orfa, [-1, 0]); assert.deepEqual(ciudad.posiciones.gremio, [0, 1]);
  for (const id of ['orfa', 'gremio']) {
    assert.deepEqual(d.nodos[id].conexiones, {});
    for (const n of Object.values(d.nodos)) assert.equal(Object.values(n.conexiones).includes(id), false);
    assert.deepEqual(d.nodos[id].fondo, original.nodos[id].fondo);
  }
  assert.deepEqual(d.nodos.extenia.conexiones, original.nodos.extenia.conexiones);
  assert.deepEqual(d.nodos.ext_taberna.conexiones, original.nodos.ext_taberna.conexiones);
  validar(d);
});

test('mantener la casilla o fallar el movimiento no corta conexiones ni añade historial', () => {
  const d = fixture(), h = new Historial(d);
  assert.equal(h.cambiar(d => reubicarNodo(d, 'ciudad', 'orfa', 0, 1)), false);
  assert.throws(() => h.cambiar(d => reubicarNodo(d, 'ciudad', 'orfa', 101, 1)), /coordenadas/);
  assert.deepEqual(h.actual, d); assert.equal(h.antes.length, 0);
});

test('copiar conserva datos independientes y crea un lugar nuevo sin caminos en todas sus vistas', () => {
  const d = fixture(), original = copiar(d), h = new Historial(d);
  h.cambiar(d => { copiarNodo(d, 'ciudad', 'gremio', 'gremio_copia_1', 0, -1); incluirNuevoEnVistas(d, 'ciudad', 'gremio_copia_1'); });
  const copia = h.actual.nodos.gremio_copia_1;
  assert.equal(copia.nombre, 'gremio (copia)'); assert.equal(copia.copiaDe, 'gremio');
  assert.deepEqual(copia.conexiones, {}); assert.deepEqual(copia.npcs, original.nodos.gremio.npcs);
  assert.deepEqual(copia.requiere, original.nodos.gremio.requiere);
  for (const id of ['ciudad', 'CID_TODO', 'CONT_PRINCIPAL']) assert.ok(h.actual.mapas.find(m => m.id === id).posiciones.gremio_copia_1);
  assert.deepEqual(importar(empaquetar(h.actual)), h.actual);
  copia.fondo.dia.original = '/mapa-borrador/revision-assets/otro.png'; copia.npcs.push('nuevo'); copia.requiere.mision = 'otra';
  assert.deepEqual(h.actual.nodos.gremio, original.nodos.gremio);
  h.deshacer(); assert.deepEqual(h.actual, original);
});

test('los espacios conectan solo el vecino siguiente en la misma fila o columna de la vista', () => {
  const d = fixture(); crearNodo(d, 'ciudad', {id: 'mirador', nombre: 'Mirador'}, 3, 0);
  const vecinos = vecinosDeMapa(d, 'ciudad');
  assert.ok(vecinos.some(v => v.origen === 'plaza' && v.destino === 'mirador' && v.direccion === 'este'));
  assert.equal(vecinos.some(v => v.origen === 'gremio' && v.destino === 'mirador'), false);
  assert.equal(vecinos.some(v => [v.origen, v.destino].includes('extenia')), false);
  assert.equal(vecinos.some(v => v.origen === 'gremio' && v.destino === 'orfa'), false);
  assert.throws(() => alternarCamino(d, 'ciudad', 'gremio', 'mirador'), /siguiente/);
  assert.throws(() => alternarCamino(d, 'ciudad', 'plaza', 'extenia'), /esta vista/);
});

test('un clic quita el camino en ambas direcciones y otro clic lo restituye con cruceta coherente', () => {
  const d = fixture();
  assert.equal(alternarCamino(d, 'ciudad', 'plaza', 'orfa'), false);
  assert.equal(d.nodos.plaza.conexiones.sur, undefined); assert.equal(d.nodos.orfa.conexiones.norte, undefined);
  assert.equal(alternarCamino(d, 'ciudad', 'orfa', 'plaza'), true);
  assert.equal(d.nodos.plaza.conexiones.sur, 'orfa'); assert.equal(d.nodos.orfa.conexiones.norte, 'plaza');
});

test('conectar de nuevo limpia los accesos anteriores de ambos extremos y sus retornos', () => {
  const d = fixture();
  d.nodos.plaza.conexiones.sur = 'extenia'; d.nodos.extenia.conexiones.norte = 'plaza';
  d.nodos.orfa.conexiones.norte = 'ext_taberna'; d.nodos.ext_taberna.conexiones.sur = 'orfa';
  assert.equal(alternarCamino(d, 'ciudad', 'plaza', 'orfa'), true);
  assert.equal(d.nodos.extenia.conexiones.norte, undefined); assert.equal(d.nodos.ext_taberna.conexiones.sur, undefined);
  assert.equal(d.nodos.plaza.conexiones.sur, 'orfa'); assert.equal(d.nodos.orfa.conexiones.norte, 'plaza');
  assert.equal(d.nodos.extenia.conexiones.este, 'ext_taberna'); validar(d);
});

test('el clic también elimina enlaces antiguos de una vía o con dirección mal anotada', () => {
  const d = fixture(); delete d.nodos.plaza.conexiones.sur; delete d.nodos.orfa.conexiones.norte;
  d.nodos.orfa.conexiones.este = 'plaza';
  assert.equal(alternarCamino(d, 'ciudad', 'plaza', 'orfa'), false);
  assert.equal(d.nodos.orfa.conexiones.este, undefined);
  assert.equal(alternarCamino(d, 'ciudad', 'plaza', 'orfa'), true);
  assert.equal(d.nodos.orfa.conexiones.norte, 'plaza');
});
