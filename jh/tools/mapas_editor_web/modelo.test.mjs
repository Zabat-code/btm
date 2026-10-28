import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {copiar, crearBase, conectar, desconectar, aplicarAccesos, mover,
  crearNodo, eliminarNodo, direccionEntre, empaquetar, importar, Historial,
  guardarHistorial, abrirHistorial} from './modelo.mjs';

const fixture = () => ({mapas: [
  {id: 'uno', nombre: 'Pueblo', posiciones: {plaza: [0, 0], forja: [-1, 0], templo: [1, 0]}},
  {id: 'dos', nombre: 'Montaña', posiciones: {cumbre: [0, 0], mina: [0, 1]}}
], nodos: Object.fromEntries(['plaza', 'forja', 'templo', 'cumbre', 'mina'].map(id =>
  [id, {id, nombre: id, conexiones: {}, npcs: [], requiere: id === 'mina' ? 'mision_terminada' : null}]))});

test('conexiones de ida y vuelta y eliminación sin dejar caminos colgantes', () => {
  const datos = fixture(); conectar(datos, 'plaza', 'oeste', 'forja');
  assert.equal(datos.nodos.forja.conexiones.este, 'plaza');
  desconectar(datos, 'plaza', 'oeste');
  assert.deepEqual(datos.nodos.plaza.conexiones, {});
  assert.deepEqual(datos.nodos.forja.conexiones, {});
});

test('puede conectar mapas diferentes y conserva las condiciones de historia', () => {
  const datos = fixture(); conectar(datos, 'templo', 'norte', 'mina', false);
  assert.equal(datos.nodos.templo.conexiones.norte, 'mina');
  assert.equal(datos.nodos.mina.conexiones.sur, undefined);
  assert.equal(datos.nodos.mina.requiere, 'mision_terminada');
});

test('una casilla ocupada o una conexión incompatible no destruyen el borrador', () => {
  const datos = fixture(); conectar(datos, 'plaza', 'este', 'templo');
  const h = new Historial(datos), antes = copiar(h.actual);
  assert.throws(() => h.cambiar(d => mover(d, 'uno', 'forja', 0, 0)), /ocupa/);
  assert.deepEqual(h.actual, antes);
  assert.throws(() => h.cambiar(d => conectar(d, 'forja', 'este', 'templo')), /ya usa/);
  assert.deepEqual(h.actual, antes);
  assert.equal(h.antes.length, 0);
});

test('crear, mover y borrar es reversible y limpia accesos entre mapas', () => {
  const h = new Historial(fixture());
  h.cambiar(d => crearNodo(d, 'uno', {id: 'jardin', nombre: 'Jardín', fondo: null}, 0, 1));
  h.cambiar(d => conectar(d, 'plaza', 'sur', 'jardin'));
  h.cambiar(d => conectar(d, 'cumbre', 'este', 'jardin', false));
  h.cambiar(d => eliminarNodo(d, 'jardin'));
  assert.equal(h.actual.nodos.jardin, undefined);
  assert.deepEqual(h.actual.nodos.cumbre.conexiones, {});
  h.deshacer(); assert.equal(h.actual.nodos.cumbre.conexiones.este, 'jardin');
  h.rehacer(); assert.equal(h.actual.nodos.jardin, undefined);
});

test('el formulario conserva las conexiones originales que no se han modificado', () => {
  const datos = fixture(); conectar(datos, 'plaza', 'este', 'templo', false);
  const h = new Historial(datos);
  assert.equal(h.cambiar(d => aplicarAccesos(d, 'plaza', {este: 'templo'}, true)), false);
  assert.equal(h.actual.nodos.templo.conexiones.oeste, undefined);
});

test('un cambio fallido del formulario revierte también las desconexiones anteriores', () => {
  const datos = fixture(); conectar(datos, 'plaza', 'oeste', 'forja');
  conectar(datos, 'cumbre', 'este', 'templo');
  const h = new Historial(datos);
  assert.throws(() => h.cambiar(d => aplicarAccesos(d, 'plaza', {este: 'templo'})), /ya usa/);
  assert.equal(h.actual.nodos.plaza.conexiones.oeste, 'forja');
  assert.equal(h.actual.nodos.forja.conexiones.este, 'plaza');
});

test('exportar e importar conserva datos completos y rechaza archivos ajenos', () => {
  const datos = fixture(); datos.nodos.plaza.nota = 'Revisar luego';
  assert.deepEqual(importar(JSON.parse(JSON.stringify(empaquetar(datos)))), datos);
  assert.throws(() => importar({datos}), /exportado/);
  const archivo = empaquetar(datos); archivo.datos.nodos.plaza.conexiones.sur = 'inexistente';
  assert.throws(() => importar(archivo), /inválido/);
  const otro = empaquetar(datos); otro.datos.nodos.plaza.fondo = {dia: {original: 'https://externo/', miniatura: 'https://externo/'}};
  assert.throws(() => importar(otro), /visor local/);
});

test('las direcciones automáticas corresponden a la cruceta', () => {
  assert.equal(direccionEntre([0, 0], [-1, 0]), 'oeste');
  assert.equal(direccionEntre([0, 0], [0, -1]), 'norte');
  assert.equal(direccionEntre([0, 0], [0, 1]), 'sur');
  assert.equal(direccionEntre([0, 0], [1, 0]), 'este');
  assert.throws(() => direccionEntre([0, 0], [1, 1]), /misma fila/);
});

test('deshacer conserva el borrador anterior incluso después de restablecer y recargar', () => {
  const original = fixture(), h = new Historial(original);
  h.cambiar(d => crearNodo(d, 'uno', {id: 'jardin', nombre: 'Jardín'}, 0, 1));
  h.cambiar(d => conectar(d, 'plaza', 'sur', 'jardin'));
  const editado = copiar(h.actual);
  h.cambiar(d => { d.mapas = copiar(original.mapas); d.nodos = copiar(original.nodos); });
  const recargado = abrirHistorial(JSON.parse(JSON.stringify(guardarHistorial(h))));
  assert.deepEqual(recargado.actual, original);
  assert.equal(recargado.deshacer(), true);
  assert.deepEqual(recargado.actual, editado);
  const otraRecarga = abrirHistorial(JSON.parse(JSON.stringify(guardarHistorial(recargado))));
  assert.equal(otraRecarga.rehacer(), true);
  assert.deepEqual(otraRecarga.actual, original);
});

test('un historial defectuoso no pierde el borrador actual', () => {
  const h = new Historial(fixture()), archivo = guardarHistorial(h);
  archivo.recuperacion.antes.push({mapas: [], nodos: {}});
  const abierto = abrirHistorial(archivo);
  assert.deepEqual(abierto.actual, h.actual);
  assert.equal(abierto.antes.length, 0);
});

test('los 18 mapas reales pueden exportarse, modificarse y restaurarse sin perder habitantes o requisitos', () => {
  const raw = readFileSync('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/revision-datos.js', 'utf8');
  const revision = JSON.parse(raw.slice(raw.indexOf('=') + 1).trim().replace(/;$/, ''));
  const base = crearBase(revision), h = new Historial(base);
  assert.equal(base.mapas.length, 18); assert.equal(Object.keys(base.nodos).length, 194);
  h.cambiar(d => crearNodo(d, 'ciudad', {id: 'nuevo_qa', nombre: 'Lugar de prueba', fondo: null}, 90, 90));
  const original = base.nodos.ciudadela_plaza;
  h.cambiar(d => conectar(d, 'nuevo_qa', 'sur', 'ciudadela_plaza', false));
  const guardado = importar(empaquetar(h.actual));
  assert.deepEqual(guardado.nodos.ciudadela_plaza, original);
  h.deshacer(); h.deshacer(); assert.deepEqual(h.actual, base);
});
