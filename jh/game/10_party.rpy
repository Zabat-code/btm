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
            renpy.notify("Reclutamiento: %s se unió al grupo" % pid.capitalize())
            renpy.restart_interaction()
            return True
        renpy.notify("%s quedó disponible en la reserva" % pid.capitalize())
        renpy.restart_interaction()
        return False

    def quitar_companero(pid):
        if pid in party_activa:
            party_activa.remove(pid)
            if pid not in party_reserva:
                party_reserva.append(pid)
            renpy.notify("%s quedó en la reserva" % pid.capitalize())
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
        renpy.notify("%s se unió a la party activa" % pid.capitalize())
        renpy.restart_interaction()
        return True

label reclutar_dorian:
    $ agregar_companero("dorian")
    $ modificar_afinidad("dorian", 5)
    dorian "Vamos juntos. Y si esto sale mal, acordate de que probablemente fue idea tuya."
    return

label reclutar_mira:
    $ agregar_companero("mira")
    $ modificar_afinidad("mira", 5)
    mira "Voy con vos. Alguien tiene que recordar las vendas mientras ustedes recuerdan las armas."
    return

label reclutar_theron:
    $ agregar_companero("theron")
    $ modificar_afinidad("theron", 5)
    theron "Acepto. Vos coordinás; yo aviso cuando una decisión contradiga evidencia básica."
    return

label reclutar_wren:
    $ agregar_companero("wren")
    $ modificar_afinidad("wren", 10)
    wren "Voy a seguir con ustedes. Encontrás problemas con bastante constancia; me conviene."
    return

label reclutar_elyra:
    $ agregar_companero("elyra")
    $ modificar_afinidad("elyra", 5)
    elyra "Bien. Ustedes encuentran demasiados problemas interesantes como para dejarlos ir solos."
    return

label reclutar_sable:
    $ agregar_companero("sable")
    $ modificar_afinidad("sable", 5)
    sable "Ganarte una pelea no te convierte en interesante para siempre. Pero alcanza para que vaya con vos un rato."
    return

label recuperar_dorian:
    if flags.get("dorian_recuperado"):
        return
    if current_node != "cueva_dorian_ciudadela" or not flags.get("buscar_dorian"):
        "El aviso de Adela conduce a la cueva del sendero de las rocas. Hay que investigar allí."
        return
    scene bg_combate_cueva
    "El rastro cruza las piedras del sendero y termina dentro de la cueva que Adela señaló."
    "Afuera hay huellas grandes. Dentro, bajo una cornisa, alguien apartó ramas para ocultarse."
    "Primero encuentran una tira de tela de Aldenbrock. Después una marca de bota en el barro."
    if "mira" in party_activa:
        mira "Dorian..."
        "Mira empieza a correr antes de que Kael pueda pedirle que tenga cuidado."
    "Dorian está apoyado contra una roca, vendado de manera horrible con un trozo de su propia camisa."
    if "mira" in party_activa:
        mira "¡DORIAN!"
        dorian "Podrías gritar un poco más. Creo que en Aldenbrock no te escucharon."
        "Mira lo golpea en el hombro y, sin darle tiempo a protestar, lo abraza."
        mira "¡Idiota! ¡Idiota, idiota, idiota!"
        dorian "Sí. Ese diagnóstico ya me lo hicieron."
    else:
        dorian "Kael... Pensé que el único que hacía ruido por aquí era el troll."
    p "¿Cómo sobreviviste?"
    dorian "El Troll cayó primero. Yo tuve la suerte de encontrar un árbol a mitad del barranco con la espalda."
    dorian "No recomiendo el método."
    dorian "Algo grande merodeaba afuera. Me escondí aquí; con esta pierna no iba a ganarle una carrera. Los gruñidos que oyó esa mujer no eran míos."
    "La broma dura poco. Dorian mira al grupo."
    dorian "Pensé que ustedes también habían caído."
    p "Nosotros pensamos lo mismo de vos."
    "Durante unos segundos ninguno tiene una respuesta buena para eso."
    $ flags["dorian_recuperado"] = True
    $ flags["cueva_dorian_abierta"] = True
    $ flags["dorian_perdido"] = False
    $ flags["buscar_dorian"] = False
    $ agregar_companero("dorian")
    $ modificar_afinidad("dorian", 8)
    $ completar_mision("buscar_dorian", "Investigamos los ruidos de la cueva de Adela y encontramos a Dorian vivo. Lo acompañamos a Ciudadela.")
    $ agregar_diario("Dorian sobrevivió a la caída del puente. Volvió con nosotros a la Ciudadela.")
    scene bg_barrio_refugiados
    $ current_node = "barrio_refugiados"
    "Horas después, Dorian ya está entre los refugiados. Herido, dolorido y completamente incapaz de dejar de hacer bromas."
    return
