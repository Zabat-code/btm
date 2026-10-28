import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {crearBase, copiar, validar, moverOIntercambiar, Historial, guardarHistorial,
  abrirHistorial, crearNodo, eliminarNodo} from './modelo.mjs';
import {asegurarContinentes, continenteDeMapa, nodosDelContinente, moverConVistas, incluirNuevoEnVistas} from './continentes.mjs';

const raw = readFileSync('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/revision-datos.js', 'utf8');
const revision = JSON.parse(raw.slice(raw.indexOf('=') + 1).trim().replace(/;$/, ''));
const base = crearBase(revision);
const datos = () => asegurarContinentes(copiar(base), base);

test('agrupar continentes conserva las posiciones, habitantes y conexiones del borrador', () => {
  const d = datos(); validar(d);
  assert.equal(d.mapas.length, 24);
  assert.deepEqual(d.nodos, base.nodos);
  for (const m of base.mapas) assert.deepEqual(d.mapas.find(x => x.id === m.id).posiciones, m.posiciones);
  const principal = d.mapas.find(m => m.id === 'CONT_PRINCIPAL');
  for (const id of ['plaza', 'ciudadela_plaza', 'extenia', 'cresta_norte', 'cueva_dorian_ciudadela', 'subsuelo_tramo_7', 'ext_salon_rey'])
    assert.ok(principal.posiciones[id], id);
  assert.equal(principal.posiciones.plaza_aldenbrock, undefined);
  assert.ok(d.mapas.find(m => m.id === 'CONT_PRINCIPAL_REGRESO').posiciones.plaza_aldenbrock);
});

test('las conexiones ofrecidas permanecen dentro del continente correcto', () => {
  const d = datos();
  const main = nodosDelContinente(d, 'ciudad');
  assert.ok(main.has('extenia') && main.has('bosque_gris') && main.has('sotano_bram'));
  assert.equal(main.has('puerto_ballenar'), false);
  const islas = nodosDelContinente(d, 'BAL');
  for (const id of ['puerto_ballenar', 'caleta_rovena', 'bahia_wyndmere', 'wyn_base_entrada']) assert.ok(islas.has(id));
  assert.equal(islas.has('extenia'), false);
  assert.equal(continenteDeMapa(d.mapas.find(m => m.id === 'QAZ')), 'quazelia');
  assert.ok(nodosDelContinente(d, 'LUM').has('slevferia'));
  assert.equal(nodosDelContinente(d, 'FINAL').has('qaz_plaza'), false);
});

test('Orfanato y Gremio intercambian posiciones y vecinos conservando recursos y condiciones', () => {
  const d = datos(), original = copiar(d), h = new Historial(d);
  const ciudad = original.mapas.find(m => m.id === 'ciudad');
  const destino = ciudad.posiciones.gremio;
  h.cambiar(d => moverOIntercambiar(d, 'ciudad', 'orfanato_ciudadela', ...destino));
  const nuevo = h.actual.mapas.find(m => m.id === 'ciudad');
  assert.deepEqual(nuevo.posiciones.orfanato_ciudadela, ciudad.posiciones.gremio);
  assert.deepEqual(nuevo.posiciones.gremio, ciudad.posiciones.orfanato_ciudadela);
  assert.equal(h.actual.nodos.ciudadela_plaza.conexiones.oeste, 'orfanato_ciudadela');
  assert.equal(h.actual.nodos.templo_refugio.conexiones.sur, 'gremio');
  for (const id of ['gremio', 'orfanato_ciudadela'])
    for (const campo of ['nombre', 'fondo', 'npcs', 'requiere']) assert.deepEqual(h.actual.nodos[id][campo], original.nodos[id][campo]);
  validar(h.actual);
  h.deshacer(); assert.deepEqual(h.actual, original);
  h.rehacer(); const recargado = abrirHistorial(guardarHistorial(h));
  recargado.deshacer(); assert.deepEqual(recargado.actual, original);
});

test('intercambiar nodos adyacentes no crea enlaces a ellos mismos', () => {
  const d = datos();
  moverOIntercambiar(d, 'ciudad', 'gremio', ...d.mapas.find(m => m.id === 'ciudad').posiciones.ciudadela_plaza);
  assert.equal(d.nodos.gremio.conexiones.oeste, 'ciudadela_plaza');
  assert.equal(d.nodos.ciudadela_plaza.conexiones.este, 'gremio');
  validar(d);
});

test('las vistas parciales cambian de miembro cuando solo contienen uno de los nodos intercambiados', () => {
  const d = datos(); const map = d.mapas.find(m => m.id === 'ciudad');
  moverOIntercambiar(d, 'CONT_PRINCIPAL', 'gremio', ...d.mapas.find(m => m.id === 'CONT_PRINCIPAL').posiciones.ext_taberna);
  assert.equal(map.posiciones.gremio, undefined);
  assert.ok(map.posiciones.ext_taberna);
  assert.ok(d.mapas.find(m => m.id === 'EXT').posiciones.gremio);
  validar(d);
});

test('mover un lugar mantiene su posición relativa en las vistas generales', () => {
  const d = datos(), h = new Historial(d);
  h.cambiar(d => moverConVistas(d, 'ciudad', 'orfanato_ciudadela', 0, 3));
  for (const id of ['ciudad', 'CID_TODO', 'CONT_PRINCIPAL', 'CONT_PRINCIPAL_REGRESO'])
    assert.deepEqual(h.actual.mapas.find(m => m.id === id).posiciones.orfanato_ciudadela, [0, 3]);
});

test('incorporar un borrador antiguo respeta las posiciones editadas por Gerardo', () => {
  const viejo = copiar(base); viejo.mapas.find(m => m.id === 'ciudad').posiciones.orfanato_ciudadela = [0, 3];
  const anterior = copiar(viejo); asegurarContinentes(viejo, base);
  assert.deepEqual(viejo.mapas.find(m => m.id === 'ciudad').posiciones, anterior.mapas.find(m => m.id === 'ciudad').posiciones);
  assert.deepEqual(viejo.mapas.find(m => m.id === 'CONT_PRINCIPAL').posiciones.orfanato_ciudadela, [0, 3]);
  const copia = copiar(viejo); asegurarContinentes(viejo, base); assert.deepEqual(viejo, copia);
});

test('el portal élfico es un enlace oculto del boceto, sin crear caminos ni condiciones en el juego', () => {
  const d = datos(), vista = d.mapas.find(m => m.id === 'CONT_LUMENSIA');
  assert.equal(vista.enlaces.length, 1); assert.equal(vista.enlaces[0].oculto, true);
  assert.equal(vista.enlaces[0].provisional, true);
  assert.deepEqual(d.nodos.lum_exterior.conexiones, base.nodos.lum_exterior.conexiones);
  eliminarNodo(d, 'lum_exterior'); assert.equal(vista.enlaces.length, 0); validar(d);
});

test('los nodos creados en una zona aparecen también en las vistas del continente', () => {
  const d = datos(); crearNodo(d, 'ciudad', {id: 'qa_jardin', nombre: 'Jardín'}, 0, 3);
  incluirNuevoEnVistas(d, 'ciudad', 'qa_jardin');
  for (const id of ['CID_TODO', 'CONT_PRINCIPAL', 'CONT_PRINCIPAL_REGRESO']) assert.ok(d.mapas.find(m => m.id === id).posiciones.qa_jardin);
  validar(d);
});
