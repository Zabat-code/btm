# Regresión aislada para el recorrido activo de octubre.
init python:
    def qa_revision_pulsar():
        if renpy.get_screen("nodo_casa_karmilla"):
            qa_captura("karmilla-" + store.karmilla_tanda)
            _clave = "qa_casa_" + store.karmilla_tanda
            _veces = store.flags.get(_clave, 0)
            store.flags[_clave] = _veces + 1
            return "karmilla" if _veces == 0 else "mira" if _veces == 1 else "avanzar"
        if renpy.get_screen("nodo_huida"):
            if store.huida_paso == 0 and store.huida_regresos < 3:
                return "volver"
            return "seguir"
        if renpy.get_screen("battle_menu"):
            if not store.flags.get("qa_batalla_" + store.combate_actual.bg_combate):
                qa_captura("batalla-" + store.combate_actual.bg_combate)
                store.flags["qa_batalla_" + store.combate_actual.bg_combate] = True
            for e in enemigos_vivos():
                e.hp = 1
            return "atacar"
        if renpy.get_screen("battle_target"):
            return enemigos_vivos()[0]
        if renpy.get_screen("say"):
            return True
        if renpy.get_screen("choice"):
            return renpy.run(renpy.get_screen("choice").scope["items"][0].action)

screen qa_revision_auto():
    zorder 250
    timer .05 repeat True action Function(qa_revision_pulsar)

screen qa_revision_captura(nombre):
    zorder 250
    timer .4 action Function(qa_captura, nombre)
    timer .6 action Return("cerrar")

label qa_revision_octubre:
    call qa_arte_retornado
    call qa_examen_cumpleanos
    call qa_panel_combate
    call qa_rutas_don
    python:
        _stats_previos = {}
        for _lv in range(1, LEVEL_MAX+1):
            nivel = _lv
            for _pid in ARQUETIPOS:
                _s = stats_companero(_pid, incluir_arma=False)
                assert all(_s[k] == fila_progresion(_pid)[k] for k in _s)
                assert all(1 <= v <= STAT_MAX for v in _s.values())
                if _pid in _stats_previos:
                    assert all(_s[k] >= _stats_previos[_pid][k] for k in _s)
                _stats_previos[_pid] = _s
        nivel = 3
        assert maximos_personaje("mira")[0] == fila_progresion("mira")["hp"]
        assert maximos_personaje("dorian")[0] >= fila_progresion("dorian")["hp"]
        bestiario_descubiertos["destigio_ascendido"] = True
        assert not entrada_bestiario_visible("destigio_ascendido")
        assert nota_kael("destigio_ascendido") == ""
        assert boceto_bestiario("destigio_ascendido") is None
        bestiario_encuentros["lobo_ceniza"] = 1
        bestiario_descubiertos["lobo_ceniza"] = True
        assert entrada_bestiario_visible("lobo_ceniza")
        assert nota_kael("lobo_ceniza")
        assert not sincronizar_notas_theron()
        assert susceptibilidades_bestiario("lobo_ceniza") == ""
    show screen qa_revision_captura("bestiario-sin-theron")
    call screen pantalla_mochila("bestiario", True)
    hide screen qa_revision_captura
    $ agregar_companero("theron")
    $ sincronizar_notas_theron()
    $ assert flags["bestiario_notas_theron"]
    show screen qa_revision_captura("bestiario-con-theron")
    call screen pantalla_mochila("bestiario", True)
    hide screen qa_revision_captura
    python:
        party_activa.remove("theron")
        party_reserva.remove("theron")
        flags["theron_reclutado"] = False
        assert not sincronizar_notas_theron()
    $ qa_balance_ff4()
    $ party_activa = []
    $ recursos_party.clear()
    $ nivel = 3
    $ player_don = "agua"
    $ oro = 150
    $ armas_poseidas = ["corte"]
    $ arma_elegida = "corte"
    $ agregar_companero("mira")
    python:
        assert renpy.has_image("bg_casa_karmilla_interior")
        assert renpy.has_image("karmilla_civil")
        assert renpy.has_image("karmilla_alterada")
        for _eid, _data in ENEMIGOS_DB.items():
            assert _data.get("sprite") and renpy.has_image(_data["sprite"]), _eid
        assert not nodo_destino_disponible("biblioteca", "monasterio_eruditos")
        flags["acceso_monasterio"] = True
        assert nodo_destino_disponible("biblioteca", "monasterio_eruditos")
        flags["acceso_monasterio"] = False
        _r, _hm, _mm = asegurar_recursos("mira")
        _r["hp"] = max(1, _hm-5)
        _qty = inventario["pocion"]
        _msg = usar_item_fuera("pocion", "mira")
        assert _r["hp"] == _hm
        assert inventario["pocion"] == _qty-1
        caidos["mira"] = 1
        _r["hp"] = 0
        _qty = inventario["pocion"]
        usar_item_fuera("pocion", "mira")
        assert inventario["pocion"] == _qty
        assert _r["hp"] == 0
        caidos.clear()
        restaurar_grupo()
        _h = crear_heroe("Mira", 35, 20, 8, 4, 5, "agua", "corte", pid="mira")
        _h.hp = 0
        _h.vivo = False
        _h.curar(30)
        assert _h.hp == 0 and not _h.vivo
        inventario["bateria"] = 1
        _ok, _msg = usar_item_batalla("bateria", _h)
        assert _ok and _h.vivo and _h.hp > 0
        inventario["pocion"] = 3
        _h.hp = _h.hp_max-5
        _ok, _msg = usar_item_batalla("pocion", _h)
        assert _ok and _h.hp == _h.hp_max and inventario["pocion"] == 2
        _ok, _msg = usar_item_batalla("pocion", _h)
        assert not _ok and inventario["pocion"] == 2
        _h.hp = 0
        _h.vivo = False
        _mp_antes = _h.mp
        ejecutar_magia(_h, {"tipo":"cura", "poder":20, "mp":2}, _h)
        assert _h.hp == 0 and _h.mp == _mp_antes
        flags["encargos_mira_completados"] = True
        reparar_equipo_guardado()
        assert "mira" in party_activa or "mira" in party_reserva
        restaurar_grupo()
    scene bg_casa_karmilla_interior
    show screen qa_revision_captura("party-revision")
    $ mochila_tab = "party"
    call screen pantalla_mochila("party")
    hide screen qa_revision_captura
    show screen qa_revision_captura("mapa-revision")
    call screen pantalla_mochila("mapa")
    hide screen qa_revision_captura
    $ flags["llegada_ciudadela"] = True
    $ current_node = "puertas_ciudadela"
    show screen qa_revision_captura("mapa-ciudadela-revision")
    call screen pantalla_mochila("mapa")
    hide screen qa_revision_captura
    $ flags["llegada_ciudadela"] = False
    $ current_node = "plaza"
    show screen qa_revision_auto
    call ataque_aldea
    return

label qa_revision_comprobar_huida:
    hide screen qa_revision_auto
    python:
        assert huida_regresos == 3 and huida_sin_regreso
        assert flags.get("dorian_perdido")
        assert "dorian" not in party_activa
        assert flags.get("karmilla_confianza_inicial")
        assert flags.get("cueva_rastros_aldenbrock")
        assert flags.get("karmilla_primer_encuentro")
        assert not flags.get("ysolda_holy_aldenbrock")
    show screen qa_revision_auto
    call encuentro_refugiados_aldenbrock
    hide screen qa_revision_auto
    python:
        assert flags.get("ysolda_holy_aldenbrock")
        assert flags.get("reencuentro_refugiados")
        from pathlib import Path
        Path("/home/gerardo/Desktop/btm/jh/qa-revision-octubre.txt").write_text("OK: curvas FFIV PSP adaptadas para seis compañeros; niveles 1–100 y crecimiento monotónico; fichas ocultas sin combate; notas de Theron ligadas a reclutamiento; curas sin resurrección; recursos; puertas; huida con tres regresos; puente; tres tandas de Karmilla; dos combates; cueva; revelación diferida en refugiados.\n")
    $ renpy.quit()
    return
