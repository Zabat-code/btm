# Cierre excepcional de historia; no altera los requisitos de los combos normales.
init python:
    def magias_triple_aldenbrock():
        return [("prota", MAGIA_PROTA.get(store.player_don or "tierra", MAGIA_PROTA["tierra"])[0]),
                ("mira", MAGIAS["mira"][0]), ("dorian", MAGIAS["dorian"][0])]

    def impacto_triple_aldenbrock(participantes, objetivo):
        total, efectos = 0, []
        for pid, magia in magias_triple_aldenbrock():
            dano, absorbido = dano_magico(participantes[pid], objetivo, magia["poder"], magia["elemento"])
            total += max(0, dano)
            estado = magia.get("estado")
            if dano > 0 and estado and renpy.random.random() < .65 and aplicar_estado_obj(objetivo, estado):
                efectos.append(estado)
        return total, efectos

    def preparar_triple_puente(b):
        for h in b.heroes:
            if h.pid not in ("prota", "mira", "dorian"):
                continue
            if not h.vivo or h.hp <= 0 or store.caidos.get(h.pid, 0):
                h.hp = 1
                h.vivo = True
                store.caidos.pop(h.pid, None)
            h.estados = {}
            h.turnos_combo_pendientes = 0
            guardar_recursos_combate(h)

    def ejecutar_triple_puente(b, troll):
        if store.flags.get("dorian_recuperado", False):
            return None
        if store.flags.get("combo_triple_puente", False):
            return store.flags["combo_triple_puente_resultado"]
        preparar_triple_puente(b)
        participantes = {h.pid:h for h in b.heroes}
        magias = magias_triple_aldenbrock()
        # Los PV agotados significan que retrocede, no que ha muerto.
        troll.vivo = True
        troll.hp = 1
        for pid, magia in magias:
            h = participantes[pid]
            # Último esfuerzo del guion: gasta lo disponible sin bloquear ni dar PM.
            h.mp = max(0, h.mp - magia["mp"])
            guardar_recursos_combate(h)
        combo_animar({"id":"kael_mira_dorian","miembros":["prota","mira","dorian"]}, participantes, [troll])
        total, efectos = impacto_triple_aldenbrock(participantes, troll)
        troll.hp = 1
        resultado = {"dano":total, "magias":[m["nombre"] for pid,m in magias], "efectos":efectos}
        store.flags["combo_triple_puente"] = True
        store.flags["combo_triple_puente_resultado"] = resultado
        if "kael_mira_dorian" not in store.tecnicas_desbloqueadas:
            store.tecnicas_desbloqueadas.append("kael_mira_dorian")
        return resultado

screen triple_puente_reparto(b):
    zorder 5
    $ _imagen, _ancho, _alto = perfil_enemigo_combate(0, b)
    add _imagen at orientar_rival_combate(b.enemies[0]) xpos 320 ypos 540 xanchor .5 yanchor 1.0
    for i,h in enumerate(b.heroes):
        add imagen_combate(h.img, 205, 395) xpos posicion_heroe_combate(i,b) ypos 540 xanchor .5 yanchor 1.0

transform destello_triple_puente:
    alpha 0.0
    linear .18 alpha .55
    linear .4 alpha 0.0

screen triple_puente_destello():
    zorder 10
    add Solid("#b8e3ee") at destello_triple_puente
    timer .6 action Hide("triple_puente_destello")

label combo_triple_troll_guion(b, troll):
    if flags.get("combo_triple_puente", False) or flags.get("dorian_recuperado", False):
        return
    $ preparar_triple_puente(b)
    $ limpiar_reparto()
    $ audio_puente_cambiar("combate")
    scene bg_bosque_gris
    show screen triple_puente_reparto(b)
    $ dialogo_ilustrado = True
    "La bestia se tambalea, pero vuelve a levantar la maza. Los tres apenas se sostienen en pie."
    p "¡Este tipo no se muere! Mira, Dorian... ¡ataquemos juntos, los tres a la vez!"
    mira "Me queda muy poco... pero puedo intentarlo."
    dorian "¡Entonces mirad bien! Yo lo haré retroceder."
    p "¡Ahora!"
    $ _triple_puente = ejecutar_triple_puente(b, troll)
    show screen triple_puente_destello
    with hpunch
    "El Agua de Mira y la Tierra de Dorian se unen al Don de [player_name!q]. Los tres golpes alcanzan al troll al mismo tiempo y lo hacen retroceder hacia el puente."
    "Durante un instante parece vencido. Entonces sus manos vuelven a cerrarse sobre la maza."
    hide screen triple_puente_destello
    hide screen triple_puente_reparto
    $ dialogo_ilustrado = False
    $ agregar_diario("Los tres unimos nuestros Dones contra el troll. Ni siquiera así logramos detenerlo; tuvimos que buscar otra salida.")
    return
