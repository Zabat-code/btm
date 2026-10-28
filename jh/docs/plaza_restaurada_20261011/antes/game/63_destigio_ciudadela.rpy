# renpy
# BRAVIESTALE — primer ataque de Destigio a la Ciudadela · cierre demo

label destigio_ciudadela_legacy:
    $ qsave_prejefe("Destigio — Ciudadela")
    scene bg_ciudadela_plaza
    "Las campanas de alarma empiezan antes de que nadie entienda de dónde vienen los monstruos."
    "No atacan como un ejército. Entran por puntos distintos, retroceden, vuelven a presionar. Alguien está observando cómo responde la Ciudadela."

    $ _ola1 = [crear_enemigo_db("goblin_merodeador"), crear_enemigo_db("lobo_ceniza")]
    call iniciar_batalla(_ola1, "bg_combate_ciudadela")
    if not _return:
        return

    $ _ola2 = [crear_enemigo_db("jabalí_acorazado"), crear_enemigo_db("ent_joven")]
    call iniciar_batalla(_ola2, "bg_combate_ciudadela")
    if not _return:
        return

    "Cuando cae la segunda oleada, los monstruos dejan de avanzar al mismo tiempo."
    "Un hombre de negro camina entre ellos como si la avenida estuviera vacía."
    destigio "Suficiente."
    p "¿Tú hiciste esto?"
    destigio "Hice una pregunta. La ciudad respondió."
    "[player_name!q] no entiende la frase. Sí entiende que el hombre no parece preocupado por estar rodeado."
    destigio "Ahora tengo otra."

    $ _d = crear_enemigo("Destigio", 760, 90, 20, 14, 24, "sombra", "impacto", True, "destigio1")
    $ _d.ai_profile = "destigio_ciudadela"
    $ _d.mag = 24
    $ _d.mdef = 16
    $ _d.victoria_hp_ratio = .68
    $ _d.sin_recompensa = True
    call iniciar_batalla([_d], "bg_combate_ciudadela")
    if not _return:
        return

    "Por primera vez Destigio retrocede. No parece herido tanto como... interesado."
    destigio "Curioso."
    "La oscuridad alrededor de su mano se concentra otra vez."
    "Antes de que pueda lanzarla, una línea blanca atraviesa la avenida."
    ysolda "¡KAEL, ABAJO!"
    "[player_name!q] apenas alcanza a obedecer."
    "Ysolda se coloca entre el grupo y Destigio. Está agotada, aún con vendas y polvo de los refugiados en la ropa."
    destigio "Vos."
    ysolda "Yo."
    "La Luz alrededor de Ysolda no se parece a la magia que [player_name!q] le había visto usar para sanar."
    ysolda "Hermana Redia, una vez más."
    "Destigio sonríe por primera vez."
    destigio "No. Esto es anterior a ese nombre."
    "Ysolda no responde. Ataca."
    "Luz y Sombra chocan sobre la avenida. [player_name!q] intenta incorporarse, pero el aire mismo parece empujarlo contra el suelo."
    mira "¡[player_name!q]!"
    "Una segunda explosión borra el sonido."
    scene white
    with Dissolve(.25)
    "Después, nada."

    $ flags["demo_destigio_resuelto"] = True
    $ flags["destigio_interes_ysolda"] = True
    $ agregar_diario("Destigio atacó la Ciudadela para medir sus defensas. Ysolda intervino y su magia llamó su atención.")
    jump demo_despertar_refugiados_legacy

label demo_despertar_refugiados_legacy:
    scene bg_barrio_refugiados
    "La mañana llega despacio."
    "[player_name!q] despierta sobre un catre del campamento de refugiados. Le duele todo, pero está vivo."
    "Afuera escucha cubos, pasos, discusiones por mantas y el sonido de una ciudad que decidió seguir funcionando."
    "Por primera vez en varios días, no sabe exactamente qué viene después."
    $ restaurar_grupo()
    $ current_node = "barrio_refugiados"
    $ bloque = "mañana"
    $ renpy.save("demo-end")
    $ renpy.save("auto-1")
    "Partida guardada."
    centered "BRAVIESTALE\n\nFIN DE LA DEMOSTRACIÓN"
    $ renpy.full_restart()
