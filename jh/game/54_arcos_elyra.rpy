# renpy
# BRAVIESTALE — Arco de Elyra (200 años, apariencia ~22)

label elyra_etapa1:
    scene bg_templo_refugio
    show elyra neutral at sprite_dialogo
    elyra feliz "Ustedes siempre encuentran problemas interesantes. Me caen bien."
    p "¿Esa es tu razón para venir?"
    elyra "He probado razones más profundas. Pesan demasiado en la mochila."
    "Elyra es una semielfa hedonista: curiosa, juguetona y experimentada; disfruta de lo que encuentra, aunque a veces use otra aventura para aplazar una conversación."
    $ arc_stage["elyra"] = max(arc_stage.get("elyra", 0), 1)
    return

label elyra_etapa2:
    $ audio_scene_start("elyra_old_home")
    scene bg_lumenia
    show elyra neutral at sprite_dialogo
    "Elyra abre la casa que heredó de su padre humano. Algunas habitaciones siguen casi iguales después de décadas."
    thomas "Mira, hija… yo no te prometí llegar a verte crecer. Te prometí llegar a verte nacer."
    thomas "Y no llegué. Pero tú naciste. Eso es lo único que me juraste."
    elyra "Podemos dormir aquí. El techo es mío; la comida no aparece por magia, así que compramos provisiones."
    "Los viejos muebles hacen que doscientos años parezcan mucho menos."
    $ flags["elyra_casa_visitada"] = True
    $ arc_stage["elyra"] = max(arc_stage.get("elyra", 0), 2)
    $ audio_scene_end()
    return

label elyra_etapa3:
    $ audio_scene_start("elyra_old_home")
    scene bg_slevferia
    show elyra neutral at sprite_dialogo
    alindras "Dos siglos y todavía corres cuando algo duele."
    elyra "Los humanos envejecen en un parpadeo. Los elfos tardan décadas en decidir dónde sentarse."
    alindras "Yo amé a Thomas sabiendo que moriría antes."
    elyra "¿Cómo pudiste?"
    alindras "Porque saber cómo termina algo no significa que no valga la pena vivirlo."
    elyra "Quiero hablarte de Belios. Pero si vas a explicarme cómo debería sentirme, prefiero dejarlo para otro día."
    "Alindras aparta una taza de la silla que tiene al lado."
    alindras "Puedo escucharte. También hay cosas que te dije y que debemos hablar."
    elyra "Hoy me alcanza con sentarme aquí."
    "Madre e hija se abrazan por primera vez en cincuenta años. Al separarse, Elyra se queda a terminar el té."
    "Hay preguntas pendientes. Esta vez acuerdan volver a hablar, aunque ninguna tenga una respuesta preparada."
    $ flags["alindras_hablada"] = True
    $ arc_stage["elyra"] = max(arc_stage.get("elyra", 0), 3)
    $ audio_scene_end()
    return

label elyra_etapa4:
    if not flags.get("alindras_hablada", False):
        return
    $ audio_scene_start("loss_farewell")
    scene bg_lumenia
    show elyra neutral at sprite_dialogo
    "El nieto de Hernes reconoce a Elyra y le entrega una carta guardada durante años."
    "«Para ti quizá fue poco tiempo. Para mí fueron algunos de los mejores años de mi vida.»"
    "Después, Elyra visita por primera vez desde su muerte la tumba de Belios, el hombre al que amó."
    elyra "Te ves horrible. Yo sigo estupenda."
    "Intenta sonreír. No puede."
    elyra triste "Te extraño."
    "Por primera vez en décadas no busca una aventura para escapar del dolor. Se queda allí hasta que termina de llorar."
    $ flags["elyra_carta_hernes"] = True
    $ flags["arco_elyra_completado"] = True
    $ arc_stage["elyra"] = 4
    $ modificar_afinidad("elyra", 20)
    $ audio_scene_end()
    return

label elyra_romance:
    if afinidad.get("elyra", 0) < 80 or romance_state.get("elyra") == "pareja":
        return
    $ audio_scene_start("romance_quiet")
    elyra "Me gustas. Y me gusta divertirme contigo. Sin promesas que no podamos cumplir."
    menu:
        "Me parece bien":
            $ iniciar_romance("elyra")
            elyra "Perfecto. Amigos con ventajas. Suena eficiente."
        "Prefiero amistad":
            elyra "También me gusta eso."
    $ audio_scene_end()
    return

label elyra_epilogo_hija:
    if romance_state.get("elyra") != "pareja" or not flags.get("arco_elyra_completado", False):
        return
    scene bg_slevferia
    show elyra neutral at sprite_dialogo
    "Años después, Elyra sigue buscando aventuras. Ahora también regresa."
    "En una playa, una niña rubia corre hacia ella."
    elyra "No te alejes demasiado. Lo digo por experiencia."
    $ flags["elyra_hija_epilogo"] = True
    return
