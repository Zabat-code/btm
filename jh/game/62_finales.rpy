# renpy
# BRAVIESTALE — tramo final con carrera contra el tiempo

label capitulo_destigio:
    scene bg_continente_olvidado
    $ _dias_ysolda = max(0, dia - flags.get("dia_secuestro_ysolda", dia))
    "El grupo alcanza el Continente Olvidado tras [_dias_ysolda] días desde el secuestro de Ysolda."
    call ysolda_capsula
    call destigio_discurso
    if _dias_ysolda <= 8:
        $ flags["ruta_ysolda"] = "rapida"
    elif _dias_ysolda < 25:
        $ flags["ruta_ysolda"] = "tarde"
    else:
        $ flags["ruta_ysolda"] = "perdida"
    jump final_bueno

label final_bueno:
    scene bg_combate_final
    if flags.get("ruta_ysolda") == "rapida":
        call ysolda_final_rapido
        $ _d = crear_enemigo("Destigio", 3200, 250, 76, 60, 62, "sombra", "impacto", True, "destigio1")
        call iniciar_batalla([_d], "bg_combate_final")
        if not _return:
            jump game_over
        $ flags["destigio_muerto"] = True
        call ysolda_sacrificio
    else:
        call ysolda_final_tarde
        $ _y = crear_enemigo("Ysolda Poseída", 1900, 220, 62, 48, 58, "luz", "corte", True, "ysolda1")
        call iniciar_batalla([_y], "bg_combate_final")
        if not _return:
            jump game_over
        $ _d = crear_enemigo("Destigio", 3600, 280, 82, 64, 66, "sombra", "impacto", True, "destigio1")
        call iniciar_batalla([_d], "bg_combate_final")
        if not _return:
            jump game_over
        $ flags["destigio_muerto"] = True
        call ysolda_sacrificio
    call escape_continente
    jump cierre_final

label destigio_viene_por_grupo:
    scene bg_ciudadela_plaza
    "Han pasado veinticinco días. El grupo está ocupado con sus propios asuntos cuando el cielo se oscurece."
    elyra "¿No se suponía que nosotros íbamos a buscarlo?"
    theron "Aparentemente perdió la paciencia."
    dorian "Nos ahorró el viaje."
    sable "Dorian. Cállate."
    "Destigio llega en una forma mucho más estable. El tiempo que recibió fue suficiente para avanzar demasiado con Ysolda y el Miasma."
    $ flags["ruta_ysolda"] = "perdida"
    $ _df = crear_enemigo("Destigio Ascendido", 4600, 320, 92, 72, 72, "sombra", "impacto", True, "destigio1")
    call iniciar_batalla([_df], "bg_ciudadela_plaza")
    if not _return:
        jump game_over
    $ flags["destigio_muerto"] = True
    $ flags["ysolda_muerta"] = True
    $ flags["ysolda_viva"] = False
    "La victoria llega demasiado tarde para Ysolda."
    jump cierre_final

# Se conservan etiquetas de finales malos para compatibilidad, pero redirigen al flujo normal.
label final_malo:
    jump final_bueno
label final_malo_sombra:
    jump final_bueno
label final_malo_elemental:
    jump final_bueno
label final_malo_luz:
    jump final_bueno
