# renpy
# BRAVIESTALE — Arco de Sable / Roselia (24 años)

label sable_etapa1:
    show sable neutral at sprite_dialogo
    sable "Bien. Voy con ustedes. No prometo hacerte los discursos que hace Gorrak."
    p "Con que avises antes de salir alcanza."
    sable "Eso puedo hacerlo. Y si necesito estar sola, también lo voy a decir."
    "Por primera vez parece estar decidiendo quedarse, en lugar de buscar la próxima puerta."
    $ arc_stage["sable"] = max(arc_stage.get("sable", 0), 1)
    return

label sable_etapa2:
    scene bg_taberna
    show sable neutral at sprite_dialogo
    "Sable despierta de un sueño: su antiguo grupo derrotado, el Forastero experimentando con ellos, Geras desapareciendo entre gritos."
    geras "No vine a cuidar a nadie. Vine porque Sable me pidió que no la buscaran."
    geras "Si la encuentro, se lo diré. Si me encuentra ella, se lo dirá ella a mí."
    sable "Antes era samurái. Tenía Sombra, fuerza y demasiado confianza."
    sable "Después me quedé sin Don. Así que aprendí a no necesitarlo."
    $ arc_stage["sable"] = max(arc_stage.get("sable", 0), 2)
    return

label sable_etapa3:
    scene bg_bahia_wyndmere
    show sable neutral at sprite_dialogo
    "Sable decide quedarse en el barco. Nadie del puerto conoce ese nombre. Orin reconoce la descripción."
    orin "Roselia. ¿Está viva?"
    "El reencuentro con Marek es incómodo y breve. En casa, Orin menciona a Geras sin querer."
    sable "¿Geras?"
    marek "Lo contraté para que te cuidara. No sabía cómo pedirte que volvieras."
    sable "Murió."
    "Marek sale. Sable pide quedarse sola."
    $ arc_stage["sable"] = max(arc_stage.get("sable", 0), 3)
    return

label sable_etapa4:
    scene bg_bahia_wyndmere
    show sable neutral at sprite_dialogo
    "Sable deja todas sus armas con [player_name!q], se cambia a ropa cómoda y sube al viejo bote con Marek."
    marek "Nunca me avergoncé de ti. Me avergonzaba de mí."
    sable "No parecía."
    marek "No sabía cómo parecer orgulloso."
    sable "Quiero pescar contigo. Lo de Geras todavía tenemos que hablarlo."
    marek "Debí hablar contigo antes de contratarlo. Me toca escuchar lo que tengas que decir."
    sable "Y llámame Sable. Es el nombre que elegí."
    marek "Sable. Alcánzame ese remo."
    "Un monstruo marino golpea el bote. Sable pelea a Mano Limpia: evasión, lectura y contraataque en lugar de poder bruto."
    $ _mar = crear_enemigo("Monstruo Marino", 1700, 40, 50, 40, 48, "agua", "impacto", True, None)
    call iniciar_batalla([_mar], "bg_bahia_wyndmere")
    if _return:
        if flags.get("marek_mortal", False):
            call sable_marek_muerte
        else:
            marek "Sigues agarrando mal la caña."
            sable feliz "Te voy a tirar al agua."
            $ flags["marek_vivo"] = True
    $ flags["arco_sable_completado"] = True
    $ arc_stage["sable"] = 4
    $ modificar_afinidad("sable", 20)
    return

label sable_marek_muerte:
    $ audio_scene_start("loss_farewell")
    "Marek está mortalmente herido. Sable rema con todas sus fuerzas."
    marek "Sable... perdóname. Geras... yo solo quería..."
    sable "Después. Respiras ahora y hablamos después."
    "Las pociones no funcionan. Al tocar tierra, Marek ya no respira."
    "Sable usa el desfibrilador. Nada. Wren intenta Fénix. Nada."
    wren "Al templo. Ya."
    "Sable carga a su padre y corre hasta que las piernas casi no le responden."
    "El sacerdote termina el ritual y baja la mirada."
    "—Su cuerpo todavía está aquí. Él no. No quedaba nada que lo atara a esta tierra."
    sable "..."
    sable triste "La gente muere. Eso no hace que duela menos."
    $ flags["marek_vivo"] = False
    $ audio_scene_end()
    return

label sable_romance:
    if afinidad.get("sable", 0) < 80 or romance_state.get("sable") == "pareja":
        return
    $ audio_scene_start("romance_quiet")
    sable "Pelear contigo es fácil. Necesitarte es la parte que no me gusta."
    menu:
        "Puedes necesitarme":
            $ iniciar_romance("sable")
        "No quiero prometer eso":
            sable "Bien. Prefiero una verdad incómoda."
    $ audio_scene_end()
    return

label sable_dejemoslo_asi:
    sable "Creí que podía volver a lo de antes. No puedo."
    sable "Dejémoslo así."
    $ romance_state["sable"] = "roto"
    return
