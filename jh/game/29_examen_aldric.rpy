# Misión de cumpleaños: aprender con los vecinos antes de la prueba.
init python:
    EXAMEN_ALDRIC = [
        ("¿Qué nombre recibe la deidad venerada por Ysolda?", ("Morwena", "Redia", "Karmilla"), 1, "Ysolda habla de Redia en sus oraciones."),
        ("¿Cuántos Dones elementales existen?", ("Cuatro", "Ocho", "Seis"), 2, "Fuego, Agua, Tierra, Aire, Luz y Sombra: seis."),
        ("¿Qué atributo aumenta directamente el tu ataque físico?", ("Fuerza", "Carisma", "Sabiduría"), 0, "La Fuerza aumenta el ataque físico; la defensa del enemigo también influye en el daño."),
        ("Después de varias peleas, ¿por qué conviene descansar y no ignorar la fatiga?", ("Para ganar un Don nuevo", "Para recuperar HP y PM y descansar", "Para resucitar automáticamente a todos"), 1, "Dormir recupera los recursos de los vivos; no reemplaza la reanimación."),
        ("Según Ysolda, ¿qué ocurre con el alma cuando muere el cuerpo?", ("Desaparece inmediatamente", "Pasa al arma que llevaba", "Puede seguir ligada a personas, promesas, lugares u objetos antes de cruzar"), 2, "La muerte del cuerpo no borra el alma. Si ya cruzó, no debemos forzar su regreso."),
        ("¿Cuánto recupera una poción cuando falta suficiente salud?", ("30% del HP máximo, con mínimo de 30 HP", "Siempre todo el HP", "30% del HP que te queda"), 0, "Cura el 30% del máximo, con mínimo de 30, sin superar el HP máximo."),
        ("¿Qué son los PM o MP?", ("Monedas para comprar armas", "Puntos de magia que gastan los hechizos y algunas habilidades", "Puntos de movimiento entre casas"), 1, "Los PM son la reserva necesaria para ejecutar habilidades que tienen coste mágico."),
        ("¿De dónde proceden originalmente los Dones?", ("De los reyes actuales", "Del gremio de aventureros", "De los Antiguos"), 2, "Su origen está en los Antiguos; los portadores actuales pueden transmitirlos."),
        ("¿Cómo obtienes un Don?", ("Lo recibe de un portador capaz de transmitirlo y solo puede elegir uno", "Compra dos y los mezcla", "Nace durante cualquier fiesta"), 0, "La elección es única y requiere un portador que pueda transmitir su Don."),
        ("Un compañero cae a cero HP. ¿Qué necesita para volver a luchar?", ("Una poción corriente", "Un estimulante o una batería con desfibrilador", "Cambiar de arma"), 1, "El estimulante devuelve 1 PV. La batería necesita desfibrilador propio o a Wren en el equipo; las pociones y dormir no reaniman."),
    ]

    def preparando_examen_aldric():
        return bool(store.flags.get("aldric_examen_aceptado", False) and not store.flags.get("aldric_examen_aprobado", False))

    def examen_aldric_disponible():
        return preparando_examen_aldric() and store.dia >= store.flags.get("aldric_examen_dia", store.dia + 1)

    def aceptar_examen_aldric():
        if store.flags.get("aldric_examen_aceptado") or store.flags.get("aldric_examen_aprobado"):
            return False
        store.flags["aldric_examen_aceptado"] = True
        store.flags["aldric_examen_dia"] = store.dia + 1
        iniciar_mision("examen_aldric", "La prueba de cumpleaños", "Aldric me felicitó y me invitó a demostrar que estoy preparado para elegir un Don. Tomás también hará el examen.", "Pregunta a Ysolda, Bram, Miranda y el soldado; vuelve a la escuela a partir de mañana. Diez preguntas, siete aciertos para aprobar.", "Preparación · examen desde el día %d" % (store.dia + 1))
        return True

    def entregar_premio_examen_aldric():
        cantidad = max(0, int(store.flags.get("aldric_premio_pendiente", 0)))
        item = store.flags.get("aldric_premio_objeto", "pocion")
        real = agregar_item_limitado(item, cantidad) if cantidad else 0
        store.flags["aldric_premio_pendiente"] = cantidad - real
        if real:
            agregar_diario("Recogí %d %s del premio de Aldric." % (real, nombre_item_visible(item)))
            renpy.notify("Premio de Aldric: %s ×%d" % (nombre_item_visible(item), real))
        return real

    def resolver_examen_aldric(aciertos):
        if not examen_aldric_disponible():
            return None
        aciertos = max(0, min(10, int(aciertos)))
        store.flags["aldric_examen_intentos"] = store.flags.get("aldric_examen_intentos", 0) + 1
        store.flags["aldric_examen_ultimo"] = aciertos
        store.flags["tomas_examen_hecho"] = True
        if aciertos < 7:
            actualizar_mision("examen_aldric", objetivo="Repasa con los vecinos y vuelve con Aldric para reintentar; necesitas siete aciertos.", progreso="Último intento: %d/10" % aciertos)
            return False
        store.flags["aldric_examen_aprobado"] = True
        store.flags["aldric_examen_premiado"] = True
        store.flags["aldric_premio_objeto"] = "antidoto" if store.inventario.get("pocion", 0) > 6 else "pocion"
        store.flags["aldric_premio_pendiente"] = 4
        store.intelecto = min(STAT_MAX, store.intelecto + 1)
        entregar_premio_examen_aldric()
        completar_mision("examen_aldric", "Aprobé con %d/10. Gané un punto de Intelecto y cuatro objetos; Aldric guarda los que no caben en mi mochila." % aciertos)
        agregar_diario("Aldric me concedió +1 Intelecto al aprobar su examen de cumpleaños.")
        return True

label examen_aldric:
    if not examen_aldric_disponible():
        aldric "Primero acepta la prueba y vuelve a partir del día siguiente. Si ya aprobaste, no hace falta repetirla."
        return
    if not flags.get("tomas_examen_hecho", False):
        show tomas1 at sprite_nodo(640)
        tomas "¿Puedo sentarme lejos de la ventana? Si veo el huerto, me acuerdo de todo menos de lo que estudié."
        aldric "Siéntate. Y deja de negociar con los muebles."
        p "Suerte, Tomás."
        tomas "Diez preguntas. Tampoco pueden ser diez catástrofes, ¿no?"
        hide tomas1
    aldric "Diez preguntas. Siete aciertos. Lee antes de contestar; no voy a cambiar una pregunta porque la hayas leído deprisa."
    $ aciertos = 0
    $ _examen_numero = 0
    while _examen_numero < len(EXAMEN_ALDRIC):
        $ _pregunta, _opciones, _correcta, _explicacion = EXAMEN_ALDRIC[_examen_numero]
        $ _numero_visible = _examen_numero + 1
        aldric "Pregunta [_numero_visible]/10: [_pregunta]"
        $ _respuesta = renpy.display_menu([(texto, i) for i, texto in enumerate(_opciones)])
        if _respuesta == _correcta:
            $ aciertos += 1
            aldric "Correcto."
        else:
            aldric "Incorrecto."
        aldric "[_explicacion]"
        $ _examen_numero += 1
    $ _aprobado = resolver_examen_aldric(aciertos)
    if _aprobado:
        aldric "[aciertos] de diez. Aprobado. No te sabes el mundo entero, pero ya sabes hacer preguntas útiles."
        if flags["aldric_premio_objeto"] == "antidoto":
            aldric "Llevas más de seis pociones. Te daré cuatro antídotos para que no confundas estar preparado con llevar cuatro veces lo mismo."
        else:
            aldric "Tu premio son cuatro pociones. Usalas con más cuidado del que algunos usan sus respuestas."
        aldric "Y lo aprendido se queda contigo: ganaste un punto de Intelecto."
        if flags.get("aldric_premio_pendiente", 0):
            aldric "La mochila está llena. Te guardaré los objetos que faltan; ven a recogerlos cuando tengas espacio."
    else:
        aldric "[aciertos] de diez. Necesitabas siete. Puedes repetirlo después de estudiar; el fracaso no te prohíbe aprender."
    return

label examen_pista_bram:
    bram "Seis Dones: Fuego, Agua, Tierra, Aire, Luz y Sombra. Su origen está en los Antiguos. Hoy solo un portador que sepa hacerlo puede transmitir uno; tú solo puedes elegir uno."
    p "¿Y puedo cambiar de arma sin cambiar de Don?"
    bram "Claro. El arma y el Don no son lo mismo. Cada tipo de arma tiene su propia maestría; puedes revisar sus bonos antes de equiparla. En la herrería puedes comprar armas y comparar sus características antes de elegir."
    bram "Para golpear más fuerte necesitas Fuerza. Pero el arma, la defensa de tu adversario y tu preparación también cuentan. Una espada no piensa por ti."
    $ agregar_diario("Apuntes del examen: Bram explicó los seis Dones, los Antiguos, su transmisión única y la Fuerza para el ataque físico.")
    return

label examen_pista_ysolda:
    ysolda "Hablo de Redia. Algunos aquí la nombran como San Redia en las ofrendas; ese nombre acompaña nuestras oraciones."
    ysolda "Cuando el cuerpo muere, el alma no desaparece. Puede seguir ligada a personas, promesas, lugares u objetos antes de cruzar. Si ya cruzó, no debemos forzar su regreso."
    p "¿Y una poción puede levantar a un compañero caído?"
    ysolda "No. Necesita reanimación antes de volver a recibir los cuidados habituales."
    $ flags["ysolda_lore_muerte"] = True
    $ agregar_diario("Apuntes del examen: Redia; tránsito del alma; un compañero caído necesita reanimación, no una poción corriente.")
    return

label examen_pista_miranda:
    $ flags["dialogo_pociones_explicadas"] = True
    $ flags["dialogo_dupocion_explicada"] = True
    miranda "Una poción recupera el treinta por ciento del HP máximo, como mínimo treinta puntos. Si te faltan menos, solo cura lo que falta."
    miranda "La dupoción restaura el doble que una poción corriente y cuesta el doble. Solo la venden las boticarias; tampoco puede reanimar a un compañero caído."
    miranda "El antídoto trata veneno, quemaduras, sangrado, ceguera y barro adherido durante el combate. No devuelve HP ni borra todas las maldiciones. Fuera de una pelea no hace falta gastarlo: esos estados terminan al acabar el encuentro."
    miranda "Un estimulante alquímico reanima con un punto de vida, sin máquina. Una batería necesita un desfibrilador y devuelve la salud que recuperaría una poción."
    miranda "El tónico recupera un cuarto de los PM máximos, con mínimo de veinte. No lo desperdicies si apenas te falta magia."
    miranda "Los PM, o MP, son puntos de magia: la reserva que gastas en hechizos y algunas habilidades. Un tónico ayuda a recuperarla."
    p "¿Entonces una poción sirve para todo?"
    miranda "Si sirviera para todo, yo tendría una sola estantería."
    miranda "El estimulante cuesta 70 monedas y la batería 95. En Ciudadela puedes comprar la máquina por 1000; una sanadora como Wren lleva la suya. Sin ella en el equipo ni máquina propia, una batería no te servirá."
    $ agregar_diario("Apuntes del examen: poción = 30% HP máximo (mínimo 30); dupoción = doble curación y doble precio, solo boticarias; tónico = 25% PM máximo (mínimo 20); antídoto trata veneno, quemadura, sangrado, ceguera y barro en combate; estimulante = 1 PV; batería requiere desfibrilador propio o Wren en el equipo y recupera como una poción; PM/MP son puntos de magia.")
    return

label examen_pista_soldado:
    soldado "La fatiga no es una medalla. Dormir te devuelve HP y PM y te permite descansar antes de otra pelea. Agotar tus recursos y seguir por orgullo no es una estrategia."
    soldado "Mira el orden de turnos: la Agilidad influye en cuándo vuelves a actuar. Usar un objeto también consume el turno. No esperes a estar a un golpe de caer para pensar a quién curar."
    soldado "Defender reduce a la mitad el siguiente golpe y adelanta tu próximo turno. No te protege para siempre: después tienes que volver a decidir. Huir funciona parecido: te preparas, adelantas turno y en el siguiente se resuelve el intento; si fallas, aún puedes actuar, pero huir deja la espalda expuesta y te vuelve muy vulnerable a críticos."
    soldado "No confundas cansancio con estar caído: dormir o beber una poción no reanima a un compañero. Primero consigue ayuda o un objeto de reanimación."
    $ agregar_diario("Apuntes del examen: dormir recupera HP y PM de los vivos; descanso y reanimación son cuidados diferentes.")
    return

label examen_pista_nadia:
    nadia "No todo lo que deja un monstruo es basura. La madera dura, las placas y los minerales pueden servir en la forja; algunos ingredientes de alquimia interesan a Miranda."
    p "¿Entonces vendo todo lo que encuentre?"
    nadia "Primero mira las recetas. Vender la última pieza que necesitabas para una mejora es una manera cara de hacer espacio. Y no todos los enemigos dejan lo mismo ni lo dejan siempre."
    nadia "A veces también llevan algo robado. Una pertenencia con dueño no es lo mismo que un material: pregunta en el pueblo antes de deshacerte de ella."
    $ agregar_diario("Apuntes de Nadia: el botín puede servir para recetas o venderse; revisar materiales y monedas necesarios antes de vender. Las pertenencias robadas se devuelven a sus dueños.")
    return

label examen_pista_mira:
    mira "Antes de salir, mira a todos. Que tú estés bien no significa que Dorian no esté a medio golpe de caer."
    p "¿Puedo curarlos sin pelear?"
    mira "Sí, con objetos y las curas que ya conozcas. Pero fíjate en la salud que les falta: una poción no guarda lo que sobra para más tarde."
    mira "Los golpes se quedan contigo al terminar la pelea. Descansar o curarte antes de la siguiente es parte del viaje, no una vergüenza."
    $ agregar_diario("Apuntes de Mira: revisar HP y PM de cada aliado; curar fuera de combate cuando haga falta; la salud gastada no se recupera automáticamente entre peleas.")
    return

label examen_pista_dorian:
    dorian "La Fuerza importa, pero también importa llegar a pegar. Mira quién actúa después de ti antes de elegir."
    p "¿Más Agilidad significa que siempre voy primero?"
    dorian "Influye, pero también importa lo que acabas de hacer. Un objeto o una técnica tienen su coste; no es una carrera de una sola salida."
    dorian "Los tres compartimos nivel, pero no crecemos igual. Mira no necesita convertirse en mí para ayudar. Y tú no necesitas competir conmigo cada vez que subes una escalera."
    $ agregar_diario("Apuntes de Dorian: Agilidad y coste de acción determinan los turnos; el nivel del grupo es compartido, con crecimiento propio por clase.")
    return

label examen_pista_hector:
    hector "Bram te dirá cómo está hecha un arma. Yo te digo que no cargues una solo porque se vea imponente."
    hector "El hacha da fuerza y resistencia; la espada combina fuerza y agilidad; la lanza ayuda a la precisión; la maza aporta fuerza y defensa. Revisa los bonos y elige para tu manera de pelear."
    p "¿Y una buena arma me asegura ganar?"
    hector "Te asegura que vas a perder con un arma buena si no prestas atención. El rival también tiene defensa."
    $ agregar_diario("Apuntes de Héctor: armas con bonos distintos; elegir por estilo y revisar la defensa del adversario, no solo la apariencia.")
    return

label examen_pista_granjero:
    granjero "No te pido que salgas a buscar una hazaña. Te pido que mires cuántos animales hay y que no te metas entre todos a la vez."
    p "¿Pedir ayuda cuenta como hacer trampa?"
    granjero "Cuenta como querer volver. Nadia permite que Mira o Dorian te acompañen contra el lobo grande."
    granjero "Y cuando termines, vuelve con quien te encargó el trabajo. Resolver un problema y cobrarlo son dos pasos distintos."
    $ agregar_diario("Apuntes del granjero: pedir ayuda contra el lobo grande es válido; volver con quien dio el encargo para cerrar la misión y recibir su recompensa.")
    return

label examen_pista_greta:
    greta "Una cosa es enterarte y otra creerlo todo. Si el soldado habla de robos, preguntale qué se llevaron; no decidas quién es culpable porque alguien hable fuerte."
    p "Eso suena distinto de lo que haces normalmente."
    greta "Yo colecciono rumores. No te he dicho que los conviertas en sentencias."
    $ agregar_diario("Apuntes de Greta: distinguir rumores de pruebas; preguntar a quien conoce el problema antes de acusar.")
    return

label examen_pista_elric:
    elric "En el templo hablamos de Redia, pero cuidar no consiste solo en repetir su nombre. Ysolda necesita vendas, medicinas y gente que se quede con los heridos."
    p "¿La Luz cura cualquier cosa?"
    elric "No confundas curar con devolver la vida. Ysolda te puede explicar qué pasa con el alma; yo todavía estoy aprendiendo cuándo hablar y cuándo ayudar."
    $ agregar_diario("Apuntes de Elric: Redia es el nombre de las oraciones del templo; curación y reanimación son distintas; ayudar también requiere tiempo y recursos.")
    return

label examen_pista_forastero:
    forastero "Luz no significa bondad garantizada, ni Sombra crueldad. Un Don no decide por quien lo usa."
    forastero "Tampoco supongas que cada elemento hará más daño por ver otro enfrente. Observa: algunos provocan estados; una criatura puede anular una magia o incluso absorberla."
    p "¿Entonces tengo que saberlo todo antes de combatir?"
    forastero "Tienes que estar dispuesto a corregirte. Es bastante menos cómodo."
    $ agregar_diario("Apuntes del forastero: los Dones no deciden la moral del portador; elementos y estados no forman una rueda automática de daño; observar anulaciones y absorciones.")
    return

label examen_pista_perrin:
    perrin "La primera regla es mirar antes de poner un nombre. Encontrar una criatura en combate permite abrir su ficha en el bestiario."
    p "¿Y ya sabré todo de ella?"
    perrin "Tendrás un registro para consultar, no una garantía de que peleará como quieres. Su comportamiento sigue importando."
    $ agregar_diario("Apuntes de Perrin: las fichas del bestiario se abren al combatir con la criatura; consultar el registro y observar su comportamiento.")
    return

label examen_pista_lia:
    lia "Antes de irte al bosque, revisa tus recursos y tus compañeros. Una mochila llena no sirve si todos los remedios se quedan sin usar."
    p "Perrin parece bastante confiado."
    lia "Por eso viajo con él. Tener un Don no te vuelve prudente, y no tenerlo no te vuelve inútil."
    $ agregar_diario("Apuntes de Lia: revisar recursos y compañía antes de explorar; un Don no sustituye la prudencia ni determina el valor de una persona.")
    return
