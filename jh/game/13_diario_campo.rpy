# Diario de campo de Kael: observación, análisis y experiencia de compañeros.
default bajas_por_personaje = {}
default frases_bajas_dichas = []
default frases_bajas_pendientes = []
default bestiario_theron = {}
default bestiario_encuentros = {}

init python:
    NOTAS_KAEL = {
        "goblin_ratero": "Se llevó hasta lo que parecía inútil. Es pequeño y rápido; si pierde la ventaja, intenta escapar. Mejor revisar qué carga antes de darlo todo por perdido.",
        "goblin_merodeador": "Lo encontré cerca de los huertos. Hace mucho ruido para lo poco valiente que es, pero no conviene dejar que rodee a alguien solo.",
        "lobo_ceniza": "No vino de frente: buscó un costado. Cuando veo uno, miro también detrás de mí. Los colmillos explican por qué los vecinos evitan este camino.",
        "troll_bosque": "Tuve que levantar la cabeza para mirarlo. Cada golpe suyo parece mover el suelo. No quiero descubrir cuántos puedo aguantar.",
        "lobo_lider_huerto": "El más grande de la manada. Entró hasta los cultivos como si fueran suyos. Nadia tenía razón: había que sacarlo de ahí.",
        "alraune_joven": "Al principio parecía una planta. Después se movió hacia mí. Ya no pienso recoger flores sin mirar dos veces.",
    }
    NOTAS_JOBS_KAEL = {
        "tanque": "Parece difícil de derribar. Prefiero pensar antes de gastar todas mis fuerzas.",
        "ladron": "Se mueve demasiado rápido. No quiero perderlo de vista.",
        "mago": "No pienso darle todo el tiempo que necesita para preparar sus hechizos.",
        "berserker": "Pega con rabia. Si lo dejo acercarse sin cuidado, voy a lamentarlo.",
        "curandero": "Lo vi recuperarse. Ganarle va a exigir algo más que intercambiar golpes.",
    }
    FRASES_20_BAJAS = {
        "prota": "Veinte. Ya no cuento para presumir; cuento para recordar lo que aprendí.",
        "dorian": "Veinte. Bueno... supongo que entrenar sí servía para algo.",
        "mira": "Veinte enemigos menos. Ojalá alguna vez podamos caminar sin tener que pelear.",
        "theron": "Veinte casos observados. Empiezo a reconocer patrones bastante fiables.",
        "wren": "Veinte. Ahora revisemos si alguien necesita ayuda antes de seguir.",
        "elyra": "Veinte, y sigo prefiriendo una pelea que pueda evitar.",
        "sable": "Veinte. Ahora dejá de contarlos y mirá dónde ponés los pies.",
    }

    def entrada_bestiario_visible(eid):
        # Una marca antigua de avistamiento no demuestra que se haya combatido.
        return store.bestiario_encuentros.get(eid, 0) > 0 or store.bestiario_derrotados.get(eid, 0) > 0

    def sincronizar_notas_theron():
        # Reclutado incluye la reserva; ver o hablar con Theron no abre sus notas.
        habilitado = "theron" in store.party_activa or "theron" in store.party_reserva
        store.flags["bestiario_notas_theron"] = habilitado
        return habilitado

    def nota_kael(eid):
        alias = {"goblin": "goblin_ratero", "lobo": "lobo_ceniza", "troll": "troll_bosque"}
        eid = alias.get(eid, eid)
        if not entrada_bestiario_visible(eid):
            return ""
        if eid in NOTAS_KAEL:
            return NOTAS_KAEL[eid]
        d = BESTIARIO_DB.get(eid, {})
        job = ENEMIGOS_DB.get(eid, {}).get("job")
        return "Lo anoté como %s. %s %s" % (d.get("nombre", eid), d.get("basica", "Todavía tengo poco que anotar."), NOTAS_JOBS_KAEL.get(job, "Quiero observarlo mejor antes de confiarme."))

    def susceptibilidades_bestiario(eid):
        if not entrada_bestiario_visible(eid) or not sincronizar_notas_theron():
            return ""
        if not store.bestiario_theron.get(eid, False):
            return "Theron todavía no lo ha analizado."
        datos = ENEMIGOS_DB.get(eid, {})
        afin = datos.get("afin", {})
        grupos = []
        etiquetas = {"debil": "Más susceptible", "resiste": "Resiste", "nulo": "Inmune", "absorbe": "Absorbe"}
        for tipo, titulo in etiquetas.items():
            elementos = [e.capitalize() for e, valor in afin.items() if valor == tipo]
            if elementos:
                grupos.append(titulo + ": " + ", ".join(elementos))
        return "\n".join(grupos) if grupos else "No detecté susceptibilidades especiales a estados elementales."

    def registrar_baja_personaje(actor, enemigo):
        b = store.combate_actual
        if not actor or actor.es_enemigo or not enemigo.es_enemigo or getattr(enemigo, "baja_contada", False):
            return
        if b and (getattr(b, "nonlethal", False) or getattr(enemigo, "victoria_hp_ratio", None) is not None):
            return
        enemigo.baja_contada = True
        pid = actor.pid
        total = store.bajas_por_personaje.get(pid, 0) + 1
        store.bajas_por_personaje[pid] = total
        if total >= 20 and pid not in store.frases_bajas_dichas:
            store.frases_bajas_dichas.append(pid)
            frase = FRASES_20_BAJAS.get(pid, "Veinte. Cada combate deja algo que aprender.")
            store.frases_bajas_pendientes.append((actor.nombre, frase))
            agregar_diario(actor.nombre + ": " + frase)

init python:
    def registrar_encuentros_batalla(enemigos):
        # Fotografía del conocimiento previo antes de registrar ningún avistamiento.
        anteriores = {}
        for enemigo in enemigos:
            bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
            anteriores.setdefault(bid, store.bestiario_encuentros.get(bid, 1 if store.bestiario_descubiertos.get(bid) else 0))
        for enemigo in enemigos:
            bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
            enemigo.datos_visibles = anteriores[bid] > 0 or store.bestiario_theron.get(bid, False)
        for bid, total in anteriores.items():
            store.bestiario_encuentros[bid] = total + 1

    def mostrar_recursos_enemigo(enemigo):
        bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
        return getattr(enemigo, "datos_visibles", False) or store.bestiario_theron.get(bid, False)

init python:
    def boceto_bestiario(eid):
        if not entrada_bestiario_visible(eid):
            return None
        img = imagen_bestiario(eid)
        registrado = renpy.get_registered_image(img) if img else None
        archivo = getattr(registrado, "filename", None)
        if archivo and renpy.loadable(archivo):
            # Tinta sobre transparencia; composición nativa del motor, sin cambiar el arte fuente.
            return im.MatrixColor(archivo, im.matrix.colorize("#3e3325", "#3e3325"))
        return None
