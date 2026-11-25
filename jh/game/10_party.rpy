# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 10_party.rpy
#  Party, reclutamiento
# ════════════════════════════════════════════════════════════════

init python:
    def agregar_companero(pid):
        store.flags[pid + "_reclutado"] = True
        if pid == "theron":
            store.flags["bestiario_notas_theron"] = True
        if pid == "mira":
            store.flags["mira_reclutada"] = True
            store.flags["mira_en_party"] = True
        if pid in party_activa:
            return True
        if pid not in party_reserva:
            party_reserva.append(pid)
        if len(party_activa) < MAX_PARTY_SIZE:
            party_activa.append(pid)
            renpy.notify("Reclutamiento: %s se unió al grupo" % nombre_personaje(pid))
            renpy.restart_interaction()
            return True
        renpy.notify("%s quedó disponible en la reserva" % nombre_personaje(pid))
        renpy.restart_interaction()
        return False

    def quitar_companero(pid):
        if pid in party_activa:
            party_activa.remove(pid)
            if pid not in party_reserva:
                party_reserva.append(pid)
            renpy.notify("%s quedó en la reserva" % nombre_personaje(pid))
            renpy.restart_interaction()
            return True
        return False

    def activar_companero(pid):
        if pid not in party_reserva or pid in party_activa:
            return False
        if len(party_activa) >= MAX_PARTY_SIZE:
            renpy.notify("La party activa está completa")
            return False
        party_activa.append(pid)
        renpy.notify("%s se unió a la party activa" % nombre_personaje(pid))
        renpy.restart_interaction()
        return True

label reclutar_dorian:
    $ agregar_companero("dorian")
    $ modificar_afinidad("dorian", 5)
    dorian "Vamos juntos. Y si esto sale mal, acuérdate de que probablemente fue idea tuya."
    return

label reclutar_mira:
    $ agregar_companero("mira")
    $ modificar_afinidad("mira", 5)
    mira "Voy contigo. Alguien tiene que recordar las vendas mientras ustedes recuerdan las armas."
    return

label reclutar_theron:
    $ agregar_companero("theron")
    $ modificar_afinidad("theron", 5)
    theron "Acepto. Tú coordinas; yo aviso cuando una decisión contradiga evidencia básica."
    return

label reclutar_wren:
    $ agregar_companero("wren")
    $ modificar_afinidad("wren", 10)
    wren "Voy a seguir con ustedes. Encuentras problemas con bastante constancia; me conviene."
    return

label reclutar_elyra:
    $ agregar_companero("elyra")
    $ modificar_afinidad("elyra", 5)
    elyra "Bien. Ustedes encuentran demasiados problemas interesantes como para dejarlos ir solos."
    return

label reclutar_sable:
    $ agregar_companero("sable")
    $ modificar_afinidad("sable", 5)
    sable "Ganarte una pelea no te convierte en interesante para siempre. Pero alcanza para que vaya contigo un rato."
    return

label recuperar_dorian:
    if flags.get("dorian_recuperado"):
        return
    if current_node != "cueva_dorian_ciudadela" or not flags.get("buscar_dorian"):
        "El aviso de Adela conduce a la cueva al oeste del camino exterior. Hay que investigar allí."
        return
    scene bg_combate_cueva
    "El rastro cruza las piedras del sendero y termina dentro de la cueva que Adela señaló."
    "Afuera hay huellas grandes. Dentro, bajo una cornisa, alguien apartó ramas para ocultarse."
    "Primero encuentran una tira de tela de Aldenbrock. Después una marca de bota en el barro."
    if "mira" in party_activa:
        mira "Dorian..."
        "Mira empieza a correr antes de que [player_name!q] pueda pedirle que tenga cuidado."
    "Dorian está apoyado contra una roca, vendado de manera horrible con un trozo de su propia camisa."
    if "mira" in party_activa:
        mira "¡DORIAN!"
        dorian "Podrías gritar un poco más. Creo que en Aldenbrock no te escucharon."
        "Mira lo golpea en el hombro y, sin darle tiempo a protestar, lo abraza."
        mira "¡Idiota! ¡Idiota, idiota, idiota!"
        dorian "Sí. Ese diagnóstico ya me lo hicieron."
    else:
        dorian "[player_name!q]... Pensé que el único que hacía ruido por aquí era el troll."
    p sorprendido "¿Cómo sobreviviste?"
    dorian "El Troll cayó primero. Yo tuve la suerte de encontrar un árbol a mitad del barranco con la espalda."
    dorian "No recomiendo el método."
    dorian "Algo grande merodeaba afuera. Me escondí aquí; con esta pierna no iba a ganarle una carrera. Los gruñidos que oyó esa mujer no eran míos."
    "La broma dura poco. Dorian mira al grupo."
    dorian "Pensé que ustedes también habían caído."
    p triste "Nosotros pensamos lo mismo de ti."
    "Durante unos segundos ninguno tiene una respuesta buena para eso."
    if not flags.get("troll_dorian_derrotado", False):
        "Un gruñido retumba en la entrada. El troll que rondaba la cueva bloquea la salida; las piedras vibran bajo sus pies."
        dorian "Ese es el vecino. Tiene una piel que parece roca. Y no se queda quieto como el del puente."
        p enojado "Quédate detrás. Vamos a abrir el camino."
        "El troll mantiene los brazos protegiendo el cuerpo. Su guardia reduce cada golpe, incluso los ataques mágicos."
        $ _troll_dorian = crear_troll_rescate_dorian()
        call iniciar_batalla([_troll_dorian], "bg_combate_cueva")
        if not _return:
            "El troll sigue bloqueando el camino. Hay que volver a la cueva y vencerlo para sacar a Dorian."
            return
        $ flags["troll_dorian_derrotado"] = True
        "El troll cae y las piedras dejan de temblar. La salida de la cueva está despejada."
        if flags.get("hacha_hector_recuperada") and not flags.get("hacha_hector_reconocida"):
            "Entre el botín del troll hay un hacha de leñador. Dorian la toma y examina el mango."
            dorian triste "Esta marca..."
            "Dorian cubre el mango con la mano antes de que [player_name!q] pueda verlo mejor."
            dorian neutral "Me la llevo. Después hablamos."
            "La guarda con más cuidado del que merecería un hacha tan gastada."
            $ flags["hacha_hector_reconocida"] = True
        dorian "Ahora sí. Me gustaría caminar hacia una cama antes de que aparezca otro."
        p feliz "Vamos. Esta vez volvemos juntos."
    $ flags["dorian_recuperado"] = True
    $ flags["cueva_dorian_abierta"] = True
    $ flags["dorian_perdido"] = False
    $ flags["buscar_dorian"] = False
    $ agregar_companero("dorian")
    $ modificar_afinidad("dorian", 8)
    $ completar_mision("buscar_dorian", "Encontramos a Dorian vivo en la cueva de Adela, vencimos al troll que bloqueaba la salida y lo acompañamos a Ciudadela.")
    $ agregar_diario("Dorian sobrevivió a la caída del puente. Volvió con nosotros a la Ciudadela.")
    scene bg_barrio_refugiados
    $ current_node = "barrio_refugiados"
    "Horas después, Dorian ya está entre los refugiados. Herido, dolorido y completamente incapaz de dejar de hacer bromas."
    return
