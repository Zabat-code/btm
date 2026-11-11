# Barco, naufragio, curso de vuelo y viaje libre.
init 825 python:
    CAMPANA_PUERTOS = dict((k,v["muelle"]) for k,v in CAMPANA_CIUDADES.items())
    CAMPANA_PUERTOS["CID"] = "muelle_ciudadela"
    CAMPANA_NOMBRES_DESTINO = dict((k,v["nombre"]) for k,v in CAMPANA_CIUDADES.items())
    CAMPANA_NOMBRES_DESTINO.update(CID="Ciudadela",ALD="Aldenbrock",FINAL="Expedición al Continente Olvidado")

    def campana_destinos_barco():
        if store.barco_estado.get("estado") != "operativo":
            return []
        destinos = ["CID","BAL"]
        for clave,flag in (("ROV","rovena_ruta_abierta"),("WYN","wyndmere_ruta_abierta"),("EXT","extenia_ruta_abierta")):
            if store.flags.get(flag): destinos.append(clave)
        return [(c,CAMPANA_NOMBRES_DESTINO[c] + " · un día") for c in destinos if c != store.campana_puerto]

    def campana_destinos_avion():
        if not store.avion_estado.get("habilitado"):
            return []
        ciudad = campana_ciudad_actual()
        destinos = list(CAMPANA_CIUDADES) + ["CID","ALD"]
        if not store.final_estado.get("terminado"): destinos.append("FINAL")
        return [(c,CAMPANA_NOMBRES_DESTINO[c] + " · una tanda") for c in destinos if c != ciudad]

    def campana_aplicar_naufragio():
        if store.naufragio_estado:
            return False
        roster = list(campana_roster())
        perdidos = {}
        objetos_equipo = set(ARMAS_POR_NOMBRE.keys()) | {"espada_bandido","espada_militar","lanza_pesada","daga_oxidada","daga_fina","tridente_triton","guante_orco","arco_curvo","arco_centauro"}
        for item in list(store.inventario):
            cantidad = store.inventario[item]
            perdida = cantidad if item in objetos_equipo else cantidad//2 if item in ("pocion","eter","bateria","estimulante","antidoto") else 0
            if perdida:
                store.inventario[item] -= perdida
                perdidos[item] = perdida
        store.naufragio_estado = {"supervivientes":roster,"perdidos":perdidos,"armas_perdidas":list(store.armas_poseidas),"equipamiento_anterior":dict(store.armas_equipo),"oro_perdido":store.oro//5,"reunidos":[],"lugares":{}}
        store.oro -= store.naufragio_estado["oro_perdido"]
        store.armas_poseidas[:] = []
        store.armas_equipo.clear()
        store.arma_elegida = "manolimpia"
        # Maestrías y documentos se conservan; se perdió equipo, no aprendizaje.
        lugares = ("qaz_costa","qaz_puesto","qaz_boticaria")
        for i,pid in enumerate(roster):
            lugar = lugares[i%len(lugares)]
            store.naufragio_estado["lugares"][pid] = lugar
            campana_estado_personaje(pid,"retenido" if lugar == "qaz_puesto" else "disperso","Naufragio",lugar)
        campana_estado_personaje("gorrak","muerto","Sacrificio durante el naufragio")
        store.barco_estado["estado"] = "destruido"
        store.flags["barco_operativo"] = False
        store.flags["gorrak_muerto"] = True
        campana_recuperar("prota",.60)
        return True

label campana_embarcar:
    if barco_estado.get("estado") != "operativo":
        "El barco ya no está disponible."
        return
    $ _camp_ciudad = campana_ciudad_actual()
    $ campana_puerto = _camp_ciudad if _camp_ciudad in CAMPANA_PUERTOS else "CID"
    $ campana_ir("barco_proa")
    return

label campana_desembarcar:
    $ campana_ir(CAMPANA_PUERTOS[campana_puerto])
    return

label campana_viaje_barco:
    call screen campana_lista_opciones("Elegir puerto · un día de viaje",campana_destinos_barco())
    $ _camp_destino_barco = _return
    if _camp_destino_barco not in [c for c,t in campana_destinos_barco()]:
        return
    $ _camp_nombre_destino = CAMPANA_NOMBRES_DESTINO[_camp_destino_barco]
    menu:
        "Navegar a [_camp_nombre_destino] · un día":
            pass
        "Seguir en este puerto":
            return
    scene bg_barco_proa
    $ audio_scene_start("sea_voyage")
    maese_ferro "Amarren las bolsas. No necesito probar que flotan."
    gorrak "Cada cual tiene un turno. Si una cuerda se mueve, avisen antes de discutir quién la ató."
    call ladrones_piratas
    if not _return:
        $ audio_scene_end()
        return
    call campana_charla_barco
    if barco_estado.get("viajes",0)>0 and renpy.random.random()<.25:
        "Ferro señala una estela que se acerca a la cubierta. Algo golpea el casco."
        maese_ferro "¡Apártenlo de los amarres!"
        call iniciar_batalla([crear_enemigo_db("triton_costero",20)],"bg_barco_combate")
        if not _return:
            $ audio_scene_end()
            return
    python:
        for _tanda in range(3): avanzar_bloque()
        barco_estado["viajes"] += 1
        campana_puerto = _camp_destino_barco
        campana_ir(CAMPANA_PUERTOS[_camp_destino_barco])
    "Tras un día de navegación, el grupo llega a [_camp_nombre_destino]."
    $ audio_scene_end()
    $ renpy.save("auto-1")
    return

label campana_charla_barco:
    call convivencia_momento("barco")
    if _return:
        return
    $ _camp_charla = next((p for p in campana_presentes() if ("charla_mar_"+p) not in campana_escenas),None)
    if _camp_charla == "mira":
        mira "Con ese movimiento no puedo medir una dosis. Voy a terminar inventando la medicina por aproximación."
        p "¿Quieres subir un momento?"
        mira "Sí. Y después tú sostienes los frascos. El mar ya está poniendo bastante de su parte."
    elif _camp_charla == "dorian":
        dorian "Cuando era pequeño juré que me iría en un barco. En mi plan no había nadie vomitando junto a mí."
        p "En tus planes siempre falta alguna parte."
        dorian "Los hago más cortos para que los entiendas."
    elif _camp_charla == "wren":
        wren "Por primera vez hay suficiente espacio para que alguien duerma sin apoyarse en mi bolsa."
        p "Podrías probarlo tú."
        wren "Estoy considerando esa teoría. No la arruines hablando."
    elif _camp_charla == "theron":
        theron "El nudo tiene una distribución de tensión bastante elegante."
        maese_ferro "Vuelve a hacerlo. El elegante se soltó."
        theron "Una observación útil, aunque pudo formularla con más cuidado."
    elif _camp_charla == "elyra":
        elyra "La costa se ve distinta cuando no estás buscando una salida por ella."
        p "¿Te gusta?"
        elyra "Muchísimo. Todavía no decido si me gusta el camarote. Roncas con vocación."
    elif _camp_charla == "sable":
        sable "Gorrak lleva media hora sin nombrar al público."
        p "¿Eso te preocupa?"
        sable "No. Me cae bastante mejor así. No se lo digas."
    else:
        maese_ferro "Si no hay nada que revisar, mira el horizonte. Descansar también forma parte del trabajo."
    if _camp_charla:
        $ campana_cerrar_escena("charla_mar_"+_camp_charla)
    return

label campana_temporal:
    if campana_etapa != "persecucion":
        return
    menu:
        "Partir por el rumbo observado hacia el Pacífico":
            pass
        "Revisar el grupo primero":
            return
    scene bg_barco_proa
    "El dirigible se pierde mucho antes de que desaparezca la costa. Ferro conserva su rumbo general y los diarios permanecen en una bolsa de emergencia."
    maese_ferro "El temporal está creciendo. Ajusten la carga y dejen libre la salida de los camarotes."
    menu:
        "Ayudar a preparar los flotadores":
            "[player_name!q] pasa los amarres a quienes están junto a la borda."
        "Asegurar la bolsa de documentos y las provisiones":
            "[player_name!q] fija la bolsa al equipaje de emergencia y despeja el pasillo."
    scene bg_barco_combate
    "La vela revienta. Una ola atraviesa la cubierta y la pasarela se atasca entre dos tablas partidas."
    gorrak "¡Ferro, llévalos por ese lado!"
    "Gorrak tira del cabo que mantiene abierto el paso. El grupo cruza hacia los flotadores mientras el casco empieza a separarse."
    p "¡Gorrak, ven!"
    gorrak "¡Sigue!"
    "La siguiente ola golpea la cubierta. El cabo desaparece bajo las tablas y Gorrak cae con ellas."
    scene black
    "El mar borra las voces."
    $ campana_aplicar_naufragio()
    $ avanzar_hasta_manana()
    $ campana_ir("qaz_costa")
    scene bg_playa_ballenar
    "[player_name!q] despierta entre restos del barco. La bolsa de documentos está a su lado; las armas y buena parte de la carga se perdieron."
    "Una patrulla se acerca. Sus palabras no se parecen a ninguna de las lenguas que has oído. Un aparato repite una versión que sí puedes comprender."
    "—No te levantes todavía. Estamos recogiendo a los demás."
    "Ferro está con la patrulla. Tiene un brazo vendado y señala los restos que todavía llegan a la orilla."
    maese_ferro "Gorrak nos dejó pasar. No voy a gastar esa oportunidad dejando a nadie sin buscar."
    $ campana_cerrar_escena("naufragio")
    $ agregar_diario("El barco naufragó en el Pacífico. Gorrak murió manteniendo abierto el paso de evacuación. Perdimos las armas, equipo de combate, la mitad de consumibles comunes y una quinta parte del oro; documentos, tomos, objetos de misión y maestrías se conservaron.")
    $ campana_fijar_etapa("quazelia_reunion")
    $ renpy.save("campana-naufragio")
    return

label campana_reunir_companeros:
    $ _camp_en_lugar = [p for p,l in naufragio_estado.get("lugares",{}).items() if l == current_node and p not in naufragio_estado.get("reunidos",[])]
    if not _camp_en_lugar:
        "La patrulla confirma que no quedan compañeros del grupo en este lugar."
        return
    if current_node == "qaz_puesto":
        "El guardia compara los nombres con el registro de la patrulla. El traductor permite explicar que viajaban juntos."
        "—Estaban retenidos mientras averiguábamos qué ocurrió. Ya pueden reunirse."
    elif current_node == "qaz_boticaria":
        "Los rescatados están recibiendo atención. Reconocen a [player_name!q] antes de que el traductor termine la pregunta."
    else:
        "La patrulla señala un refugio improvisado entre las rocas. Los compañeros encontrados allí han pasado la noche juntos."
    python:
        for _pid in _camp_en_lugar:
            if campana_vivo(_pid):
                campana_estado_personaje(_pid,"disponible","Reunido en Quazelia")
                campana_recuperar(_pid,.70)
                naufragio_estado["reunidos"].append(_pid)
                if len(party_activa)<MAX_PARTY_SIZE: activar_companero(_pid)
    $ _camp_reunidos_nombres = ", ".join(nombre_personaje(p) for p in _camp_en_lugar)
    "[_camp_reunidos_nombres] vuelven al grupo."
    return

label campana_contacto_quazelia:
    $ _camp_faltan = [p for p in naufragio_estado.get("supervivientes",[]) if campana_vivo(p) and p not in naufragio_estado.get("reunidos",[])]
    if _camp_faltan:
        "La oficina indica los puntos de atención: costa, puesto de acogida y boticaria. Primero hay que reunir a quienes faltan."
        return
    scene bg_quazelia
    enlace_quazelia "El traductor no vuelve ciertas las palabras. Díganme qué pasó y qué pueden mostrar."
    p "Alguien secuestró a una sanadora. Estos diarios explican por qué necesita regresar al lugar de una antigua batalla. Vimos partir su dirigible antes de salir de Extenia."
    enlace_quazelia "Necesito comparar esos registros con el rumbo. Mientras tanto les daremos equipo de campo. Nadie debe salir a buscar a los suyos sin lo necesario."
    ivo "La grúa está en el hangar. Si hay algo que mover, primero despejamos el paso."
    lia_quazelia "Los sanadores que buscan no siempre llegan sanos. A veces llegan con la magia a medio deshacer."
    python:
        for _arma in ("corte","punzante","mazas","impacto","proyectil"):
            if _arma not in armas_poseidas: armas_poseidas.append(_arma)
        campana_recuperar("prota")
    $ campana_cerrar_escena("contacto_quazelia",objetos={"pocion":3,"eter":2,"bateria":1})
    $ campana_fijar_etapa("quazelia_prueba")
    return

label campana_pruebas_quazelia:
    if "pruebas_quazelia" in campana_escenas:
        "El hangar espera al grupo para la prueba de coordinación."
        return
    enlace_quazelia "La tierra baldía de estos mapas coincide con el rumbo y con el lugar que describen los diarios. Ustedes lo llaman Continente Olvidado."
    p "Entonces sabemos adónde fue."
    enlace_quazelia "Sabemos adónde parece haber ido. Ayudarles requiere algo más que un relato. Ree quiere ver cómo trabajan juntos."
    $ flags["quazelia_pruebas_presentadas"] = True
    $ campana_cerrar_escena("pruebas_quazelia")
    return

label campana_prueba_hangar:
    if not flags.get("quazelia_pruebas_presentadas"):
        "La coordinadora debe revisar los diarios y el rumbo antes de autorizar la prueba."
        return
    scene bg_quazelia
    ree "Una grúa se quedó detenida sobre una línea de paso. No quiero que adivinen cómo arreglarla. Quiero que me digan qué harían primero."
    menu:
        "Despejar el paso y preguntar al técnico cómo cortar la alimentación":
            ree "Bien. Pueden necesitar información sin dejar de tomar decisiones."
        "Tirar del brazo de la grúa para apartarla":
            ree "¿Con gente debajo? Primero despejen el paso. Después preguntamos cómo detenerla. Vuelvan a mirar."
            "El grupo despeja la línea y sigue las instrucciones del técnico."
    "La grúa baja sobre sus apoyos. Cada integrante avisa cuando termina su tarea, antes de que el siguiente mueva nada."
    enlace_quazelia "Eso sí podemos evaluar. Tendrán ayuda para el viaje y una brújula. Aprenderán a usar el avión antes de salir."
    $ inventario["brujula_quazelia"] = 1
    $ quazelia_curso["inicio"] = dia
    $ campana_cerrar_escena("prueba_quazelia",experiencia=3500,oro=60)
    $ campana_fijar_etapa("quazelia_curso")
    return

label campana_leccion_vuelo:
    if campana_etapa != "quazelia_curso":
        return
    if dia in quazelia_curso["dias"]:
        ree "La lección de hoy ya terminó. Descansa; mañana seguimos."
        return
    if bloque != "tarde":
        "El curso se imparte por la tarde."
        menu:
            "Esperar hasta la próxima clase":
                if bloque == "noche":
                    $ avanzar_hasta_manana()
                $ avanzar_bloque()
            "Volver después":
                return
    $ _camp_leccion = len(quazelia_curso["dias"]) + 1
    scene bg_quazelia
    if _camp_leccion == 1:
        ree "Hoy: controles y salida segura. Si algo no responde, avisen antes de intentar compensarlo."
    elif _camp_leccion == 2:
        ree "El horizonte ayuda tanto como los instrumentos. Míralos por turnos, no olvides uno por el otro."
    elif _camp_leccion == 3:
        ree "La brújula orienta. No decide la altura ni el lugar donde vas a aterrizar."
    elif _camp_leccion == 4:
        ree "Hoy practicamos giros y aproximación. Dar otra vuelta es mejor que forzar una entrada."
    elif _camp_leccion == 5:
        ree "Si cambia el tiempo, conserva una salida. El destino puede esperar más que una máquina dañada."
    elif _camp_leccion == 6:
        ree "Preparación de ruta. Revisa quién viaja, las provisiones y dónde vas a dejar el avión."
    else:
        ree "Última tarde. Despegue, ruta y regreso. Esta vez tú das las instrucciones."
    p "Controles revisados. Ruta preparada. Confirmo que podemos salir."
    if campana_disponible("theron"):
        if _camp_leccion <= 4:
            call theron_quazelia_dia(_camp_leccion)
        elif _camp_leccion == 5:
            theron "El mecanismo canaliza energía. Mis notas trataban cada pieza como un recipiente. Eso explica por qué mis predicciones fallaban."
        elif _camp_leccion == 6:
            theron "He dejado los cálculos terminados antes de subir. Puede anotarlo como un avance personal."
            ree "Lo anoté cuando miraste la pista."
        else:
            theron "Quiero pilotar en el próximo viaje."
            p "Adelante. Si necesitas relevo, yo también aprendí."
    $ quazelia_curso["dias"].append(dia)
    $ avanzar_bloque()
    $ campana_recuperar("prota")
    if len(quazelia_curso["dias"]) >= 7:
        $ avion_estado.update(habilitado=True,kael_piloto=True,theron_piloto=campana_disponible("theron"),dia_obtencion=dia,ruta_directa_ysolda=True,salio_del_continente=False)
        if campana_disponible("theron"):
            call theron_etapa4
        ree "Ya pueden usar el avión. Cada plaza autorizada tiene un lugar de llegada; el Continente Olvidado requiere preparar una expedición."
        $ campana_cerrar_escena("curso_vuelo",experiencia=4000)
        $ campana_fijar_etapa("mundo_abierto")
    else:
        $ _camp_completadas = len(quazelia_curso["dias"])
        "Lecciones completadas: [_camp_completadas]/7. La próxima será otra tarde."
    $ renpy.save("auto-1")
    return

label campana_viaje_avion:
    call screen campana_lista_opciones("Elegir destino · una tanda de viaje",campana_destinos_avion())
    $ _camp_destino_avion = _return
    if _camp_destino_avion not in [c for c,t in campana_destinos_avion()]:
        return
    $ _camp_nombre_vuelo = CAMPANA_NOMBRES_DESTINO[_camp_destino_avion]
    if _camp_destino_avion == "FINAL":
        menu:
            "Preparar la expedición al Continente Olvidado":
                $ renpy.save("antes-expedicion")
            "Resolver otros asuntos primero":
                return
    else:
        menu:
            "Volar a [_camp_nombre_vuelo] · una tanda":
                pass
            "Quedarse aquí":
                return
    $ campana_registrar_vuelo(_camp_destino_avion)
    $ audio_scene_start("flight_horizon")
    if campana_disponible("theron") and avion_estado.get("theron_piloto"):
        theron "Ruta comprobada. Si cambio algo, te aviso antes de hacerlo."
    else:
        p "Ruta comprobada. Vamos a [_camp_nombre_vuelo]."
    call convivencia_momento("avion")
    $ avanzar_bloque()
    if _camp_destino_avion == "CID":
        $ campana_ir("ciudadela_plaza")
    elif _camp_destino_avion == "ALD":
        $ campana_ir("plaza_aldenbrock")
    elif _camp_destino_avion == "FINAL":
        $ campana_ir("fin_llegada")
        $ campana_fijar_etapa("continente_final")
    else:
        $ campana_ir(CAMPANA_CIUDADES[_camp_destino_avion]["plaza"])
    if _camp_destino_avion != "FINAL" and campana_etapa == "continente_final":
        $ campana_fijar_etapa("mundo_abierto")
    $ audio_scene_end()
    $ renpy.save("auto-1")
    return
