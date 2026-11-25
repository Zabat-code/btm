# Duelo opcional de Greg en el Coliseo (tras reclutar a Sable).
init 210 python:
    def enemigo_greg_coliseo():
        e = crear_enemigo("Greg", 520, 40, 22, 14, 13, "sombra", "impacto", True, "greg1")
        e.db_id = "greg_coliseo"
        e.ai_profile = "greg_coliseo"
        e.nivel = 12
        e.drenaje_mp_ataque = (0.10, 0.35)
        e.prob_critico_jefes = 0.10
        return e

    _greg_coliseo_ia_anterior = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor, "ai_profile", None) != "greg_coliseo":
            return _greg_coliseo_ia_anterior(actor)
        vivos = heroes_vivos()
        if not vivos:
            return actor.nombre + " no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        objetivo = min(vivos, key=lambda h: h.hp) if actor.ai_turn % 3 == 0 else renpy.random.choice(vivos)
        if actor.ai_turn % 4 == 0 and actor.usar_mp(6):
            d = max(1, int(actor.atk * 1.15 - objetivo.df * .35))
            actor._ataque_normal_drenaje = True
            try:
                real = objetivo.recibir_dano(d, actor)
            finally:
                actor._ataque_normal_drenaje = False
            return "Greg descarga una ráfaga de tomahawks contra %s por %d." % (objetivo.nombre, real)
        d = calcular_dano(actor, objetivo)
        actor._ataque_normal_drenaje = True
        try:
            real = objetivo.recibir_dano(d, actor)
        finally:
            actor._ataque_normal_drenaje = False
        return "Greg ataca a %s por %d." % (objetivo.nombre, real)

label greg_coliseo_desafio:
    if not flags.get("greg_desafio_disponible") or flags.get("greg_coliseo_derrotado"):
        return
    scene bg_coliseo
    greg "Así que viniste. Bien. Sable no sigue a cualquiera."
    greg "Muéstrame que puedes mantenerte en pie cuando el golpe duele de verdad."
    $ qsave_prejefe("Greg")
    $ _g = enemigo_greg_coliseo()
    call iniciar_batalla([_g], "bg_coliseo", True)
    if _return:
        $ flags["greg_coliseo_derrotado"] = True
        greg "Ja... está bien. Me ganaste limpio."
        greg "Sable vio algo en ti. Ahora yo también. Toma, mis hachas: te las ganaste."
        python:
            if "impacto" not in store.armas_poseidas:
                store.armas_poseidas.append("impacto")
            store.nivel_arma["impacto"] = max(store.nivel_arma.get("impacto", 1), 14)
        $ registrar_recompensa("Duelo con Greg", oro=60, experiencia=40, objetos={}, diario="Greg me entregó sus dos hachas (impacto nivel 14) tras el duelo en el Coliseo.")
    elif ultima_batalla_huida:
        greg "¿Te echas atrás? Vuelve cuando quieras intentarlo en serio."
    else:
        greg "Todavía no. Pero tienes temple. Entrena y vuelve."
    return
