init 190 python:
    if renpy.os.environ.get("BTM_QA") == "ren07":
        config.label_overrides["start"] = "qa_ren07"
        config.label_overrides["coliseo_pelea"] = "qa_ren07_cruce"
        config.label_overrides["mision_occam"] = "qa_ren07_cruce"
        config.label_overrides["contratos_wren"] = "qa_ren07_cruce"

label qa_ren07_cruce:
    $ raise AssertionError("El amanecer de Ren inició un arco ajeno")

label qa_ren07:
    show screen qa_revision06_auto
    python:
        from pathlib import Path
        flags["llegada_ciudadela"] = True
        flags["mision_coliseo"] = True
        flags["mision_occam"] = True
        flags["mision_alraune"] = True
        flags["sable_reclutada"] = False
        flags["theron_reclutado"] = False
        flags["wren_reclutada"] = False
        flags["gorrak_victorias"] = 0
        flags["gorrak_derrotado"] = False
        current_node = "taberna_marta"
        dia_ciudadela = 4
        bloque = "noche"
        oro = max(oro, 20)
        _qa_dormir_oro = oro
    call dormir_ciudadela
    python:
        assert dia_ciudadela == 5 and bloque == "mañana"
        assert current_node == "taberna_marta" and oro == _qa_dormir_oro - 10
        assert not flags["sable_reclutada"]
        fugitivo_estado = "en_ruta"
        current_node = "campamento_escolta"
        dia_ciudadela = 7
        bloque = "tarde"
        _qa_ren07_oro = oro
    call campamento_fugitivo
    python:
        assert fugitivo_estado == "acampado"
        assert dia_ciudadela == 8 and bloque == "mañana"
        assert current_node == "campamento_escolta"
        assert not flags["sable_reclutada"]
        assert not flags["theron_reclutado"]
        assert not flags["wren_reclutada"]
        assert oro == _qa_ren07_oro
    call entrega_caravana_fugitivo
    $ assert fugitivo_estado == "rescatado" and oro == _qa_ren07_oro + 50
    $ Path(config.basedir, "qa-ren07.txt").write_text("PASS: dormir en taberna día 4→5 y campamento real de Ren día 7→8 sin llamar Sable/Theron/Wren con sus misiones activas; ubicaciones conservadas; cama cobrada 10; entrega a caravana y recompensa 50.\n")
    $ renpy.quit()
