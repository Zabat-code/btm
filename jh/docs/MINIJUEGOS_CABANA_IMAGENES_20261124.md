# Minijuegos de la cabaña — imágenes y mecanicas (2026-11-24)

Estado: **jugable**. Codigo en `game/94_cabana_minijuegos_20261124.rpy`.
Actividades en `game/92_cabana_base_20261119.rpy`. Sin errores detectados en las pruebas de lint.

## 1. Límite de estudio en la escuela de Aldric

- `estudios_aldric` cuenta las sesiones por partida. Tope: **5**.
- La opcion desaparece al llegar a 5 y se sustituye por «Hablar de las runas con Aldric».
- Si se estudia por la **tarde** y aun no ha ocurrido, viene a buscarte **Mira o Miranda**
  (segun disponibilidad) y te saca de la escuela. La tanda se consume en el camino.
- Solo ocurre una vez por partida (`flags["estudio_tarde_interrumpido"]`).

## 2. Profundidad del granjero

Nuevas opciones en `label dialogo_granjero`:

- Hablar del rio y la pesca (explica las tres clases de sombra).
- Aprender a pescar con lanza (abre el minijuego).
- Como era el huerto antes (historia personal, unica vez).
- Probar el escudo en la senda.
- Echar un pulso.

Cada novedad escribe una entrada al diario la primera vez.

## 3. Los cuatro minijuegos

### 3.1 Pescar con lanza (`pescar`)

- Fondo: `images/bg/bg_costa_claro-v1.webp` (existente).
- 18 segundos. Objetivos efimeros que aparecen en posiciones aleatorias.
- Tres clases de pez:
  - **Sombra**: se queda 2,3 s. Vale 1.
  - **Pez rapido**: cruza de derecha a izquierda y se va. Vale 2.
  - **Pez pequeno**: mas dificil de clicar, zoom 0,62. Vale 3.
- Clic fuera del pez = salpicadura, sin puntos.
- Compiten **Milo (4-7)**, **Nera (5-8)** y **Tobin (3-6)**: rangos fijos por defecto,
  se tiran al terminar el tiempo y se muestran los resultados.
- Ganas: +1 afinidad con el companero, +8 exp. Pierdes: +4 exp.

### 3.2 Bajada en escudo (`escudo`)

- Fondo: `images/bg/bg_montana_sendero-v1.webp` (existente).
- Tres senderos con recorridos distintos: 9, 13 y 17 arboles; velocidad creciente.
- Tres carriles. Se cambia de carril con `◀`/`▶` o con las flechas del teclado.
- Tres golpes de arbol y te detienes. Meta: 100 de recorrido en 18 segundos.
- Ganas: +1 afinidad, +8 exp. Si no: +3 exp.

### 3.3 Echar un pulso (`pulso`)

- Fondo: `images/bg/bg_costa_cabana-v1.webp` (existente).
- 15 segundos. Cada clic suma 4-7 puntos; a partir de 25 y 40 clics el brazo cansa
  y la ganancia baja (minimo 2).
- El rival suma puntos automaticamente segun su rango: Mira/Wren 5-9, Dorian/Bram 6-10,
  Elyra 7-11, Sable 7-11, Theron 8-12.
- Primero en llegar a 100 gana. Ganas: +1 afinidad, +7 exp. Si no: +3 exp.

### 3.4 Tiro al blanco (`tiro`)

- Fondo: `images/bg/bg_claro_entrenamiento.webp` (existente).
- Companeros posibles: **Sable, Elyra y Wren**; cada uno da una pista distinta antes de empezar.
- Mirilla en primera persona (`mira.webp`) fija en el centro; los cartones cruzan
  la pantalla de derecha a izquierda en 15 rondas de 0,9-1,6 s cada una.
- El rival dispara desde fuera de pantalla (detras de la empalizada) y se apunta
  algunos cartones segun probabilidad: Sable 62 %, Elyra 55 %, Wren 48 %.
- Clic en el carton = acierto; clic fuera = disparo al aire; si cae sin disparo,
  se anota el mensaje correspondiente. Al terminar se comparan los 15 cartones.
- Ganas: +1 afinidad, +8 exp. Empate: +5 exp. Pierdes: +3 exp.
- Es una galeria de tiro 2D con estetica de primera persona, **no un FPS real**.

## 4. Imagenes

### 4.1 Ya existentes (no hay que generarlas)

| Uso | Archivo |
| --- | --- |
| Pescar | `game/images/bg/bg_costa_claro-v1.webp` |
| Escudo | `game/images/bg/bg_montana_sendero-v1.webp` |
| Pulso | `game/images/bg/bg_costa_cabana-v1.webp` |
| Tiro | `game/images/bg/bg_claro_entrenamiento.webp` |
| Escuela | `game/images/bg/bg_escuela_interior.webp` |

### 4.2 Placeholders generados (WebP, listos para usar)

Estan en `game/images/minijuegos/`. Son dibujos vectoriales simples para que el
minijuego sea jugable ya; **no son arte final**.

| Archivo | Tamano | Uso |
| --- | --- | --- |
| `pez_sombra.webp` | 300x150 | Sombra que se queda |
| `pez_rapido.webp` | 300x150 | Pez que cruza pantalla |
| `pez_pequeno.webp` | 220x120 | Pez pequeno |
| `salpicadura.webp` | 220x160 | Fallo al clicar el agua |
| `lanza.webp` | 340x90 | Lanza decorativa |
| `escudo.webp` | 220x340 | Escudo del carril |
| `arbol.webp` | 200x300 | Obstaculo |
| `mesa_pulso.webp` | 480x240 | Mesa del pulso |
| `objetivo.webp` | 260x320 | Carton de tiro al blanco |
| `mira.webp` | 180x180 | Mirilla en primera persona |

### 4.3 Sprites «home» (ropa comoda para la cabaña)

Los 17 PNG originales estaban en
`/media/gerardo/1C02208A02206ACA2/Braviestale/03-recursos/PNG-originales-JH/game/images/sprites/SPRITE Main home/`
y **nunca estuvieron trackeados en el repo JH**. Se han convertido a WebP **sin recortar
ni redimensionar** en `game/images/sprites/atuendo/home/` (17 archivos, quality 88).

Alias jugables definidos en `94_cabana_minijuegos_20261124.rpy` (asignacion **provisional**,
revisable por el autor):

| Imagen | Archivo WebP |
| --- | --- |
| `mira_home` | `home_herbolario_cobrizo.webp` |
| `dorian_home` | `home_dorian_noche.webp` |
| `wren_home` | `home_erudito_capucha.webp` |
| `elyra_home` | `home_elfa_tunica.webp` |
| `sable_home` | `home_guerrera_pelo_cobrizo.webp` |
| `theron_home` | `home_guerrero_pelo_rojo.webp` |
| `bram_home` | `home_trabajador_brazos_cruzados.webp` |
| `miranda_home` | `home_mujer_serena_variantes.webp` |

El resto se conserva con nombre descriptivo (`home_ropa_casa`, `home_variantes_casuales`,
`home_variantes_elegantes`, `home_heroe_variantes`, `home_dorian_vestuario`,
`home_dorian_variantes`, `home_viajero_manto`, `home_ref_outfit_sheet_3`, `home_ref_estilos`).

### 4.4 Arte final pendiente (recomendado)

1. Tres peces con sombras realistas y animacion de aleta (RGBA, 512x256).
2. Lanza en primera persona con punto de mira (RGBA, 1024x256).
3. Escudo largo visto desde arriba con tres variantes de madera (RGBA, 512x768).
4. Arbol de copa alta que no tape los otros carriles (RGBA, 384x576).
5. Mesa de pulso con los antebrazos de cada personaje (RGBA, 960x480, una variante por rival).
6. Revision de la asignacion provisional de los sprites `*_home` a cada personaje.
7. Cartel de galeria con cartones apilados y mirilla de metal para el tiro (RGBA, 1024x720).

## 5. Integracion y traduccion

- Nombres de actividad traducidos en runtime con `ayuda_idioma` + `CABANA_ACTIVIDADES_EN`.
- Dialogos nuevos con `ayuda_idioma` y entradas anadidas a `game/localization_en.json`.
- `call screen` + `Return("fin")`; sin `.rpyc` copiados de otros proyectos.
