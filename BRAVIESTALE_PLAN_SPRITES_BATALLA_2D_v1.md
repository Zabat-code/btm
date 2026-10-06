# BRAVIESTALE · PLAN DE IMPLEMENTACIÓN · SPRITES DE BATALLA 2D
## Estado: APROBADO / LISTO PARA EJECUCIÓN
**Fecha:** 2026-09-28

---

## 1. Decisión aprobada

Braviestale **no** se moverá a un sistema de combate tipo Fire Emblem completo con pixel art integral, animación compleja por frames, enemigos pixelados, magia pixelada y técnicas pixeladas.

Esa dirección aumentaría demasiado la escala del proyecto y lo acercaría a un juego distinto, menos adecuado para la producción actual en Ren’Py.

### Dirección aprobada en su lugar
Se implementará un sistema de combate con:

- **sprites de batalla 2D dedicados**;
- **misma línea artística general del juego**;
- **poses de combate** en vez de animación compleja frame a frame;
- **aliados mirando a la izquierda**;
- **enemigos mirando a la derecha**;
- **efectos visuales simples** para vender impacto y dinamismo.

---

## 2. Objetivo

Mejorar visualmente las batallas sin convertir Braviestale en un proyecto de combate complejo.

La meta es conseguir:

- combate más vistoso;
- identidad de combate por personaje;
- mejor lectura visual;
- producción realista para Ren’Py;
- reutilización de recursos.

---

## 3. Qué sí se hará

### 3.1 Sprites de batalla 2D
Cada personaje importante tendrá sprites nuevos de batalla en arte 2D, separados de:

- sprites de exploración;
- retratos o secuencias habladas;
- cualquier propuesta de pixel art general.

### 3.2 Orientación fija
- **Aliados:** siempre mirando hacia la **izquierda**.
- **Enemigos:** siempre mirando hacia la **derecha**.

### 3.3 Poses en vez de animación compleja
La ilusión de combate se construirá con:

- pose base / idle;
- pose de anticipación;
- pose de ataque;
- pose de impacto o follow-through;
- pose de daño;
- pose de defensa;
- pose de skill o magia cuando aplique;
- pose de KO opcional si se considera necesaria.

### 3.4 Efectos visuales simples
En vez de animación pesada, se usarán overlays y efectos como:

- flash blanco;
- slash overlay;
- chispas;
- humo / polvo;
- blur o sensación de movimiento;
- screen shake;
- destellos de magia;
- oscurecimiento del fondo para críticos o habilidades especiales;
- tintes de color.

---

## 4. Qué no se hará

No se hará por ahora:

- sistema de combate full pixel art;
- sprites frame a frame tipo Fire Emblem para todos;
- pixel art para todas las charlas;
- rediseño completo del juego alrededor del combate;
- biblioteca extensa de magias animadas por frames;
- enemigos hechos bajo una lógica de pixel art integral;
- cambiar de motor por esta razón en esta etapa.

---

## 5. Producción por fases

## FASE 1 · Prototipo del sistema
Primero se validará el sistema con un prototipo mínimo.

### Assets del prototipo
#### Kael
- sprite base de batalla;
- pose de ataque;
- pose de daño;
- pose de defensa.

#### Enemigo dummy
- sprite base;
- pose de ataque;
- pose de daño.

#### Efectos base
- slash físico;
- impacto;
- flash.

### Objetivo de la fase
Confirmar que el sistema funciona visualmente dentro del combate sin disparar la carga de producción.

---

## FASE 2 · Biblioteca base reutilizable
Una vez aprobado el prototipo:

### Efectos físicos base
- corte;
- impacto;
- guard / bloqueo;
- polvo / humo;
- golpe crítico.

### Efectos mágicos base
- cast flash;
- proyectil mágico;
- impacto mágico;
- aura;
- curación.

### Objetivo de la fase
Construir una base reusable para evitar producir todo desde cero por personaje.

---

## FASE 3 · Expansión al elenco principal
Después del prototipo y la biblioteca base:

- Sable
- Dorian
- Theron
- Wren
- Mira
- Elyra

Cada uno respetando su identidad de combate ya aprobada.

---

## 6. Orden de ejecución aprobado

### Paso 1
Definir y producir el **sprite base de batalla de Kael**.

### Paso 2
Producir para Kael:
- ataque;
- daño;
- defensa.

### Paso 3
Crear un enemigo dummy básico para prueba.

### Paso 4
Crear efectos base mínimos:
- slash;
- impacto;
- flash.

### Paso 5
Montar prueba visual del sistema de combate.

### Paso 6
Evaluar si la sensación visual alcanza el nivel deseado.

### Paso 7
Si se aprueba, expandir a biblioteca reusable y resto del elenco.

---

## 7. Criterios visuales

Los sprites de batalla deben:

- respetar la línea artística general de Braviestale;
- comunicar función y personalidad;
- leerse bien sobre el BG de batalla;
- tener silueta clara;
- evitar complejidad innecesaria;
- transmitir acción mediante pose + VFX, no por exceso de frames.

---

## 8. Criterios técnicos

El sistema debe ser viable en Ren’Py y mantenerse simple de implementar.

Por eso:

- se prioriza pose swapping;
- se priorizan overlays reutilizables;
- se evita construir sistemas demasiado complejos;
- se trabaja con assets por capas lógicas cuando convenga;
- se debe buscar compatibilidad con UI y layout de combate existente o planificado.

---

## 9. Siguiente acción inmediata

### Acción aprobada para ejecutar ahora
**Empezar por Kael.**

Orden inmediato:
1. sprite base de batalla;
2. pose de ataque;
3. pose de daño;
4. pose de defensa.

Kael será el **personaje prototipo** del sistema.

---

## 10. Estado canónico

Queda establecido como plan vigente:

- Braviestale usará **sprites de batalla 2D**, no sistema full pixel-art.
- Las charlas **no** pasan a pixel art por esta decisión.
- Aliados miran a la izquierda.
- Enemigos miran a la derecha.
- El dinamismo vendrá de **poses + efectos simples**.
- Kael es el primer personaje a producir.

---

## 11. Checklist de ejecución

- [ ] Validar visualmente el concepto final del sistema.
- [ ] Diseñar sprite base de Kael.
- [ ] Diseñar pose de ataque de Kael.
- [ ] Diseñar pose de daño de Kael.
- [ ] Diseñar pose de defensa de Kael.
- [ ] Diseñar enemigo dummy.
- [ ] Diseñar slash base.
- [ ] Diseñar impacto base.
- [ ] Diseñar flash base.
- [ ] Montar prueba de combate.
- [ ] Revisar si el sistema convence.
- [ ] Expandir al resto del elenco si se aprueba.

