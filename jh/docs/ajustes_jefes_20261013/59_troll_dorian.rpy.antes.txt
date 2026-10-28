# Troll exclusivo del rescate: el encuentro temprano del puente no cambia.
init 210 python:
    def crear_troll_rescate_dorian():
        e = crear_enemigo("Troll de las Rocas", 720, 40, 32, 24, 24,
                         "tierra", "impacto", True, "troll1")
        e.db_id = "troll_bosque"
        e.ai_profile = "troll_dorian"
        e.mdef = 18
        e.mag = 18
        e.exp_recompensa = 260
        e.guardia_permanente = True
        e.defendiendo = True
        return e

    _ia_antes_troll_dorian = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor, "ai_profile", None) != "troll_dorian":
            return _ia_antes_troll_dorian(actor)
        vivos = heroes_vivos()
        if not vivos:
            return "El Troll de las Rocas no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        actor.defendiendo = True
        if actor.ai_turn % 2 == 0 and actor.mp >= 6:
            actor.mp -= 6
            resultados = []
            for h in vivos:
                dano, absorbido = dano_magico(actor, h, 10, "tierra")
                if dano > 0:
                    h.recibir_dano(dano, actor)
                    aplicar_estado_elemental(h, "tierra", "pesado")
                resultados.append("%s: %s" % (h.nombre,
                    "absorbe" if absorbido else str(max(0, dano))))
            return "El troll lanza Temblor de Tierra. %s. Mantiene su guardia." % ", ".join(resultados)
        objetivo = renpy.random.choice(vivos)
        dano = calcular_dano(actor, objetivo)
        objetivo.recibir_dano(dano, actor)
        aviso = " Las rocas se levantan: prepara Temblor de Tierra." if actor.mp >= 6 else " Su magia se ha agotado."
        return "El troll golpea a %s por %d sin bajar la guardia.%s" % (objetivo.nombre, dano, aviso)
