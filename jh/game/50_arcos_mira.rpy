# renpy
# BRAVIESTALE — Arco de Mira / Miraldy (18 años, 7 meses mayor que Kael)

label mira_etapa1:
    # Mantener fondo y sprites de la conversación que inicia el recuerdo.
    show mira neutral at sprite_dialogo
    mira "Antes de que preguntes: sí, puedo ayudar. Y no, no pienso cargar un tronco si existe una cuerda."
    p "Sigues siendo tú."
    mira "Gracias. Creo."
    "Mira sabe pelear, pero todavía no está acostumbrada a que algo intente matarla de verdad."
    $ arc_stage["mira"] = max(arc_stage.get("mira", 0), 1)
    return

label mira_etapa2:
    scene bg_barrio_refugiados
    "Mira limpia barro de sus manos en el borde de una caja. Antes de terminar ya está buscando el siguiente frasco."
    mira "En casa podía medirlo todo dos veces. Aquí, si mides todo dos veces, alguien empeora mientras cuentas."
    if "wren" in party_activa or "wren" in party_reserva:
        wren "Bienvenida a la medicina de campo."
        mira "No sé si fue una bienvenida o una amenaza."
    $ arc_stage["mira"] = max(arc_stage.get("mira", 0), 2)
    return

label mira_etapa3:
    $ audio_scene_start("loss_farewell")
    scene bg_casa_mira
    "Aldric está muerto. Miranda ya no parece humana."
    mira "Papá corregía todo con tinta roja. Siempre había una respuesta correcta en alguna parte."
    "Mira mira la puerta de la casa. No entra."
    mira "Supongo que crecí creyendo que la vida también tenía margen para correcciones."
    $ arc_stage["mira"] = max(arc_stage.get("mira", 0), 3)
    $ audio_scene_end()
    return

label mira_etapa4:
    if flags.get("mira_madre_curada") or not campana_disponible("mira"):
        return
    if not flags.get("mira_madre_congelada", False):
        return
    if not flags.get("true_dispel_mira", False):
        return
    scene bg_casa_mira
    "Mira prepara el tratamiento con sus apuntes y la técnica que Alindras le enseñó."
    "La alteración activa cede. El tratamiento no borra las secuelas, pero permite que Miranda vuelva a ser ella misma."
    miranda "Miraldy..."
    mira "Mamá."
    "Mira la abraza. Aldric no vuelve. La casa tampoco vuelve a ser la misma."
    mira "Mamá... quería contarte tantas cosas."
    miranda "Te escucho."
    "Mira sigue abrazándola. Por una vez deja que la siguiente pregunta espere."
    mira "Hoy no sé por dónde empezar. ¿Podemos quedarnos así un momento?"
    $ flags["mira_madre_curada"] = True
    $ flags["arco_mira_completado"] = True
    $ arc_stage["mira"] = 4
    $ modificar_afinidad("mira", 15)
    $ agregar_diario("Mira curó a Miranda con ayuda del conocimiento élfico. Aceptó que recuperar a su madre no recupera el pasado.")
    return

label mira_romance:
    if afinidad.get("mira", 0) < 80 or romance_state.get("mira") == "pareja":
        return
    $ audio_scene_start("romance_quiet")
    scene bg_casa_mira
    "Mira roza la mano de [player_name!q] y después entrelaza sus dedos con los suyos."
    mira "Sé pedirte vendas y cuerdas. Esto me sale bastante peor."
    mira "Me gusta estar contigo. También cuando no estamos resolviendo nada."
    menu:
        "Quiero estar contigo":
            $ iniciar_romance("mira")
            mira "Bien. Y recuerda que soy siete meses mayor."
            p "Eso no cuenta."
            mira "Cuenta muchísimo."
        "Prefiero que sigamos siendo amigos":
            mira "Me dolerá un poco. Pero prefiero una respuesta honesta."
            $ modificar_afinidad("mira", -5)
    $ audio_scene_end()
    return

label mira_poliamor:
    if romance_state.get("mira") != "pareja" or romance_state.get("elyra") != "pareja":
        return
    $ audio_scene_start("romance_quiet")
    scene bg_taberna
    mira "Si esto va a funcionar, quiero reglas claras. Nada de esconder cosas."
    elyra "Me parece justo."
    mira "Y si digo que esto me está haciendo daño, paramos."
    elyra "También me parece justo."
    $ flags["mira_elyra_acuerdo"] = True
    $ audio_scene_end()
    return
