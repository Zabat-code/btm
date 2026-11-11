# renpy
# BRAVIESTALE — Dual Tech evolutivas y Triple Tech ofensivas.

init python:
    COMBOS_INICIALES = [
        {"id":"kael_mira_auxilios", "miembros":["prota","mira"],
         "nombre":"Primeros Auxilios Conjuntos", "tipo":"inicial", "tier":1,
         "costos":{"prota":4,"mira":4}},
        {"id":"kael_mira_dorian", "miembros":["prota","mira","dorian"],
         "nombre":"Unión de Aldenbrock", "tipo":"triple_inicial", "tier":1,
         "costos":{"prota":4,"mira":4,"dorian":4}},
    ]

    DUAL_TECHS = [
        {"id":"dorian_mira","miembros":["dorian","mira"],"nombre":"Guardia de Marea"},
        {"id":"mira_wren","miembros":["mira","wren"],"nombre":"Manos Sanadoras"},
        {"id":"dorian_theron","miembros":["dorian","theron"],"nombre":"Acero Incandescente"},
        {"id":"mira_theron","miembros":["mira","theron"],"nombre":"Choque Térmico"},
        {"id":"dorian_wren","miembros":["dorian","wren"],"nombre":"Bastión Sagrado"},
        {"id":"sable_elyra","miembros":["sable","elyra"],"nombre":"Marca Fantasma"},
        {"id":"elyra_theron","miembros":["elyra","theron"],"nombre":"Sabotaje Arcano"},
    ]
    TRIPLE_TECHS = [
        {"id":"triple_acero","miembros":["prota","dorian","sable"],"nombre":"Tríada de Acero"},
        {"id":"triple_arcana","miembros":["prota","mira","theron"],"nombre":"Tríada Arcana"},
        {"id":"triple_caza","miembros":["prota","elyra","sable"],"nombre":"Cacería Perfecta"},
        {"id":"triple_luz","miembros":["prota","mira","wren"],"nombre":"Juicio de Vida"},
    ]

    def pid_actor(actor):
        return getattr(actor,"pid",actor.nombre.lower())

    def puede_aprender_combo_mira():
        return (store.afinidad.get("mira", 0) >= 15
                and "kael_mira_auxilios" not in store.tecnicas_desbloqueadas
                and store.nivel >= next(m["nivel"] for m in MAGIAS["mira"] if m["id"] == "cura")
                and not store.caidos.get("mira", 0)
                and (not store.flags.get("ataque_aldea", False)
                     or store.flags.get("llegada_ciudadela", False)))

    def participantes_combo_inicial(combo, actor):
        b = store.combate_actual
        if b is None or pid_actor(actor) not in combo["miembros"]:
            return None
        aprendido = combo["id"] in store.tecnicas_desbloqueadas
        if combo["id"] == "kael_mira_dorian":
            aprendido = aprendido or store.flags.get("combo_triple_puente", False)
            if not store.flags.get("dorian_recuperado", False):
                return None
        if not aprendido:
            return None
        participantes = {pid_actor(h):h for h in b.heroes if h.vivo and h.hp > 0}
        for pid in combo["miembros"]:
            h = participantes.get(pid)
            if (h is None or h.mp < combo["costos"][pid]
                    or getattr(h, "turnos_combo_pendientes", 0)
                    or any(e in h.estados for e in ("congelado", "sueno", "aturdido", "paralisis", "silencio"))):
                return None
        habilidades = (("prota", "primeros_auxilios"), ("mira", "cura")) if combo["id"] == "kael_mira_auxilios" else ()
        if combo["id"] == "kael_mira_dorian":
            if not store.player_don:
                return None
            habilidades = (("prota", MAGIA_PROTA[store.player_don][0]["id"]),
                           ("mira", MAGIAS["mira"][0]["id"]), ("dorian", MAGIAS["dorian"][0]["id"]))
        if combo["id"] == "kael_theron_comparacion":
            if not store.player_don:
                return None
            habilidades = (("prota", MAGIA_PROTA[store.player_don][0]["id"]), ("theron", MAGIAS["theron"][0]["id"]))
        for pid, habilidad in habilidades:
            if not any(m["id"] == habilidad for m in magias_actor(participantes[pid])):
                return None
        if combo["id"] == "kael_elyra_objetos" and not objetos_combo_elyra(participantes["elyra"]):
            return None
        return participantes

    def consumir_turno_combo_pendiente(actor):
        pendientes = getattr(actor, "turnos_combo_pendientes", 0)
        if not pendientes:
            return False
        consumir_turno(actor, "skill")
        actor.turnos_combo_pendientes = pendientes - 1
        store.combate_actual.mensaje = "%s ya participó en el combo y cede este turno." % actor.nombre
        return True

    def descripcion_combo(combo):
        if combo["id"] == "kael_elyra_objetos":
            return "[player_name!q]: 0 PM · Elyra: 6 PM curas / 8 PM runas · un objeto, dos usos"
        nombres = {"prota":store.player_name or "Protagonista"}
        costos = combo.get("costos", {})
        if costos:
            return " · ".join("%s: %d PM" % (nombres.get(pid, pid.capitalize()), costos[pid])
                              for pid in combo["miembros"])
        return " + ".join(nombres.get(pid, pid.capitalize()) for pid in combo["miembros"])

    def elegir_combo_combate(actor, combos):
        if getattr(store.combate_actual, "auto", False):
            previo = getattr(actor, "ultimo_comando", {}).get("detalle")
            if isinstance(previo, dict):
                return next((c for c in combos if c["id"] == previo.get("id")), combos[0])
            return combos[0]
        resultado = renpy.call_screen("battle_combo_menu", actor=actor, combos=combos)
        # Una interacción ajena puede cerrar la pantalla con True/False.
        # Resolver solo un ID ofrecido; cancelar no gasta PM ni turnos.
        if not isinstance(resultado, dict):
            return None
        return next((c for c in combos if c["id"] == resultado.get("id")), None)

    def nivel_dual(c):
        vals=[store.afinidad.get(pid,100 if pid=="prota" else 0) for pid in c["miembros"]]
        a=min(vals)
        if a>=90 and all(store.flags.get("arco_%s_completado"%pid,True if pid=="prota" else False) for pid in c["miembros"]): return 3
        if a>=70: return 2
        if a>=40: return 1
        return 0

    def combos_disponibles(actor):
        if not store.combate_actual: return []
        aid=pid_actor(actor); vivos=[pid_actor(h) for h in store.combate_actual.heroes if h.vivo]
        out=[dict(c) for c in COMBOS_INICIALES if participantes_combo_inicial(c, actor)]
        for c in DUAL_TECHS:
            if aid in c["miembros"] and all(x in vivos for x in c["miembros"]):
                lv=nivel_dual(c)
                if lv: out.append(dict(c,tipo="dual",tier=lv))
        for c in TRIPLE_TECHS:
            if aid in c["miembros"] and all(x in vivos for x in c["miembros"]):
                if all(store.afinidad.get(x,100 if x=="prota" else 0)>=75 for x in c["miembros"]):
                    out.append(dict(c,tipo="triple",tier=1))
        return out

    def ejecutar_combo(combo, actor):
        cid=combo["id"]; tier=combo.get("tier",1); b=store.combate_actual
        if cid in COMBOS_FREEMIUM_IDS:
            return ejecutar_combo_freemium(combo, actor)
        if cid == "kael_mira_dorian":
            combo = next(c for c in COMBOS_INICIALES if c["id"] == cid)
            participantes = participantes_combo_inicial(combo, actor)
            objetivos = enemigos_vivos() if b is not None else []
            if participantes is None or not objetivos:
                return "El triple requiere a los tres disponibles, su magia y 4 PM de cada uno."
            objetivo = objetivos[0]
            for pid in combo["miembros"]:
                participantes[pid].usar_mp(combo["costos"][pid])
                if participantes[pid] is not actor:
                    participantes[pid].turnos_combo_pendientes = 1
            combo_animar(combo, participantes, [objetivo])
            total, efectos = impacto_triple_aldenbrock(participantes, objetivo)
            objetivo.recibir_dano(total, actor)
            return "Unión de Aldenbrock: %d de daño%s. 4 PM de cada uno; un turno de los tres." % (total, (" + " + ", ".join(efectos)) if efectos else "")
        if cid == "kael_mira_auxilios":
            combo = COMBOS_INICIALES[0]
            participantes = participantes_combo_inicial(combo, actor)
            if participantes is None:
                return "El combo requiere a ambos disponibles y 4 PM de cada uno."
            cura = next(m for m in magias_actor(participantes["mira"]) if m["id"] == "cura")
            for pid in combo["miembros"]:
                participantes[pid].usar_mp(combo["costos"][pid])
                if participantes[pid] is not actor:
                    participantes[pid].turnos_combo_pendientes = 1
            combo_animar(combo, participantes, heroes_vivos())
            total = 0
            for h in heroes_vivos():
                cantidad = int(cantidad_curacion(cura, participantes["mira"].sab, h.hp_max)
                               * (1.0 + arco_bonus("mira", "cura")))
                total += h.curar(cantidad)
            return "Primeros Auxilios Conjuntos: el grupo recupera %d HP. 4 PM de cada participante." % total
        if combo["tipo"]=="triple":
            obj=enemigos_vivos()[0] if enemigos_vivos() else None
            if not obj: return "No hay objetivo."
            poder=sum(max(h.atk,h.mag) for h in heroes_vivos() if pid_actor(h) in combo["miembros"])
            d=max(1,int(poder*(1.45+.12*tier)-obj.df*.25-obj.mdef*.25)); obj.recibir_dano(d, actor)
            for h in heroes_vivos():
                if pid_actor(h) in combo["miembros"]: h.ctb += int(ctb_delay(h,"skill")*.80)
            return "%s causa %d de daño no elemental."%(combo["nombre"],d)

        dur=1+tier
        if cid=="dorian_mira":
            for h in heroes_vivos():
                if getattr(h, "vivo", False) and getattr(h, "hp", 0) > 0:
                    h.curar(max(5,int(h.hp_max*(.04+.03*tier)))); aplicar_estado_obj(h,"escudo",dur)
            return "Guardia de Marea: cura ligera + protección."
        if cid=="mira_wren":
            for h in heroes_vivos():
                if getattr(h, "vivo", False) and getattr(h, "hp", 0) > 0:
                    h.curar(max(8,int(h.hp_max*(.08+.04*tier)))); curar_estados_obj(h,"purificacion")
            return "Manos Sanadoras: cura y limpia estados."
        if cid=="dorian_theron":
            for h in heroes_vivos(): aplicar_estado_obj(h,"fuerza",dur)
            return "Acero Incandescente aumenta la fuerza del grupo."
        if cid=="mira_theron":
            for e in enemigos_vivos():
                aplicar_estado_obj(e,"frio",dur); aplicar_estado_obj(e,"quemadura",dur)
            return "Choque Térmico aplica Frío y Quemadura."
        if cid=="dorian_wren":
            for h in heroes_vivos(): aplicar_estado_obj(h,"escudo",dur); aplicar_estado_obj(h,"coraza",dur)
            return "Bastión Sagrado refuerza ambas defensas."
        if cid=="sable_elyra":
            for e in enemigos_vivos(): aplicar_estado_obj(e,"vulnerable",dur); aplicar_estado_obj(e,"ceguera",dur)
            return "Marca Fantasma abre al enemigo a críticos."
        if cid=="elyra_theron":
            for e in enemigos_vivos(): aplicar_estado_obj(e,"debilidad",dur); aplicar_estado_obj(e,"desorientado",dur)
            return "Sabotaje Arcano reduce el control enemigo."
        return "Técnica combinada."

screen battle_combo_menu(actor, combos):
    style_prefix "combate_don"
    modal True
    zorder 25
    default _action_info = None
    frame:
        xpos 24 ypos 175 xsize 566 ysize 365
        background marco_combate_don(566,365)
        padding (20,18)
        vbox:
            spacing 6
            text ayuda_idioma("Técnicas combinadas","Combined techniques") size 24 color acento_interfaz_combate()
            viewport:
                xsize 526 ysize 246 mousewheel True draggable True
                vbox:
                    spacing 3
                    for c in combos:
                        fixed:
                            xsize 526 ysize 38
                            textbutton localize_presentation(c['nombre']):
                                id ('combo-'+c['id'])
                                action Return(c)
                                hovered SetScreenVariable('_action_info',ayuda_combo(actor,c))
                                text_size 18
                                xfill True
                                ysize 38
            textbutton ayuda_idioma("Cancelar","Cancel") action Return(False) text_size 18 xfill True ysize 34
    use battle_action_help(_action_info,ayuda_idioma("Señala un combo para ver sus efectos y el coste de cada participante.","Point to a combo to see its effects and each participant's cost."))
    key "game_menu" action Return(False)

label aprender_combo_kael_mira:
    if not puede_aprender_combo_mira():
        return
    $ tecnicas_desbloqueadas.append("kael_mira_auxilios")
    $ iniciar_conversacion_nodo("mira")
    mira "He visto cómo aplicas primeros auxilios. ¿Quién te enseñó?"
    p "Bram. En la forja conviene saber qué hacer cuando alguien se lastima."
    mira "Debería saberlo todo el mundo. Es demasiado importante para dejarlo a la suerte."
    mira "Una poción puede ayudar con las vendas. Y con mi Don de Agua podemos repartir la curación entre todos, sin gastar una poción."
    p "¿Tú y yo, al mismo tiempo?"
    mira "Sí. Cuando estemos peleando, avísame antes de hacerlo y te echaré una mano."
    mira "Pero tendremos que coordinarnos: los dos gastaremos magia y nuestro turno."
    $ agregar_diario("Mira y yo aprendimos Primeros Auxilios Conjuntos: cura al grupo como su Curación, cuesta 4 PM de cada uno y consume un turno de ambos.")
    "Combo aprendido: Primeros Auxilios Conjuntos. 4 PM de cada uno; un turno de ambos."
    return
