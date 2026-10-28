# Escolta persistente: una derrota o huida no repite encuentros ya superados.
default silvan_etapa = 0
default silvan_postura = None

init 180 python:
    _ubicacion_antes_silvan = nodo_de_npc
    def nodo_de_npc(pid):
        if pid == "mercader_escolta" and estado_encargo_gremio("escolta") not in ("resuelto", "cobrado"):
            return "puertas_ciudadela"
        return _ubicacion_antes_silvan(pid)

    def lobos_escolta_silvan(alfa=False):
        enemigos = [crear_enemigo_db("lobo_ceniza") for _ in range(1 if alfa else 3)]
        for e in enemigos:
            e.df *= 3 if alfa else 2
            if alfa:
                e.nombre = "Lobo alfa"
                e.hp *= 3
                e.hp_max = e.hp
                e.evasion_bonus *= 2
                e.es_jefe = True
                # Se retira herido: no entrega restos ni cuenta como baja.
                e.victoria_hp_ratio = .01
                e.sin_recompensa = True
        return enemigos

label escolta_silvan_cueva:
    if estado_encargo_gremio("escolta") != "aceptado":
        return
    $ renpy.hide("npc_ciudad")
    $ renpy.hide("prota_ciudad")
    $ actualizar_mision("gremio_escolta", objetivo="Escolta a Silvan hasta la cueva y de regreso a Ciudadela. Después cobra con Irene.")
    if silvan_etapa == 0:
        scene bg_puerta_norte
        show mercader_escolta1 at sprite_dialogo
        mercader_escolta "Vamos a una cueva del camino. Necesito extraer unas rocas. No te preocupes por el cargamento; tú vigila los árboles."
        hide mercader_escolta1
        $ silvan_etapa = 1
    if silvan_etapa == 1:
        scene bg_camino_ciudadela
        "Tres lobos salen juntos de entre los árboles. Avanzan alrededor del grupo sin separarse."
        call iniciar_batalla(lobos_escolta_silvan(), "bg_camino_ciudadela")
        if not _return:
            call silvan_retirada
            return
        $ silvan_etapa = 2
        $ actualizar_mision("gremio_escolta", progreso="Primera manada superada · Camino a la cueva")
    if silvan_etapa == 2:
        scene bg_bosque_gris
        "Cerca de la entrada, otra manada de tres lobos bloquea el paso. Silvan aprieta las correas de sus bolsas."
        call iniciar_batalla(lobos_escolta_silvan(), "bg_bosque_gris")
        if not _return:
            call silvan_retirada
            return
        $ silvan_etapa = 3
    if silvan_etapa == 3:
        scene bg_combate_cueva
        show mercader_escolta1 at sprite_dialogo
        "Silvan extrae varias rocas y llena una bolsa. Después, un gemido se oye desde lo profundo de la cueva."
        p neutral "¿Qué hay ahí dentro? Los lobos no nos han dejado de seguir."
        mercader_escolta "Un nido. Vengo por las rocas, pero también recojo crías de lobo para venderlas. Por eso nos atacan los adultos."
        p sorprendido "¿Lo sabías antes de traernos?"
        mercader_escolta "Claro. Es solo un negocio. También ustedes recogieron materiales de los lobos que matamos. Colmillos, pieles... hay compradores para todo."
        menu:
            "Estoy a favor: también vivimos de vender materiales":
                $ silvan_postura = "a_favor"
                p triste "Nos quedamos con sus materiales y luego los vendemos. No puedo fingir que no participamos de este negocio."
                mercader_escolta "Exactamente. Cada uno se gana la vida como puede."
            "Estoy en contra: nos ocultaste lo del nido y las crías":
                $ silvan_postura = "en_contra"
                p enojado "Defendernos y recoger lo que queda no te da derecho a ocultarnos que venías por sus crías. No estoy de acuerdo con este negocio."
                mercader_escolta "No te pido que estés de acuerdo. Pero esos materiales que guardaste también van a terminar en un mostrador."
        mercader_escolta "Es suficiente material de todos modos. Regresemos; ya recolecté bastante."
        $ agregar_diario("Silvan reveló que vende crías del nido de la cueva. Los lobos defendían su guarida. " + player_name + " se declaró " + ("a favor" if silvan_postura == "a_favor" else "en contra") + " de ese negocio.")
        hide mercader_escolta1
        $ silvan_etapa = 4
        $ actualizar_mision("gremio_escolta", objetivo="Regresa con Silvan a las puertas de Ciudadela.", progreso="Cargamento recogido · Regreso")
    if silvan_etapa == 4:
        scene bg_bosque_gris
        "El regreso por el bosque transcurre sin ataques. Solo se oyen nuestros pasos y el peso de las bolsas de Silvan."
        scene bg_camino_ciudadela
        "Cruzamos el camino exterior sin encontrar otra manada. Las puertas de la ciudad ya están cerca."
        scene bg_puerta_norte
        "En el último tramo, un lobo enorme se interpone ante las puertas. Sus ojos siguen las bolsas del mercader."
        call iniciar_batalla(lobos_escolta_silvan(alfa=True), "bg_puerta_norte")
        if not _return:
            call silvan_retirada
            return
        "Herido, el lobo alfa se aparta y escapa hacia el bosque. No deja ningún material atrás."
        $ silvan_etapa = 5
        $ current_node = "puertas_ciudadela"
        $ resolver_encargo_gremio("escolta")
        show mercader_escolta1 at sprite_dialogo
        mercader_escolta "Ya estamos dentro. Gracias por la escolta. Irene puede confirmar la entrega y pagarte."
        hide mercader_escolta1
    return

label silvan_retirada:
    $ current_node = "puertas_ciudadela"
    "La escolta queda pendiente. Regresamos a las puertas para reorganizarnos; Silvan conservará lo avanzado hasta que podamos continuar."
    return
