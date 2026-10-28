# Regresión aislada del fallo de interpolación y la recompensa del Coliseo.
default qa_wren_gorrak_etapa = ""

init python:
    def qa_wren_gorrak_pulsar():
        if renpy.get_screen("compra_cantidad"):
            if store.qa_nessa_paso == 0:
                store.qa_nessa_paso = 1
                return 3
            store.qa_nessa_paso = 3
            return 0
        if renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope.get("items")
            if not items:
                return None
            if store.qa_wren_gorrak_etapa == "wren":
                elegido = next(i for i in items if "Ayudarte a ordenar" in i.caption)
                texto, _ = renpy.substitutions.substitute(elegido.caption)
                assert texto.startswith("[INT 6]"), texto
            elif store.qa_wren_gorrak_etapa == "thrain":
                elegido = next(i for i in items if "Hace mucho" in i.caption)
                assert not any("Extenia" in i.caption for i in items)
            elif store.qa_wren_gorrak_etapa == "theron":
                elegido = next(i for i in items if "Qué prueba demostraría" in i.caption)
                texto, _ = renpy.substitutions.substitute(elegido.caption)
                assert texto.startswith("[INT 6]"), texto
                qa_captura("theron-menu-requisito")
            elif store.qa_wren_gorrak_etapa == "theron_reclutado":
                elegido = next(i for i in items if "premisa está mal" in i.caption)
                texto, _ = renpy.substitutions.substitute(elegido.caption)
                assert texto.startswith("[INT 7]"), texto
            elif store.qa_wren_gorrak_etapa == "nessa":
                if store.qa_nessa_paso == 0:
                    elegido = next(i for i in items if "Comprar poción" in i.caption)
                elif store.qa_nessa_paso == 1:
                    assert store.inventario["pocion"] == 3
                    assert store.oro == 1000 - 3 * precio_con_carisma(20)
                    store.qa_nessa_paso = 2
                    elegido = next(i for i in items if "Comprar antídoto" in i.caption)
                else:
                    elegido = next(i for i in items if "Nada, gracias" in i.caption)
            else:
                elegido = items[0]
            return renpy.run(elegido.action)
        if renpy.get_screen("battle_menu"):
            for e in enemigos_vivos():
                e.hp = 1
            return "atacar"
        if renpy.get_screen("battle_target"):
            return enemigos_vivos()[0]
        if renpy.get_screen("say"):
            return True

    def qa_wren_gorrak_tick():
        resultado = qa_wren_gorrak_pulsar()
        if resultado is not None:
            renpy.end_interaction(resultado)

screen qa_wren_gorrak_auto():
    timer .1 repeat True action Function(qa_wren_gorrak_tick)

label qa_wren_gorrak:
    $ flags["llegada_ciudadela"] = True
    $ flags["wren_reclutada"] = False
    $ flags["wren_ayuda_registro"] = False
    $ intelecto = 10
    $ percepcion = 10
    $ carisma = 10
    $ voluntad = 10
    $ current_node = "gremio"
    $ nivel = 10
    $ party_activa[:] = []
    $ party_reserva[:] = []
    $ restaurar_grupo()
    show screen qa_wren_gorrak_auto
    $ qa_wren_gorrak_etapa = "wren"
    call dialogo_wren_otros
    $ assert flags.get("wren_ayuda_registro")
    $ qa_wren_gorrak_etapa = "theron"
    $ current_node = "biblioteca"
    $ flags["theron_desbloqueado"] = False
    $ flags["theron_reclutado"] = False
    $ flags["theron_prueba_autoria"] = False
    call dialogo_theron
    $ assert flags.get("theron_prueba_autoria")
    $ qa_wren_gorrak_etapa = "theron_reclutado"
    $ flags["theron_reclutado"] = True
    $ flags["theron_discusion_metodo"] = False
    call dialogo_theron
    $ assert flags.get("theron_discusion_metodo")
    $ flags["theron_reclutado"] = False
    $ qa_wren_gorrak_etapa = "thrain"
    $ current_node = "herreria_thrain"
    call dialogo_thrain
    $ qa_wren_gorrak_etapa = "nessa"
    $ current_node = "botica_old_nessa"
    $ oro = 1000
    $ inventario["pocion"] = 0
    $ inventario["antidoto"] = 0
    $ qa_nessa_paso = 0
    call dialogo_old_nessa
    python:
        assert qa_nessa_paso == 3
        assert inventario["antidoto"] == 0
        assert oro == 1000 - 3 * precio_con_carisma(20)
        inventario["pocion"] = 9
        assert limite_compra("pocion", 20) == 1
        assert comprar_cantidad("pocion", 20, 5) == 1
        assert inventario["pocion"] == 10
        assert limite_compra("pocion", 20) == 0
        oro = 19
        inventario["pocion"] = 0
        assert limite_compra("pocion", 20) == 0
        assert comprar_cantidad("pocion", 20, 1) == 0
        assert oro == 19
    $ qa_wren_gorrak_etapa = "gorrak"
    $ current_node = "coliseo"
    $ _qa_oro_antes = oro
    $ _qa_exp_antes = sum(exp_requerida(lv) for lv in range(1, nivel)) + exp_actual
    call gorrak_pelea
    python:
        assert flags.get("gorrak_derrotado")
        assert oro - _qa_oro_antes == 100, (oro, _qa_oro_antes)
        assert sum(exp_requerida(lv) for lv in range(1, nivel)) + exp_actual - _qa_exp_antes == 300
        from pathlib import Path
        Path(config.basedir, "qa-wren-gorrak.txt").write_text("OK: menús reales de Wren [INT 6] y Theron [INT 6]/[INT 7], selección y diálogos antes/después de reclutar; nueva charla cotidiana de Thrain sin opción Extenia; compra de tres pociones con retorno al menú de Nessa, cancelación sin cobrar, límite diez y monedas insuficientes; victoria de Gorrak con +100 monedas y +300 EXP. Batalla abreviada para comprobar entrega de premio, sin evaluar balance.\n")
    hide screen qa_wren_gorrak_auto
    $ renpy.quit()
