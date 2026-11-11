# El cuaderno pertenece a Kael: descripción propia y citas de sus compañeros.
init python:
    VOCES_BESTIARIO = {
        "mira": (
            "Voy a necesitar limpiar mis frascos otra vez. Se meten en todas partes.",
            "Ojalá pudiéramos cruzarnos sin terminar peleando.",
            "¿Todos están bien? Miren también debajo de las mangas; ahí se esconden los rasguños.",
        ),
        "dorian": (
            "De tanto pelear con ellos, ya hasta me persiguen en sueños.",
            "Creo que voy a seguir viendo uno detrás de cada árbol durante un rato.",
            "La próxima vez que alguien diga que será un paseo tranquilo, me quedo en casa.",
        ),
        "wren": (
            "Ya reconozco las heridas que deja. Déjame ver ese brazo antes de seguir.",
            "No aprietes los dientes y me digas que estás bien. Enséñame dónde te duele.",
            "Mañana va a doler. Hoy todavía podemos hacer algo al respecto.",
        ),
        "theron": (
            "Repite el mismo movimiento antes de atacar. Una costumbre puede ser más útil que una debilidad.",
            "Ya puedo distinguir cuándo va a acercarse. Quiero comprobar si responde siempre al mismo estímulo.",
            "La próxima vez observaré cómo respira. Suele avisar antes de cambiar de ritmo.",
        ),
        "elyra": (
            "Ahora entiendo por qué nadie se detiene a descansar por aquí.",
            "Me gustaría conocer este camino sin tener que sacar el arma.",
            "Voy a recordar ese ruido. No pienso confundirlo con el viento otra vez.",
        ),
        "sable": (
            "Ya conozco ese amago. Si quiere engañarme, tendrá que inventar otro.",
            "Cada vez deja la misma abertura. Sería descortés no aprovecharla.",
            "Si vuelve a acercarse así, no va a gustarle cómo termina.",
        ),
        "bram": (
            "Ya me tiene cansado. Y a mi hacha también.",
            "Estos golpes no salen gratis. Cuando volvamos, habrá que revisar el filo.",
            "Si el camino sigue así, voy a cobrar por el mantenimiento del equipo.",
        ),
    }
    COMENTARIOS_POR_ESPECIE = {
        "goblin_ratero": {
            "mira": "Se ve tan lindo cuando duerme.",
            "dorian": "De tanto pelear con ellos, ya hasta me persiguen en sueños.",
            "wren": "Apesta a cloaca. Lávate ese arañazo antes de que empiece a darte problemas.",
            "theron": "Primero mira los bolsillos y después la salida. No parece tener otra estrategia.",
            "elyra": "Hasta cuando huye se lleva algo. Conviene contar las cosas antes de celebrar.",
            "sable": "Tiene manos rápidas. Lástima que siempre delate hacia dónde va a correr.",
            "bram": "Como encuentre otro de sus trapos en mi bolsa, lo pongo a limpiar la forja.",
        },
        "goblin_merodeador": {
            "mira": "Qué escándalo para alguien que huye tan deprisa.",
            "dorian": "Grita tanto que termino oyéndolo incluso cuando ya no está.",
            "wren": "Mientras uno distrae, otro busca el costado. No se separen.",
            "theron": "Cambia de objetivo en cuanto alguien le planta cara. Confunde ruido con ventaja.",
            "elyra": "Con ese ruido sería imposible perderlo en el bosque.",
            "sable": "Amenaza mucho para lo poco que aguanta la mirada.",
            "bram": "Podría espantar cuervos sin tocar una herramienta. Lástima que también roba la cosecha.",
        },
        "lobo_ceniza": {
            "mira": "Cuando baja las orejas me recuerda a un perro. Después enseña los dientes y se me pasa.",
            "dorian": "Si oigo otro aullido esta noche, voy a dormir sentado.",
            "wren": "Los colmillos dejan heridas profundas. Que sangre poco no significa que esté bien.",
            "theron": "No sigo al que tengo delante; sigo la dirección de sus orejas. Suele revelar dónde están los otros.",
            "elyra": "Nunca viene solo. El que no vemos es el que me preocupa.",
            "sable": "Ya sabía que iba a buscar ese costado. Se le nota antes de saltar.",
            "bram": "Si vuelve a morder mi bota, va a tener que pagármela.",
        },
        "troll_bosque": {
            "mira": "Le he encontrado hojas entre los dedos. ¿Dormirá abrazado a los árboles?",
            "dorian": "Ya reconozco sus pasos. Lo malo es que también los imagino cuando el suelo cruje.",
            "wren": "Contra eso no basta con vendar. Apartarse a tiempo es parte del tratamiento.",
            "theron": "Carga el peso antes de golpear. El suelo avisa mucho antes que sus brazos.",
            "elyra": "A este bosque le vendría bien un vecino más silencioso.",
            "sable": "Puede seguir levantando ese brazo. Yo no pienso seguir debajo.",
            "bram": "Para romper piedra sería estupendo. Para entrar en mi taller, ni de broma.",
        },
        "alraune_joven": {
            "mira": "Sus flores son preciosas. Voy a admirarlas desde aquí.",
            "dorian": "Ahora hasta las macetas me dan mala espina.",
            "wren": "No arranques las espinas con los dedos. Que parezca una flor no la vuelve inofensiva.",
            "theron": "La flor atrae y las raíces sujetan. Hay que observar la planta entera.",
            "elyra": "Se mueve como una enredadera con hambre. No me gusta la combinación.",
            "sable": "Bonita flor. Pésima manera de pedir que me acerque.",
            "bram": "Si alguien me regala una de esas, la planto lejos de la puerta.",
        },
    }

    def especie_comentario_bestiario(enemigo):
        eid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
        return {"goblin": "goblin_ratero", "lobo": "lobo_ceniza", "troll": "troll_bosque"}.get(eid, eid)

    def frase_de_criatura(pid, eid):
        especifica = COMENTARIOS_POR_ESPECIE.get(eid, {}).get(pid)
        if especifica:
            return especifica
        opciones = VOCES_BESTIARIO[pid]
        # Estable entre guardados; no consume el azar de los combates.
        return opciones[sum(ord(c) for c in eid) % len(opciones)]

    def citas_de_criatura(eid):
        eid = {"goblin": "goblin_ratero", "lobo": "lobo_ceniza", "troll": "troll_bosque"}.get(eid, eid)
        return list(store.citas_bestiario.get(eid, {}).values())

    def tomar_comentario_bestiario(b):
        candidatos = list(store.frases_bajas_pendientes)
        store.frases_bajas_pendientes[:] = []
        # Una intervención por victoria normal; no interrumpe duelos ni el asalto.
        if not b.ganada or getattr(b, "nonlethal", False) or getattr(b, "practica_coliseo", False):
            return None
        if b.enemies and all(getattr(e, "sin_recompensa", False) for e in b.enemies):
            return None
        if store.asalto.get("fase") in ("rescate", "jefe", "vencido"):
            return None
        vivos = {h.pid for h in b.heroes if h.vivo}
        elegidos = []
        for pid, eid in candidatos:
            if pid not in VOCES_BESTIARIO or pid not in vivos:
                continue
            if store.bajas_por_especie.get(pid, {}).get(eid, 0) < 20 or pid in store.citas_bestiario.get(eid, {}):
                continue
            elegidos.append((pid, eid))
        if elegidos:
            # Solo se presenta una cita por victoria; conservar las demás.
            store.frases_bajas_pendientes.extend(elegidos[1:])
            pid, eid = elegidos[0]
            return pid, eid, frase_de_criatura(pid, eid)
        return None

    def registrar_cita_bestiario(comentario):
        pid, eid, frase = comentario
        citas = store.citas_bestiario.setdefault(eid, {})
        if pid not in citas:
            citas[pid] = {"nombre": nombre_personaje(pid), "frase": frase}
            nombre_criatura = BESTIARIO_DB.get(eid, {}).get("nombre", eid)
            agregar_diario("Anoté junto a %s: «%s» — %s" % (nombre_criatura, frase, citas[pid]["nombre"]))

label comentario_bestiario_postcombate(_batalla_citas):
    $ _comentario_criatura = tomar_comentario_bestiario(_batalla_citas)
    if _comentario_criatura:
        $ registrar_cita_bestiario(_comentario_criatura)
        $ renpy.say(getattr(store, _comentario_criatura[0]), _comentario_criatura[2])
        $ limpiar_reparto()
    return
