# Ents naturales: magia de Tierra; el encargo cambia encuentros, no añade botones.
init 260 python:
    _crear_db_antes_ents_tierra = crear_enemigo_db
    def crear_enemigo_db(eid, nivel_objetivo=None):
        e = _crear_db_antes_ents_tierra(eid, nivel_objetivo)
        if eid.startswith("ent_"):
            e.ai_profile = "ent_tierra"
            e.mag = max(10, e.mag)
            e.mp_max = e.mp = max(18, e.mp)
        return e

    _encuentros_antes_ents_nessa = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if zona == "ciudadela" and store.tonico_nessa_estado == "en_curso" and renpy.random.random() < .30:
            escalon = escalon_bosque_ciudadela()
            lv = nivel_enemigo_bosque("ent_joven", escalon)
            return [crear_enemigo_db("ent_joven", lv) for _ in range(3)]
        return _encuentros_antes_ents_nessa(zona)

    _ia_antes_ents_tierra = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor, "ai_profile", None) != "ent_tierra":
            return _ia_antes_ents_tierra(actor)
        vivos = heroes_vivos()
        if not vivos:
            return "El ent no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        objetivo = renpy.random.choice(vivos)
        if actor.ai_turn % 2 == 0 and actor.mp >= 4:
            actor.mp -= 4
            dano, absorbido = dano_magico(actor, objetivo, 8, "tierra")
            if dano > 0:
                objetivo.recibir_dano(dano, actor)
                aplicar_estado_elemental(objetivo, "tierra", "pesado")
            resultado = "absorbe" if absorbido else str(max(0, dano))
            return "%s lanza Raíces de Tierra contra %s: %s." % (actor.nombre, objetivo.nombre, resultado)
        dano = calcular_dano(actor, objetivo)
        objetivo.recibir_dano(dano, actor)
        aviso = " Las raíces se alzan: prepara magia de Tierra." if actor.mp >= 4 else " Su magia se ha agotado."
        return "%s golpea a %s por %d.%s" % (actor.nombre, objetivo.nombre, dano, aviso)
