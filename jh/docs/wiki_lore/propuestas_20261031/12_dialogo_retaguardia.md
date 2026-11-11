# 12 · Diálogo de retaguardia (explicación de "solo 2 hablan, el resto vigila")

[Índice](../00_indice.md) · Revisión: 31 octubre 2026

**Estado:** PROPUESTA / BORRADOR. No es canon. Formato Ren'Py, listo para copiar y pegar.

**Decisión del autor:** solo los dos compañeros activos conversan y pelean junto a Kael. Los demás van más atrás, vigilando la retaguardia y listos para relevar. Cuando el equipo supera 3 integrantes, **un diálogo** explica este detalle una sola vez, y punto.

**Matiz importante:** el reparto de "vanguardia + retaguardia" aplica **solo al juego** (exploración, misiones, combate). En las **escenas de historia** (guion/cutscenes), el grupo completo está presente: al final de cuentas, son un grupo y ahí aparecen todos juntos.

---

## Disparador

- Se llama **la primera vez que el grupo supera 3 personas**: Kael + 2 activos + al menos 1 en reserva (es decir, cuando la reserva deja de estar vacía).
- Usa el flag `retaguardia_explicada` para no repetirse.
- Si el grupo baja de 4 y vuelve a subir, **no** se vuelve a explicar.

## Guion (copiar y pegar)

```renpy
# ════════════════════════════════════════════════════════════════
# Diálogo de retaguardia — se dispara cuando el equipo supera 3.
# ════════════════════════════════════════════════════════════════

label explicar_retaguardia:
    if flags.get("retaguardia_explicada"):
        return
    $ flags["retaguardia_explicada"] = True

    nar "Con el nuevo integrante, el grupo es demasiado grande para moverse y pelear todos en una sola línea."

    # Quien esté en vanguardia lo dice con su propia voz.
    if "dorian" in party_activa:
        dorian "Si nos apretamos todos, nos estorbamos las espadas. Tres adelante y el resto atrás."
    elif "sable" in party_activa:
        sable "Pelear todos juntos es pedir que nos rodeen. Tres en vanguardia; los demás, retaguardia."
    elif "theron" in party_activa:
        theron "En formación cerrada solo nos estorbamos. Tres delante, el resto vigilando la espalda."
    elif "mira" in party_activa:
        mira "Mejor repartirnos. Unos delante, otros detrás cuidando que nadie se quede atrás."
    elif "wren" in party_activa:
        wren "No pienso curar a alguien si me apretan contra una pared. Tres delante, los demás atrás."
    elif "elyra" in party_activa:
        elyra "Hacer bulto no sirve. Vamos los de siempre delante y el resto cubre la espalda."

    p "Solo dos pueden acompañarme de cerca. El resto va un poco más atrás, cubriendo la retaguardia."

    nar "Desde ahora, solo quienes caminan junto a [player_name!q] conversan y pelean a su lado. Los demás se mantienen cerca, vigilando la retaguardia y listos para relevar."

    return
```

## Dónde llamarlo

En `game/10_party.rpy`, dentro de `agregar_companero(pid)`, cuando alguien pasa a reserva por primera vez (la reserva deja de estar vacía):

```python
def agregar_companero(pid):
    # ... lógica existente ...
    if pid not in party_reserva:
        party_reserva.append(pid)
    # Nueva llamada: explica el reparto cuando el grupo pasa de 3.
    if len(party_activa) + len(party_reserva) > 2 and not store.flags.get("retaguardia_explicada"):
        renpy.run(call_retaguardia)  # o renpy.jump / renpy.call según el flujo
```

> Nota: ajustar la forma de invocar `label explicar_retaguardia` al flujo del juego (puede ser `call explicar_retaguardia` en un contexto de label, o `renpy.call`/`renpy.run` según convenga). La condición `len(party_activa) + len(party_reserva) > 2` equivale a "Kael + 2 activos + al menos 1 en reserva = más de 3".

## Decisiones de Gerardo pendientes

1. Aprobar el texto y la voz de cada variante.
2. Confirmar que el flag sea global (una sola vez por partida).
3. Confirmar el punto de llamada (`agregar_companero`) o preferir otro (p. ej., al entrar a un nodo salvaje con reserva no vacía).
4. Traducción ES/EN.


## Actualización A27 · explicación integrada y alcance pendiente ·1-11-2026

Autoridad: autorización posterior de propuestas01–12 en `AMPLIACION-FORJAS-PROPUESTAS-GALGAMES.md`, adaptada al canon vigente. Implementación revisable, no ratificación automática de cada frase del borrador. NO copiar el ejemplo `renpy.run(call_retaguardia)`: no es una API ejecutable demostrada.

Se integran `retaguardia_plan.py`, `99_retaguardia_20261101.rpy` y una llamada segura antes de la pantalla del mundo en los controladores de aldea, Ciudadela y campaña. El reclutamiento queda intacto: el tutorial espera a que termine la escena en curso. Requiere los dos activos elegibles y al menos otro compañero disponible en reserva. La reserva del motor también contiene activos, por lo que se deduplica y se excluyen éstos antes del umbral; no cuenta aliases, muertos, cautivos, dispersos o KO como relevo. No obliga a activar un segundo acompañante para forzar el evento.

Flag global por partida `retaguardia_explicada`: una vez mostrada la explicación, bajar/subir de integrantes, reentrar o cargar no la vuelve a disparar. Se respetan combate, asalto y escena obligatoria pendiente. Tres líneas en español de narrador/Kael explican la marcha futura; no trasladan a una persona que está en una rutina urbana ni cambian activos, reserva, reloj, recursos, afinidad, oro o inventario. No se añadió una recompensa.

Verificación:8 pruebas puras, lint0, seis entradas en tres controladores reales con estados preparados, tres líneas vistas por ruta y segunda visita sin repetición, guardar/cargar1 durante la explicación, flag portable; revisión técnica de tres capturas y regresión española de guardias. La salida de cada bucle fue inyectada por un label sólo QA: NO son seis clics, seis misiones ni tres campañas jugadas. Evidencia `.hermes/work/braviestale-cierre-20261031/A27-retaguardia/APLICACION.json`.

PENDIENTE: auditar el reparto de TODAS las cutscenes para comprobar la regla del grupo completo disponible; las variantes vocales de los seis compañeros del borrador no se implementaron aquí. Inglés de las tres líneas se traduce/reconcilia y prueba antes de beta. La propuesta12 NO se marca globalmente completa y esto no cambia el gate artístico ni modifica sprites.
