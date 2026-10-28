# renpy
# ════════════════════════════════════════════════════════════════
# BRAVIESTALE — 17_magia.rpy
# Magia secundaria al combate físico. Sin rueda de daño elemental.
# Los elementos se diferencian por estados y utilidad.
# ════════════════════════════════════════════════════════════════

init python:
    AFINIDAD_ESTADO_CHANCE = {
        "nulo": 0.00,
        "resiste": 0.10,
        "normal": 0.20,
        "debil": 0.60,
        "absorbe": 0.00,
    }

    # Afinidad elemental = cómo reacciona a los estados del elemento.
    # No modifica el daño normal. "nulo" anula magia elemental y
    # "absorbe" convierte el daño elemental en curación.
    def afinidad_elemental_obj(obj, elemento):
        tabla = getattr(obj, "afinidades_elementales", {})
        return tabla.get(elemento, "normal")

    def analisis_ya_conocido(objetivo):
        return bool(objetivo and store.bestiario_theron.get(bestiario_id(objetivo.nombre),False))

    def mensaje_analisis_theron(objetivo):
        tabla=getattr(objetivo,"afinidades_elementales",{})
        grupos=[]
        for tipo,titulo in (("debil","débil ante los efectos de"),("resiste","resiste los efectos de"),("nulo","inmune a"),("absorbe","absorbe")):
            elementos=[e.capitalize() for e in ("fuego","agua","tierra","aire","luz","sombra") if tabla.get(e)==tipo]
            if elementos:
                grupos.append(titulo+" "+", ".join(elementos))
        return "Theron: %s — %s." % (objetivo.nombre,"; ".join(grupos) if grupos else "no tiene debilidades ni resistencias elementales especiales")

    def chance_estado_elemental(obj, elemento, bono=0.0):
        af = afinidad_elemental_obj(obj, elemento)
        return min(.85, AFINIDAD_ESTADO_CHANCE.get(af, .20) + bono)

    def aplicar_estado_elemental(obj, elemento, estado, bono=0.0):
        if not estado:
            return False
        if renpy.random.random() < chance_estado_elemental(obj, elemento, bono):
            return aplicar_estado_obj(obj, estado)
        return False

    def dano_magico(actor, objetivo, poder, elemento=None, no_elemental=False):
        base = max(1, int((poder + actor.mag * 1.35 - objetivo.mdef * .55) * (1 + actor.nivel * .07)))
        base = int(base * renpy.random.uniform(.94, 1.06))

        if no_elemental or not elemento:
            return max(1, base), False

        af = afinidad_elemental_obj(objetivo, elemento)
        if af == "nulo":
            return 0, False
        if af == "absorbe":
            objetivo.curar(max(1, base))
            return -max(1, base), True
        return max(1, base), False

    # Desbloqueos pensados para una campaña cuyo final ronda nivel 62.
    # Los definitivos aparecen cerca del final, no al nivel 10.
    MAGIAS = {
        # DORIAN: Tierra. La magia no es su fuerte; sus hechizos sirven
        # sobre todo para provocar estados y apoyar su rol físico.
        "dorian": [
            {"id":"guijarro","nombre":"Guijarro","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"tierra","poder":10,"estado":"pesado"},
            {"id":"piedra_filosa","nombre":"Piedra Filosa","nivel":18,"mp":7,"tipo":"ofensiva","elemento":"tierra","poder":18,"estado":"pesado"},
            {"id":"temblor","nombre":"Temblor","nivel":34,"mp":10,"tipo":"ofensiva","elemento":"tierra","poder":28,"estado":"aturdido"},
            {"id":"avalancha","nombre":"Avalancha","nivel":52,"mp":16,"tipo":"ofensiva","elemento":"tierra","poder":42,"estado":"paralisis"},
            {"id":"bendicion_roca","nombre":"Bendición de Roca","nivel":12,"mp":5,"tipo":"apoyo","efecto":"coraza"},
        ],

        # MIRA: 4 ofensivas + curación/apoyo. Balanceada, no supera a Wren sanando.
        "mira": [
            {"id":"chorro","nombre":"Chorro","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"agua","poder":12,"estado":"mojado"},
            {"id":"lanza_hielo","nombre":"Lanza de Hielo","nivel":18,"mp":7,"tipo":"ofensiva","elemento":"agua","poder":22,"estado":"frio"},
            {"id":"marea","nombre":"Marea","nivel":34,"mp":11,"tipo":"ofensiva","elemento":"agua","poder":32,"estado":"frio","area":True},
            {"id":"cero_absoluto","nombre":"Cero Absoluto","nivel":54,"mp":18,"tipo":"ofensiva","elemento":"agua","poder":46,"estado":"congelado"},
            {"id":"cura","nombre":"Curación","nivel":5,"mp":5,"tipo":"cura","poder":18},
            {"id":"cura_mayor","nombre":"Curación Mayor","nivel":28,"mp":10,"tipo":"cura","poder":40},
            {"id":"escudo_agua","nombre":"Escudo de Agua","nivel":22,"mp":8,"tipo":"apoyo","efecto":"escudo"},
            {"id":"purificar_agua","nombre":"Agua Serena","nivel":42,"mp":9,"tipo":"limpia"},
        ],

        # THERON: 5 ataques. Cuatro de fuego + máquina no elemental.
        "theron": [
            {"id":"chispa","nombre":"Chispa","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"fuego","poder":14},
            {"id":"bola_fuego","nombre":"Bola de Fuego","nivel":16,"mp":7,"tipo":"ofensiva","elemento":"fuego","poder":25,"estado":"quemadura"},
            {"id":"lanzallamas","nombre":"Lanzallamas","nivel":30,"mp":11,"tipo":"ofensiva","elemento":"fuego","poder":36,"estado":"quemadura"},
            {"id":"infierno","nombre":"Infierno","nivel":52,"mp":18,"tipo":"ofensiva","elemento":"fuego","poder":52,"estado":"incendio","area":True},
            {"id":"cañon_eter","nombre":"Cañón de Éter","nivel":38,"mp":12,"tipo":"ofensiva","poder":34,"no_elemental":True},
            {"id":"analizar","nombre":"Analizar","nivel":5,"mp":2,"tipo":"analizar"},
            {"id":"sobrecarga","nombre":"Sobrecarga","nivel":44,"mp":10,"tipo":"apoyo","efecto":"foco"},
        ],

        # ELYRA: solo 3 ofensivas. Su centro es sabotear.
        "elyra": [
            {"id":"rafaga","nombre":"Ráfaga","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"aire","poder":11,"estado":"mareo"},
            {"id":"cuchilla_viento","nombre":"Cuchilla de Viento","nivel":24,"mp":8,"tipo":"ofensiva","elemento":"aire","poder":24,"estado":"desorientado"},
            {"id":"huracan","nombre":"Huracán","nivel":50,"mp":16,"tipo":"ofensiva","elemento":"aire","poder":40,"estado":"confusion","area":True},
            {"id":"marca_cazadora","nombre":"Marca de Cazadora","nivel":14,"mp":5,"tipo":"debuff","estado":"vulnerable"},
            {"id":"viento_torpe","nombre":"Viento Torpe","nivel":28,"mp":7,"tipo":"debuff","estado":"debilidad"},
            {"id":"niebla","nombre":"Niebla","nivel":40,"mp":8,"tipo":"debuff","estado":"ceguera"},
            {"id":"cura_silvestre","nombre":"Cura Silvestre","nivel":32,"mp":9,"tipo":"cura","poder":24},
        ],

        # WREN: no ofensiva estándar. Soporte puro.
        # Holy es una excepción tardía y deliberadamente cara.
        "wren": [
            {"id":"cura_luz","nombre":"Luz Restauradora","nivel":1,"mp":5,"tipo":"cura","poder":25},
            {"id":"regenerar","nombre":"Regeneración","nivel":16,"mp":7,"tipo":"apoyo","efecto":"regeneracion"},
            {"id":"purificacion","nombre":"Purificación","nivel":24,"mp":8,"tipo":"limpia"},
            {"id":"bendicion","nombre":"Bendición","nivel":34,"mp":10,"tipo":"apoyo","efecto":"bendicion"},
            {"id":"cura_total","nombre":"Gran Curación","nivel":42,"mp":14,"tipo":"cura_grupo","poder":34},
            {"id":"santuario","nombre":"Santuario","nivel":50,"mp":16,"tipo":"apoyo_grupo","efecto":"santuario"},
            {"id":"fenix","nombre":"Fénix","nivel":56,"mp":22,"tipo":"revivir","poder":25},
        ],

        # SABLE: sin magia. Sus debuffs son técnicas físicas/ninja.
        "sable": [
            {"id":"polvo_ojos","nombre":"Polvo a los Ojos","nivel":1,"mp":0,"tipo":"debuff_fisico","estado":"ceguera"},
            {"id":"golpe_nervio","nombre":"Golpe al Nervio","nivel":30,"mp":0,"tipo":"debuff_fisico","estado":"paralisis"},
            {"id":"marca_mortal","nombre":"Marca Mortal","nivel":46,"mp":0,"tipo":"debuff_fisico","estado":"vulnerable"},
        ],
    }


    MAGIAS_ESPIRITU = {
        "theron":{"flag":"espiritu_fuego_recompensa","magia":{"id":"pira_carmesi","nombre":"Pira Carmesí","nivel":1,"mp":16,"tipo":"ofensiva","elemento":"fuego","poder":45,"estado":"incendio","area":True}},
        "mira":{"flag":"espiritu_agua_recompensa","magia":{"id":"glaciar","nombre":"Glaciar","nivel":1,"mp":15,"tipo":"ofensiva","elemento":"agua","poder":42,"estado":"frio","area":True}},
        "dorian":{"flag":"espiritu_tierra_recompensa","magia":{"id":"terremoto","nombre":"Terremoto","nivel":1,"mp":14,"tipo":"ofensiva","elemento":"tierra","poder":40,"estado":"aturdido","area":True}},
        "elyra":{"flag":"espiritu_aire_recompensa","magia":{"id":"tempestad","nombre":"Tempestad","nivel":1,"mp":15,"tipo":"ofensiva","elemento":"aire","poder":38,"estado":"desorientado","area":True}},
        "wren":{"flag":"espiritu_luz_recompensa","magia":{"id":"holy","nombre":"Holy","nivel":1,"mp":22,"tipo":"ofensiva","elemento":"luz","poder":58}},
    }

    # Técnica universal disponible incluso sin Don.
    PRIMEROS_AUXILIOS = {"id":"primeros_auxilios","nombre":"Primeros Auxilios","nivel":1,"mp":8,"tipo":"cura_fija","poder":13}

    # El protagonista aprende por su Don. 4 ofensivas + utilidades.
    MAGIA_PROTA = {
        "fuego": [
            {"id":"p_llama","nombre":"Llama","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"fuego","poder":12,"estado":"calor"},
            {"id":"p_bola","nombre":"Bola de Fuego","nivel":18,"mp":7,"tipo":"ofensiva","elemento":"fuego","poder":23,"estado":"quemadura"},
            {"id":"p_lanzallamas","nombre":"Lanzallamas","nivel":34,"mp":11,"tipo":"ofensiva","elemento":"fuego","poder":34,"estado":"quemadura"},
            {"id":"p_infierno","nombre":"Infierno","nivel":54,"mp":18,"tipo":"ofensiva","elemento":"fuego","poder":48,"estado":"incendio"},
        ],
        "agua": [
            {"id":"p_agua","nombre":"Chorro","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"agua","poder":12,"estado":"mojado"},
            {"id":"p_hielo","nombre":"Lanza de Hielo","nivel":18,"mp":7,"tipo":"ofensiva","elemento":"agua","poder":23,"estado":"frio"},
            {"id":"p_marea","nombre":"Marea","nivel":34,"mp":11,"tipo":"ofensiva","elemento":"agua","poder":34,"estado":"frio"},
            {"id":"p_cero","nombre":"Cero Absoluto","nivel":54,"mp":18,"tipo":"ofensiva","elemento":"agua","poder":48,"estado":"congelado"},
        ],
        "tierra": [
            {"id":"p_roca","nombre":"Roca","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"tierra","poder":12,"estado":"pesado"},
            {"id":"p_piedra","nombre":"Piedra Filosa","nivel":18,"mp":7,"tipo":"ofensiva","elemento":"tierra","poder":23,"estado":"pesado"},
            {"id":"p_temblor","nombre":"Temblor","nivel":34,"mp":11,"tipo":"ofensiva","elemento":"tierra","poder":34,"estado":"aturdido"},
            {"id":"p_avalancha","nombre":"Avalancha","nivel":54,"mp":18,"tipo":"ofensiva","elemento":"tierra","poder":48,"estado":"paralisis"},
        ],
        "aire": [
            {"id":"p_rafaga","nombre":"Ráfaga","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"aire","poder":12,"estado":"mareo"},
            {"id":"p_cuchilla","nombre":"Cuchilla de Viento","nivel":18,"mp":7,"tipo":"ofensiva","elemento":"aire","poder":23,"estado":"desorientado"},
            {"id":"p_tornado","nombre":"Tornado","nivel":34,"mp":11,"tipo":"ofensiva","elemento":"aire","poder":34,"estado":"desorientado"},
            {"id":"p_huracan","nombre":"Huracán","nivel":54,"mp":18,"tipo":"ofensiva","elemento":"aire","poder":48,"estado":"confusion"},
        ],
        "luz": [
            {"id":"p_destello","nombre":"Destello","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"luz","poder":11},
            {"id":"p_rayo","nombre":"Rayo Luminoso","nivel":20,"mp":8,"tipo":"ofensiva","elemento":"luz","poder":23},
            {"id":"p_juzgar","nombre":"Juzgar","nivel":38,"mp":13,"tipo":"ofensiva","elemento":"luz","poder":36},
            {"id":"p_holy","nombre":"Holy","nivel":58,"mp":24,"tipo":"ofensiva","elemento":"luz","poder":58},
            {"id":"p_cura","nombre":"Curación Sagrada","nivel":12,"mp":6,"tipo":"cura","poder":20},
            {"id":"p_purificar","nombre":"Purificación","nivel":30,"mp":8,"tipo":"limpia"},
        ],
        "sombra": [
            {"id":"p_sombra","nombre":"Sombra","nivel":1,"mp":4,"tipo":"ofensiva","elemento":"sombra","poder":12,"estado":"vulnerable"},
            {"id":"p_garra","nombre":"Garra Umbría","nivel":20,"mp":8,"tipo":"ofensiva","elemento":"sombra","poder":24,"estado":"vulnerable"},
            {"id":"p_drenar","nombre":"Drenar Vida","nivel":38,"mp":12,"tipo":"ofensiva","elemento":"sombra","poder":34,"estado":"maldicion","drenaje":.35},
            {"id":"p_vacio","nombre":"Vacío","nivel":58,"mp":22,"tipo":"ofensiva","elemento":"sombra","poder":54,"estado":"eclipse","crit_bonus":.25},
        ],
    }


    DEFINITIVAS = {
        "mira":{"id":"manantial_helado","nombre":"Manantial Helado","nivel":1,"mp":24,"tipo":"ultimate_mira"},
        "wren":{"id":"fenix_def","nombre":"Fénix","nivel":1,"mp":28,"tipo":"ultimate_wren"},
        "elyra":{"id":"viento_purificador","nombre":"Viento Purificador","nivel":1,"mp":22,"tipo":"ultimate_elyra"},
        "theron":{"id":"canion_quazeliano","nombre":"Cañón Quazeliano","nivel":1,"mp":24,"tipo":"ultimate_theron"},
        "sable":{"id":"warcry","nombre":"Warcry","nivel":1,"mp":0,"tipo":"ultimate_sable"},
        "dorian":{"id":"juramento_aldenbrock","nombre":"Juramento de Aldenbrock","nivel":1,"mp":0,"tipo":"ultimate_dorian"},
        "prota":{"id":"definitiva_prota","nombre":"Trascendencia del Don","nivel":1,"mp":26,"tipo":"ultimate_prota"},
    }

    def magias_actor(actor):
        if actor.pid == "prota":
            lista = [PRIMEROS_AUXILIOS]
            if store.player_don:
                lista += list(MAGIA_PROTA.get(store.player_don, []))
        else:
            lista = list(MAGIAS.get(actor.pid, []))
        _esp = MAGIAS_ESPIRITU.get(actor.pid)
        if _esp and store.flags.get(_esp["flag"], False):
            lista.append(_esp["magia"])
        if definitiva_disponible(actor.pid):
            lista.append(DEFINITIVAS[actor.pid])
        return [m for m in lista if store.nivel >= m.get("nivel", 1)]

    def ejecutar_magia(actor, magia, objetivo=None):
        tipo = magia["tipo"]
        costo = magia.get("mp", 0)

        if tipo in ("cura", "cura_fija", "limpia") and objetivo is not None and not objetivo.vivo:
            return "La curación no puede reanimar a un caído."
        if costo and not actor.usar_mp(costo):
            return "%s no tiene suficiente MP." % actor.nombre

        # Ofensiva
        if tipo == "ofensiva":
            objetivos = enemigos_vivos() if magia.get("area") else ([objetivo] if objetivo else [])
            if not objetivos:
                return "No hay objetivo."

            mensajes = []
            for obj in objetivos:
                dano, absorbido = dano_magico(
                    actor, obj, magia.get("poder", 10),
                    magia.get("elemento"),
                    magia.get("no_elemental", False)
                )
                if dano > 0:
                    # Sombra puede aumentar críticos, pero solo en sus hechizos.
                    crit = False
                    bono_crit = magia.get("crit_bonus", 0.0)
                    if bono_crit and renpy.random.random() < bono_crit:
                        dano = int(dano * 1.5)
                        crit = True
                    obj.impacto_critico = crit
                    obj.recibir_dano(dano, actor)
                    if magia.get("drenaje"):
                        actor.curar(max(1, int(dano * magia["drenaje"])))
                    aplicado = aplicar_estado_elemental(
                        obj, magia.get("elemento"), magia.get("estado"),
                        magia.get("chance_bonus", 0.0)
                    )
                    txt = "%s recibe %d" % (obj.nombre, dano)
                    if crit: txt += " CRÍTICO"
                    if aplicado: txt += " + " + magia.get("estado", "")
                    mensajes.append(txt)
                elif absorbido:
                    mensajes.append("%s absorbe la magia." % obj.nombre)
                else:
                    mensajes.append("%s anula la magia." % obj.nombre)
            return " / ".join(mensajes)

        # Primeros Auxilios: cura fija, no escala con Sabiduría.
        if tipo == "cura_fija":
            obj = objetivo or actor
            cant = cantidad_curacion(magia, actor.sab, obj.hp_max)
            real = obj.curar(cant)
            return "%s recupera %d HP. Salud: %d/%d." % (obj.nombre, real, obj.hp, obj.hp_max)

        # Cura individual
        if tipo == "cura":
            obj = objetivo or actor
            cant = int(cantidad_curacion(magia, actor.sab, obj.hp_max) * (1.0 + arco_bonus(actor.pid,"cura")))
            real = obj.curar(cant)
            return "%s recupera %d HP. Salud: %d/%d." % (obj.nombre, real, obj.hp, obj.hp_max)

        # Cura grupal
        if tipo == "cura_grupo":
            total = 0
            for h in heroes_vivos():
                cant = int(cantidad_curacion(magia, actor.sab, h.hp_max) * (1.0 + arco_bonus(actor.pid,"cura")))
                total += h.curar(cant)
            return "El grupo recupera %d HP en total." % total

        if tipo == "apoyo":
            aplicar_estado_obj(actor, magia.get("efecto"))
            return "%s obtiene %s." % (actor.nombre, magia.get("efecto"))

        if tipo == "apoyo_grupo":
            for h in heroes_vivos():
                aplicar_estado_obj(h, magia.get("efecto"))
            return "El grupo obtiene %s." % magia.get("efecto")

        if tipo == "limpia":
            obj = objetivo or actor
            curar_estados_obj(obj, "purificacion")
            return "%s queda purificado." % obj.nombre

        if tipo == "revivir":
            # En combate: revive un aliado caído.
            caidos = [h for h in store.combate_actual.heroes if not h.vivo]
            obj = objetivo or (caidos[0] if caidos else None)
            if not obj:
                return "No hay nadie que revivir."
            obj.vivo = True
            obj.hp = max(1, int(obj.hp_max * .25))
            reprogramar_reanimado(obj)
            store.caidos.pop(obj.pid, None)
            return "%s vuelve al combate." % obj.nombre

        if tipo == "analizar":
            if objetivo:
                analizar_bestiario(objetivo.nombre)
                return mensaje_analisis_theron(objetivo)
            return "No hay objetivo."

        if tipo in ("debuff", "debuff_fisico"):
            if not objetivo:
                return "No hay objetivo."
            prob = .65 if tipo == "debuff_fisico" else .55
            if renpy.random.random() < prob:
                aplicar_estado_obj(objetivo, magia.get("estado"))
                return "%s sufre %s." % (objetivo.nombre, magia.get("estado"))
            return "%s resiste el efecto." % objetivo.nombre


        if tipo == "ultimate_mira":
            total = 0
            for e in enemigos_vivos():
                d = max(1, int(actor.mag*1.15 + actor.sab*.65))
                e.recibir_dano(d, actor); total += d
                aplicar_estado_obj(e,"frio",2)
            for h in heroes_vivos():
                h.curar(max(12,int(actor.sab*1.4)))
            return "Manantial Helado: %d daño total y curación grupal." % total

        if tipo == "ultimate_wren":
            caidos = [h for h in store.combate_actual.heroes if not h.vivo]
            if caidos:
                for h in caidos:
                    h.vivo=True; h.hp=max(1,int(h.hp_max*.60)); h.estados={}
                    reprogramar_reanimado(h)
                    store.caidos.pop(h.pid, None)
                return "Fénix devuelve a los caídos."
            for h in heroes_vivos():
                h.curar(max(20,int(actor.sab*1.7)))
                curar_estados_obj(h,"purificacion")
            return "Fénix restaura al grupo."

        if tipo == "ultimate_elyra":
            for h in heroes_vivos():
                curar_estados_obj(h,"purificacion")
                aplicar_estado_obj(h,"prisa",3)
                aplicar_estado_obj(h,"foco",2)
            return "Viento Purificador limpia y potencia al grupo."

        if tipo == "ultimate_theron":
            if not objetivo:
                objetivo = enemigos_vivos()[0] if enemigos_vivos() else None
            if not objetivo: return "No hay objetivo."
            d=max(1,int(actor.mag*2.2 + actor.per*.6 - objetivo.mdef*.35))
            objetivo.recibir_dano(d, actor)
            return "Cañón Quazeliano causa %d de daño no elemental." % d

        if tipo == "ultimate_sable":
            for h in heroes_vivos():
                aplicar_estado_obj(h,"prisa",3)
                aplicar_estado_obj(h,"foco",3)
                aplicar_estado_obj(h,"fuerza",3)
            return "Warcry eleva velocidad, críticos y fuerza."

        if tipo == "ultimate_dorian":
            for h in heroes_vivos():
                aplicar_estado_obj(h,"escudo",2)
                aplicar_estado_obj(h,"coraza",2)
            return "Juramento de Aldenbrock protege al grupo durante dos turnos."

        if tipo == "ultimate_prota":
            elem = store.player_don or "tierra"
            objetivo = objetivo or (enemigos_vivos()[0] if enemigos_vivos() else None)
            if not objetivo: return "No hay objetivo."
            poder = 66
            d,_ = dano_magico(actor, objetivo, poder, elem, False)
            objetivo.recibir_dano(max(1,d), actor)
            estado = {"fuego":"incendio","agua":"congelado","aire":"confusion","tierra":"paralisis","sombra":"eclipse"}.get(elem)
            if estado:
                aplicar_estado_obj(objetivo,estado,2)
            if elem == "luz":
                for h in heroes_vivos(): h.curar(max(15,int(actor.sab*1.2)))
            return "La forma máxima de tu Don golpea por %d." % max(1,d)


        return "La técnica no tuvo efecto."
