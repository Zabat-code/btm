# Continuación JH: estado persistente, consecuencias y objetivos.
default campana_etapa = "previa"
default campana_version = 0
default continuidad_personajes = {}
default campana_escenas = []
default campana_puerto = "BAL"
default barco_estado = {"estado": "no_obtenido", "capitan": None, "viajes": 0}
default secta_infiltracion = {"pistas": [], "sospecha": 0, "resultado": None}
default naufragio_estado = {}
default quazelia_curso = {"dias": [], "inicio": None}
default avion_estado = {"habilitado": False, "kael_piloto": False, "theron_piloto": False}
default tomos_obtenidos = []
default final_estado = {"fase": 0, "terminado": False}

init 800 python:
    import json as campana_json
    from campana_mundo import construir_mundo

    CAMPANA_MUNDO = construir_mundo()
    CAMPANA_CIUDADES = CAMPANA_MUNDO["ciudades"]
    CAMPANA_MAPAS = CAMPANA_MUNDO["mapas"]
    CAMPANA_TITULOS_MAPA = dict((k,v["nombre"]) for k,v in CAMPANA_CIUDADES.items())
    CAMPANA_TITULOS_MAPA.update({"BASE":"Base de la secta", "PALACIO":"Palacio de Extenia", "ALD_REGRESO":"Aldenbrock · regreso", "BARCO":"Barco", "FINAL":"Continente Olvidado"})
    CAMPANA_ORDEN = ("previa", "recuperacion", "regreso_aldea", "ballenar", "rovena", "infiltracion", "base_secta", "extenia", "palacio", "rey_escape", "persecucion", "quazelia_reunion", "quazelia_prueba", "quazelia_curso", "mundo_abierto", "continente_final", "despedida", "terminada")
    # EXP fija por hitos, una sola vez. Investigar y aprender también permiten
    # llegar preparado al final sin hacer todos los encargos opcionales.
    CAMPANA_EXPERIENCIA_HISTORIA = {
        "karmilla_final":2200, "consejo_ballenar":1800,
        "emboscada_secta":3600, "infiltracion":2400,
        "base_entrada":1700, "base_depositos":2200, "celdas":1800,
        "morwena":7000, "palacio_acceso":3200,
        "laboratorio_extenia":6500, "rey_escape":5400,
        "prueba_quazelia":9500, "curso_vuelo":11000,
    }
    CAMPANA_OBJETIVOS = {
        "recuperacion": ("Volver a ponerse en pie", "Ysolda fue secuestrada. La ciudad necesita ayuda y el grupo debe recuperarse.", "Visita el templo refugio y descansa con Nerea.", ["templo_refugio"]),
        "regreso_aldea": ("Al otro lado del puente", "El puente fue reparado. Los soldados que fueron a Aldenbrock no regresaron.", "Cruza el puente desde la ruta del bosque y revisa la plaza de Aldenbrock.", ["llegada_puente_ciudadela", "entrada_aldenbrock", "plaza_aldenbrock"]),
        "ballenar": ("Ayuda al otro lado de la costa", "Karmilla mencionó a Morwena. Hay sanadores desaparecidos y Ciudadela necesita suministros.", "Prepara la salida en el muelle de Ciudadela. En Ballenar visita el consejo.", ["muelle_ciudadela", "bal_consejo"]),
        "rovena": ("La reunión de Rovena", "La investigación del consejo apunta a la ciudad natal de Wren.", "Viaja a Rovena, habla en el registro y revisa la pasarela de almacenes.", ["muelle_ballenar", "rov_registro", "rov_pasarela"]),
        "infiltracion": ("Entre los fieles", "Conseguimos ropa y un mapa. Sus palabras y sus turnos pueden ayudarnos a pasar inadvertidos.", "Lee las pistas en la tienda de tejidos y entra a la reunión.", ["rov_tejidos", "rov_reunion"]),
        "base_secta": ("Tras el mapa escondido", "La secta trasladó a sus prisioneros a una base en Wyndmere.", "Viaja a Wyndmere. Desde el camino exterior sube al rompeolas y a la base.", ["rov_reunion", "wyn_rompeolas", "wyn_base_celdas", "wyn_base_laboratorio"]),
        "extenia": ("El científico de Extenia", "El diario de Morwena vincula al Forastero con un orfanato y un laboratorio de Extenia.", "Viaja a Extenia y busca una entrada al palacio. Bram o Thrain pueden ayudar; los uniformes son otra vía.", ["ext_palacio_patio"]),
        "palacio": ("Dentro del palacio", "El Forastero trabaja en la corte. Cedric puede facilitar el paso.", "Resuelve el puesto de guardia, habla con Cedric y registra el laboratorio.", ["ext_guardia", "ext_calabozo", "ext_corredor", "ext_laboratorio"]),
        "rey_escape": ("El rumbo del dirigible", "Ysolda está viva. El Forastero debe regresar al origen de la gran batalla.", "Revisa el salón del rey y conserva los diarios.", ["ext_salon_rey"]),
        "persecucion": ("Salir de Extenia", "El Forastero partió en dirigible. El grupo conoce su rumbo general.", "Sal por las cloacas, vuelve al muelle y prepara la travesía.", ["ext_cloacas", "ext_salida_cloacas", "ext_muelle"]),
        "quazelia_reunion": ("Los que llegaron a la costa", "El barco naufragó. Los compañeros están dispersos; Gorrak murió ayudándonos a salir.", "Busca a los supervivientes en la costa, el puesto de acogida y la boticaria. Después visita la oficina.", ["qaz_costa", "qaz_puesto", "qaz_boticaria", "qaz_oficina"]),
        "quazelia_prueba": ("Dar razones para confiar", "El traductor permite explicar lo ocurrido. Los diarios y el rumbo son nuestras pruebas.", "Presenta el relato y ayuda en la prueba de coordinación del hangar.", ["qaz_oficina", "qaz_hangar"]),
        "quazelia_curso": ("Una semana para aprender", "Quazelia ofrece ayuda y una brújula. Necesitamos aprender a pilotar.", "Asiste al curso en el hangar durante siete tardes distintas. Puedes descansar y explorar entre lecciones.", ["qaz_hangar"]),
        "mundo_abierto": ("Antes de la expedición", "Ya podemos volar. El Continente Olvidado es el destino del Forastero.", "Resuelve asuntos pendientes o prepara la expedición desde una plaza. Volar cuesta una tanda.", ["qaz_plaza", "fin_llegada"]),
        "continente_final": ("Hasta el laboratorio", "El grupo llegó al lugar de la gran batalla. Hay que encontrar el contenedor de Ysolda.", "Marca una salida, cruza las ruinas y entra al laboratorio. Guarda antes del combate final.", ["fin_laboratorio", "fin_contenedor"]),
        "despedida": ("Salir juntos", "Ysolda recuperó su voluntad y lanzó Holy sobre el cuerpo compartido.", "Sigue la salida del laboratorio.", []),
        "terminada": ("Lo que queda por vivir", "Destigio fue destruido. Conservamos la memoria de Ysolda y Gorrak.", "Puedes volver a las ciudades y continuar los asuntos pendientes.", []),
    }

    def campana_activa():
        return getattr(store,"campana_etapa","previa") != "previa"

    def campana_vivo(pid):
        if pid == "marek" and store.flags.get("marek_vivo") is False:
            return False
        return not asalto_muerto(pid) and store.continuidad_personajes.get(pid,{}).get("estado") != "muerto"

    def campana_roster():
        return [pid for pid in ARQUETIPOS if campana_vivo(pid) and (pid in store.party_activa or pid in store.party_reserva or store.flags.get(pid+"_reclutado") or store.flags.get(pid+"_reclutada"))]

    def campana_disponible(pid, reclutado=True):
        if not campana_vivo(pid):
            return False
        if store.continuidad_personajes.get(pid,{}).get("estado") in ("herido_asalto","cautivo","disperso","retenido"):
            return False
        if pid in store.flags.get("companeros_capturados",[]):
            return False
        return not reclutado or pid in campana_roster()

    def campana_presentes():
        return [pid for pid in campana_roster() if campana_disponible(pid)]

    def campana_estado_final(pid):
        """Estado de un compañero para los epílogos: presente, muerto o ausente."""
        if not campana_vivo(pid):
            return "muerto"
        if pid not in campana_roster() or not campana_disponible(pid):
            return "ausente"
        return "presente"

    def campana_registrar_vuelo(destino):
        """Marca si el grupo voló directo al Continente Olvidado o se desvió.

        La ruta directa solo sobrevive si el primer vuelo tras obtener el avión
        va a FINAL y el grupo no sale después del continente. Cualquier otro
        vuelo la anula de forma permanente.
        """
        if not store.avion_estado.get("habilitado"):
            return
        if destino != "FINAL" and store.campana_etapa == "continente_final":
            store.avion_estado["salio_del_continente"] = True
            store.avion_estado["ruta_directa_ysolda"] = False
        elif destino != "FINAL":
            store.avion_estado["ruta_directa_ysolda"] = False

    def campana_estado_personaje(pid, estado, causa="", lugar=None):
        if not campana_vivo(pid) and estado != "muerto":
            return False
        store.continuidad_personajes[pid] = {"estado":estado,"causa":causa,"lugar":lugar}
        if estado == "muerto":
            store.flags[pid+"_muerto"] = True
        if estado in ("muerto","herido_asalto","cautivo","disperso","retenido"):
            store.party_activa[:] = [p for p in store.party_activa if p != pid]
            store.party_reserva[:] = [p for p in store.party_reserva if p != pid]
        elif pid in ARQUETIPOS and pid in campana_roster() and pid not in store.party_reserva:
            store.party_reserva.append(pid)
        return True

    def campana_normalizar_equipo():
        if not campana_activa():
            return
        store.party_activa[:] = list(dict.fromkeys(p for p in store.party_activa if campana_disponible(p)))[:MAX_PARTY_SIZE]
        store.party_reserva[:] = list(dict.fromkeys(p for p in store.party_reserva if campana_disponible(p)))

    def campana_ir(nodo):
        if nodo not in NODOS:
            raise ValueError("Destino de campaña inexistente: " + nodo)
        store.current_node = nodo
        registrar_nodo_actual()

    def campana_fijar_etapa(etapa):
        if etapa not in CAMPANA_ORDEN:
            raise ValueError("Etapa desconocida: " + etapa)
        store.campana_etapa = etapa
        objetivo = CAMPANA_OBJETIVOS.get(etapa)
        if objetivo:
            fijar_objetivo_principal(*objetivo[:3], destinos=objetivo[3])

    def campana_cerrar_escena(escena, experiencia=0, oro=0, objetos=None):
        if escena in store.campana_escenas:
            return False
        store.campana_escenas.append(escena)
        experiencia = CAMPANA_EXPERIENCIA_HISTORIA.get(escena,experiencia)
        if experiencia or oro or objetos:
            registrar_recompensa("Avance de la historia", experiencia=experiencia, oro=oro, objetos=objetos)
        return True

    def campana_recuperar(pid, proporcion=1.0):
        if not campana_vivo(pid):
            return False
        store.caidos.pop(pid,None)
        datos,hm,mm = asegurar_recursos(pid)
        datos.update(hp=max(1,int(hm*proporcion)),mp=int(mm*proporcion))
        store.estados_party[pid] = {}
        return True

    def campana_preparar_recuperacion():
        if store.campana_etapa != "previa":
            return
        store.demo_limite_ciudadela = False
        store.campana_version = 1
        if campana_disponible("wren"):
            store.flags.setdefault("wren_union_dia",max(1,store.dia-1))
        store.flags["campana_recuperacion_inicio"] = store.dia
        for pid,resultado in store.asalto.get("resultado",{}).items():
            if resultado.get("estado") == "herido_grave" and campana_vivo(pid):
                campana_estado_personaje(pid,"herido_asalto","Heridas del asalto","templo_refugio")
        campana_fijar_etapa("recuperacion")

    def campana_migrar():
        # Demos publicadas son carpetas independientes; esta fuente es solo JH.
        store.demo_limite_ciudadela = False
        if store.campana_etapa == "previa" and store.flags.get("demo_destigio_resuelto") and store.asalto.get("fase") == "terminado":
            campana_preparar_recuperacion()
        if store.campana_etapa == "previa" and store.flags.get("morwena_derrotada"):
            store.barco_estado.update(estado="operativo",capitan="gorrak")
            store.flags["barco_operativo"] = True
            campana_fijar_etapa("extenia")
        store.campana_version = 1
        alias = {"calle_este_ballenar":"bal_boticaria","calle_oeste_ballenar":"taberna_ballenar","cuartel_ballenar":"bal_registro"}
        if campana_disponible("wren"):
            store.flags.setdefault("wren_union_dia",max(1,store.dia-1))
        if campana_activa() and store.current_node in alias:
            campana_ir(alias[store.current_node])
        campana_normalizar_equipo()

    def campana_region(nodo=None):
        return NODOS.get(nodo or store.current_node,{}).get("region_campana")

    def campana_ciudad_actual():
        region = campana_region()
        if region is None and campana_activa():
            return "CID"
        return {"BASE":"WYN", "PALACIO":"EXT", "ALD_REGRESO":"ALD"}.get(region,region)

    def campana_ubicacion_companero(pid):
        region = campana_region()
        if region == "ALD_REGRESO":
            return {"mira":"casa_mira_regreso","dorian":"casa_dorian_regreso","bram":"forja_aldenbrock"}.get(pid)
        if region in CAMPANA_CIUDADES and campana_disponible(pid, pid in ARQUETIPOS):
            return CAMPANA_CIUDADES[region]["plaza"]
        return None

    _campana_asegurar_progreso = asegurar_estado_progreso
    def asegurar_estado_progreso():
        _campana_asegurar_progreso()
        campana_normalizar_equipo()

    _campana_activar_anterior = activar_companero
    def activar_companero(pid):
        if campana_activa() and not campana_disponible(pid):
            renpy.notify("No está disponible: " + nombre_personaje(pid))
            return False
        return _campana_activar_anterior(pid)

    _campana_reparar_anterior = reparar_equipo_guardado
    def reparar_equipo_guardado():
        _campana_reparar_anterior()
        campana_normalizar_equipo()

    _campana_npc_anterior = npc_visible
    def npc_visible(npc):
        if campana_activa():
            if not campana_disponible(npc,False):
                return False
            if npc == "ysolda" and store.flags.get("ysolda_secuestrada"):
                return False
            if npc in ("aldric","miranda","nadia","tomas") and campana_region() != "ALD_REGRESO":
                return False
            if npc == "ralf" and not store.flags.get("ralf_vivo",True):
                return False
            if npc == "hector" and campana_region() == "EXT":
                return store.bloque in HORARIOS.get(npc,())
        return _campana_npc_anterior(npc)

    _campana_nodo_npc_anterior = nodo_de_npc
    def nodo_de_npc(npc):
        if campana_activa() and campana_region():
            if npc in ARQUETIPOS or npc == "bram":
                return campana_ubicacion_companero(npc)
            if npc == "maese_ferro" and store.barco_estado.get("estado") == "destruido":
                return "qaz_muelle"
            if npc == "ralf" and not store.flags.get("ralf_traslado_rovena"):
                return "taberna_marta"
            return CAMPANA_NPC_LUGARES.get(npc)
        return _campana_nodo_npc_anterior(npc)

    config.after_load_callbacks.append(campana_migrar)
