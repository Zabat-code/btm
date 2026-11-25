# Fauna de montaña: arte existente, tácticas y niveles propios desde Ciudadela.
init 880 python:
    # Especie de altura: conserva el arte, sin fortalecer los cuervos de la huida.
    ENEMIGOS_DB["cuervo_montanes"] = {k:v for k,v in ENEMIGOS_DB["cuervo_del_bosque"].items()
        if k not in ("hp","mp","atk","df","agi","mag","mdef","exp")}
    ENEMIGOS_DB["cuervo_montanes"].update(nombre="Cuervo Montañés", zona="montanas_ciudadela", nivel=7, job="saboteador")
    def restaurar_boceto_cuervo_montanes():
        BOCETOS_INICIALES["cuervo_montanes"] = BOCETOS_INICIALES["cuervo_del_bosque"]
    restaurar_boceto_cuervo_montanes()
    config.after_load_callbacks.append(restaurar_boceto_cuervo_montanes)
    FAUNA_NORTE_PERFILES = {
        "cuervo_montanes": {"nivel":7, "hp":1.60, "atk":1.50, "mdef":1.0},
        "cabra_pizarra": {"nivel":7, "hp":1.65, "atk":1.80, "mdef":.65},
        "lince_cristal": {"nivel":8, "hp":3.0, "atk":1.60, "mdef":1.0},
        "buitre_risco": {"nivel":7, "hp":1.35, "atk":1.60, "mdef":1.0},
    }
    for _eid, _perfil in FAUNA_NORTE_PERFILES.items():
        ENEMIGOS_DB[_eid]["nivel"] = _perfil["nivel"]
    NOTAS_KAEL.update({
        "cuervo_montanes":"En bandadas de tres, sus ráfagas de aire nos debilitan. Cada ráfaga consume PM: después se limitan a picotear. Conviene concentrar los ataques para reducir la bandada.",
        "cabra_pizarra":"Baja la cabeza y mira a uno de nosotros antes de cargar. Defender ayuda; tras la embestida, sus placas dejan un hueco. La magia atraviesa mejor su defensa que los golpes.",
        "lince_cristal":"Acecha al más herido antes de saltar; sus garras dejan sangrado. Entre saltos hace resonar los cristales con magia de aire. Curar al perseguido y defenderlo da tiempo para contraatacar.",
        "buitre_risco":"El polvo que levanta con las alas nos ralentiza. El antídoto limpia ese barro. Junto a una cabra o un lince, conviene impedir que nos retrase a todos.",
    })
    BESTIARIO_FLAVOR.update({eid:NOTAS_KAEL[eid] for eid in FAUNA_NORTE_PERFILES})
    construir_bestiario()

    _fauna_norte_crear_anterior = crear_enemigo_db
    def crear_enemigo_db(eid, nivel_objetivo=None):
        e = _fauna_norte_crear_anterior(eid, nivel_objetivo)
        perfil = FAUNA_NORTE_PERFILES.get(eid)
        if perfil:
            e.ai_profile = "fauna_norte_" + eid
            e.hp_max = max(1, int(e.hp_max * perfil["hp"]))
            e.hp = e.hp_max
            e.atk = max(1, int(e.atk * perfil["atk"]))
            e.mdef = max(1, int(e.mdef * perfil["mdef"]))
            e.df_norte_reposo = e.df
        return e

    def fauna_norte_objetivo(actor, vivos):
        # Guardar pid, no posición ni referencia a otro estado de batalla.
        pid = getattr(actor, "objetivo_norte", None)
        return next((h for h in vivos if h.pid == pid),
                    min(vivos, key=lambda h: float(h.hp) / max(1, h.hp_max)))

    def fauna_norte_golpe(actor, objetivo, factor=1.0):
        # Respeta evasión, defensa, dificultad y caídos del combate normal.
        dano = max(0, int(calcular_dano(actor, objetivo) * factor))
        if dano:
            actor._ataque_normal_drenaje = True
            try:
                return objetivo.recibir_dano(dano, actor)
            finally:
                actor._ataque_normal_drenaje = False
        return 0

    _fauna_norte_ia_anterior = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        perfil = getattr(actor, "ai_profile", "") or ""
        if not perfil.startswith("fauna_norte_"):
            return _fauna_norte_ia_anterior(actor)
        vivos = heroes_vivos()
        if not vivos:
            return actor.nombre + " no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        fase = (actor.ai_turn - 1) % 3

        if perfil == "fauna_norte_cabra_pizarra":
            if fase == 0:
                actor.df = actor.df_norte_reposo
                objetivo = renpy.random.choice(vivos)
                actor.objetivo_norte = objetivo.pid
                actor.cargando_ataque = True
                return "%s baja la cabeza hacia %s. Embestirá en su próxima acción: puedes defenderte." % (actor.nombre, objetivo.nombre)
            if fase == 1:
                objetivo = fauna_norte_objetivo(actor, vivos)
                actor.cargando_ataque = False
                dano = fauna_norte_golpe(actor, objetivo, 1.65)
                actor.df = max(1, int(actor.df_norte_reposo * .50))
                return "%s embiste a %s por %d. Queda expuesta hasta su próxima acción: ¡contraataca!" % (actor.nombre, objetivo.nombre, dano)
            actor.df = actor.df_norte_reposo
            dano = fauna_norte_golpe(actor, renpy.random.choice(vivos), .85)
            return "%s recupera su postura y golpea por %d." % (actor.nombre, dano)

        if perfil == "fauna_norte_lince_cristal":
            if fase == 0:
                objetivo = min(vivos, key=lambda h: float(h.hp) / max(1, h.hp_max))
                actor.objetivo_norte = objetivo.pid
                actor.cargando_ataque = True
                return "%s acecha a %s, el más herido. El salto llega en su próxima acción: cura o defiende a su objetivo." % (actor.nombre, objetivo.nombre)
            objetivo = fauna_norte_objetivo(actor, vivos)
            if fase == 1:
                actor.cargando_ataque = False
                dano = fauna_norte_golpe(actor, objetivo, 1.35)
                sangra = dano > 0 and renpy.random.random() < .60 and aplicar_estado_obj(objetivo, "sangrado", 3)
                return "%s salta sobre %s por %d.%s" % (actor.nombre, objetivo.nombre, dano, " Provoca sangrado; un antídoto lo limpia." if sangra else "")
            if actor.usar_mp(4):
                dano, absorbido = dano_magico(actor, objetivo, 8, "aire")
                real = objetivo.recibir_dano(dano, actor) if dano > 0 else 0
                return "%s gasta 4 PM en Resonancia de Aire contra %s: %s." % (actor.nombre, objetivo.nombre, "absorbe" if absorbido else str(real))
            dano = fauna_norte_golpe(actor, objetivo)
            return "%s se queda sin PM y araña a %s por %d." % (actor.nombre, objetivo.nombre, dano)

        if perfil == "fauna_norte_cuervo_montanes":
            objetivo = min(vivos, key=lambda h: float(h.hp) / max(1, h.hp_max))
            if fase == 0 and actor.usar_mp(3):
                dano, absorbido = dano_magico(actor, objetivo, 6, "aire")
                real = objetivo.recibir_dano(dano, actor) if dano > 0 else 0
                debil = real > 0 and renpy.random.random() < .25 and aplicar_estado_obj(objetivo, "debilidad", 3)
                return "%s gasta 3 PM en una ráfaga contra %s: %s.%s" % (actor.nombre, objetivo.nombre,
                    "absorbe" if absorbido else str(real), " Sus golpes pierden fuerza por tres acciones." if debil else "")
            dano = fauna_norte_golpe(actor, objetivo)
            return "%s picotea a %s por %d." % (actor.nombre, objetivo.nombre, dano)

        # Buitre: polvo en un objetivo, nunca ralentización de todo el grupo.
        if fase == 0:
            pendientes = [e for e in enemigos_vivos() if getattr(e, "cargando_ataque", False)]
            objetivo = fauna_norte_objetivo(pendientes[0], vivos) if pendientes else max(vivos, key=lambda h:h.atk)
            aplicado = aplicar_estado_obj(objetivo, "fangoso", 3)
            return "%s levanta polvo sobre %s.%s" % (actor.nombre, objetivo.nombre, " Queda ralentizado: un antídoto limpia el polvo. El buitre volverá a levantarlo." if aplicado else " Su protección impide la ralentización.")
        objetivo = min(vivos, key=lambda h: float(h.hp) / max(1, h.hp_max))
        dano = fauna_norte_golpe(actor, objetivo)
        return "%s picotea a %s por %d." % (actor.nombre, objetivo.nombre, dano)
