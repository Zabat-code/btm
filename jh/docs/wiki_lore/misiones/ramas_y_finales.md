# Ramas y finales: estructura del desenlace

> **Actualización autoral del 31-10-2026:** la distribución vigente es humano → Lucyfer aéreo en segunda → nueva inmersión/derrumbe y forma colosal en tercera. Ver [canon, pendientes y propuestas actualizados](../analisis/registro_autoral_20261031.md). Se conservan aquí las rutas de Ysolda, quince días y puerta de arcos del 29; las referencias históricas de código a Lucyfer tercero no prueban que la nueva secuencia esté migrada. La aclaración posterior concreta el cumpleaños de **19 años**, tras **365 días transcurridos desde el inicio**, y el cierre visual epílogos individuales → recogidas por Theron en avión → fiesta en cabaña. Ver [decisiones y casos temporales abiertos](cumpleanos_19_y_reunion.md). El encaje de Holy/derrumbe y los parámetros de ataques siguen separados como pendientes/propuestas.
>
> **Correcciones de lectura del legado:** Bram no muere; la frase histórica de «si murió, su martillo» más abajo no autoriza una rama nueva. La descripción antigua de `72_reunion_final.rpy` debe comprobarse contra el archivo actual: no usar el índice viejo como prueba de una puerta Ysolda-viva o de reunión en Aldenbrock. El flujo activo se verifica por sus llamadas reales.

[Índice de la wiki](../README.md) · Revisión: 29 octubre 2026

**Estado:** mixto; cada sección declara su autoridad.

**Alcance:** define cómo se compone el final de JH según las decisiones del autor del 29 de octubre de 2026. No reescribe los epílogos del código: los mapea, registra lo aplicado y señala lo que falta.

---

## 1. Estructura confirmada (CONFIRMADO)

### 1.1 Ruta principal

- Destigio es derrotado.
- Ysolda muere, salvo en la ruta directa descrita en la sección 2.
- El grupo actual —solo quienes estén en la party, activa o en reserva— recibe su desenlace según cómo se desarrolló su arco.
- No hay un cierre idéntico para todos: cada personaje tiene su propia variante.

### 1.2 Tres desenlaces por personaje

Cada personaje tiene alrededor de tres desenlaces posibles. El nivel depende de su desarrollo, no de una decisión única al final.

### 1.3 La extensión: la cabaña del sur

- Solo si **todos los arcos de los personajes jugables** están completos se abre una escena adicional.
- Es la reunión de todo el grupo.
- Ocurre en **la cabaña del sur**, la casa al sur de Ciudadela, que funciona como base y lugar compartido del grupo.
- Se suma después de los epílogos individuales; no los sustituye.

### 1.4 Variantes por pareja

- La historia del epílogo cambia según a quién elija el protagonista como pareja.
- Esas variantes afectan al final: cambian el lugar, la compañía y el tono del cierre.
- La pareja no anula el desenlace de los demás; se combina con él.

### 1.5 Muertes y reclutamiento

- Ysolda solo puede morir en el final. No muere antes.
- Mira, Dorian, Theron, Sable, Elyra, Wren y Marek pueden morir o no ser reclutados.
- Sus desenlaces distinguen estado final: presente, muerto o ausente.
- Bram no muere en el canon actual.

---

## 2. La ruta directa de Ysolda (CONFIRMADO)

### 2.1 Condición de supervivencia

La única forma de que Ysolda sobreviva es esta:

1. Obtener el avión.
2. Volar de inmediato al Continente Olvidado.
3. No pasar por ninguna otra ciudad.
4. No salir del continente después de llegar.

Si se cumplen las cuatro, la fusión no ha avanzado lo suficiente y Ysolda resiste. Destigio es destruido y ella sobrevive.

### 2.2 Si el grupo se desvía

- Si el grupo se monta en el avión y vuela a otra ciudad, la ruta directa se pierde para siempre.
- Si llega al continente y después sale, también se pierde.
- Una vez perdida, no se recupera: Ysolda muere al matar a Destigio.
- Elegir «Resolver otros asuntos primero» sin volar no rompe la ruta; volar a otro destino sí.

### 2.3 Implementación

- `avion_estado` guarda `dia_obtencion`, `ruta_directa_ysolda` y `salio_del_continente`.
- `campana_registrar_vuelo(destino)` anula la ruta en cuanto el destino no es `FINAL` o en cuanto el grupo sale del continente.
- `campana_despedida` comprueba la bandera y la cantidad de días: solo deja viva a Ysolda si la ruta sigue activa y no han pasado quince días.

---

## 3. La variante de los quince días (CONFIRMADO)

Si el grupo va a pelear con Destigio y han pasado **quince días o más** desde que obtuvo el avión:

- La fusión ya se completó.
- Destigio está en su fase 3 y ataca directamente, sin pasar por las fases 1 y 2.
- Tiene **el doble de vida**.
- Tiene **un 20% más de agilidad**.
- Tiene **un 15% más de defensa física y mágica**.

En esta variante Ysolda muere: la fusión avanzó demasiado y la ruta directa queda anulada.

La comprobación se hace al entrar al combate final: `dia - avion_estado["dia_obtencion"] >= 15`. Si se cumple, se salta a la fase 3 y se aplican los modificadores al enemigo de esa fase.

---

## 4. El epílogo bueno (CONFIRMADO)

El epílogo bueno —la reunión de la cabaña del sur— se abre al completar **todos los arcos de los personajes jugables**:

- Dorian
- Mira
- Theron
- Wren
- Elyra
- Sable

No exige que Ysolda esté viva. Tampoco exige que Bram esté vivo ni que no haya compañeros caídos: la condición es el arco, no la supervivencia. Bram no muere en el canon actual.

La escena se adapta a lo que haya ocurrido:

- Si Ysolda vive, llega a la reunión; si murió, su bastón queda junto a la puerta.
- Si Bram vive, llega con las manos manchadas de hollín; si murió, su martillo queda en la repisa.
- Si algún personaje jugable murió, su silla queda vacía; la escena se adapta a quién puede llegar.
- El cierre cambia según la pareja del protagonista.
- El grupo se hace una foto.

---

## 5. Lo que ya hace el código (DOCUMENTADO)

### 5.1 Campaña activa

El desenlace activo es `campana_despedida` → `campana_creditos`, en `game/69_campana_final.rpy`. `campana_creditos` resume lo ocurrido a cada compañero y, si se cumple la puerta de los arcos, llama a `campana_reunion_final`.

### 5.2 Epílogos por personaje

`game/71_epilogos.rpy` contiene variantes por personaje según `arc_stage`, flags y `romance_state`. Es código legado: no se llama desde la campaña activa. La campaña usa las líneas condicionales de `campana_creditos`.

### 5.3 Código legado

`game/72_reunion_final.rpy` y `game/73_cierre.rpy` tampoco se llaman desde la campaña. Conservan la puerta antigua —`not ysolda_muerta`— y la reunión en Aldenbrock. No son la implementación vigente.

---

## 6. Implementación aplicada (DOCUMENTADO)

| Archivo | Cambio |
|---|---|
| `game/64_campana_estado.rpy` | Nueva función `campana_registrar_vuelo(destino)`. |
| `game/67_campana_viajes.rpy` | Al obtener el avión se guardan `dia_obtencion`, `ruta_directa_ysolda` y `salio_del_continente`. Cada vuelo llama a `campana_registrar_vuelo`. |
| `game/69_campana_final.rpy` | Comprobación de los quince días, salto a la fase 3, modificadores de Lucifer, rama de supervivencia de Ysolda, `campana_reunion_final` y llamada desde `campana_creditos`; estados finales presentes/muertos/ausentes para los epílogos. |

El lint de Ren'Py no marca errores nuevos. Solo aparecen los avisos que ya existían en el proyecto.

---

## 7. Pendientes (PENDIENTE)

1. Ratificar el contenido completo del epílogo bueno: emparejamientos, oficios y ciudades. Sigue como propuesta en [la sesión del 29 de octubre](../analisis/sesion_20261029_final_destigio_y_epilogo.md).
2. Crear un fondo propio para la cabaña del sur. Ahora se usa `bg_costa_cabana` como provisional.
3. Decidir si los tres niveles por personaje se formalizan con `arc_stage < 4`, `arc_stage >= 4` y `arc_stage >= 4` + flag.
4. Decidir si el código legado `71_epilogos.rpy`, `72_reunion_final.rpy` y `73_cierre.rpy` se elimina o se conecta.
5. Probar en partida la ruta directa, la variante de los quince días y la puerta de la reunión.
