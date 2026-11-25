# Rutas fijas de Ciudadela tras la llegada. La huida mantiene su recorrido.
image bg_montana_sendero = Transform("images/bg/bg_montana_sendero-v1.webp", xysize=(1280,720))
image bg_montana_cantera = Transform("images/bg/bg_montana_cantera-v1.webp", xysize=(1280,720))

image bg_norte_bosque_rocas = Transform("images/bg/bg_norte_bosque_rocas-v1.webp", xysize=(1280,720))
image bg_norte_senderos = Transform("images/bg/bg_norte_senderos-v1.webp", xysize=(1280,720))
image bg_norte_ladera_alta = Transform("images/bg/bg_norte_ladera_alta-v1.webp", xysize=(1280,720))
image bg_norte_campamento = Transform("images/bg/bg_norte_campamento-v1.webp", xysize=(1280,720))
image bg_norte_desfiladero = Transform("images/bg/bg_norte_desfiladero-v1.webp", xysize=(1280,720))
image bg_norte_cresta = Transform("images/bg/bg_norte_cresta-v1.webp", xysize=(1280,720))

init 280 python:
    # Coordenadas de cruceta. Se comparten con el borrador exportado.
    CIUDADELA_RUTAS = {
        "ciudadela_plaza":{"norte":"muralla","sur":"avenida_principal","oeste":"gremio","este":"entrada_coliseo"},
        "muralla":{"sur":"ciudadela_plaza","norte":"puerta_montanas","oeste":"biblioteca","este":"distrito_artesanal"},
        "puerta_montanas":{"sur":"muralla","norte":"sendero_montana"},
        "avenida_principal":{"norte":"ciudadela_plaza","sur":"puertas_ciudadela","oeste":"barrio_refugiados","este":"taberna_marta"},
        "barrio_refugiados":{"este":"avenida_principal","oeste":"orfanato_ciudadela","norte":"gremio"},
        "taberna_marta":{"oeste":"avenida_principal","este":"muelle_ciudadela","norte":"entrada_coliseo"},
        "muelle_ciudadela":{"oeste":"taberna_marta"},
        "entrada_coliseo":{"oeste":"ciudadela_plaza","este":"coliseo","norte":"distrito_artesanal","sur":"taberna_marta"},
        "distrito_artesanal":{"sur":"entrada_coliseo","norte":"herreria_thrain","este":"botica_old_nessa","oeste":"muralla"},
        "herreria_thrain":{"sur":"distrito_artesanal"},
        "gremio":{"este":"ciudadela_plaza","oeste":"templo_refugio","norte":"biblioteca","sur":"barrio_refugiados"},
        "biblioteca":{"sur":"gremio","este":"muralla","norte":"monasterio_eruditos"},
        "monasterio_eruditos":{"sur":"biblioteca"},
        "botica_old_nessa":{"oeste":"distrito_artesanal"},
        "templo_refugio":{"este":"gremio","sur":"orfanato_ciudadela"},
        "orfanato_ciudadela":{"norte":"templo_refugio","este":"barrio_refugiados"},
        "sendero_montana":{"sur":"puerta_montanas","norte":"paso_montanoso","oeste":"sendero_rocas_ciudadela","este":"mirador_montana"},
        "sendero_rocas_ciudadela":{"este":"sendero_montana","oeste":"cueva_dorian_ciudadela","norte":"cantera_norte"},
        "mirador_montana":{"oeste":"sendero_montana"},
        "paso_montanoso":{"sur":"sendero_montana","oeste":"cantera_norte","este":"camino_norte_escolta"},
        "cantera_norte":{"sur":"sendero_rocas_ciudadela","este":"paso_montanoso","norte":"fondo_cantera"},
        "fondo_cantera":{"sur":"cantera_norte","este":"collado_caravana"},
        "collado_caravana":{"oeste":"fondo_cantera","este":"campamento_escolta","sur":"paso_montanoso"},
        "camino_norte_escolta":{"oeste":"paso_montanoso","norte":"campamento_escolta"},
        "campamento_escolta":{"sur":"camino_norte_escolta","oeste":"collado_caravana","norte":"desfiladero_norte"},
        "desfiladero_norte":{"sur":"campamento_escolta","norte":"cresta_norte"},
        "cresta_norte":{"sur":"desfiladero_norte"},
    }
    MAPAS_CIUDADELA = {
        "ciudad": {
            "monasterio_eruditos":(1,0), "herreria_thrain":(3,0), "puerta_montanas":(2,0),
            "biblioteca":(1,1), "muralla":(2,1), "distrito_artesanal":(3,1), "botica_old_nessa":(4,1),
            "templo_refugio":(0,2), "gremio":(1,2), "ciudadela_plaza":(2,2), "entrada_coliseo":(3,2), "coliseo":(4,2),
            "orfanato_ciudadela":(0,4), "barrio_refugiados":(1,4), "avenida_principal":(2,4), "taberna_marta":(3,4),
            "puertas_ciudadela":(2,5), "muelle_ciudadela":(4,4),
        },
        "norte": {
            "cresta_norte":(3,0), "desfiladero_norte":(3,1),
            "fondo_cantera":(1,2), "collado_caravana":(2,2), "campamento_escolta":(3,2),
            "cantera_norte":(1,3), "paso_montanoso":(2,3), "camino_norte_escolta":(3,3),
            "cueva_dorian_ciudadela":(0,4), "sendero_rocas_ciudadela":(1,4), "sendero_montana":(2,4), "mirador_montana":(3,4),
            "puerta_montanas":(2,5), "muralla":(2,6),
        },
        "sur": {
            "puertas_ciudadela":(4,0), "casa_karmilla_interior":(2,0), "cueva_refugio":(3,0),
            "llegada_puente_ciudadela":(0,1), "sendero_karmilla":(1,1), "casa_karmilla_exterior":(2,1), "cruce_cueva_huida":(3,1), "camino_exterior_ciudadela":(4,1),
        },
    }

    MAPAS_CIUDADELA_TITULOS = {"ciudad":"Ciudadela", "norte":"Montañas del norte", "sur":"Bosque del sur"}
    for _nid, _bg in (("puerta_montanas","bg_muralla_ciudadela"), ("paso_montanoso","bg_norte_senderos"), ("cantera_norte","bg_norte_senderos"), ("fondo_cantera","bg_montana_cantera"), ("collado_caravana","bg_norte_ladera_alta"), ("desfiladero_norte","bg_norte_desfiladero"), ("cresta_norte","bg_norte_cresta"), ("cruce_cueva_huida","bg_bosque_gris")):
        NODOS[_nid] = {"bg":_bg,"npcs":[],"conexiones":{}}
    for _nid, _rutas in CIUDADELA_RUTAS.items():
        NODOS[_nid]["conexiones"] = dict(_rutas)
    NODOS["barrio_refugiados"].setdefault("bloqueados", {})["orfanato_ciudadela"] = "orfanato_abierto"
    # Camino del puente siempre al este; cueva e interior solo un desvío norte.
    NODOS["puertas_ciudadela"]["conexiones"] = {"norte":"avenida_principal", "sur":"camino_exterior_ciudadela"}
    NODOS["camino_exterior_ciudadela"]["conexiones"] = {"norte":"puertas_ciudadela", "oeste":"cruce_cueva_huida"}
    NODOS["sendero_karmilla"]["conexiones"] = {"oeste":"llegada_puente_ciudadela", "este":"casa_karmilla_exterior"}
    NODOS["casa_karmilla_exterior"]["conexiones"] = {"oeste":"sendero_karmilla", "este":"cruce_cueva_huida", "norte":"casa_karmilla_interior"}
    NODOS["cruce_cueva_huida"]["conexiones"] = {"oeste":"casa_karmilla_exterior", "este":"camino_exterior_ciudadela", "norte":"cueva_refugio"}
    NODOS["cueva_refugio"]["conexiones"] = {"sur":"cruce_cueva_huida"}
    NODOS["llegada_puente_ciudadela"]["conexiones"] = {"este":"sendero_karmilla", "oeste":"puente_troll"}
    NODOS["sendero_karmilla"].get("bloqueados", {}).pop("cueva_refugio", None)
    NODOS["sendero_karmilla"].pop("aviso_bloqueo", None)
    NODOS["cruce_cueva_huida"]["bloqueados"] = {"cueva_refugio":"ysolda_libros_aceptados"}
    NODOS["cruce_cueva_huida"]["aviso_bloqueo"] = "La cueva está al norte. Después de llegar a Ciudadela, acepta recuperar los libros de Ysolda para volver a entrar."
    NODOS["camino_exterior_ciudadela"].pop("aviso_bloqueo", None)
    NODOS["camino_exterior_ciudadela"].get("bloqueados", {}).pop("sendero_montana", None)
    NODOS["sendero_montana"].pop("bloqueados", None)
    NODOS["muralla"].get("bloqueados", {}).pop("camino_norte_escolta", None)
    for _nid in ("sendero_montana", "sendero_rocas_ciudadela", "mirador_montana"):
        NODOS[_nid]["bg"] = "bg_norte_bosque_rocas"
    NODOS["camino_norte_escolta"]["bg"] = "bg_norte_senderos"
    NODOS["campamento_escolta"]["bg"] = "bg_norte_campamento"
    for _nid in ("sendero_montana", "sendero_rocas_ciudadela", "paso_montanoso", "cantera_norte", "cruce_cueva_huida", "collado_caravana", "desfiladero_norte", "cresta_norte"):
        NODOS[_nid]["salvaje"] = True
    # El collado conecta el paso con cantera/caravana; no abre sus permisos.
    NODOS["paso_montanoso"]["conexiones"]["norte"] = "collado_caravana"
    NODOS["sendero_montana"]["aviso_bloqueo"] = "El mirador requiere las indicaciones de Rebeca. El paso alto se abre con el encargo de patrulla de Irene o la escolta de Bastián."
    NODOS["sendero_rocas_ciudadela"]["aviso_bloqueo"] = "La cueva requiere permiso de investigación. La cantera se abre al terminar la patrulla o aceptar el encargo del Cíclope."
    NODOS["paso_montanoso"]["aviso_bloqueo"] = "La caravana espera únicamente a quienes aceptaron la escolta de Bastián. La cantera requiere autorización de Irene."
    NODOS["cantera_norte"]["aviso_bloqueo"] = "El fondo de la cantera permanece cerrado hasta aceptar el encargo del Cíclope Acorazado."
    MAPA_NOMBRE.update({"puerta_montanas":"Puerta de las montañas", "paso_montanoso":"Paso montañoso", "cantera_norte":"Cantera del norte", "fondo_cantera":"Fondo de la cantera", "sendero_montana":"Cruce de la ladera", "collado_caravana":"Collado de la caravana", "desfiladero_norte":"Desfiladero del norte", "cresta_norte":"Cresta montañosa", "cruce_cueva_huida":"Desvío de la cueva"})
    # Se conservan identificadores y flags de las partidas anteriores.
    MAPA_CIUDAD_GRID = dict(MAPAS_CIUDADELA["ciudad"])
    _es_ciudadela_antes_norte = es_nodo_ciudadela
    def es_nodo_ciudadela(nodo):
        return any(nodo in g for g in MAPAS_CIUDADELA.values()) or _es_ciudadela_antes_norte(nodo)

    ENCARGOS_GREMIO.update({
        "patrulla_norte": {
            "titulo":"Reabrir el paso de montaña", "descripcion":"Una cabra de pizarra y un buitre del risco han cortado el paso de la patrulla.",
            "contexto":"La cabra baja la cabeza antes de embestir y el buitre levanta polvo que dificulta reaccionar. Lleva un compañero y antídotos; defiéndete ante la carga y aprovecha cuando la cabra quede expuesta.",
            "condiciones":"Desde la plaza suban por la muralla, la puerta de las montañas y el cruce de la ladera. Continúen al norte hasta el paso. La autorización abre ese tramo, no el campamento de la caravana.",
            "objetivo":"Plaza → muralla → puerta de las montañas → cruce de la ladera → norte: paso montañoso. Despeja el paso y vuelve con Irene.",
            "cierre":"El paso montañoso quedó despejado. Irene pagó la patrulla y autorizó el acceso a la cantera.",
            "respuesta":"La patrulla ya puede subir sin rodear la ladera. Dejaré abierta la ruta de la cantera; todavía deben vigilar las rocas.",
            "nodo":"paso_montanoso", "oro":25, "objetos":{"pocion":1}, "label":"encargo_patrulla_norte",
        },
        "cantera_norte": {
            "titulo":"Herramientas entre las rocas", "descripcion":"Dos goblins han ocupado la cantera y se llevaron las herramientas de los canteros.",
            "contexto":"Sin picos ni cuñas, los trabajadores no pueden reparar el muro. Los goblins se ocultan entre los bloques donde la patrulla a caballo no puede seguirlos.",
            "condiciones":"Después de despejar el paso, tomen el ramal oeste hacia la cantera. Recuperen las herramientas de esa pareja y regresen a Irene. No hace falta bajar al fondo de la cantera.",
            "objetivo":"En el paso montañoso gira al oeste: cantera del norte. Recupera las herramientas y entrégalas a Irene.",
            "cierre":"Las herramientas regresaron al gremio. Irene las entregó a los canteros y pagó el encargo.",
            "respuesta":"Las cuñas están completas. Los canteros podrán reparar el muro; el fondo de la cantera sigue siendo asunto de otro contrato.",
            "nodo":"cantera_norte", "oro":35, "objetos":{}, "label":"encargo_herramientas_norte",
        },
    })
    ENCARGOS_GREMIO["ciclope"].update({
        "nodo":"fondo_cantera",
        "descripcion":"Encargo especial: derrotar al Cíclope Acorazado en el fondo de la cantera del norte.",
        "contexto":"El Cíclope ocupa la zona más profunda de la cantera. Los canteros no pueden extraer piedra mientras siga allí y la patrulla no puede vigilar las puertas y enfrentarlo a la vez.",
        "condiciones":"Desde la muralla suban a la ladera, sigan al norte hasta el paso y giren al oeste hacia la cantera. La autorización de este contrato permite bajar al fondo. Observen sus defensas y lleven curas.",
        "objetivo":"Plaza → muralla → ladera → paso montañoso → oeste: cantera → norte: fondo de la cantera. Vence al Cíclope y vuelve con Irene.",
        "cierre":"El Cíclope Acorazado fue derrotado en la cantera del norte. Irene cerró el aviso y pagó al grupo.",
        "respuesta":"Ahora los canteros pueden volver a la parte profunda. La patrulla mantendrá vigilancia en el paso; esta amenaza concreta queda resuelta.",
    })
    _disponible_antes_norte = encargo_gremio_disponible
    def encargo_gremio_disponible(mid):
        if mid == "patrulla_norte":
            return estado_encargo_gremio(mid) == "disponible" and estado_encargo_gremio("goblins") == "cobrado"
        if mid == "cantera_norte":
            return estado_encargo_gremio(mid) == "disponible" and estado_encargo_gremio("patrulla_norte") == "cobrado"
        return _disponible_antes_norte(mid)

    def permiso_paso_norte():
        return (estado_encargo_gremio("patrulla_norte") != "disponible" or
                estado_encargo_gremio("ciclope") != "disponible" or store.flags.get("fugitivo_ruta_abierta", False))

    def permiso_cantera_norte():
        return estado_encargo_gremio("patrulla_norte") in ("resuelto", "cobrado") or estado_encargo_gremio("ciclope") != "disponible"

    _acceso_antes_norte = nodo_destino_disponible
    def nodo_destino_disponible(origen, destino):
        if getattr(store, "gameshark_bypass_locks", False):
            return destino in NODOS
        # Siempre poder regresar, incluso cargando una partida antigua allí.
        if destino == "paso_montanoso" and origen not in ("cantera_norte", "camino_norte_escolta") and not permiso_paso_norte():
            return False
        if destino == "cantera_norte" and origen != "fondo_cantera" and not permiso_cantera_norte():
            return False
        if destino == "fondo_cantera" and estado_encargo_gremio("ciclope") == "disponible":
            return False
        if destino == "campamento_escolta" and origen != "desfiladero_norte" and not store.flags.get("fugitivo_ruta_abierta"):
            return False
        if destino == "mirador_montana" and not (store.flags.get("viuda_flores_aceptadas") or store.flags.get("viuda_despedida")):
            return False
        if destino == "camino_norte_escolta" and origen != "campamento_escolta" and not store.flags.get("fugitivo_ruta_abierta"):
            return False
        return _acceso_antes_norte(origen, destino)

    def aviso_exploracion_nodo(nodo):
        avisos = []
        if nodo == "sendero_montana":
            if not nodo_destino_disponible(nodo, "mirador_montana"):
                avisos.append("Este: pide a Rebeca o Irene las indicaciones del mirador.")
            if not nodo_destino_disponible(nodo, "paso_montanoso"):
                avisos.append("Norte: acepta la patrulla de Irene o la escolta de Bastián.")
        elif nodo == "sendero_rocas_ciudadela":
            if not nodo_destino_disponible(nodo, "cantera_norte"):
                avisos.append("Norte: despeja el paso o acepta el contrato del Cíclope.")
        elif nodo == "paso_montanoso":
            if not nodo_destino_disponible(nodo, "cantera_norte"):
                avisos.append("Oeste: despeja el paso para abrir la cantera.")
            if not nodo_destino_disponible(nodo, "camino_norte_escolta"):
                avisos.append("Este: el campamento requiere la escolta de Bastián.")
        elif nodo == "cantera_norte":
            if not nodo_destino_disponible(nodo, "fondo_cantera"):
                avisos.append("Norte: el fondo requiere el contrato del Cíclope Acorazado.")
        else:
            info = NODOS.get(nodo, {})
            # El aviso describe una salida cerrada, no una condición permanente.
            if info.get("bloqueados") and not any(not nodo_destino_disponible(nodo, destino)
                       for destino in info.get("bloqueados", {})):
                return ""
            return info.get("aviso_bloqueo", "")
        return " ".join(avisos)

    def region_mapa_ciudadela(nodo):
        if nodo in MAPAS_CIUDADELA["norte"] and nodo not in ("muralla", "puerta_montanas"):
            return "norte"
        if nodo in MAPAS_CIUDADELA["sur"] and nodo != "puertas_ciudadela":
            return "sur"
        return "ciudad"

    # Niveles regionales fijos; subir de nivel no fortalece la fauna.
    # Grupos de tres desde Ciudadela; niveles propios de cada tramo.
    NORTE_NIVELES = {"sendero_montana":7, "sendero_rocas_ciudadela":8,
        "paso_montanoso":8, "cantera_norte":9, "collado_caravana":9,
        "desfiladero_norte":10, "cresta_norte":11}
    NORTE_FORMACIONES = {
        "sendero_montana":(("cuervo_montanes",)*3, ("cabra_pizarra","cuervo_montanes","buitre_risco")),
        "sendero_rocas_ciudadela":(("lince_cristal",)*3, ("cabra_pizarra","lince_cristal","buitre_risco")),
        "paso_montanoso":(("cuervo_montanes",)*3, ("cabra_pizarra","buitre_risco","cuervo_montanes")),
        "cantera_norte":(("cabra_pizarra","lince_cristal","buitre_risco"), ("cabra_pizarra",)*3),
        "collado_caravana":(("lince_cristal",)*3, ("cabra_pizarra","lince_cristal","cuervo_montanes")),
        "desfiladero_norte":(("lince_cristal","buitre_risco","cuervo_montanes"), ("cabra_pizarra","lince_cristal","buitre_risco")),
        "cresta_norte":(("cabra_pizarra","lince_cristal","buitre_risco"), ("lince_cristal",)*3),
    }
    _generador_antes_norte = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if zona != "montanas_ciudadela":
            return _generador_antes_norte(zona)
        ids = renpy.random.choice(NORTE_FORMACIONES.get(store.current_node, (("cuervo_montanes",)*3,)))
        return [crear_enemigo_db(eid, NORTE_NIVELES.get(store.current_node, 7)) for eid in ids]

    def zona_encuentro_actual():
        if store.flags.get("llegada_ciudadela") and store.current_node in NORTE_FORMACIONES:
            return "montanas_ciudadela"
        return "ciudadela" if store.flags.get("llegada_ciudadela") else "aldenbrock"

    def fondo_encuentro_actual():
        if zona_encuentro_actual() == "montanas_ciudadela":
            return NODOS[store.current_node]["bg"]
        return "bg_combate_bosque"

    def actualizar_rutas_diario_norte():
        # Modificar únicamente objetivos aún activos, sin premios ni estados nuevos.
        # Este callback también se ejecuta en el menú, antes de que los `default`
        # inicialicen estas variables; no asumir que ya existen en el store.
        flags = getattr(store, "flags", None)
        diario = getattr(store, "diario_misiones_secundarias", None)
        if not flags or not diario or not flags.get("llegada_ciudadela"):
            return
        objetivos = {"flores_rebeca":"Desde la plaza sube por la muralla y la puerta de las montañas. En el cruce de la ladera gira al este al mirador; lleva las flores a Rebeca en el muelle.",
                     "buscar_dorian":"Desde la puerta principal baja al camino exterior. Avanza al oeste por el sendero hasta Adela y continúa al oeste a la cueva.",
                     "gremio_ciclope":ENCARGOS_GREMIO["ciclope"]["objetivo"]}
        if getattr(store, "fugitivo_estado", None) == "en_ruta":
            objetivos["escolta_bastian"] = "Desde la muralla sube por la puerta de las montañas y la ladera hasta el paso; gira al este y luego al norte al campamento. Acampa y espera la caravana; también puedes denunciarlo a la guardia del Coliseo."
        if not flags.get("ysolda_libros_en_mochila") and not flags.get("ysolda_libros_recuperados"):
            objetivos["ysolda_libros"] = "Desde el camino exterior entra al sur en la cueva del refugio. Recupera los libros y entrégalos a Ysolda."
        for mid, objetivo in objetivos.items():
            if mid == "flores_rebeca" and flags.get("viuda_flores_recogidas"):
                continue
            if mid == "buscar_dorian" and flags.get("dorian_recuperado"):
                continue
            m = diario.get(mid, {})
            if m.get("estado") == "activa" and (mid != "gremio_ciclope" or estado_encargo_gremio("ciclope") == "aceptado"):
                # Callback idempotente, sin notificaciones ni reiniciar interacción.
                if m.get("objetivo") != objetivo:
                    m["objetivo"] = objetivo
    config.interact_callbacks.append(actualizar_rutas_diario_norte)

label encargo_patrulla_norte:
    "Una cabra de hombros pétreos bloquea el camino. Sobre el cargamento abandonado, un buitre abre las alas y levanta una nube de polvo."
    $ _norte_enemigos = [crear_enemigo_db("cabra_pizarra", 8), crear_enemigo_db("buitre_risco", 8)]
    call iniciar_batalla(_norte_enemigos, "bg_norte_senderos")
    if _return:
        $ resolver_encargo_gremio("patrulla_norte")
        "Los animales se retiran del camino. La patrulla podrá alcanzar la cantera por este paso. Queda informar a Irene."
    return

label encargo_herramientas_norte:
    "Entre los bloques encontramos los picos y las cuñas. Dos goblins salen de detrás de la piedra para impedir que nos acerquemos."
    $ _norte_enemigos = [crear_enemigo_db("goblin_ratero", 9), crear_enemigo_db("goblin_merodeador", 9)]
    call iniciar_batalla(_norte_enemigos, "bg_norte_senderos")
    if _return:
        $ resolver_encargo_gremio("cantera_norte")
        "Reunimos las herramientas y las atamos en un fardo. Irene podrá devolvérselas a los canteros."
    return
