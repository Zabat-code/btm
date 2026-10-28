default coliseo_pruebas_ganadas = []

init python:
    def iniciar_mision_alraune():
        if store.flags.get("wren_medicina_preparada") or not mision_wren_disponible():
            return
        store.flags["mision_alraune"] = True
        if "wren_alraune" in store.diario_misiones_secundarias:
            return
        iniciar_mision("wren_alraune", "Las raíces del sendero", "Wren quiere investigar una planta que crece cerca de los rastros de monstruos.", "Gana tres combates contra clases diferentes de monstruos en el sendero de Karmilla. Después busca el brote con Wren.", "0/3 clases de monstruos")

    def iniciar_mision_theron():
        if store.flags.get("theron_desbloqueado"):
            return
        store.flags["mision_occam"] = True
        if "theron_occam" in store.diario_misiones_secundarias:
            return
        iniciar_mision("theron_occam", "La autoría de Theron", "Theron quiere demostrar que Occam se apropió de su investigación.", "Ve al monasterio y busca el diario de Occam con Theron.", "Diario pendiente")

    def acciones_arcos_nodo(nodo):
        acciones = []
        if nodo == "sendero_karmilla":
            if store.flags.get("mision_alraune") and not store.flags.get("wren_medicina_preparada") and not store.flags.get("wren_dos_alraunes") and len(store.flags.get("wren_especies", [])) >= 3:
                acciones.append(("Buscar la Alraune con Wren", "wren_cazar_alraune"))
            if store.flags.get("mision_occam_documentos") and not store.flags.get("theron_codice_obtenido"):
                acciones.append(("Buscar el códice con Theron", "theron_buscar_codice"))
        if nodo == "biblioteca" and store.flags.get("mision_occam") and not store.flags.get("acceso_monasterio"):
            acciones.append(("Preparar la solicitud al monasterio", "solicitud_monasterio"))
        if nodo == "monasterio_eruditos":
            if store.flags.get("mision_occam") and not store.flags.get("mision_occam_documentos"):
                acciones.append(("Buscar el diario con Theron", "theron_buscar_diario"))
            elif store.flags.get("theron_codice_obtenido") and not store.flags.get("theron_desbloqueado"):
                acciones.append(("Presentar las pruebas a Occam", "theron_presentar_pruebas"))
        if nodo == "coliseo":
            acciones.append(("Pruebas y exhibiciones del Coliseo", "eventos_coliseo"))
            if store.flags.get("mision_coliseo") and not store.flags.get("sable_reclutada") and store.bloque == "mañana":
                acciones.append(("Desafiar a Sable", "coliseo_pelea"))
        return acciones

    def equipo_temporal_arco(pid):
        # Garantiza la presencia del personaje de la misión sin reclutarlo.
        anterior = (list(store.party_activa), list(store.party_reserva))
        if pid not in store.party_activa:
            store.party_activa[:] = store.party_activa[:1] + [pid]
        return anterior

    def restaurar_equipo_arco(anterior):
        store.party_activa[:] = anterior[0]
        store.party_reserva[:] = anterior[1]

label dialogo_wren:
    if caidos.get("wren",0):
        wren "Primero necesito recuperarme. No voy a cobrarte un contrato que todavía no puedo cumplir. Vamos al templo."
        return
    if flags.get("wren_reclutada", False):
        wren "Si vas a quedarte mirando, por lo menos pásame la venda limpia."
        menu:
            "¿Seguimos buscando plantas?" if mision_wren_disponible() and not flags.get("wren_medicina_preparada", False):
                $ iniciar_mision_alraune()
                wren "En el sendero. Observemos tres clases distintas de monstruos; sus rastros nos llevarán al brote que busco."
            "Traje la esencia" if flags.get("wren_dos_alraunes", False) and esencia_disponible_wren() > 0:
                call wren_preparar_medicina
            "¿Cómo va tu hermano?" if flags.get("wren_habla_ralf", False):
                wren "Ralf sigue haciendo preguntas incluso cuando le falta el aire. Prefiero eso a que deje de hacerlas."
                wren "No necesitaba promesas. Necesitaba a alguien que fuera conmigo y volviera."
            "¿Por qué guardas los objetos raros?":
                wren "Porque sé distinguir un ingrediente de una piedra bonita. Los ingredientes raros del botín van a mi bolsa. Tus documentos, armas de misión y recompensas de encargos siguen siendo tuyos."
            "¿Cuánto descansas?" if not flags.get("wren_descanso", False):
                $ flags["wren_descanso"] = True
                wren "¿Descansar? Eso es lo que hago entre contratos."
                "Wren guarda sus herramientas. No las ordena bien."
                wren "No estoy cansada. Estoy... eficientemente agotada."
                p "¿Eso es una metáfora?"
                wren "Es una diagnosis. Puedo curar la herida; el agotamiento crónico no tiene cura conocida."
                "Dice el chiste sin sonrisa. O quizá con media sonrisa."
                wren "Si te preocupa, hazme un favor: no me des más trabajo del que ya tengo. Esa es la única ayuda que acepto."
                $ modificar_afinidad("wren", 3)
            "¿Qué no soportas?" if not flags.get("wren_no_soportas", False):
                $ flags["wren_no_soportas"] = True
                wren "¿Qué no soporto? La gente que no se deja curar."
                wren "Llevo años poniendo vendas en quienes no vuelven al siguiente día porque decidieron que el dolor era más importante que la vida."
                p "¿Y eso te enoja?"
                wren "No me enoja. Me cansa."
                "Se limpia las manos con un paño."
                wren "Puedo curar la herida. La estupidez no tiene cura. Y la estupidez repetida... tampoco."
                wren "Si vas a hacer algo estúpido, al menos ten la decencia de decírmelo antes. Para saber dónde poner la venda."
                $ modificar_afinidad("wren", 3)
            "¿Por qué te hiciste curandera?" if not flags.get("wren_curandera_motivo", False):
                $ flags["wren_curandera_motivo"] = True
                wren "Porque alguien tenía que hacerlo."
                "No da más detalles. Wren no explica sus cicatrices."
                wren "Mis padres murieron. Yo sobreviví. Y decidí que la próxima vez, yo pondría la venda."
                p "¿La próxima vez?"
                wren "No te preocupes. No estoy pensando en 'la próxima vez'. Estoy pensando en ahora."
                "Pero mira la bolsa de medicinas cuando dice eso. Y la bolsa está llena."
                wren "Ralf necesita tratamiento. El grupo necesita curación. Y yo necesito que ambos mejoren. En ese orden."
                $ modificar_afinidad("wren", 4)
            "Luego hablamos":
                pass
        return
    $ _contratos_hechos = flags.get("wren_contrataciones", 0)
    if flags.get("wren_combates_restantes", 0):
        $ _restantes_wren = flags["wren_combates_restantes"]
        wren "Quedan [_restantes_wren] peleas. El contrato sigue vigente aunque esperes hasta mañana."
        return
    if _contratos_hechos == 0:
        wren "¿Qué? Si necesitas una curandera, cuesta cincuenta monedas. Cuatro peleas. No soy tu guía ni tu amiga."
    elif _contratos_hechos == 1:
        wren "Volviste. Bien. Cincuenta monedas, cuatro peleas. Esta vez trae las vendas donde pueda encontrarlas."
    else:
        wren "Guardé una bolsa de suministros. Por si venías. No hagas de eso una conversación. Las condiciones son las mismas."
    menu:
        "Contratarla · 50 monedas · 4 combates" if oro >= 50:
            $ contratar_wren()
            wren "Listo. Voy en el grupo activo. Los que cedan su lugar seguirán disponibles."
        "[[INT 6] Ayudarte a ordenar los casos" if intelecto >= 6 and not flags.get("wren_ayuda_registro", False):
            $ flags["wren_ayuda_registro"] = True
            p "Puedo ordenar esas fichas por urgencia."
            wren "Si no confundes urgente con ruidoso, empieza por esa pila."
            $ modificar_afinidad("wren", 2)
        "No tengo cincuenta monedas" if oro < 50:
            wren "Entonces consigue un encargo con Irene. Cobra, y después hablamos."
        "Nos vemos":
            wren "Sí. Cuidado con cómo cierras la puerta."
    return

label wren_cazar_alraune:
    if not flags.get("mision_alraune") or flags.get("wren_dos_alraunes") or len(flags.get("wren_especies", [])) < 3:
        return
    $ _equipo_alraune = equipo_temporal_arco("wren")
    wren "Tres rastros distintos y las raíces siempre alrededor de la misma humedad. Ahí. No hay una: hay dos."
    call iniciar_batalla([crear_enemigo_db("alraune_medicinal"), crear_enemigo_db("alraune_medicinal")], "bg_bosque_gris")
    $ _victoria_alraune = _return
    $ restaurar_equipo_arco(_equipo_alraune)
    if _victoria_alraune:
        $ flags["wren_dos_alraunes"] = True
        $ flags["wren_habla_ralf"] = True
        if esencia_disponible_wren() == 0:
            $ agregar_item_limitado("planta_alraune",1)
        wren "La necesito para mi hermano. Se llama Ralf."
        "Wren limpia la tierra del frasco. Esta vez no busca una frase para cerrar la conversación."
        wren "No te lo dije antes porque no quería que me contrataras por lástima. Hay días en los que le cuesta respirar. Esta esencia puede ayudarlo."
        $ actualizar_mision("wren_alraune", prosa="Tras encontrar dos Alraunes, Wren nos habló de Ralf y de su tratamiento.", objetivo="Habla con Wren para preparar la medicina.", progreso="Esencia obtenida")
    return

label wren_preparar_medicina:
    if flags.get("wren_medicina_preparada") or esencia_disponible_wren() < 1:
        return
    $ audio_scene_start("wren_treatment")
    $ consumir_esencia_wren()
    wren "Primero la dilución. Si nos pasamos, el remedio sería otro problema."
    "Wren mezcla la esencia con cuidado y guarda el preparado en un frasco pequeño."
    wren feliz "No va a curarlo de golpe. Pero ahora podemos avanzar con el tratamiento. Gracias."
    $ flags["wren_medicina_preparada"] = True
    $ completar_mision("wren_alraune", "Conseguimos la esencia de Alraune y Wren preparó la medicina para Ralf.")
    $ modificar_afinidad("wren", 5)
    $ audio_scene_end()
    return

label theron_buscar_diario:
    if not flags.get("mision_occam") or flags.get("mision_occam_documentos"):
        return
    if "theron_occam" not in diario_misiones_secundarias:
        $ iniciar_mision_theron()
    theron "Mi índice de experimentos señala este archivo. Revisa las fechas; yo buscaré las notas del método."
    "Entre los registros del monasterio encuentras un diario con correcciones de dos manos distintas."
    $ agregar_item_limitado("diario_occam", 1)
    $ flags["mision_occam_documentos"] = True
    theron "Está codificado. Necesitamos el códice que quedó en las ruinas del sendero. Ahora sí, voy contigo."
    $ arc_stage["theron"] = max(arc_stage.get("theron", 0), 1)
    $ actualizar_mision("theron_occam", objetivo="Busca el códice con Theron en el sendero de Karmilla.", progreso="Diario obtenido")
    return

label theron_buscar_codice:
    if not flags.get("mision_occam_documentos") or flags.get("theron_codice_obtenido"):
        return
    $ _equipo_codice = equipo_temporal_arco("theron")
    theron "El códice está dentro. Ese guardián no parece interesado en prestárnoslo."
    call iniciar_batalla([crear_enemigo_db("guardian_codice")], "bg_bosque_gris")
    $ _victoria_codice = _return
    $ restaurar_equipo_arco(_equipo_codice)
    if _victoria_codice:
        $ agregar_item_limitado("codice_theron", 1)
        $ flags["theron_codice_obtenido"] = True
        $ arc_stage["theron"] = max(arc_stage.get("theron", 0), 2)
        theron feliz "Fecha, método y resultados. Ahora podemos demostrar de quién era la investigación."
        $ actualizar_mision("theron_occam", objetivo="Presenta las pruebas a Occam en el monasterio.", progreso="Códice obtenido")
    return

label theron_presentar_pruebas:
    if not flags.get("theron_codice_obtenido") or flags.get("theron_desbloqueado"):
        return
    theron "Las notas originales están fechadas. El método es mío; las correcciones posteriores son suyas."
    occam "Demostrar la autoría no te autoriza a llevarte documentos del monasterio."
    theron enojado "No cambia lo que dicen."
    call theron_etapa3
    $ flags["theron_desbloqueado"] = True
    $ completar_mision("theron_occam", "Buscamos el diario, recuperamos el códice y presentamos las pruebas. Theron está disponible para unirse si se lo propongo.")
    return

label eventos_coliseo:
    scene bg_coliseo
    "El encargado anuncia pruebas de aspirantes y exhibiciones. Los combates terminan cuando uno de los participantes se rinde."
    menu:
        # Nivel 1: 1 novato
        "Exhibición: 1 novato · 10 monedas":
            $ _evento_arena = "novato1"
            $ _enemigos_arena = [crear_enemigo_db("arena_novato")]
            $ _paga_arena = 10
        # Nivel 2: 3 novatos
        "Exhibición: 3 novatos · 20 monedas" if "novato1" in coliseo_pruebas_ganadas:
            $ _evento_arena = "novatos3"
            $ _enemigos_arena = [crear_enemigo_db("arena_novato") for _ in range(3)]
            $ _paga_arena = 20
        # Nivel 3: 2 guerreros
        "Exhibición: 2 guerreros · 30 monedas" if "novatos3" in coliseo_pruebas_ganadas:
            $ _evento_arena = "guerreros2"
            $ _enemigos_arena = [crear_enemigo_db("arena_guerrero") for _ in range(2)]
            $ _paga_arena = 30
        # Nivel 4: 3 guerreros
        "Exhibición: 3 guerreros · 40 monedas" if "guerreros2" in coliseo_pruebas_ganadas:
            $ _evento_arena = "guerreros3"
            $ _enemigos_arena = [crear_enemigo_db("arena_guerrero") for _ in range(3)]
            $ _paga_arena = 40
        # Nivel 5: Gorrak
        "[etiqueta_exhibicion_gorrak()]" if "guerreros3" in coliseo_pruebas_ganadas:
            $ _evento_arena = "gorrak"
            $ _enemigos_arena = [enemigo_gorrak_revancha()]
            $ _paga_arena = 50
        # Nivel 6+: Sub-befes
        "Exhibición: Sirena Matriarca · 60 monedas" if "gorrak" in coliseo_pruebas_ganadas:
            $ _evento_arena = "sirena"
            $ _enemigos_arena = [crear_enemigo_db("sirena_matriarca")]
            $ _paga_arena = 60
        "Exhibición: Cíclope Acorazado · 70 monedas" if "gorrak" in coliseo_pruebas_ganadas:
            $ _evento_arena = "ciclope"
            $ _enemigos_arena = [crear_enemigo_db("ciclope_acorazado")]
            $ _paga_arena = 70
        "Exhibición: Mantícora Alfa · 80 monedas" if "gorrak" in coliseo_pruebas_ganadas:
            $ _evento_arena = "manticora"
            $ _enemigos_arena = [crear_enemigo_db("manticora_alfa")]
            $ _paga_arena = 80
        "Desafiar a Sable" if flags.get("mision_coliseo") and not flags.get("sable_reclutada") and bloque == "mañana":
            call coliseo_pelea(desde_bastian=True)
            return
        "Volver":
            return
    $ iniciar_mision("coliseo_" + _evento_arena, "Coliseo: " + _evento_arena.replace("_", " ").title(), "Una prueba pública sin combate mortal.", "Gana el combate de exhibición.")
    call iniciar_batalla(_enemigos_arena, "bg_coliseo", True)
    if _return:
        if _evento_arena == "gorrak":
            $ registrar_victoria_gorrak()
        if _evento_arena not in coliseo_pruebas_ganadas:
            $ coliseo_pruebas_ganadas.append(_evento_arena)
        $ completar_mision("coliseo_" + _evento_arena, "Superé la prueba y recibí su premio.")
        $ registrar_recompensa("Prueba del Coliseo", oro=_paga_arena)
        "El público celebra la victoria. El encargado registra el resultado y entrega el premio."
    return
