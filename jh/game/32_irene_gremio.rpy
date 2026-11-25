# Irene centraliza aceptación, seguimiento y pago de los contratos del gremio.
default gremio_encargos = {}
default gremio_goblins_derrotados = 0

init python:
    ENCARGOS_GREMIO = {
        "goblins": {"titulo": "Limpiar el sendero de goblins", "descripcion": "Derrota a diez goblins que asaltan los caminos de Ciudadela.", "nodo": "sendero_karmilla", "oro": 20, "objetos": {"pocion": 1}, "previo": None},
        "escolta": {"titulo": "Escoltar al comerciante", "descripcion": "Silvan espera en las puertas de Ciudadela. Quiere una escolta hasta una cueva para extraer rocas y regresar con su cargamento.", "nodo": "puertas_ciudadela", "oro": 25, "objetos": {}, "previo": "goblins"},
        "objeto": {"titulo": "Recuperar el registro robado", "descripcion": "Un goblin se llevó un registro del gremio. Lo vieron cerca del puente derrumbado.", "nodo": "llegada_puente_ciudadela", "oro": 30, "objetos": {"pocion": 1}, "previo": "escolta"},
        "mina_herramientas": {"titulo": "Herramientas para la mina", "descripcion": "Grogf y su cuadrilla reabrieron la mina tras la caída del dragón. Thrain tiene un cargamento de picos y herramientas listo para ellos.", "nodo": "mina_entrada", "oro": 35, "objetos": {"pocion": 1}, "label": "encargo_mina_herramientas", "flag": "mina_herramientas_entregada", "previo": "objeto", "requiere": "mina_rehabitada"},
        "mina_caceria": {"titulo": "Cacería en la cueva", "descripcion": "Las bestias de la roca viva siguen saliendo a la galería y frenan el trabajo de los mineros.", "nodo": "subsuelo_tramo_2", "oro": 40, "objetos": {"eter": 1}, "label": "encargo_mina_caceria", "flag": "mina_caza_completa", "previo": "mina_herramientas"},
        "mina_san_jorsten": {"titulo": "El Día de San Jorsten", "descripcion": "Los mineros deben descansar por tradición. Grogf quiere pasar el feriado en la Ciudadela con su gente.", "nodo": "ciudadela_plaza", "oro": 30, "objetos": {"pocion": 1}, "label": "encargo_mina_san_jorsten", "flag": "mina_san_jorsten_completado", "previo": "mina_caceria"},
        "mina_regreso_dragon": {"titulo": "El regreso del dragón", "descripcion": "El Dragón de la Falla volvió a la mina. Los mineros lo están conteniendo dentro de las galerías.", "nodo": "subsuelo_tramo_5", "oro": 80, "objetos": {"pocion": 2}, "label": "mina_regreso_dragon", "flag": "dragon_falla_regreso_derrotado", "previo": "mina_san_jorsten"},
        "manticora": {"titulo": "Mantícora Alfa", "descripcion": "Encargo especial para grupos experimentados: localizar y derrotar a la Mantícora Alfa.", "nodo": "sendero_karmilla", "oro": 80, "objetos": {"aguijon_manticora": 2}, "label": "miniboss_manticora", "flag": "gremio_manticora"},
        "ciclope": {"titulo": "Cíclope Acorazado", "descripcion": "Encargo especial para grupos experimentados: derrotar al Cíclope Acorazado.", "nodo": "sendero_karmilla", "oro": 100, "objetos": {"mineral_miasma": 1}, "label": "miniboss_ciclope", "flag": "gremio_ciclope"},
        "sirena": {"titulo": "Sirena Matriarca", "descripcion": "Encargo especial para grupos experimentados: seguir el rastro de la Sirena Matriarca desde el camino exterior.", "nodo": "camino_exterior_ciudadela", "oro": 90, "objetos": {"cristal_marino": 2}, "label": "miniboss_sirena", "flag": "gremio_sirena"},
    }
    ENCARGOS_INICIALES = ("goblins", "escolta", "objeto")

    RELATOS_ENCARGOS_GREMIO = {
        "goblins": {
            "contexto": "Los goblins eligen a quienes cargan bolsas y no pueden correr. Los vecinos ya están dando un rodeo para entrar a Ciudadela; lo que empieza como un robo termina dejando a alguien sin comida o medicinas.",
            "condiciones": "Búscalos en el sendero del Bosque. Son grupos de tres; necesito diez goblins derrotados desde que aceptas el trabajo. También cuentan los goblins de otros combates normales durante el encargo. Vuelve cuando completes los diez.",
            "objetivo": "Derrota a 10 goblins; el sendero del Bosque permite buscarlos. Después informa a Irene y cobra.",
            "cierre": "Diez goblins fueron derrotados. Irene registró el trabajo y pagó el encargo.",
            "respuesta": "Bien. Que una familia pueda pasar con sus bolsas sin perderlas ya es un resultado. Si aparecen nuevos ataques, abriré otro aviso; este queda cerrado.",
        },
        "escolta": {
            "contexto": "Silvan paga por entrar, trabajar y volver con su cargamento. Dice que busca rocas para vender. No lleva luchadores y la cueva está fuera del recorrido que vigila la patrulla.",
            "condiciones": "Encuéntralo en las puertas y escucha sus instrucciones antes de salir. No basta con vencer a un animal del camino: debe regresar con ustedes. Si sus condiciones cambian, quiero que me lo cuentes al volver.",
            "objetivo": "Habla con Silvan en las puertas, escóltalo a la cueva y de regreso a Ciudadela; después informa a Irene.",
            "cierre": "Silvan regresó con el cargamento. La escolta descubrió que también extrae crías del nido; Irene recibió el informe y pagó el trayecto completado.",
            "respuesta": "Silvan llegó con el cargamento; esa parte está cumplida. Pero pedir una escolta para extraer rocas y ocultar lo del nido cambia el riesgo del trabajo. Voy a dejarlo anotado para la próxima solicitud.",
        },
        "objeto": {
            "contexto": "El registro robado contiene quién pidió cada trabajo y qué paga quedó comprometida. Sin él, un recibo perdido puede convertir el sueldo de alguien en una discusión. No quiero que los aventureros ni quienes pidieron ayuda tengan que pagar ese desorden.",
            "condiciones": "Un goblin lo llevó hacia el puente derrumbado. Busca el cuaderno con el sello del gremio y recupéralo. El papel importa más que la bolsa que lo acompañaba; no necesito que persigas a nadie después de recuperarlo.",
            "objetivo": "Recupera el registro con el sello del gremio junto al puente derrumbado y devuélvelo a Irene.",
            "cierre": "El registro robado volvió al gremio. Irene recuperó las solicitudes y los pagos pendientes y entregó la recompensa.",
            "respuesta": "El sello está entero y las últimas páginas todavía se leen. Con esto puedo comprobar los pagos pendientes sin pedirle a cada persona que demuestre otra vez lo que hizo.",
        },
        "manticora": {
            "contexto": "Los avisos del sendero hablan de una mantícora, no de otra manada de lobos. Una criatura así puede alcanzar a alguien que se aleje del grupo; mandar escoltas pequeñas una por una solo multiplicaría el peligro.",
            "condiciones": "Busquen a la Mantícora Alfa desde el sendero del Bosque. Es un contrato para un grupo preparado: lleven curas y acuerden cómo retirarse antes de entrar. Si no pueden sostener la pelea, el informe vale más que otro desaparecido.",
            "objetivo": "Localiza y vence a la Mantícora Alfa en el sendero del Bosque; informa a Irene para cobrar.",
            "cierre": "La Mantícora Alfa fue derrotada. Irene cerró el aviso de peligro y entregó la paga del contrato.",
            "respuesta": "Cerrar este aviso evita que otra escolta entre pensando que solo hay lobos. La recompensa incluye los aguijones acordados; no los manipulen con la mano descubierta.",
        },
        "ciclope": {
            "contexto": "El Cíclope Acorazado convierte el sendero en un cuello de botella: no hace falta que persiga a todos si nadie se atreve a pasar junto a él. Los viajeros esperan y la patrulla no tiene gente para enfrentarlo y vigilar las puertas a la vez.",
            "condiciones": "Su armadura es la razón de la paga. No cuenten con derribarlo repitiendo el mismo golpe. Partan desde el sendero del Bosque, observen sus defensas y vuelvan si les faltan recursos.",
            "objetivo": "Vence al Cíclope Acorazado en el sendero del Bosque y vuelve con Irene para cerrar el aviso.",
            "cierre": "El Cíclope Acorazado fue derrotado. Irene cerró el aviso que impedía atravesar el sendero y pagó al grupo.",
            "respuesta": "Ahora la patrulla puede concentrarse en vigilar el paso. No voy a dar el sendero entero por seguro, pero esa amenaza concreta ya está resuelta.",
        },
        "sirena": {
            "contexto": "La Sirena Matriarca atrae a quienes se apartan del camino. Los testimonios no coinciden en lo que escucharon, pero sí en que siguieron la voz antes de advertir que estaban solos. No quiero tratar esas desapariciones como simples descuidos.",
            "condiciones": "El rastro empieza en el camino exterior. Mantengan al grupo unido; si alguno empieza a actuar confundido, ocúpense de él antes de seguir atacando. El encargo termina al vencer a la Matriarca y traer el informe.",
            "objetivo": "Sigue el rastro desde el camino exterior, derrota a la Sirena Matriarca y vuelve con Irene.",
            "cierre": "La Sirena Matriarca fue derrotada. Irene registró el informe de la cacería y entregó el pago y los cristales acordados.",
            "respuesta": "Voy a adjuntar su informe a los avisos del camino exterior. Saber cómo actúa una amenaza ayuda incluso después de derrotarla: los viajeros deben reconocer las señales.",
        },
        "mina_herramientas": {
            "contexto": "Tras la caída del dragón, Grogf y su cuadrilla volvieron a la mina. Thrain preparó un cargamento de picos, cuñas y herramientas para ellos, pero nadie ha podido llevarlo hasta la entrada de la cueva.",
            "condiciones": "Recoge el cargamento en la forja de Thrain y llévalo a la entrada de la mina. Los mineros quieren revisar la carga ellos mismos antes de firmar la entrega.",
            "objetivo": "Lleva el cargamento de Thrain a la entrada de la mina y habla con Grogf y Maura.",
            "cierre": "El cargamento llegó a la mina. Grogf, Maura, Brummel y Torkeyn recibieron las herramientas y compartieron su mesa con el grupo.",
            "respuesta": "Herramientas que llegan enteras son una semana de trabajo que no se pierde. Anotaré la entrega y hablaré con Thrain del siguiente pedido.",
        },
        "mina_caceria": {
            "contexto": "El ruido de la labor atrae bestias de la roca viva. No son un ejército, pero cada día que salen obligan a los mineros a dejar el frente y perder turnos.",
            "condiciones": "Grogf quiere el paso limpio antes de abrir la galería profunda: cinco armadillos ocres, cinco murciélagos de eco, cinco arañas de pedernal y cinco escarabajos de cuarzo. Brummel lleva la cuenta.",
            "objetivo": "Caza cinco ejemplares de cada bestia de la cueva (armadillo ocre, murciélago de eco, araña de pedernal y escarabajo de cuarzo) y vuelve con Irene.",
            "cierre": "La cueva quedó despejada de las bestias que frenaban la labor. Los mineros retomaron el turno completo.",
            "respuesta": "Brummel trajo la cuenta y cuadra. Con la galería despejada puedo cerrar el aviso; si vuelven a salir, ya sabemos por dónde.",
        },
        "mina_san_jorsten": {
            "contexto": "El Día de San Jorsten Vardjord es jornada de descanso obligatorio para los mineros. Grogf no negocia la tradición, y su gente lleva meses sin ver nada que no sea roca.",
            "condiciones": "Acompáñalos durante el feriado: el duelo de exhibición en el Coliseo por la mañana, el mercado artesanal por la tarde y la taberna de noche. No hay combate previsto.",
            "objetivo": "Pasa el Día de San Jorsten con Grogf, Maura, Brummel y Torkeyn en la Ciudadela.",
            "cierre": "Los mineros pasaron el feriado en la Ciudadela. Volvieron a la mina con historias y con la sensación de que la superficie también puede ser su casa.",
            "respuesta": "Un día sin picos también es parte del oficio. Gracias por acompañarlos; mañana rendirán el doble y lo saben.",
        },
        "mina_regreso_dragon": {
            "contexto": "El Dragón de la Falla volvió por la grieta y alcanzó al guardia de la entrada. Grogf, Maura, Brummel y Torkeyn lo están conteniendo dentro de las galerías, sin refuerzos y sin salida clara.",
            "condiciones": "Entra por la cámara profunda (quinto tramo) y ayuda a los mineros. La bestia ya conoce la mina y golpea más fuerte que la primera vez: lleva curas y no entres solo.",
            "objetivo": "Defiende la mina del regreso del Dragón de la Falla y vuelve con Irene.",
            "cierre": "El Dragón de la Falla cayó por segunda vez. La mina quedó a salvo y los mineros siguieron en pie.",
            "respuesta": "La mina respira otra vez. El gremio no paga milagros, pero sí paga lo que se cumple: aquí tienes la bolsa y los suministros.",
        },
    }
    for _mid, _relato in RELATOS_ENCARGOS_GREMIO.items():
        ENCARGOS_GREMIO[_mid].update(_relato)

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
        d = ENCARGOS_GREMIO[mid]
        previo = d.get("previo")
        if mid not in ENCARGOS_INICIALES and not encargos_iniciales_cobrados():
            return False
        if previo is not None and estado_encargo_gremio(previo) != "cobrado":
            return False
        # Algunos encargos dependen del estado de la historia (por ejemplo, el
        # arco de la mina solo empieza cuando los enanos vuelven tras el dragón).
        requiere = d.get("requiere")
        if requiere:
            condicion = globals().get(requiere)
            if condicion is not None and not condicion():
                return False
        return True

    def aceptar_encargo_gremio(mid):
        if not encargo_gremio_disponible(mid):
            return False
        # Emergencia por KO de Kael: no se aceptan misiones hasta atenderlo.
        if 'kael_emergencia_puede_aceptar_misiones' in globals() and not kael_emergencia_puede_aceptar_misiones():
            return False
        d = ENCARGOS_GREMIO[mid]
        store.gremio_encargos[mid] = "aceptado"
        iniciar_mision("gremio_" + mid, d["titulo"], d["descripcion"] + " " + d["contexto"], d["objetivo"], "Aceptado")
        if mid == "goblins":
            actualizar_progreso_goblins()
        if mid == "mina_herramientas":
            store.flags["mina_herramientas_contacto_plaza"] = False
            store.flags["mina_herramientas_cargamento"] = True
        if mid == "mina_caceria":
            store.flags["mina_caza_activa"] = True
            store.mina_caza_conteo = {"armadillo_ocre": 0, "murcielago_eco": 0, "arana_pedernal": 0, "escarabajo_cuarzo": 0}
        return True

    def resolver_encargo_gremio(mid):
        if mid == "goblins" and store.gremio_goblins_derrotados < 10:
            return
        if estado_encargo_gremio(mid) == "aceptado":
            store.gremio_encargos[mid] = "resuelto"
            actualizar_mision("gremio_" + mid, objetivo="Vuelve al gremio y habla con Irene para cobrar.", progreso="Resuelto · Recompensa pendiente")

    def actualizar_progreso_goblins():
        if estado_encargo_gremio("goblins") == "aceptado":
            m = store.diario_misiones_secundarias.get("gremio_goblins", {})
            m["objetivo"] = ENCARGOS_GREMIO["goblins"]["objetivo"]
            m["progreso"] = "%d/10 goblins derrotados" % store.gremio_goblins_derrotados
    config.after_load_callbacks.append(actualizar_progreso_goblins)

    def contar_goblins_encargo(batalla):
        # Contar las bajas reales una vez; si huyes, las ya derrotadas cuentan.
        if getattr(batalla,"goblins_encargo_contados",False):
            return
        batalla.goblins_encargo_contados = True
        if estado_encargo_gremio("goblins") != "aceptado":
            return
        cantidad = sum(1 for e in batalla.enemies if not e.vivo
            and getattr(e,"db_id","").startswith("goblin_")
            and not getattr(e,"sin_recompensa",False))
        if not cantidad:
            return
        store.gremio_goblins_derrotados = min(10,store.gremio_goblins_derrotados + cantidad)
        actualizar_progreso_goblins()
        if store.gremio_goblins_derrotados == 10:
            resolver_encargo_gremio("goblins")
        renpy.notify("Goblins derrotados: %d/10" % store.gremio_goblins_derrotados)

    def cobrar_encargo_gremio(mid):
        if estado_encargo_gremio(mid) != "resuelto":
            return False
        d = ENCARGOS_GREMIO[mid]
        store.gremio_encargos[mid] = "cobrado"
        cierre = d["cierre"]
        if mid == "escolta" and store.silvan_postura is None:
            cierre = "Silvan llegó a Ciudadela. Irene verificó la escolta y entregó la recompensa."
        completar_mision("gremio_" + mid, cierre)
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
                avance = " · %d/10" % store.gremio_goblins_derrotados if mid == "goblins" else ""
                opciones.append(("En curso: " + d["titulo"] + avance, ("estado", mid)))
            elif estado == "resuelto":
                opciones.append(("Cobrar: " + d["titulo"], ("cobrar", mid)))
        if not (store.flags.get("irene_wren_explicada", False) or store.flags.get("wren_reclutada", False)
                or store.flags.get("wren_combates_restantes", 0) or store.flags.get("wren_contrataciones", 0)):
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
        $ _irene_accion, _irene_mid = menu_conversacion(opciones_irene())
        if _irene_accion == "salir":
            return
        elif _irene_accion == "fugitivo":
            call encargo_escolta_bastian
        elif _irene_accion == "personal":
            call encargo_personal_gremio(_irene_mid)
        elif _irene_accion == "wren":
            $ flags["irene_wren_explicada"] = True
            irene "Wren trabaja por su cuenta: cincuenta monedas por cuatro combates. Las condiciones se acuerdan con ella."
            irene "Mis encargos y sus contrataciones son cosas distintas. Puedes realizar los trabajos con el equipo que elijas."
        elif _irene_accion == "ver":
            $ _irene_d = ENCARGOS_GREMIO[_irene_mid]
            $ _irene_descripcion = _irene_d["descripcion"]
            $ _irene_oro = _irene_d["oro"]
            irene "[_irene_descripcion]"
            $ _irene_contexto = _irene_d["contexto"]
            $ _irene_condiciones = _irene_d["condiciones"]
            irene "[_irene_contexto]"
            irene "[_irene_condiciones]"
            irene "La paga es de [_irene_oro] monedas. Primero debes realizar el encargo y después volver conmigo."
            menu:
                "Aceptar el encargo":
                    $ _aceptado = aceptar_encargo_gremio(_irene_mid)
                    if _aceptado:
                        irene "Queda registrado. La ubicación y el objetivo están en tu diario."
                    else:
                        irene "No puedo asignarte más trabajo ahora. Atiende a tu compañero herido; cuando esté estable, vuelve."
                "Ahora no":
                    pass
        elif _irene_accion == "estado":
            $ _irene_d = ENCARGOS_GREMIO[_irene_mid]
            $ _irene_objetivo = _irene_d["objetivo"]
            irene "[_irene_objetivo]"
            if _irene_mid == "goblins":
                irene "Llevas [gremio_goblins_derrotados] de 10. El encargo sigue abierto hasta completar los diez."
        elif _irene_accion == "cobrar":
            $ _irene_d = ENCARGOS_GREMIO[_irene_mid]
            $ _irene_oro = _irene_d["oro"]
            $ _irene_pagado = cobrar_encargo_gremio(_irene_mid)
            if _irene_pagado:
                $ _irene_respuesta = _irene_d["respuesta"]
                if _irene_mid == "escolta" and silvan_postura is None:
                    $ _irene_respuesta = "Silvan llegó a Ciudadela. La escolta está cumplida; ya puedo cerrar su solicitud."
                irene "[_irene_respuesta]"
                irene "Confirmado. Aquí tienes las [_irene_oro] monedas y los suministros acordados. Gracias por el trabajo."
    return

label ejecutar_encargo_gremio(mid):
    if mid in OBJETIVOS_ENCARGO_UNICOS and current_node != ENCARGOS_GREMIO[mid]["nodo"]:
        return
    if estado_encargo_gremio(mid) != "aceptado":
        return
    if mid == "escolta":
        call escolta_silvan_cueva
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
            $ _contrato_enemigos = [crear_enemigo_db("goblin_ratero"), crear_enemigo_db("goblin_merodeador"), crear_enemigo_db("goblin_ratero")]
        else:
            "Un goblin junto al camino lleva el registro con el sello del gremio."
            $ _contrato_enemigos = [crear_enemigo_db("goblin_merodeador")]
        call iniciar_batalla(_contrato_enemigos, "bg_bosque_gris")
        $ _contrato_victoria = _return
        if _contrato_victoria:
            if _contrato_actual == "goblins":
                if gremio_goblins_derrotados < 10:
                    "Este grupo ya no bloquea el paso. Llevamos [gremio_goblins_derrotados]/10 goblins derrotados; debemos seguir buscando."
                    return
                "Ya hemos derrotado a los diez goblins del encargo. Podemos llevarle el informe a Irene."
            else:
                "Recuperamos el cuaderno con el sello del gremio. Algunas hojas están manchadas, pero los nombres y las cantidades todavía se leen. Lo guardamos para entregarlo a Irene."
            $ resolver_encargo_gremio(_contrato_actual)
            "El encargo está resuelto. Debes regresar con Irene para cobrar."
    return
