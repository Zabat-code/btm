# Desarrollo posterior a la demo: historias V2 y vecinos con marcadores.
default historias_postdemo_estado = {"version":1,"arcos":{},"visitas":{},"trio":{}}

init 850 python:
    import json as _historias_json
    import hashlib as _historias_hash
    import functools as _historias_func
    from historias_ciudades import (migrar_estado as historias_migrar_datos,
        progreso_arco, pendientes_nodo, requisitos_cumplidos,
        avanzar_escena, marcar_recompensa, validar_historias)
    from nombres_regionales import migrar_nombres_diario
    with renpy.file("data/historias_postdemo.json") as _historias_archivo:
        HISTORIAS_POSTDEMO = _historias_json.load(_historias_archivo)
    PERSONAJES_POSTDEMO = HISTORIAS_POSTDEMO["personajes"]
    ARCOS_CIUDADES = HISTORIAS_POSTDEMO["arcos"]
    validar_historias(HISTORIAS_POSTDEMO,CAMPANA_MUNDO,
        [k for k,v in vars(store).items() if isinstance(v,renpy.character.ADVCharacter)])
    for _pid, _ficha in PERSONAJES_POSTDEMO.items():
        _color = "#" + _historias_hash.sha256(_pid.encode()).hexdigest()[:6]
        _sprite = "images/dev_placeholders/personajes/dev_ph_" + _pid + ".webp"
        renpy.image(_pid + "1", _sprite)
        setattr(store,_pid,Character(_ficha["nombre"],color="#eee2cc",
            what_outlines=[(1,_color,0,0)],
            callback=_historias_func.partial(mostrar_interlocutor,_pid)))
        NODOS_POR_NPC[_pid] = _ficha["nodo"]
    _historias_nombre_anterior = nombre_personaje
    def nombre_personaje(pid):
        if pid in PERSONAJES_POSTDEMO:
            return PERSONAJES_POSTDEMO[pid]["nombre"]
        return _historias_nombre_anterior(pid)
    for _nid, _pids in HISTORIAS_POSTDEMO["reparto"].items():
        NODOS[_nid]["npcs"] = list(dict.fromkeys(NODOS[_nid].get("npcs",[]) + _pids))

    def historias_migrar():
        store.historias_postdemo_estado = historias_migrar_datos(store.historias_postdemo_estado,ARCOS_CIUDADES)
        store.diario_misiones_secundarias, store.DIARIO_EVENTOS = migrar_nombres_diario(
            store.diario_misiones_secundarias, store.DIARIO_EVENTOS, HISTORIAS_POSTDEMO)
    config.after_load_callbacks.append(historias_migrar)

    def historias_condiciones():
        orden = CAMPANA_ORDEN.index(store.campana_etapa)
        return {"wren_disponible":campana_disponible("wren"),
            "ralf_rovena":store.flags.get("ralf_traslado_rovena",False) and store.flags.get("ralf_vivo",True),
            "sable_familia":campana_disponible("sable") and store.arc_stage.get("sable",0)>=3,
            "ext_retorno":store.avion_estado.get("habilitado",False) and store.flags.get("rey_derrotado",False),
            "qaz_acogida":orden>=CAMPANA_ORDEN.index("quazelia_prueba")}

    def historias_pendientes(nodo=None):
        if not campana_activa(): return []
        return pendientes_nodo(HISTORIAS_POSTDEMO,store.historias_postdemo_estado,
            nodo or store.current_node,historias_condiciones())

    def historias_objetivo(mid):
        arco = ARCOS_CIUDADES[mid]
        paso = progreso_arco(store.historias_postdemo_estado,mid)["paso"]
        if paso >= len(arco["escenas"]): return "Completada"
        nodo = arco["escenas"][paso]["nodo"]
        texto = "Visita «%s» · Encuentro %d de %d." % (MAPA_NOMBRE[nodo],paso+1,len(arco["escenas"]))
        if not requisitos_cumplidos(arco,store.historias_postdemo_estado,ARCOS_CIUDADES,historias_condiciones()):
            texto += " Antes falta completar un encuentro personal previo o recuperar al participante."
        return texto

    def historias_revisitas_npc(npc):
        if not campana_activa(): return []
        return [mid for mid,a in ARCOS_CIUDADES.items() if npc in a["foco"]
            and progreso_arco(store.historias_postdemo_estado,mid)["paso"] == len(a["escenas"])
            and requisitos_cumplidos(a,store.historias_postdemo_estado,ARCOS_CIUDADES,historias_condiciones())]

    def historias_registrar_paso(mid,paso,eleccion=None,encuentro=False):
        arco = ARCOS_CIUDADES[mid]
        store.historias_postdemo_estado = avanzar_escena(store.historias_postdemo_estado,
            mid,paso,arco,eleccion,encuentro)
        if mid not in store.diario_misiones_secundarias:
            iniciar_mision(mid,arco["titulo"],arco["prosa"],historias_objetivo(mid))
        avance = progreso_arco(store.historias_postdemo_estado,mid)["paso"]
        if avance == len(arco["escenas"]):
            store.historias_postdemo_estado,_entregar = marcar_recompensa(store.historias_postdemo_estado,mid,arco)
            if _entregar:
                objetos = {"pocion":1} if mid in ("BAL-02","QAZ-03") else {"tela_gruesa":1} if mid == "QAZ-05" else {}
                registrar_recompensa(arco["titulo"],oro=arco["oro"],experiencia=arco["experiencia"],objetos=objetos)
            completar_mision(mid,arco["cierre"])
            store.flags["historia_"+mid.lower().replace("-","_")] = True
        else:
            actualizar_mision(mid,objetivo=historias_objetivo(mid),progreso="%d/4 encuentros" % avance)

    def historias_visita_npc(npc):
        nuevo = historias_migrar_datos(store.historias_postdemo_estado,ARCOS_CIUDADES)
        visita = nuevo["visitas"].get(npc,0)
        nuevo["visitas"][npc] = visita + 1
        store.historias_postdemo_estado = nuevo
        return visita

    _historias_nodo_npc_anterior = nodo_de_npc
    def nodo_de_npc(npc):
        if npc in PERSONAJES_POSTDEMO:
            return PERSONAJES_POSTDEMO[npc]["nodo"] if campana_activa() else None
        return _historias_nodo_npc_anterior(npc)

    _historias_visible_anterior = npc_visible
    def npc_visible(npc):
        if npc in PERSONAJES_POSTDEMO:
            if not campana_activa(): return False
            # Los organizadores han huido después de la reunión; no tratarlos
            # como vecinos amables cuando se vuelve a investigar sus papeles.
            if npc in ("vec_rov_orla","vec_rov_fedir"):
                return store.campana_etapa in ("rovena","infiltracion")
            return campana_disponible(npc,False)
        return _historias_visible_anterior(npc)

    _historias_acciones_anteriores = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_historias_acciones_anteriores(nodo))
        if historias_pendientes(nodo):
            acciones.append(("Historias del lugar","historias_del_lugar"))
        if campana_activa() and nodo in ("ald_habitacion_kael","ald_huerto_regreso","escuela_aldenbrock","boticaria_aldenbrock"):
            acciones.append(("Recordar este lugar","historias_aldea_recuerdo"))
        return acciones

label historias_lineas(lineas):
    $ preparar_prioridad_dialogos(lineas)
    python:
        for _voz, _texto in lineas:
            _quien = None if _voz == "_" else getattr(store,_voz,None)
            if _voz in ARQUETIPOS and not campana_disponible(_voz):
                continue
            renpy.say(_quien,_texto)
    return

label historias_del_lugar:
    $ _historias_opciones = [(mid,ARCOS_CIUDADES[mid]["titulo"]) for mid in historias_pendientes()]
    call screen campana_lista_opciones("Conversaciones e historias",_historias_opciones)
    if _return:
        call historias_escena(_return)
    return

label historias_escena(mid):
    if mid not in historias_pendientes():
        "Esta conversación pertenece a otra visita. Consulta el siguiente lugar en el diario."
        return
    $ _historias_arco = ARCOS_CIUDADES[mid]
    $ _historias_paso = progreso_arco(historias_postdemo_estado,mid)["paso"]
    $ _historias_escena = _historias_arco["escenas"][_historias_paso]
    $ _historias_eleccion = None
    $ _historias_lucha = False
    scene expression NODOS[current_node]["bg"]
    call historias_lineas(_historias_escena["lineas"])
    if _historias_escena.get("opciones"):
        call screen campana_lista_opciones("¿Cómo acompañas este encuentro?",[(o["id"],o["texto"]) for o in _historias_escena["opciones"]])
        if _return is False:
            "Puedes retomarlo aquí. La decisión sigue pendiente."
            return
        $ _historias_eleccion = _return
        $ _historias_respuesta = next(o for o in _historias_escena["opciones"] if o["id"] == _historias_eleccion)
        call historias_lineas(_historias_respuesta["lineas"])
    $ _historias_encuentro = _historias_escena.get("encuentro",{})
    if _historias_encuentro:
        $ _historias_lucha = not _historias_encuentro.get("solo_opcion") or _historias_eleccion == _historias_encuentro["solo_opcion"]
        if _historias_encuentro.get("opcional"):
            menu:
                "Proteger el recorrido frente a la criatura":
                    $ _historias_lucha = True
                "Usar el recorrido seguro y comprobar la salida":
                    $ _historias_lucha = False
                "Volver a prepararte; retomar aquí después":
                    return
        if _historias_lucha:
            "La criatura ocupa el paso. Puedes retirarte antes de iniciar el combate."
            menu:
                "Combatir":
                    pass
                "Prepararte antes":
                    return
            $ _historias_enemigos = [crear_enemigo_db(eid) for eid in _historias_encuentro["ids"]]
            call iniciar_batalla(_historias_enemigos,NODOS[current_node]["bg"])
            if not _return:
                return
            scene expression NODOS[current_node]["bg"]
            "El paso queda libre. Los vecinos completan su parte de la maniobra."
    $ historias_registrar_paso(mid,_historias_paso,_historias_eleccion,_historias_lucha)
    return

label historias_conversacion(npc):
    if npc in TRIO_JOVENES or (npc == "vec_wyn_halen" and trio_estado().get("fael_paso",0) == 1):
        call trio_conversacion(npc)
        return
    $ _hist_visita = historias_visita_npc(npc)
    $ _hist_pendientes = historias_pendientes()
    $ _hist_revisitas = historias_revisitas_npc(npc)
    $ _hist_menu = [("charla","Conversar")]
    $ _hist_menu += [(mid,ARCOS_CIUDADES[mid]["titulo"]) for mid in _hist_pendientes if npc in ARCOS_CIUDADES[mid]["foco"] or any(v==npc for v,t in ARCOS_CIUDADES[mid]["escenas"][progreso_arco(historias_postdemo_estado,mid)["paso"]]["lineas"])]
    $ _hist_menu += [("visita:"+mid,"Después de «"+ARCOS_CIUDADES[mid]["titulo"]+"»") for mid in _hist_revisitas]
    $ registrar_menu_conversacion()
    call screen campana_lista_opciones(PERSONAJES_POSTDEMO.get(npc,{}).get("nombre",npc.title()),_hist_menu, despedida=True)
    $ _hist_respuesta = _return
    if _hist_respuesta == "charla":
        if npc in PERSONAJES_POSTDEMO:
            $ _hist_frases = PERSONAJES_POSTDEMO[npc]["frases"]
            $ renpy.say(getattr(store,npc),_hist_frases[_hist_visita % len(_hist_frases)])
            $ _hist_abiertos = [(mid,historias_objetivo(mid)) for mid,a in ARCOS_CIUDADES.items() if npc in a["foco"] and 0 < progreso_arco(historias_postdemo_estado,mid)["paso"] < len(a["escenas"])]
            if _hist_abiertos:
                $ renpy.notify(_hist_abiertos[0][1])
        else:
            call campana_conversacion_original(npc)
    elif _hist_respuesta and _hist_respuesta.startswith("visita:"):
        $ _hist_mid = _hist_respuesta.split(":",1)[1]
        call historias_lineas(ARCOS_CIUDADES[_hist_mid]["revisitas"])
        $ _hist_registro = historias_migrar_datos(historias_postdemo_estado,ARCOS_CIUDADES)
        $ _hist_registro["arcos"][_hist_mid]["revisitas"] += 1
        $ historias_postdemo_estado = _hist_registro
    elif _hist_respuesta:
        call historias_escena(_hist_respuesta)
    return

label historias_aldea_recuerdo:
    if current_node == "ald_habitacion_kael":
        "La habitación sigue al este de la forja. La humedad ha doblado una esquina del cuaderno; las marcas del marco de la puerta no se han movido."
        p "Sabía llegar sin mirar. Pensé que eso iba a hacer más fácil entrar."
    elif current_node == "ald_huerto_regreso":
        "Las malezas atraviesan las líneas de cultivo. Quedan tierra quemada y brotes nuevos entre los cercados caídos."
        p "Casi dos meses. El huerto no esperó a que volviéramos."
    elif current_node == "escuela_aldenbrock":
        "El lugar de Aldric sigue frente a los pupitres. Una gotera ha borrado parte de lo último que escribió."
        p "No voy a encontrarlo entrando por la misma puerta."
    elif current_node == "boticaria_aldenbrock":
        "Los preparados estropeados siguen separados de los frascos vacíos. Nadie ha atendido este mostrador desde el ataque."
        p "No podemos usar algo solo porque recuerde a lo que había antes."
    return
