# Braviestale · Audio Implementation P0 v1

## Build
Integración sobre `Braviestale_PLAYTEST_GAMESHARK_2026-09-23`.

## Sistema
`00_audio.rpy` centraliza música, ambientes y SFX.

### Canales
- `music`: BGM.
- `ambience`: canal propio ligado al mixer `music`.
- `sound`: SFX.

## Reglas
- Exploración: música baja + ambiente.
- Conversación cotidiana: música reducida, ambiente predominante.
- Combate: música al frente + SFX.
- Menú principal: `main_theme.ogg`.
- Aldenbrock: tema día/noche según `bloque`.
- Bosque Gris: `gray_forest.ogg`.
- Interiores P0: ambiente específico para forja, botica y templo.
- Batalla normal: `battle_early.ogg`.
- Batalla de líder/jefe: `battle_hunt.ogg`.
- Victoria/derrota/descanso: stingers.

## Puntos integrados
- Main Menu.
- `nodo_loop`: sincronización del paisaje sonoro.
- Conversaciones Aldenbrock: ducking de BGM.
- Bram etapa 1: cue de memoria.
- Combate: start/end, armas, defensa, poción y magia.
- Botica Miranda: compra/venta.
- Descanso: SFX + sting.

## QA estático
- rutas de audio verificadas;
- `.rpyc` eliminados;
- `cache` eliminado;
- no se detectaron labels duplicados en la revisión estática.

## Pendiente
La prueba definitiva debe hacerse dentro de Ren'Py 8.5.x:
- balance de volúmenes;
- loops;
- transiciones;
- slider Music/Sound;
- carga/guardado;
- retorno de combate.
