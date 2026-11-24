# Dos cuervos anticipan el refugio; tres oleadas persiguen la huida de Karmilla.
image cuervo_bosque1 = "images/enemigos/cuervo-bosque-v1.webp"

init 170 python:
    def crear_troll_puente():
        e = crear_enemigo("Troll del Bosque", 480, 0, 32, 9, 10, "tierra", "impacto", True, "troll1")
        e.ai_profile = "troll"
        e.sin_recompensa = True
        return e

    def enemigos_oleada_cuervos():
        return [crear_enemigo_db("cuervo_del_bosque") for _ in range(2)]

    def enemigos_cuervos_karmilla():
        cuervos = enemigos_oleada_cuervos()
        for e in cuervos:
            e.hp_max *= 2
            e.hp = e.hp_max
            e.sin_recompensa = True
        return cuervos

screen descanso_cueva_mira():
    use hud_exploracion
    use boton_mochila
    textbutton "Descansar · recuperar vida y magia":
        xalign .98 ypos 590
        style "combate_don_button"
        text_style "combate_don_button_text"
        background marco_combate_don(470, 48, "boton")
        xsize 470 ysize 48
        action Return("descansar")
    if not companero_caido_exploracion("mira"):
        button:
            xpos 640 ypos 720 xanchor .5 yanchor 1.0 padding (0, 0)
            background None hover_background Solid("#f4d68b20")
            action Return("mira")
            add "mira triste" at Transform(zoom=.40)
    use flecha_nodo("sur", "cruce_cueva_huida", "cueva_refugio")
    use flecha_nodo("oeste", "sendero_refugio_entrenamiento", "cueva_refugio")

label pausa_cueva_mira:
    "El cansancio termina por vencerlos. Duermen a ratos, atentos a cualquier ruido del bosque."
    $ restaurar_grupo()
    "Al despertar, la entrada sigue tranquila. Todavía pueden detenerse un momento antes de salir."
    $ flags["pausa_cueva_mira"] = True
    $ current_node = "cueva_refugio"
    $ _salir_descanso_cueva = False
    while not _salir_descanso_cueva:
        call screen descanso_cueva_mira
        if _return == "descansar":
            $ restaurar_grupo()
            "Descansáis por turnos. Recuperáis vida y magia antes de volver a salir."
        elif _return == "mira":
            show mira triste at sprite_dialogo
            show prota1 at sprite_prota_dialogo
            p "¿Cómo estás?"
            mira "Me tiemblan las manos todavía. Pensé que por fin estábamos a salvo con ella."
            p "Yo también. ¿Qué crees que le pasó a Karmilla? Cambió de golpe..."
            mira "No lo sé. Nos cuidó, nos dio comida. Y después parecía estar luchando contra algo dentro de ella."
            mira "Tengo miedo, [player_name!q]. Pero no quiero quedarme aquí esperando que vuelva."
            p "Ya falta poco para salir de este bosque. Vamos juntos, como hasta ahora."
            mira "Sí. Solo déjame respirar un momento más. Gracias por preguntarme."
            hide mira
            hide prota1
            $ flags["hablo_mira_descanso_cueva"] = True
        elif isinstance(_return, (tuple, list)) and _return[0] == "mochila":
            call pantalla_mochila_abrir
        elif isinstance(_return, (tuple, list)) and _return[0] == "move":
            if _return[1] == "sendero_refugio_entrenamiento":
                call sendero_refugio_entrenamiento
                if not _return:
                    return False
                $ current_node = "cueva_refugio"
                scene bg_combate_cueva
            else:
                call confirmar_salida_karmilla
                $ _salir_descanso_cueva = bool(_return)
        elif _return == "seguir":
            call confirmar_salida_karmilla
            $ _salir_descanso_cueva = bool(_return)
    $ current_node = "cruce_cueva_huida"
    return True

label confirmar_salida_karmilla:
    p "Creo que he visto a Karmilla por esa dirección... Tenemos que llegar a la Ciudadela; tarde o temprano habrá que pasar."
    mira "Podemos prepararnos en el sendero lateral y volver aquí a descansar antes de intentarlo."
    menu:
        "Continuar":
            return True
        "Prepararnos un poco más":
            return False

init 995 python:
    MAPA_NOMBRE["sendero_refugio_entrenamiento"] = "Sendero junto al refugio"
    NODOS["sendero_refugio_entrenamiento"] = {
        "nombre":"Sendero junto al refugio", "fondo":"bg_bosque_gris",
        "conexiones":{"este":"cueva_refugio"}, "npcs":[], "salvaje":False,
    }

    def recompensa_sendero_refugio(victoria):
        if victoria and renpy.random.random() < .25:
            registrar_recompensa("Hallazgo del sendero", objetos={"pocion":1})

screen sendero_refugio_preparacion():
    use hud_exploracion
    use boton_mochila
    use flecha_nodo("este", "cueva_refugio", "sendero_refugio_entrenamiento")
    textbutton "Buscar enemigos":
        xalign .5 ypos 590 xsize 330 ysize 48
        style "combate_don_button"
        text_style "combate_don_button_text"
        background marco_combate_don(330,48,"boton")
        action Return("combatir")

label sendero_refugio_entrenamiento:
    $ current_node = "sendero_refugio_entrenamiento"
    scene bg_bosque_gris
    while True:
        call screen sendero_refugio_preparacion
        if _return == "combatir":
            call iniciar_batalla(enemigos_oleada_cuervos(), "bg_combate_bosque")
            $ recompensa_sendero_refugio(bool(_return) and not ultima_batalla_huida)
            if not _return and not ultima_batalla_huida:
                return False
            scene bg_bosque_gris
        elif isinstance(_return, (tuple,list)) and _return[0] == "mochila":
            call pantalla_mochila_abrir
        elif isinstance(_return, (tuple,list)) and _return == ("move", "cueva_refugio"):
            return True

label cuervos_preambulo_karmilla:
    $ _grupo_antes_preambulo = list(party_activa)
    $ party_activa[:] = ["mira"]
    "Dos cuervos observan el sendero desde una rama. Al acercarse [player_name!q] y Mira, los pájaros se lanzan sobre ellos."
    mira "¡[player_name!q], cuidado con los ojos!"
    call iniciar_batalla(enemigos_oleada_cuervos(), "bg_combate_bosque")
    $ _resultado_preambulo = _return
    $ party_activa[:] = _grupo_antes_preambulo
    if _resultado_preambulo:
        $ flags["cuervos_preambulo_superado"] = True
        "Los graznidos se alejan hacia una luz entre los árboles."
    return _resultado_preambulo

label emboscada_tres_cuervos:
    $ _grupo_antes_cuervos = list(party_activa)
    $ party_activa[:] = ["mira"]
    $ _oleada_cuervos = 1
    while _oleada_cuervos <= 3:
        if _oleada_cuervos == 1:
            "Al alejarse de la casa, los mismos graznidos vuelven a rodearlos. Dos cuervos bajan de las ramas directamente hacia sus caras."
            mira "¡No se apartan! [player_name!q], cúbrete los ojos."
        elif _oleada_cuervos == 2:
            "Apenas logran avanzar unos pasos. Otros dos cuervos se lanzan entre los troncos."
            p "Nos están siguiendo. ¡No te separes de mí!"
        else:
            "Un último par desciende sobre el camino. Más allá de sus alas, Mira distingue una abertura entre las rocas."
            mira "¡Podemos escondernos ahí! Solo un poco más."
        call iniciar_batalla(enemigos_oleada_cuervos(), "bg_combate_bosque")
        if not _return:
            $ party_activa[:] = _grupo_antes_cuervos
            return False
        $ _oleada_cuervos += 1
    $ party_activa[:] = _grupo_antes_cuervos
    $ flags["tres_oleadas_cuervos_superadas"] = True
    $ agregar_diario("Al escapar de Karmilla, Mira y yo repelimos tres oleadas de cuervos antes de escondernos en la cueva.")
    return True
