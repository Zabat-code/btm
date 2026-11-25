# Galerías naturales tras rescatar a Dorian. No dependen del calendario/demo.
init 890 python:
    from copy import copy as _roca_copia
    renpy.image("hist_enemy_murcielago_eco", "images/enemigos/catalogo120/murcielago_eco-v1.webp")
    ENEMIGOS_DB["murcielago_eco"] = {
        "nombre":"Murciélago del Eco", "zona":"subsuelo", "job":"mago",
        "elemento":"aire", "arma":"manolimpia", "nivel":14,
        "jefe":False, "encuentro_aleatorio":False,
        "sprite":"hist_enemy_murcielago_eco", "afin":{"tierra":"debil"},
        "oro_min":3, "oro_max":6, "drops":[{"item":"escama_ceniza", "probabilidad":.25, "cantidad_min":1, "cantidad_max":1, "valor":3}],
    }
    ARTE_ENEMIGOS_POSTDEMO["murcielago_eco"] = {
        "alias":"hist_enemy_murcielago_eco",
        "sprite":"images/enemigos/catalogo120/murcielago_eco-v1.webp",
        "boceto":"game/images/bestiario/bocetos120/murcielago_eco-boceto-v1.webp",
    }
    CUEVA_ROCA_PERFILES = {
        "armadillo_ocre": {"nivel":12, "variante":"Placas densas"},
        "murcielago_eco": {"nivel":14, "variante":"Resonante"},
        "arana_pedernal": {"nivel":16, "variante":"Ponzoñosa"},
        "escarabajo_cuarzo": {"nivel":18, "variante":"Cristalino"},
    }
    CUEVA_ROCA_NODOS = {"subsuelo_tramo_%d" % i:eid for i,eid in enumerate(
        ("armadillo_ocre", "murcielago_eco", "arana_pedernal", "escarabajo_cuarzo"), 1)}
    CUEVA_ROCA_FORMACIONES = ((False, False), (False, True))
    for _eid, _perfil in CUEVA_ROCA_PERFILES.items():
        ENEMIGOS_DB[_eid]["nivel"] = _perfil["nivel"]
        _BESTIARIO_EXACTO[_clave_nombre(ENEMIGOS_DB[_eid]["nombre"] + " · " + _perfil["variante"])] = _eid
    ENEMIGOS_DB["dragon_falla"]["nivel"] = 20
    NOTAS_KAEL.update({
        "armadillo_ocre":"Se enrolla y protege las placas antes de golpear. Resiste mucho las armas comunes; las mazas rompen la coraza y la magia alcanza lo que queda debajo.",
        "murcielago_eco":"Sus ecos confunden: a veces uno termina golpeando a quien no quería. Sus incrustaciones resisten el filo, pero no las mazas ni la magia. La confusión es temporal.",
        "arana_pedernal":"Sus colmillos envenenan y su telaraña ralentiza. Llevar antídotos evita acumular daño mientras intentamos atravesar sus placas con una maza o magia.",
        "escarabajo_cuarzo":"Refuerza con escudo las placas de otro escarabajo y descarga Luz. La defensa física es alta, pero las mazas abren grietas y la magia atraviesa el mineral.",
    })
    BESTIARIO_FLAVOR.update({eid:NOTAS_KAEL[eid] for eid in CUEVA_ROCA_PERFILES})
    construir_bestiario()
    for _nid in CUEVA_ROCA_NODOS:
        NODOS[_nid]["salvaje"] = True

    _roca_crear_anterior = crear_enemigo_db
    def crear_enemigo_db(eid, nivel_objetivo=None):
        e = _roca_crear_anterior(eid, nivel_objetivo)
        if eid in CUEVA_ROCA_PERFILES:
            e.ai_profile = "cueva_roca_" + eid
            e.resistencia_roca = True
            e.df = max(e.df * 2, int(12 + e.nivel * 1.5))
            e.mdef = max(1, int(e.mdef * .40))
            e.hp_max = max(1, int(e.hp_max * 1.35))
            e.hp = e.hp_max
            e.atk = max(1, int(e.atk * 1.55))
        elif eid == "dragon_falla":
            # El cierre del recorrido es un jefe para el grupo de nivel 20.
            e.hp_max = max(1, int(e.hp_max * 5.0))
            e.hp = e.hp_max
            e.atk = max(1, int(e.atk * 1.60))
        if eid == "murcielago_eco" or getattr(e, "db_id", None) == "murcielago_eco":
            e.drenaje_mp_ataque = (0.10, 0.35)
        return e

    def crear_variante_cueva(eid, reforzado=False):
        e = crear_enemigo_db(eid)
        e.variante_roca = bool(reforzado)
        if reforzado:
            e.nombre += " · " + CUEVA_ROCA_PERFILES[eid]["variante"]
            e.hp_max = int(e.hp_max * 1.25)
            e.hp = e.hp_max
            e.atk = max(1, int(e.atk * 1.15))
            e.mag = max(1, int(e.mag * 1.15))
            e.exp_recompensa = int(e.exp_recompensa * 1.25)
        return e

    _roca_dano_anterior = calcular_dano
    def calcular_dano(atacante, defensor):
        if getattr(defensor, "resistencia_roca", False) and atacante.arma == "mazas":
            # Penetra la mitad de la defensa; no mutar al defensor verdadero.
            copia = _roca_copia(defensor)
            copia.df = max(1, defensor.df // 2)
            return max(0, int(_roca_dano_anterior(atacante, copia) * 1.25))
        return _roca_dano_anterior(atacante, defensor)

    _roca_zona_anterior = zona_encuentro_actual
    def zona_encuentro_actual():
        if store.flags.get("dorian_recuperado") and store.current_node in CUEVA_ROCA_NODOS:
            return "subsuelo_roca"
        return _roca_zona_anterior()

    _roca_fondo_anterior = fondo_encuentro_actual
    def fondo_encuentro_actual():
        if store.current_node in CUEVA_ROCA_NODOS:
            return NODOS[store.current_node]["bg"]
        return _roca_fondo_anterior()

    _roca_prob_anterior = probabilidad_encuentro_nodo
    def probabilidad_encuentro_nodo(nodo):
        if nodo in CUEVA_ROCA_NODOS:
            return .30 if store.flags.get("dorian_recuperado") else 0.0
        return _roca_prob_anterior(nodo)

    _roca_encuentro_anterior = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if zona == "subsuelo_roca":
            eid = CUEVA_ROCA_NODOS.get(store.current_node)
            if not eid or not store.flags.get("dorian_recuperado"):
                return []
            return [crear_variante_cueva(eid, variante) for variante in renpy.random.choice(CUEVA_ROCA_FORMACIONES)]
        return _roca_encuentro_anterior(zona)

    _roca_acciones_anteriores = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_roca_acciones_anteriores(nodo))
        if (nodo == "subsuelo_tramo_5" and store.flags.get("dorian_recuperado")
                and not store.flags.get("dragon_subsuelo_derrotado") and not campana_activa()):
            acciones.append(("Dragón dormido · Preparar el enfrentamiento", "subsuelo_dragon_falla"))
        return acciones

    def resolver_confusion_turno(actor):
        # Usar la instantánea previa a tick_estados del bucle: incluye último turno.
        if renpy.random.random() >= .40:
            return None
        candidatos = [c for c in store.combate_actual.heroes + store.combate_actual.enemies if c.vivo and c is not actor]
        if not candidatos:
            return None
        objetivo = renpy.random.choice(candidatos)
        dano = fauna_norte_golpe(actor, objetivo)
        return "%s se confunde y golpea a %s por %d, gastando su acción." % (actor.nombre, objetivo.nombre, dano)

    _roca_ia_anterior = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        perfil = getattr(actor, "ai_profile", "") or ""
        if not perfil.startswith("cueva_roca_"):
            return _roca_ia_anterior(actor)
        vivos = heroes_vivos()
        if not vivos:
            return actor.nombre + " no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        objetivo = renpy.random.choice(vivos)
        fase = (actor.ai_turn - 1) % 3
        if perfil == "cueva_roca_armadillo_ocre" and fase == 0:
            actor.defendiendo = True
            return "%s se enrolla para proteger sus placas. Una maza o magia atraviesa mejor su defensa." % actor.nombre
        if perfil == "cueva_roca_murcielago_eco" and fase == 0 and actor.usar_mp(4):
            aplicado = renpy.random.random() < (.85 if getattr(actor, "variante_roca", False) else .65) and aplicar_estado_obj(objetivo, "confusion", 3)
            return "%s gasta 4 PM en un eco contra %s.%s" % (actor.nombre, objetivo.nombre, " Provoca confusión: puede golpear a otro combatiente por error." if aplicado else " Esta vez no logra confundirlo.")
        if perfil == "cueva_roca_arana_pedernal":
            if fase == 2:
                aplicado = aplicar_estado_obj(objetivo, "fangoso", 3)
                return "%s lanza telaraña a %s.%s" % (actor.nombre, objetivo.nombre, " Lo ralentiza; el antídoto limpia la tela." if aplicado else " La protección evita el efecto.")
            dano = fauna_norte_golpe(actor, objetivo, .90)
            aplicado = dano > 0 and renpy.random.random() < (.80 if getattr(actor, "variante_roca", False) else .60) and aplicar_estado_obj(objetivo, "veneno", 3)
            return "%s muerde a %s por %d.%s" % (actor.nombre, objetivo.nombre, dano, " Provoca veneno; usa un antídoto." if aplicado else "")
        if perfil == "cueva_roca_escarabajo_cuarzo" and fase == 0 and actor.usar_mp(4):
            aliado = min(enemigos_vivos(), key=lambda e:float(e.hp)/max(1,e.hp_max))
            aplicar_estado_obj(aliado, "escudo", 3)
            return "%s gasta 4 PM para reforzar con Escudo las placas de %s." % (actor.nombre, aliado.nombre)
        if perfil in ("cueva_roca_murcielago_eco", "cueva_roca_escarabajo_cuarzo") and fase == 1 and actor.usar_mp(4):
            elemento = "aire" if actor.db_id == "murcielago_eco" else "luz"
            dano, absorbido = dano_magico(actor, objetivo, 8, elemento)
            real = objetivo.recibir_dano(dano, actor) if dano > 0 else 0
            return "%s gasta 4 PM en magia de %s contra %s: %s." % (actor.nombre, elemento, objetivo.nombre, "absorbe" if absorbido else str(real))
        dano = fauna_norte_golpe(actor, objetivo)
        return "%s golpea a %s por %d." % (actor.nombre, objetivo.nombre, dano)
