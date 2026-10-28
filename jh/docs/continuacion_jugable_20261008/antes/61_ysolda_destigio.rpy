# renpy
# BRAVIESTALE — Ysolda, secuestro y Destigio

label ysolda_secuestro:
    scene bg_ciudadela_plaza
    "La batalla ha llenado la Ciudadela de monstruos. Ysolda sigue ayudando a evacuar heridos."
    "Cuando encuentra la fuente del ataque, reúne toda su Luz."
    ysolda "Holy."
    "Destigio evita el centro del impacto. Por primera vez ve con claridad quién produce aquella energía."
    destigio "Humana..."
    "Antes de que Ysolda pueda lanzar una segunda vez, Destigio la captura y desaparece con ella."
    $ flags["ysolda_secuestrada"] = True
    $ flags["dia_secuestro_ysolda"] = dia
    $ agregar_diario("Destigio identificó a Ysolda como la fuente de Holy y la secuestró.")
    return

label ysolda_capsula:
    scene bg_continente_olvidado
    "En el laboratorio, Ysolda está inconsciente dentro de una cápsula."
    destigio "El cuerpo humano rechaza mi esencia. El de ella soporta una emisión que confundí con una deidad."
    destigio "Necesito saber por qué."
    $ flags["ysolda_capsula_vista"] = True
    return

label destigio_discurso:
    scene bg_continente_olvidado
    destigio "Este cuerpo se está consumiendo. Todos los cuerpos humanos lo hacen."
    destigio "Los animales toleran mi esencia, pero desperdician demasiado potencial mágico."
    destigio "Ella puede resolverlo. Después recuperaré lo que quedó de mí en este continente."
    destigio "Ustedes insisten en llamarse enemigos. Yo todavía no he decidido si son siquiera una categoría útil."
    $ flags["destigio_hablo"] = True
    return

label ysolda_final_rapido:
    "El proceso aún no ha avanzado demasiado. Ysolda recupera la consciencia cuando el grupo interrumpe la fusión."
    ysolda "Sabía que vendrían."
    $ flags["ysolda_viva"] = True
    $ flags["ysolda_muerta"] = False
    return

label ysolda_final_tarde:
    "Ysolda abre los ojos dentro del laboratorio, pero la voz que sale de su boca no es solo suya."
    destigio "Este cuerpo es extraordinario."
    ysolda "[player_name!q]..."
    "Por un instante recupera control."
    ysolda "No me dejen seguir haciendo esto."
    $ flags["ysolda_poseida"] = True
    return

label ysolda_sacrificio:
    "La esencia de Destigio abandona el cuerpo por la fuerza. Ysolda apenas puede mantenerse en pie."
    if flags.get("ysolda_poseida", False):
        ysolda "Llegaron..."
        "El daño ya es demasiado grande. Ysolda muere después de recuperar su cuerpo."
        $ flags["ysolda_muerta"] = True
        $ flags["ysolda_viva"] = False
    else:
        ysolda "Todavía estoy aquí. No pienso desperdiciarlo."
        $ flags["ysolda_viva"] = True
        $ flags["ysolda_muerta"] = False
    return

label escape_continente:
    scene bg_continente_olvidado
    "El laboratorio empieza a derrumbarse. El grupo corre hacia la salida."
    $ flags["escape_continente"] = True
    return
