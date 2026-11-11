# 07 · Gorrak (muerte) y el marine de Quazelia — guion listo para pegar

[Índice](../00_indice.md) · Revisión: 31 octubre 2026

**Estado:** PROPUESTA / BORRADOR. No es canon. Formato Ren'Py, listo para copiar y pegar.

**Contenido:**
1. **Escena 1** — La muerte de Gorrak en la tormenta del Pacífico (tono: showman que mantiene la moral y suelta la máscara una sola vez, con Sable).
2. **Escena 2** — *Stinger*: el marine de Quazelia que deserta de la nave de Destigio tras verlo "comerse" a un compañero, saltando con paracaídas y lancha inflable.

---

## Notas de adaptación (leer antes de pegar)

1. **Reemplaza los tags de escena** (`bg_*`) por los fondos reales de tu proyecto.
2. **Reemplaza los prefijos de hablante** por tus objetos `Character`:
   - `g` → Gorrak
   - `s` → Sable
   - `k` → Kael (protagonista)
   - `nar` → narrador (o usa cadenas sueltas)
   - `mar` → marine de Quazelia (nuevo, define uno)
3. **Condición de presencia:** la escena 1 asume que **Sable está en el grupo**. Si no está, sustituye sus líneas por la reacción de otro compañero cercano (o por Kael), y cambia la línea de Gorrak ("Cuida al grupo, niña") según quién lo escuche.
4. **Reconciliación "barco" → "dirigible":** el canon dice que Destigio escapa en *dirigible*, y la idea del paracaídas solo funciona desde una nave aérea. Por eso la escena 2 usa **"dirigible de Destigio"**. Si prefieres barco marítimo, cambia "paracaídas" por "salto al agua" y ajusta la descripción.
5. **"Comerse" = consumir almas/cuerpos:** coherente con el canon (Destigio se apodera de cuerpos y los consume desde dentro). No es canibalismo literal; es su alimentación parasitaria.

---

## Guion (copiar y pegar)

```renpy
# ============================================================
# PROPUESTA 07 — Muerte de Gorrak + stinger del marine
# Estado: BORRADOR. No es canon.
# ============================================================

# ------------------------------------------------------------
# ESCENA 1: MUERTE DE GORRAK (tormenta del Pacífico)
# Tono: caos → silencio trágico. Gorrak mantiene la moral en
# modo showman y suelta la máscara una sola vez, con Sable.
# ------------------------------------------------------------

label gorrak_muerte:
    scene bg_mar_tormenta
    with fade

    nar "El Pacífico se alza como una muralla negra. El barco cruje, se inclina, y la cubierta empieza a partirse en dos."

    show gorrak
    g "¡Atención, público! ¡El gran Gorrak presenta su número más arriesgado: el barco que no se rinde!"

    g "¡Tú, al timón! ¡Tú, a achicar! ¡Tú, a la vela!"
    g "¡Vamos, que esto no es nada comparado con el trol que me tiraron encima en el Coliseo!"

    k "¡Gorrak, el barco se parte!"

    g "¡Claro que se parte! ¡Un final digno necesita drama!"
    g "¡Y yo no pienso dejar a mi público sin despedida!"

    nar "Un crujido. El mástil se desgaja y cae hacia el grupo."

    s "¡GORRAK!"

    nar "Gorrak lo atrapa con el hombro, apuntalándolo con todo su peso. Gana segundos. Los suficientes."

    s "¡Suéltalo! ¡Ven aquí!"

    g "No es heroísmo, Sable. Es que alguien tiene que quedarse."

    s "¡Entonces que sea otro!"

    g "Cuida al grupo, niña."

    nar "Por primera y única vez, el showman suelta el personaje. Sonríe, de verdad, sin teatro."

    nar "El agua sube. Gorrak no suelta el mástil."

    nar "Su última imagen no es un puño alzado. Es un hombre tranquilo, haciendo su trabajo, mientras el mar se lo lleva."

    scene bg_bote_debris
    with fade

    nar "En lo que queda del barco, Sable mira el mar. No llora. Solo mira."

    menu:
        "Quedarte en silencio junto a ella.":
            nar "Kael se sienta a su lado, sin decir nada."

        "Romper el silencio.":
            k "Sable…"

    s "Era un idiota."
    s "…El mejor que tuve."

    return


# ------------------------------------------------------------
# ESCENA 2: STINGER — EL MARINE DE QUAZELIA
# Planta la idea del náufrago que desertó de la nave de Destigio.
# Se coloca después de la tormenta (o al llegar a Quazelia).
# ------------------------------------------------------------

label stinger_marine_quazelia:
    scene bg_dirigible_interior
    with fade

    nar "Días después, sobre el mismo océano, el dirigible de Destigio avanza en silencio."

    nar "La tripulación trabaja sin mirarse. Nadie pregunta. Nadie habla de los que faltan."

    show marine_quazelia
    nar "Un marine de Quazelia, atado a un puesto que no eligió, observa. Ya ha visto esto antes."

    nar "Destigio se detiene junto a un tripulante. Le apoya una mano en el hombro."

    nar "El hombre se queda quieto, como un animal que no quiere espantar al depredador."

    nar "Hay un sonido seco. Un suspiro. El tripulante se desploma, y de su cuerpo sale algo que se retuerce y se pierde dentro de Destigio."

    mar "Ya lo sé. Soy el siguiente."

    nar "No lo piensa. Agarra un paracaídas. Luego, una lancha inflable plegada, atada a su cintura."

    nar "Y salta."

    scene bg_cielo_tormenta
    with fade

    nar "El viento lo golpea. Abajo, el océano, negro e infinito."

    nar "Abre el paracaídas. La lancha se despliega al rozar el agua."

    nar "No sabe dónde caerá. Solo sabe que no será comida de esa cosa."

    scene bg_mar_tormenta
    with fade

    nar "El dirigible se pierde entre las nubes. El marine desaparece entre las olas, arrastrado por la corriente."

    nar "Un náufrago más. Quizá Quazelia lo encuentre."

    return
```

---

## Continuación sugerida (hook, no desarrollado aquí)

El marine puede reaparecer **más adelante en Quazelia** como un náufrago rescatado. Ahí puede:
- Confirmar ante los quazelianos que Destigio "devora" a su propia tripulación (refuerza la amenaza y da credibilidad al grupo en el interrogatorio).
- Ser la vía para que el jugador entienda el horror de Destigio desde dentro, **sin** que Destigio explique sus planes.
- Conectar con el hilo de "los marines que nunca regresaron" de la propuesta 04.

**Voz del marine (para cuando hable):** militar, escueta, traumatizada pero pragmática. No cuenta su historia con lujo de detalles; suelta datos cortos y mira la puerta.

> **Marine** *(si se desarrolla):* —No me preguntes cómo era. Solo sé que me tocaba a mí. *(pausa)* —Y salté.

## Decisiones de Gerardo pendientes

1. Elegir tono de la despedida de Gorrak (esta versión es la "íntima"); si prefieres la "heroica", se cambian las dos últimas líneas de Gorrak.
2. Confirmar que el marine deserta del **dirigible** (no de un barco marítimo).
3. Aprobar el stinger como escena jugable o como escena de corte.
4. Nombre y ficha del marine de Quazelia (¿nuevo personaje o secundario anónimo?).
5. Decidir si reaparece en Quazelia y con qué rol (testigo, aliado, gancho de misión).
6. Traducción ES/EN.
