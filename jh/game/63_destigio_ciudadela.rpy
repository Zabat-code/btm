# renpy
# BRAVIESTALE — primer ataque de Forastero a la Ciudadela · cierre demo

label destigio_ciudadela_legacy:
    # DEPRECADO 2026-10-18: cierre antiguo (760 PV, "Hermana Redia") que contradice el
    # cierre canónico y no marca `ysolda_secuestrada`. Se redirige al cierre vivo en
    # 47_asalto_escenas.rpy para que ningún acceso antiguo ejecute un final distinto.
    jump destigio_ciudadela
    $ qsave_prejefe("Forastero — Ciudadela")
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
    "Un hombre de negro camina entre ellos como si la plaza estuviera vacía."
    forastero "Suficiente."
    p "¿Tú hiciste esto?"
    forastero "Hice una pregunta. La ciudad respondió."
    "[player_name!q] no entiende la frase. Sí entiende que el hombre no parece preocupado por estar rodeado."
    forastero "Ahora tengo otra."

    $ _d = crear_enemigo("Forastero", 760, 90, 20, 14, 24, "sombra", "impacto", True, "destigio1")
    $ _d.ai_profile = "destigio_ciudadela"
    $ _d.mag = 24
    $ _d.mdef = 12
    $ _d.victoria_hp_ratio = .68
    $ _d.sin_recompensa = True
    call iniciar_batalla([_d], "bg_combate_ciudadela")
    if not _return:
        return

    "Por primera vez el Forastero retrocede. No parece herido tanto como... interesado."
    forastero "Curioso."
    "La oscuridad alrededor de su mano se concentra otra vez."
    "Antes de que pueda lanzarla, una línea blanca atraviesa la plaza."
    ysolda "¡[player_name!q], ABAJO!"
    "[player_name!q] apenas alcanza a obedecer."
    "Ysolda se coloca entre el grupo y el Forastero. Está agotada, aún con vendas y polvo de los refugiados en la ropa."
    forastero "Vos."
    ysolda "Yo."
    "La Luz alrededor de Ysolda no se parece a la magia que [player_name!q] le había visto usar para sanar."
    ysolda "Hermana Redia, una vez más."
    "El Forastero sonríe por primera vez."
    forastero "No. Esto es anterior a ese nombre."
    "Ysolda no responde. Ataca."
    "Luz y Sombra chocan sobre la plaza. [player_name!q] intenta incorporarse, pero el aire mismo parece empujarlo contra el suelo."
    mira "¡[player_name!q]!"
    "Una segunda explosión borra el sonido."
    scene white
    with Dissolve(.25)
    "Después, nada."

    $ flags["demo_destigio_resuelto"] = True
    $ flags["destigio_interes_ysolda"] = True
    $ agregar_diario("El Forastero atacó la Ciudadela para medir sus defensas. Ysolda intervino y su magia llamó su atención.")
    jump demo_despertar_refugiados_legacy

label demo_despertar_refugiados_legacy:
    # DEPRECADO 2026-10-18: usar `demo_despertar_refugiados` (47_asalto_escenas.rpy).
    jump demo_despertar_refugiados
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
