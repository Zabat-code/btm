# Solo encuentros normales del bosque de Ciudadela; los contratos no escalan.
default bosque_escalon_desbloqueado = 0

init 230 python:
    BOSQUE_FORMACIONES = {
        0: [("goblin_ratero",), ("lobo_ceniza",)],
        1: [("goblin_ratero", "goblin_merodeador"),
            ("lobo_ceniza", "lobo_ceniza"),
            ("jabalí_acorazado", "goblin_merodeador")],
        2: [("ent_joven", "lobo_ceniza"),
            ("jabalí_acorazado", "goblin_ratero", "goblin_merodeador"),
            ("lobo_ceniza", "lobo_ceniza", "goblin_merodeador")],
    }

    def escalon_bosque_ciudadela():
        candidatos = 0
        companeros = set(store.party_activa + store.party_reserva) - {"prota"}
        if store.nivel >= 4 and len(companeros) >= 2:
            candidatos = 1
        if store.nivel >= 6 and victorias_gorrak() >= 2 and store.flags.get("sable_reclutada", False):
            candidatos = 2
        anterior = store.bosque_escalon_desbloqueado
        store.bosque_escalon_desbloqueado = max(anterior, candidatos)
        if store.bosque_escalon_desbloqueado > anterior:
            renpy.notify("El bosque presenta nuevos peligros: " +
                         ("nuevas formaciones de tres." if candidatos == 1 else "grupos mixtos y élites."))
        return store.bosque_escalon_desbloqueado

    def nivel_enemigo_bosque(eid, escalon):
        base = ENEMIGOS_DB[eid]["nivel"]
        if escalon == 0:
            return base
        # Hasta tres/seis niveles regionales extra; dos por debajo del jugador
        # cuando la base y el límite lo permiten. Entrenar conserva su ventaja.
        tope = base + (3 if escalon == 1 else 6)
        return max(base, min(tope, store.nivel - 2))

    def reforzar_elite_bosque(e):
        e.elite_bosque = True
        e.nombre += " · Élite"
        e.hp_max = int(e.hp_max * 1.25)
        e.hp = e.hp_max
        e.atk = max(1, int(e.atk * 1.10))
        e.df = max(1, int(e.df * 1.15))
        e.mdef = max(1, int(e.mdef * 1.20))
        e.exp_recompensa = int(e.exp_recompensa * 1.25)
        return e

    _encuentros_antes_escalones = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if zona != "ciudadela":
            return _encuentros_antes_escalones(zona)
        escalon = escalon_bosque_ciudadela()
        ids = renpy.random.choice(BOSQUE_FORMACIONES[escalon])
        enemigos = [crear_enemigo_db(eid, nivel_enemigo_bosque(eid, escalon)) for eid in ids]
        if escalon == 2 and renpy.random.random() < .20:
            reforzar_elite_bosque(renpy.random.choice(enemigos))
        return enemigos
