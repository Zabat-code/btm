# Revisión de las familias y de la prueba del científico forastero.
init 90 python:
    _acciones_familias_base = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_acciones_familias_base(nodo))
        if not store.flags.get("ataque_aldea", False):
            if nodo == "casa_mira" and store.bloque == "noche" and not store.flags.get("cena_familia_mira", False):
                acciones.append(("Cenar con la familia de Mira", "dialogo_familia_mira"))
            if nodo == "casa_dorian" and store.bloque == "noche" and not store.flags.get("cena_familia_dorian", False):
                acciones.append(("Cenar con la familia de Dorian", "cena_familia_dorian"))
            if nodo == "casa_dorian" and store.dia >= 5 and not store.flags.get("hector_busqueda_aceptada", False):
                acciones.append(("Dorian quiere hablar de su padre", "pedir_busqueda_hector"))
            if nodo == "bosque_gris" and store.flags.get("hector_busqueda_aceptada", False) and not store.flags.get("hector_busqueda_rastro", False):
                acciones.append(("Buscar a Héctor con Dorian", "buscar_hector_bosque"))
        return acciones

label cena_familia_dorian:
    if flags.get("cena_familia_dorian", False):
        return
    if bloque != "noche":
        nadia "Ven esta noche. Te guardamos un sitio en la mesa."
        return
    scene bg_casa_dorian
    show dorian neutral at sprite_dialogo_orientado("dorian")
    nadia "[player_name!q], acerca esa silla. Si Dorian dice que no alcanza la comida, es porque pretende repetir tres veces."
    tomas "Hoy yo hice el pan. La parte negra es la corteza."
    dorian "La corteza también está por dentro."
    nadia "Entonces comemos alrededor y mañana lo intentamos otra vez."
    "Nadia parte el pan y reparte primero los trozos menos quemados. Dorian cambia el suyo por el de Tomás sin decir nada."
    if dia == 1:
        hector "Mañana, temprano, salgo a trabajar al bosque. Tengo que revisar unos árboles más allá del sendero."
        nadia "Llévate comida. No me vuelvas con que te olvidaste de parar."
        hector "Y tú no me guardes la cena hasta que se enfríe."
        dorian "Podría acompañarte."
        hector "Esta vez quédate con tu hermano. Habrá más trabajos para hacer juntos."
    elif dia >= 2:
        "El sitio de Héctor está vacío. Nadia aparta una porción antes de servir el resto."
        dorian "Es raro que padre aún no haya regresado."
        nadia "Descuida, ya sabes cómo es él. ¿Te acuerdas de la última vez? Se fue de repente a la Ciudadela porque un viejo amigo lo invitó a beber."
        nadia "Nos tuvo esperando y volvió contando historias como si nada. De seguro está bien."
        "Dorian mira la porción apartada. No discute, pero tampoco parece convencido."
    tomas "¿[player_name!q] puede venir mañana también?"
    p "Si no les molesta."
    nadia "En esta mesa no tienes que pedir permiso para ser de los nuestros."
    "Por un rato, la conversación se reduce al pan, las bromas de Tomás y las manos de Dorian sosteniendo una mesa que cojea."
    $ flags["cena_familia_dorian"] = True
    $ modificar_afinidad("dorian", 3)
    $ restaurar_grupo()
    if dia == 1:
        $ agregar_diario("Cené con la familia de Dorian. Héctor anunció que saldrá a trabajar al bosque temprano el segundo día.")
    else:
        $ agregar_diario("Cené con la familia de Dorian sin Héctor. Dorian está preocupado; Nadia recuerda otra ausencia inesperada para tranquilizarlo.")
    $ avanzar_bloque()
    return

label pedir_busqueda_hector:
    dorian "Mi padre salió al bosque la mañana del segundo día. Ya tendría que haber vuelto."
    dorian "Mamá sigue guardándole comida. Tomás pregunta a qué hora llega. No sé qué decirles."
    dorian "¿Me acompañas a buscarlo? No quiero ir solo."
    menu:
        "Vamos a buscarlo":
            $ flags["hector_busqueda_aceptada"] = True
            $ iniciar_mision("buscar_hector", "El sitio vacío", "Héctor no vuelve desde que salió a trabajar el segundo día.", "Busca rastros con Dorian en el Bosque Gris.", "Pendiente")
        "Necesito prepararme primero":
            dorian "Te espero. Pero no tardemos más."
    return

label buscar_hector_bosque:
    scene bg_bosque_gris
    show dorian neutral at sprite_dialogo_orientado("dorian")
    "Dorian reconoce los cortes de su padre en un tronco. Más allá, las ramas están quebradas y el barro conserva huellas demasiado grandes."
    dorian "Trabajó aquí. La madera todavía está apilada, pero no encuentro su hacha."
    p "Sigamos el rastro sin separarnos."
    "Las huellas se pierden en terreno pedregoso. No hay cuerpo ni señales que permitan saber adónde fue."
    dorian "No voy a decirle a mamá que está muerto. No sin encontrarlo."
    $ flags["hector_busqueda_rastro"] = True
    $ actualizar_mision("buscar_hector", objetivo="Héctor sigue desaparecido. Conserva el rastro del bosque para continuar la búsqueda.", progreso="Rastro encontrado")
    $ avanzar_bloque()
    return

label preguntas_forastero:
    while len(flags.get("sombra_respuestas", [])) < 3:
        $ _pregunta_sombra = len(flags.get("sombra_respuestas", []))
        if _pregunta_sombra == 0:
            forastero "Un investigador intenta salvar a unos enfermos experimentando con personas sanas que no dieron su consentimiento. ¿Un fin valioso justifica esos medios?"
        elif _pregunta_sombra == 1:
            forastero "Puedes salvar a cinco personas sacrificando a una inocente. ¿Elegirías el mayor beneficio para el mayor número?"
        else:
            forastero "Una criatura consciente fue creada en un laboratorio. Su creador puede deshacerla para corregir un experimento. ¿Crearla le da derecho a disponer de su vida?"
        menu:
            "A favor":
                $ _respuesta_sombra = "a_favor"
            "En contra":
                $ _respuesta_sombra = "en_contra"
            "Indiferente":
                $ _respuesta_sombra = "indiferente"
        if _pregunta_sombra == 0:
            if _respuesta_sombra == "a_favor":
                forastero "Los enfermos están muy débiles. Nada asegura que sobrevivan al tratamiento. ¿Pondrías en peligro a alguien sano de tu familia por esa esperanza?"
                forastero "Aceptar un coste es sencillo mientras imaginas que lo pagará otro."
            elif _respuesta_sombra == "en_contra":
                forastero "Una mala respuesta para mi investigación. Si uno de los enfermos fuera alguien a quien amas, ¿mantendrías ese límite mientras lo ves morir?"
            else:
                forastero "Puedes mantenerte al margen hasta que te pidan ofrecer el brazo para el experimento. La indiferencia resulta cómoda desde fuera."
        elif _pregunta_sombra == 1:
            if _respuesta_sombra == "a_favor":
                forastero "Imagina que esa única persona es un amigo tuyo, o alguien de tu familia. Los cinco son desconocidos. ¿Seguirías aceptando el sacrificio?"
            elif _respuesta_sombra == "en_contra":
                forastero "No es la respuesta que esperaba. ¿Y si entre esos cinco estuviera tu familia, y el único sacrificado fuera un desconocido?"
            else:
                forastero "Aunque no elijas, habrá muertos. Si alguien cercano estuviera entre ellos, tu silencio también tendría un peso."
        else:
            if _respuesta_sombra == "a_favor":
                forastero "¿Qué diferencia hay con un padre que asegura ser dueño de sus hijos porque les dio la vida? ¿El origen de una vida alcanza para convertirla en propiedad?"
            elif _respuesta_sombra == "en_contra":
                forastero "Desapruebas al creador. Pero si esa criatura pusiera en peligro a tu familia, ¿seguirías negándole el derecho a deshacerla?"
            else:
                forastero "Si esa criatura fuera tú, ¿te daría igual que alguien decidiera cuándo dejas de existir?"
        $ flags["sombra_respuestas"] = list(flags.get("sombra_respuestas", [])) + [_respuesta_sombra]
        $ flags["sombra_desaprobaciones"] = flags.get("sombra_desaprobaciones", 0) + int(_respuesta_sombra == "en_contra")
        $ sincronizar_rutas_don()
        $ actualizar_mision("don_sombra", objetivo="Habla con el forastero sobre su encargo." if len(flags["sombra_respuestas"]) == 3 else "Continúa las preguntas del forastero.", progreso=str(len(flags["sombra_respuestas"])) + "/4")
    forastero "Ya tengo tus tres respuestas. Me interesa lo que queda de ellas cuando la decisión te toca de cerca."
    return

label robar_libro_forastero:
    if bloque != "noche" or current_node != "templo":
        "Ysolda lleva el libro consigo durante el día. Tendrás que volver a la iglesia de noche."
        return
    p "Ysolda, hay una persona herida en el Bosque Gris. No sé cómo ayudarla. Creo que está a punto de morir."
    ysolda "¿Por qué camino? Elric, trae vendas y ven conmigo."
    p "Por el sendero del claro. Apúrense, por favor."
    "Ysolda llama a su aprendiz y sale con él. Esperas a que sus pasos se alejen antes de acercarte a su escritorio."
    "En un cajón encuentras un volumen antiguo, envuelto en tela. Lo ocultas bajo tu ropa."
    $ flags["sombra_libro_robado"] = True
    $ flags["ysolda_falsa_alarma_pendiente"] = True
    $ agregar_diario("Mentí sobre un herido para sacar a Ysolda y Elric de la iglesia. Robé el libro antiguo que pidió el forastero.")
    $ actualizar_mision("don_sombra", objetivo="Lleva el libro antiguo al forastero.")
    $ avanzar_bloque()
    return

label ysolda_comenta_falsa_alarma:
    if flags.get("ysolda_falsa_alarma_pendiente", False):
        ysolda "Sobre el hombre del bosque: era un soldado que se había quedado dormido. Tenía una pesadilla; por eso parecía estar sufriendo."
        ysolda "Solo fue una falsa alarma. Por suerte no necesitaba nuestras vendas."
        $ flags["ysolda_falsa_alarma_pendiente"] = False
        $ flags["ysolda_falsa_alarma_comentada"] = True
    return

label batalla_prueba_forastero:
    $ asegurar_recursos("prota")
    $ flags["forastero_prueba_iniciada"] = True
    $ _grupo_prueba_guardado = list(party_activa)
    $ party_activa[:] = []
    $ _rival_prueba = crear_enemigo("Forastero", 9999, 999, 99, 99, 10, "sombra", "impacto", True, "forastero_combate")
    $ b = preparar_batalla([_rival_prueba], "bg_claro_entrenamiento")
    $ _heroe_prueba = b.heroes[0]
    $ _heroe_prueba.ctb = 0
    $ _rival_prueba.ctb = max(1, ctb_delay(_heroe_prueba) // 2)
    $ b.turno = _heroe_prueba
    $ b.mensaje = "El Forastero espera tu primer movimiento."
    show screen battle_hud
    $ _turno_forastero = 1
    while True:
        label turno_prueba_forastero:
        $ _heroe_prueba.hp = asegurar_recursos("prota")[0]["hp"]
        $ b.auto = False
        call screen battle_menu(_heroe_prueba)
        $ _accion_forastero = _return
        if _accion_forastero == "objeto":
            call screen battle_item_menu(_heroe_prueba)
            if not item_combate_valido(_return):
                jump turno_prueba_forastero
            $ _accion_forastero = "pocion"
            if _return != "pocion":
                $ b.mensaje = "En esta prueba solo puedes usar una poción."
                jump turno_prueba_forastero
        elif _accion_forastero in ("magic", "combo"):
            $ b.mensaje = "Quiere comprobar tu decisión frente a él: atacar, defenderte, usar una poción o huir."
            jump turno_prueba_forastero
        elif _accion_forastero not in ("atacar", "defender", "huir"):
            jump turno_prueba_forastero
        if _accion_forastero == "huir":
            call finalizar_interfaz_prueba
            forastero "Qué decepción. No vales la pena."
            $ flags["forastero_partio"] = True
            $ actualizar_mision("don_sombra", objetivo="El forastero se marchó. La oportunidad se perdió.")
            $ diario_misiones_secundarias["don_sombra"]["estado"] = "cerrada"
            return
        if _turno_forastero >= 5:
            if _accion_forastero == "atacar":
                call finalizar_interfaz_prueba
                "Con apenas fuerzas para mantenerte de pie, vuelves a atacar."
                forastero "Interesante. Me agradas."
                $ flags["forastero_partio"] = True
                $ flags["sombra_prueba_superada"] = True
                $ sincronizar_rutas_don()
                call don_sombra
                forastero "Espero que cuando nos volvamos a ver seas mucho más fuerte."
                "El Forastero recoge el libro y se marcha."
                return
            if _accion_forastero == "pocion":
                $ inventario["pocion"] -= 1
                "Buscas una poción. La sombra te alcanza antes de que puedas beberla."
            else:
                "Intentas protegerte. Su magia atraviesa tu defensa."
            $ asegurar_recursos("prota")[0]["hp"] = 0
            call finalizar_interfaz_prueba
            jump game_over
        if _accion_forastero == "atacar":
            $ b.mensaje = "Tu arma lo alcanza. No deja ni una marca."
            $ registrar_reaccion(_rival_prueba, "fallo")
        elif _accion_forastero == "pocion":
            $ inventario["pocion"] -= 1
            $ asegurar_recursos("prota")[0]["hp"] = min(maximos_personaje("prota")[0], asegurar_recursos("prota")[0]["hp"] + recuperacion_objeto("pocion", maximos_personaje("prota")[0]))
            $ _heroe_prueba.hp = asegurar_recursos("prota")[0]["hp"]
            $ b.mensaje = "Bebes una poción. Él espera sin moverse."
        else:
            $ b.mensaje = "Levantas la guardia. El Forastero observa tu postura."
        $ renpy.pause(.45)
        if _turno_forastero == 1:
            $ b.mensaje = "Forastero: Te falta un poco más de odio. Si no atacas con la intención de matarme, no me harás daño."
        elif _turno_forastero == 2:
            $ b.mensaje = "Forastero: Supongo que sabes usar un arma, pero no sabes cómo herir a tu enemigo."
        elif _turno_forastero == 3:
            $ b.mensaje = "Forastero: Creo que esperaba demasiado de ti."
        else:
            $ asegurar_recursos("prota")[0]["hp"] = 1
            $ _heroe_prueba.hp = 1
            $ registrar_reaccion(_heroe_prueba, "critico")
            $ b.mensaje = "La magia de Sombra te atraviesa y caes de rodillas. Forastero: ¿Qué harás ahora? ¿Atacar o huir?"
        $ renpy.pause()
        $ _turno_forastero += 1
    return

image forastero_combate = Transform("images/sprites/forastero1.png", xzoom=-1)

label finalizar_interfaz_prueba:
    hide screen battle_hud
    $ party_activa[:] = _grupo_prueba_guardado
    $ combate_actual = None
    return
