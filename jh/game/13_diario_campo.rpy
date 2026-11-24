# Diario de campo de Kael: observación, análisis y experiencia de compañeros.
default bajas_por_personaje = {}
default bajas_por_especie = {}
default citas_bestiario = {}
default frases_bajas_dichas = []
default frases_bajas_pendientes = []
default bestiario_theron = {}
default bestiario_encuentros = {}

init python:
    NOTAS_KAEL = {
        "goblin_ratero": "Pequeño y rápido, el goblin ratero aprovecha los descuidos para llevarse lo que encuentra. Cuando pierde la ventaja, suele intentar escapar.",
        "goblin_merodeador": "Acecha cerca de los huertos y busca rodear a quienes se separan del grupo. Hace ruido para intimidar, pero suele huir si pierde la ventaja.",
        "lobo_ceniza": "Caza en manada y busca los costados de su presa. Sus colmillos y ataques por sorpresa lo convierten en una amenaza para quienes recorren los caminos solos.",
        "troll_bosque": "Un gigante de los bosques, lento y resistente. Sus golpes sacuden el suelo y castigan a quienes permanecen a su alcance.",
        "lobo_lider_huerto": "El ejemplar más grande de la manada que invadió los cultivos. Es más resistente que los otros lobos y dirige sus ataques.",
        "alraune_joven": "Se confunde con la vegetación hasta que empieza a moverse. Sus raíces y flores esconden una criatura capaz de atacar a quienes se acercan.",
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
        return d.get("basica", "Criatura todavía sin una descripción detallada.")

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
        # Kael escribe la descripción; las intervenciones son de sus compañeros.
        if pid not in VOCES_BESTIARIO:
            return
        total = store.bajas_por_personaje.get(pid, 0) + 1
        store.bajas_por_personaje[pid] = total
        eid = especie_comentario_bestiario(enemigo)
        por_especie = store.bajas_por_especie.setdefault(pid, {})
        por_especie[eid] = por_especie.get(eid, 0) + 1
        clave = (pid, eid)
        if por_especie[eid] >= 20 and pid not in store.citas_bestiario.get(eid, {}) and clave not in store.frases_bajas_pendientes:
            store.frases_bajas_pendientes.append(clave)

init python:
    def registrar_encuentros_batalla(enemigos, batalla=None):
        # Una especie cuenta una vez por batalla, aunque aparezcan varios ejemplares.
        # Un avistamiento o Analizar no sustituyen una batalla anterior.
        anteriores = getattr(batalla, "encuentros_antes", None) if batalla is not None else {}
        if anteriores is None:
            anteriores = {}
            batalla.encuentros_antes = anteriores
            for previo in batalla.enemies:
                if hasattr(previo, "datos_visibles"):
                    bid = getattr(previo, "db_id", None) or bestiario_id(previo.nombre)
                    anteriores[bid] = getattr(previo, "encuentros_previos", max(0, store.bestiario_encuentros.get(bid, 0) - 1))
        nuevos = {}
        for enemigo in enemigos:
            bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
            if bid not in anteriores:
                total = store.bestiario_encuentros.get(bid, 1 if store.bestiario_derrotados.get(bid, 0) > 0 else 0)
                anteriores[bid] = total
                nuevos[bid] = total
        for enemigo in enemigos:
            bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
            enemigo.encuentros_previos = anteriores[bid]
            enemigo.datos_visibles = anteriores[bid] > 0
        for bid, total in nuevos.items():
            store.bestiario_encuentros[bid] = total + 1

    def mostrar_recursos_enemigo(enemigo):
        # Los jefes nunca revelan ficha, aunque ya se hayan combatido o analizado.
        bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
        if getattr(enemigo, "es_jefe", False) or ENEMIGOS_DB.get(bid, {}).get("jefe", False) or bid == "gorrak":
            return False
        bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
        # La instantanea no cambia al abrir menus, analizar o cargar la misma pelea.
        # La resta permite continuar combates guardados con la version anterior.
        previos = getattr(enemigo, "encuentros_previos", max(0, store.bestiario_encuentros.get(bid, 0) - 1))
        return previos > 0

init python:
    def boceto_bestiario(eid):
        if not entrada_bestiario_visible(eid):
            return None
        if store.flags.get("camara_perrin", False):
            import unicodedata
            canon = ALIAS_BOCETOS_INICIALES.get(eid, eid)
            canon = "".join(c for c in unicodedata.normalize("NFD", canon) if not unicodedata.combining(c))
            detallado = "images/bestiario/bocetos120/%s-boceto-v1.webp" % canon
            if renpy.loadable(detallado):
                return Image(detallado)
        archivo = archivo_boceto_inicial(eid)
        if archivo and renpy.loadable(archivo):
            return Image(archivo)
        img = imagen_bestiario(eid)
        registrado = renpy.get_registered_image(img) if img else None
        archivo = getattr(registrado, "filename", None)
        if archivo and renpy.loadable(archivo):
            # Tinta sobre transparencia; composición nativa del motor, sin cambiar el arte fuente.
            return im.MatrixColor(archivo, im.matrix.colorize("#3e3325", "#3e3325"))
        return None
