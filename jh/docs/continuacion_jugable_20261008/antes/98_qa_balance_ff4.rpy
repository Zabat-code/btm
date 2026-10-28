# Simulación con daño, CTB e IA reales; sin victoria forzada ni trucos.
init python:
    def qa_balance_ff4():
        from pathlib import Path
        resultados = []
        escenarios = [(1, [], "goblin_ratero", 1), (3, ["mira"], "lobo_ceniza", 1), (8, ["mira", "dorian"], "troll_bosque", 1), (3, [], "lobo_ceniza", 1), (16, ["mira", "dorian"], "triton_costero", 2), (35, ["mira", "dorian"], "satiro_errante", 2), (60, ["mira", "dorian"], "torreta_veltes", 2)]
        for lv, grupo, eid, cantidad in escenarios:
            if eid not in ENEMIGOS_DB:
                continue
            victorias = 0
            turnos = []
            for semilla in range(20):
                renpy.random.seed(semilla)
                store.nivel = lv
                store.party_activa = list(grupo)
                store.caidos.clear()
                store.recursos_party.clear()
                store.gameshark_god_mode = False
                store.gameshark_one_hit = False
                enemigos = [crear_enemigo_db(eid) for _ in range(cantidad)]
                b = preparar_batalla(enemigos)
                pasos = 0
                while heroes_vivos() and enemigos_vivos() and pasos < 300:
                    actor = elegir_actor()
                    tick_estados(actor)
                    if actor.vivo:
                        if actor.es_enemigo:
                            ejecutar_ia_enemigo(actor)
                        else:
                            objetivo = min(enemigos_vivos(), key=lambda e: e.hp)
                            objetivo.recibir_dano(calcular_dano(actor, objetivo), actor)
                        consumir_turno(actor, "atacar")
                    pasos += 1
                victorias += int(bool(heroes_vivos()) and not enemigos_vivos())
                turnos.append(pasos)
            resultados.append("Nivel %d, %s, aliados %s: %d/20 victorias, %.1f acciones promedio (solo ataques, sin curas)." % (lv, eid, grupo, victorias, sum(turnos)/20.0))
            assert victorias >= 18, resultados[-1]
        Path("/home/gerardo/Desktop/btm/jh/qa-balance-ff4.txt").write_text("\n".join(resultados) + "\n")
