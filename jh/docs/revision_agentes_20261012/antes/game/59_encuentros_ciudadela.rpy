# Convivencia incidental al visitar un lugar, antes o después del reclutamiento.
init 840 python:
    ENCUENTROS_LOCALES_CIUDADELA = {
        "templo_refugio": ("elyra",),
        "biblioteca": ("theron", "wren"),
        "herreria_thrain": ("sable",),
        "muelle_ciudadela": ("mira",),
        "taberna_marta": ("dorian",),
    }

    def encuentro_local_disponible(pid):
        return (store.flags.get("llegada_ciudadela", False)
                and not campana_activa() and not asalto_en_curso()
                and not store.flags.get("asalto_ciudadela_iniciado", False)
                and store.dia_ciudadela < 30
                and (store.bloque in ("mañana", "tarde") or pid == "dorian")
                and pid in ENCUENTROS_LOCALES_CIUDADELA.get(store.current_node, ())
                and not store.flags.get("encuentro_local_" + pid, False)
                and not store.caidos.get(pid, 0) and campana_vivo(pid)
                and asegurar_recursos(pid)[0]["hp"] > 0
                and (pid != "dorian" or store.flags.get("dorian_recuperado", False)))

    def conocido_encuentro_local(pid):
        return (store.flags.get(pid + "_reclutado", False)
                or store.flags.get(pid + "_reclutada", False)
                or pid in store.party_activa or pid in store.party_reserva
                or (pid == "wren" and store.flags.get("wren_contrataciones", 0)))

label encuentros_locales_ciudadela:
    if encuentro_local_disponible("elyra"):
        call encuentro_elyra_templo
    elif current_node == "biblioteca":
        if encuentro_local_disponible("theron"):
            call encuentro_theron_biblioteca
        if encuentro_local_disponible("wren"):
            call encuentro_wren_biblioteca
    elif encuentro_local_disponible("sable"):
        call encuentro_sable_herreria
    elif encuentro_local_disponible("mira"):
        call encuentro_mira_muelle
    elif encuentro_local_disponible("dorian"):
        call encuentro_dorian_taberna
    return

label encuentro_elyra_templo:
    $ flags["encuentro_local_elyra"] = True
    $ audio_dialogue_mode(True, "elyra")
    $ iniciar_conversacion_nodo("elyra")
    "Elyra aparece en la puerta del templo, se asoma al pasillo y cuenta las salidas con la mirada. Al verte, levanta una mano."
    elyra "¡Hola! Solo estoy de patrulla. Una inspección tranquila, por suerte."
    p "Pensaba que estabas en la muralla."
    elyra "La ciudad sigue existiendo cuando dejo de mirarla desde arriba. Conviene comprobar cómo están las cosas aquí también."
    elyra "¿Y tú? ¿Cómo te va con tu nueva vida en esta ciudad enorme?"
    p "Todavía me pierdo. En casa no necesitaba preguntar cómo volver a casa."
    elyra "Aquí hay gente que lleva años y sigue preguntando. Yo elegiría un sitio al que volver, y aprendería el resto poco a poco."
    p "El templo, por ahora."
    elyra "Es un buen comienzo. Y si nos cruzamos por ahí, puedes saludarme aunque no necesites indicaciones."
    "Elyra se despide y continúa su ronda."
    $ flags["elyra_presentada"] = True
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return

label encuentro_theron_biblioteca:
    $ flags["encuentro_local_theron"] = True
    $ audio_dialogue_mode(True, "theron")
    $ iniciar_conversacion_nodo("theron")
    "Theron tiene tres libros abiertos y un dedo sobre la misma línea. Pruebas a saludarlo. No levanta la vista."
    p "Disculpa..."
    theron "Un momento. Esta traducción cambia una palabra y, con ella, toda la conclusión."
    "Esperas. Theron pasa una página, vuelve a la anterior y escribe algo en el margen de sus notas."
    p "¿Un momento largo?"
    theron "Si supiera cuánto va a tardar, ya tendría la respuesta."
    "Por fin te mira. Parece sorprendido de encontrarte todavía ahí."
    if conocido_encuentro_local("theron"):
        theron "Ah, eres tú. Perdona. Cuando encuentre dónde está el error, podré conversar sin responderle al libro en vez de a ti."
    else:
        theron "Ah. Perdona. Theron. Cuando encuentre dónde está el error, podré conversar sin responderle al libro en vez de a ti."
    p "Entonces te dejo ganar esa discusión."
    theron "No tiene por qué haber un ganador. Basta con que el libro admita que está equivocado."
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return

label encuentro_wren_biblioteca:
    $ flags["encuentro_local_wren"] = True
    $ audio_dialogue_mode(True, "wren")
    $ iniciar_conversacion_nodo("wren")
    "En otra mesa, Wren compara un dibujo de una planta con sus apuntes. Cuando te acercas, pone un dedo sobre la línea que estaba leyendo."
    p "¿Te pillo ocupada?"
    wren "Sí. Estoy comprobando una dosis. Y necesito terminar esta línea antes de hablar."
    "Esperas a que anote una cifra. Wren cierra el cuaderno, dejando el dedo dentro para marcar la página."
    wren "Ahora sí. ¿Necesitas algo urgente?"
    p "Solo iba a saludar."
    if conocido_encuentro_local("wren"):
        wren "Hola. Si lo que necesitas puede esperar, dame un rato. Quiero comprobar esto antes de volver al trabajo."
    else:
        wren "Hola. Soy Wren. Si necesitas una curandera, me encontrarás en el gremio. Hoy estoy leyendo."
    p "Entendido. No te quito más tiempo."
    wren "Gracias. Y deja esa ventana como está; si corre aire, se vuelan las notas."
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return

label encuentro_sable_herreria:
    $ flags["encuentro_local_sable"] = True
    $ audio_dialogue_mode(True, "sable")
    $ iniciar_conversacion_nodo("sable")
    "Esperas tu turno en la herrería. Delante de ti, Sable descarga sus armas sobre el mostrador, una por una."
    sable "El hacha perdió el filo. La espada tiene una grieta junto a la guarda. Y el arco se está doblando hacia un lado."
    thrain "¿Los trajiste a reparar o estás intentando que me retire?"
    sable "Los necesito equilibrados. El arco se desvía al soltar, incluso compensando el agarre."
    thrain "Y la espada no va a dejar de agrietarse porque le hables con tanta seguridad."
    sable "Por eso te la traje."
    thrain "Vale. Deja todo en la mesa y vuelve mañana. Hay alguien detrás de ti y quiero atenderlo antes de que se haga anciano."
    "Sable mira hacia atrás y se aparta lo justo para dejarte pasar."
    sable "Te toca. Si vienes por un arma, pruébala antes de llevártela. El peso importa más que lo bonita que se vea."
    p "Trabajaba en una forja. Algo de eso se me quedó."
    if conocido_encuentro_local("sable"):
        sable "Lo sé. Por eso esperaba que tú no eligieras solo por el brillo."
    else:
        sable "Entonces ya llevas ventaja. Soy Sable."
    thrain "Y yo sigo siendo el que tiene que arreglarlas. El siguiente, por favor."
    "Sable se despide. Thrain aparta sus armas y deja libre el mostrador para atenderte."
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return

label encuentro_mira_muelle:
    $ flags["encuentro_local_mira"] = True
    $ audio_dialogue_mode(True, "mira")
    $ iniciar_conversacion_nodo("mira")
    "Mira se ha detenido junto al agua. Por un momento sigue con la mirada una ola, sin prestar atención a las voces del muelle."
    mira "No recordaba la última vez que había visto el mar."
    p "¿Habías venido aquí?"
    mira "Aquí no. Una vez fui con mi familia. Estaba tan emocionada que no quería perder ni un minuto en la orilla."
    mira "Volví a casa quemada. Mi padre se pasó todo el camino diciéndome que debía tener más cuidado y usar la crema que me había dado mi madre."
    p "¿No te la habías puesto?"
    mira "La perdí nada más llegar. Y le dije que sí me la había puesto."
    "Mira se ríe, y enseguida se lleva una mano a la mejilla, como si aún pudiera recordar el ardor."
    mira "Me enfadé porque no me creía. Y tenía toda la razón."
    "Su risa se apaga. Mira vuelve a mirar el agua."
    mira "Me pregunto si estarán bien. Si habrán encontrado un sitio donde quedarse..."
    p "Mira..."
    mira "¿Me dejas un momento a solas? Solo un momento."
    p "Claro. Estaré cerca."
    "Te apartas unos pasos y le dejas el silencio que ha pedido."
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return

label encuentro_dorian_taberna:
    $ flags["encuentro_local_dorian"] = True
    $ audio_dialogue_mode(True, "dorian")
    $ iniciar_conversacion_nodo("dorian")
    "Marta recoge una jarra delante de Dorian antes de que consiga pedir otra."
    marta "Ya has tomado suficiente. Ahora te toca descansar."
    dorian "¡Pero si solo llevo cuatro!"
    marta "Y ya llevas tres intentos de ponerte de pie. No te sirvo otra."
    "Dorian se levanta con mucho cuidado. Marta le señala la puerta y lo acompaña hasta el umbral."
    p "¿Cuatro te han dejado así?"
    dorian "Mi padre no me dejaba beber. No he tenido tantas oportunidades de practicar."
    marta "Pues aquí no vas a entrenar eso. Agua, cama y mañana me das las gracias."
    dorian "Estoy perfectamente. Solo necesito que el suelo deje de moverse."
    p "Vamos a descansar."
    "Dorian acepta apoyarse en tu hombro. Marta te entrega un vaso de agua antes de dejaros salir."
    marta "Y que no vuelva hoy a decirme que solo quería una más."
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return
