# Fuente F-afd3a23d087f

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/32_ciudadela_reclutas.rpy`

**SHA-256 del contenido original:** `afd3a23d087fe2787fd96657fcee000239627b2a1e3c26d314f7aff7018bbd9e`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/32_ciudadela_reclutas.rpy`

## Texto conservado

```text
# renpy
# BRAVIESTALE — Reclutamientos principales

label mision_occam:
    $ iniciar_mision_theron()
    theron "Empecemos por el monasterio. Necesitamos el diario antes de buscar cómo descifrarlo."
    return

label theron_lyanwe_rechazo:
    scene bg_biblioteca
    theron "Lyanwe. Creo que interpreté nuestra cercanía como algo más."
    lyanwe "Lo hiciste. Me gustan los hombres, Theron. Tú simplemente no eres mi tipo."
    theron "Ah."
    lyanwe "No es un problema para resolver."
    theron "Eso es... inconveniente."
    return

label coliseo_pelea:
    # Una llamada antigua del calendario nunca debe trasladar al grupo
    # desde una cama o campamento hasta un duelo con Sable.
    if current_node != "coliseo" or flags.get("sable_reclutada", False):
        return
    if bloque != "mañana":
        sable "Las exhibiciones las hago por la mañana. El resto del día también tengo cosas que hacer."
        return
    if victorias_gorrak() < 2:
        sable "Primero ganale dos veces a Gorrak. Una buena tarde la tiene cualquiera; quiero ver si puedes repetirla."
        return
    scene bg_coliseo
    call sable_preparar_duelo
    $ _s = enemigo_sable_coliseo()
    call iniciar_batalla([_s], "bg_coliseo", True)
    if _return:
        sable "Bien. Al menos no eres aburrido."
        $ flags["sable_reclutada"] = True
        $ agregar_companero("sable")
        $ modificar_afinidad("sable", 15)
        call sable_etapa1
    return

label gorrak_pelea:
    scene bg_coliseo
    $ qsave_prejefe("Gorrak")
    $ _revancha_gorrak = victorias_gorrak() > 0
    if _revancha_gorrak:
        gorrak "[player_name!q]. Hoy no pienso darte el mismo espectáculo. Estuve entrenando; espero que tú también."
        p "¿Sin entrada de media hora?"
        gorrak "La guardo para cuando gane. Así no desperdicio aire."
    else:
        "Gorrak espera a que las gradas terminen de acomodarse."
        gorrak "¡CIUDADELA! ¿VINIERON A VER UNA PELEA O A CONTAR PIEDRAS?"
        gorrak "[player_name!q]. Dame una buena pelea y haz que recuerden tu nombre."
    menu:
        "Seguirle el espectáculo":
            p "Deja espacio para mi nombre en ese cartel."
            gorrak "¡ESO! Alguien que entiende que también estamos trabajando."
            $ flags["gorrak_show_kael"] = True
        "No vine a actuar":
            p "Vine a pelear."
            gorrak "También sirve."
        "[[CAR 7] Hacer que el público grite" if carisma >= 7:
            p "¡Vamos a ver quién sigue en pie cuando termine!"
            $ flags["gorrak_show_kael"] = True
    $ _g = enemigo_gorrak_revancha()
    call iniciar_batalla([_g], "bg_coliseo", True)
    if _return:
        $ flags["gorrak_victorias"] = victorias_gorrak() + 1
        $ flags["gorrak_derrotado"] = True
        gorrak "Bien peleado. Esta vez no tengo una excusa que le guste al público."
        if flags["gorrak_victorias"] >= 2 and not flags.get("gorrak_hacha_entregada",False):
            $ flags["gorrak_hacha_entregada"] = True
            if "impacto" not in armas_poseidas:
                $ armas_poseidas.append("impacto")
            $ agregar_item_limitado("hacha_gorrak",1)
            $ registrar_recompensa("Hacha de Gorrak", diario="Después de la revancha Gorrak me regaló su hacha de entrenamiento. Habilita el estilo Impacto.")
            gorrak "Esta hacha me acompañó cuando yo todavía peleaba por una cena. Cuídala. Ahora ya no es un préstamo."
        elif _revancha_gorrak:
            gorrak "Vas a obligarme a practicar también mi discurso de derrota."
        else:
            gorrak "Vuelve. La próxima será una revancha de verdad."
    elif ultima_batalla_huida:
        gorrak "¿Se terminó la función? Está bien. Otro día volvemos a intentarlo."
    else:
        gorrak "Hasta ahí. Nadie vino a ver una ejecución. Descansa y vuelve cuando estés listo."
    return

```
