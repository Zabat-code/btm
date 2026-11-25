# renpy
# BRAVIESTALE — Arco de Dorian (19 años)

label dorian_etapa1:
    # Mantener fondo y sprites de la conversación que inicia el recuerdo.
    show dorian neutral at sprite_dialogo_orientado("dorian")
    show dorian feliz at sprite_dialogo_orientado("dorian")
    dorian "Cuando sea caballero voy a tener dinero, estatus y una armadura que no haya pertenecido a mi abuelo."
    p "¿Y todo eso para qué?"
    dorian "Para que nadie me mire como al hijo del herrero del pueblo. Para elegir adónde voy."
    p "Eso suena más serio de lo que esperaba."
    dorian "No te acostumbres. También quiero la armadura porque se ve increíble."
    "La hombrera que usa perteneció a su abuelo caballero. Dorian lleva años compitiendo con [player_name!q] en casi todo."
    $ arc_stage["dorian"] = max(arc_stage.get("dorian", 0), 1)
    return

label dorian_etapa2:
    scene bg_bosque_gris
    show dorian triste at sprite_dialogo_orientado("dorian")
    dorian "Mamá... ya la viste. Tomas quedó cambiado. Y papá no volvió."
    dorian "No pienso perder a nadie más."
    p "Eso no depende solo de ti."
    dorian enojado "Entonces voy a hacer que dependa."
    $ arc_stage["dorian"] = max(arc_stage.get("dorian", 0), 2)
    return

label dorian_etapa3:
    scene bg_taberna
    show dorian triste at sprite_dialogo_orientado("dorian")
    "Después del rechazo de Mira, Dorian está sentado frente a una bebida que apenas toca."
    sable "Eres fuerte. Muchísimo."
    dorian "Gracias."
    sable "Y peleas como un imbécil."
    "Sable empieza a entrenarlo: esquivar sin atacar, resolver obstáculos sin fuerza y esperar una apertura."
    sable "No necesito que pienses como Theron. Necesito que mires antes de lanzarte."
    dorian "Eso suena lento."
    sable "Por eso sigues perdiendo."
    $ flags["dorian_entrenado_sable"] = True
    $ arc_stage["dorian"] = max(arc_stage.get("dorian", 0), 3)
    return

label dorian_etapa4:
    if flags.get("arco_dorian_completado") or not campana_disponible("dorian"):
        return
    scene expression NODOS.get(current_node,{}).get("bg","bg_extenia")
    show dorian sorprendido at sprite_dialogo_orientado("dorian")
    hector "Dorian...?"
    "Dorian mira a Héctor, luego el hacha que cargó durante medio viaje."
    dorian "¿PAPÁ?"
    "Le da un golpe en el hombro antes de abrazarlo con todas sus fuerzas."
    hector "También me alegra verte."
    hector "Perdí el hacha cuando el troll me hirió. Nunca fui ese monstruo."
    dorian triste "Creí que te había matado."
    hector "No puedes proteger a todo el mundo, hijo. Eres parte de esta familia, no su escudo contra todo."
    "Dorian llora por todo lo que perdió y por primera vez deja de buscar algo que golpear para no sentirlo."
    $ flags["hector_vivo"] = True
    $ flags["arco_dorian_completado"] = True
    $ arc_stage["dorian"] = 4
    $ modificar_afinidad("dorian", 15)
    $ agregar_diario("Dorian encontró a Héctor vivo y empezó a soltar la culpa por su familia.")
    return

label dorian_confesion_mira:
    scene bg_plaza_aldenbrock
    show dorian neutral at sprite_dialogo_orientado("dorian")
    if romance_state.get("mira") == "pareja":
        dorian "[player_name!q]. Pelea conmigo."
        "El duelo empieza. Dorian ataca con fuerza; [player_name!q] espera mejor sus aperturas."
        mira "¡YA BASTA!"
        mira "¿De verdad creen que soy algo que uno de los dos puede ganar?"
        "Dorian baja el arma."
    else:
        dorian "Mira... yo te quiero. Desde hace años."
        mira "Yo también te quiero muchísimo, Dorian. Pero no de esa manera."
        dorian "...Nunca."
        mira "Nunca."
        dorian "Ah."
    call dorian_etapa3
    return
