# Irene centraliza aceptación, seguimiento y pago de los contratos del gremio.
default gremio_encargos = {}

init python:
    ENCARGOS_GREMIO = {
        "goblins": {"titulo": "Limpiar el sendero de goblins", "descripcion": "Una pareja de goblins asalta a quienes pasan por el sendero del bosque.", "nodo": "sendero_karmilla", "oro": 20, "objetos": {"pocion": 1}, "previo": None},
        "escolta": {"titulo": "Escoltar al comerciante", "descripcion": "Un comerciante espera en el camino exterior para llegar a las puertas de la Ciudadela.", "nodo": "camino_exterior_ciudadela", "oro": 25, "objetos": {}, "previo": "goblins"},
        "objeto": {"titulo": "Recuperar el registro robado", "descripcion": "Un goblin se llevó un registro del gremio. Lo vieron cerca del puente derrumbado.", "nodo": "llegada_puente_ciudadela", "oro": 30, "objetos": {"pocion": 1}, "previo": "escolta"},
        "manticora": {"titulo": "Mantícora Alfa", "descripcion": "Encargo especial para grupos experimentados: localizar y derrotar a la Mantícora Alfa.", "nodo": "sendero_karmilla", "oro": 80, "objetos": {"aguijon_manticora": 2}, "label": "miniboss_manticora", "flag": "gremio_manticora"},
        "ciclope": {"titulo": "Cíclope Acorazado", "descripcion": "Encargo especial para grupos experimentados: derrotar al Cíclope Acorazado.", "nodo": "sendero_karmilla", "oro": 100, "objetos": {"mineral_miasma": 1}, "label": "miniboss_ciclope", "flag": "gremio_ciclope"},
        "sirena": {"titulo": "Sirena Matriarca", "descripcion": "Encargo especial para grupos experimentados: seguir el rastro de la Sirena Matriarca desde el camino exterior.", "nodo": "camino_exterior_ciudadela", "oro": 90, "objetos": {"cristal_marino": 2}, "label": "miniboss_sirena", "flag": "gremio_sirena"},
    }
    ENCARGOS_INICIALES = ("goblins", "escolta", "objeto")

    def estado_encargo_gremio(mid):
        # Antes de Irene estos encargos pagaban al vencer: no volver a pagarlos.
        d = ENCARGOS_GREMIO[mid]
        if d.get("flag") and store.flags.get(d["flag"]) and mid not in store.gremio_encargos:
            store.gremio_encargos[mid] = "cobrado"
        return store.gremio_encargos.get(mid, "disponible")

    def encargos_iniciales_cobrados():
        return all(estado_encargo_gremio(mid) == "cobrado" for mid in ENCARGOS_INICIALES)

    def encargo_gremio_disponible(mid):
        if estado_encargo_gremio(mid) != "disponible":
            return False
        if mid not in ENCARGOS_INICIALES:
            return encargos_iniciales_cobrados()
        previo = ENCARGOS_GREMIO[mid].get("previo")
        return previo is None or estado_encargo_gremio(previo) == "cobrado"

    def aceptar_encargo_gremio(mid):
        if not encargo_gremio_disponible(mid):
            return False
        d = ENCARGOS_GREMIO[mid]
        store.gremio_encargos[mid] = "aceptado"
        iniciar_mision("gremio_" + mid, d["titulo"], d["descripcion"], "Ve a " + MAPA_NOMBRE.get(d["nodo"], d["nodo"]) + " y realiza el encargo. Vuelve con Irene para cobrar.", "Aceptado")
        return True

    def resolver_encargo_gremio(mid):
        if estado_encargo_gremio(mid) == "aceptado":
            store.gremio_encargos[mid] = "resuelto"
            actualizar_mision("gremio_" + mid, objetivo="Vuelve al gremio y habla con Irene para cobrar.", progreso="Resuelto · Recompensa pendiente")

    def cobrar_encargo_gremio(mid):
        if estado_encargo_gremio(mid) != "resuelto":
            return False
        d = ENCARGOS_GREMIO[mid]
        store.gremio_encargos[mid] = "cobrado"
        completar_mision("gremio_" + mid, "Irene verificó el encargo y entregó la recompensa.")
        registrar_recompensa(d["titulo"], oro=d["oro"], objetos=d["objetos"])
        return True

    def opciones_irene():
        opciones = []
        opciones.extend(opciones_encargos_personales())
        if store.fugitivo_estado == "sin_aceptar":
            opciones.append(("Encargo de Bastián: escoltar a una viajera · 50 monedas", ("fugitivo", None)))
        elif store.fugitivo_estado in ("encargado", "en_ruta", "acampado"):
            opciones.append(("En curso: escolta de Bastián", ("fugitivo", None)))
        for mid, d in ENCARGOS_GREMIO.items():
            estado = estado_encargo_gremio(mid)
            if encargo_gremio_disponible(mid):
                opciones.append(("Encargo disponible: " + d["titulo"], ("ver", mid)))
            elif estado == "aceptado":
                opciones.append(("En curso: " + d["titulo"], ("estado", mid)))
            elif estado == "resuelto":
                opciones.append(("Cobrar: " + d["titulo"], ("cobrar", mid)))
        opciones.append(("¿Quién es Wren?", ("wren", None)))
        opciones.append(("Nos vemos", ("salir", None)))
        return opciones

label bienvenida_irene:
    if not flags.get("irene_bienvenida", False):
        show irene1 at sprite_dialogo
        irene "Bienvenidos al gremio. Soy Irene; llevo el registro de encargos y me aseguro de que nadie se vaya sin cobrar lo que le corresponde."
        irene "Si buscan trabajo, hablen conmigo. Les diré qué hay disponible y dónde tienen que ir. Después vuelvan para que verifique el encargo y les entregue la recompensa."
        irene "Wren es una de nuestras curanderas. Si van a salir juntos, acuerden primero las condiciones con ella."
        $ flags["irene_bienvenida"] = True
        $ flags["wren_presentada"] = True
        $ agregar_diario("Irene, la recepcionista del gremio, administra los contratos y sus recompensas. Me habló de Wren, una curandera que trabaja con los aventureros.")
        hide irene1
    return

label conversacion_irene:
    show irene1 at sprite_dialogo
    call bienvenida_irene
    show irene1 at sprite_dialogo
    call dialogo_recepcionista_gremio
    hide irene1
    return

label irene_tablon:
    irene "Veamos tu registro. Los trabajos pendientes de cobro también están aquí."
    while True:
        $ _irene_accion, _irene_mid = renpy.display_menu(opciones_irene())
        if _irene_accion == "salir":
            return
        elif _irene_accion == "fugitivo":
            call encargo_escolta_bastian
        elif _irene_accion == "personal":
            call encargo_personal_gremio(_irene_mid)
        elif _irene_accion == "wren":
            irene "Wren trabaja por su cuenta: cincuenta monedas por cuatro combates. Las condiciones se acuerdan con ella."
            irene "Mis encargos y sus contrataciones son cosas distintas. Podés realizar los trabajos con el equipo que elijas."
        elif _irene_accion == "ver":
            $ _irene_d = ENCARGOS_GREMIO[_irene_mid]
            $ _irene_descripcion = _irene_d["descripcion"]
            $ _irene_oro = _irene_d["oro"]
            irene "[_irene_descripcion]"
            irene "La paga es de [_irene_oro] monedas. Primero debes realizar el encargo y después volver conmigo."
            menu:
                "Aceptar el encargo":
                    $ aceptar_encargo_gremio(_irene_mid)
                    irene "Queda registrado. La ubicación y el objetivo están en tu diario."
                "Ahora no":
                    pass
        elif _irene_accion == "estado":
            $ _irene_d = ENCARGOS_GREMIO[_irene_mid]
            $ _irene_destino = MAPA_NOMBRE[_irene_d["nodo"]]
            irene "Este sigue en curso. Ve a [_irene_destino] y realiza el encargo; después vuelve conmigo."
        elif _irene_accion == "cobrar":
            $ _irene_d = ENCARGOS_GREMIO[_irene_mid]
            $ _irene_oro = _irene_d["oro"]
            $ _irene_pagado = cobrar_encargo_gremio(_irene_mid)
            if _irene_pagado:
                irene "Confirmado. Aquí tienes las [_irene_oro] monedas y los suministros acordados. Gracias por el trabajo."
    return

label ejecutar_encargo_gremio(mid):
    if estado_encargo_gremio(mid) != "aceptado":
        return
    $ _contrato_actual = mid
    $ _contrato_d = ENCARGOS_GREMIO[mid]
    if _contrato_d.get("label"):
        $ _contrato_label = _contrato_d["label"]
        call expression _contrato_label
    else:
        $ _party_contrato = list(party_activa)
        $ _reserva_contrato = list(party_reserva)
        if mid == "goblins":
            "Los goblins salen al paso en el sendero que Irene señaló."
            $ _contrato_enemigos = [crear_enemigo_db("goblin_ratero"), crear_enemigo_db("goblin_merodeador")]
        elif mid == "escolta":
            "El comerciante recoge sus bolsas. Antes de llegar a las puertas, un lobo sale de entre los árboles."
            $ _contrato_enemigos = [crear_enemigo_db("lobo_ceniza")]
        else:
            "Un goblin junto al camino lleva el registro con el sello del gremio."
            $ _contrato_enemigos = [crear_enemigo_db("goblin_merodeador")]
        call iniciar_batalla(_contrato_enemigos, "bg_bosque_gris")
        $ _contrato_victoria = _return
        if _contrato_victoria:
            $ resolver_encargo_gremio(_contrato_actual)
            "El encargo está resuelto. Debes regresar con Irene para cobrar."
    return
