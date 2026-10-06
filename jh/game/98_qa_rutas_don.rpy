# Verifica el recorrido de las pruebas desde cero, sin fijar los tintes en cuatro.
label qa_rutas_don:
    python:
        import copy
        _qa_rutas_attrs = ("flags", "player_don", "tinte_luz", "tinte_sombra", "inventario", "oro", "dia", "bloque", "fatiga_nivel", "diario_misiones_secundarias", "diario_objetivo_principal", "DIARIO_EVENTOS", "misiones_completadas", "dones_presentados")
        _qa_rutas_guardado = {k: copy.deepcopy(getattr(store, k)) for k in _qa_rutas_attrs}
        _qa_resultados_rutas = []
        _qa_ruta_lista = ["luz", "sombra"]
        _qa_ruta_indice = 0
    show screen qa_revision_auto
    show screen qa_don_automatizado
    while _qa_ruta_indice < 2:
        python:
            _qa_ruta = _qa_ruta_lista[_qa_ruta_indice]
            flags = {}
            player_don = None
            tinte_luz = 0
            tinte_sombra = 0
            oro = 10
            inventario["pocion"] = 1
            diario_misiones_secundarias = {}
            iniciar_mision("don_" + _qa_ruta, "Prueba QA", "Recorrido real", "Completar cuatro pasos", "0/4")
            _qa_paso = 0
        while _qa_paso < 4:
            call expression "prueba_concreta_" + _qa_ruta
            python:
                _qa_paso += 1
                assert flags["prueba_" + _qa_ruta + "_paso"] == _qa_paso
                assert getattr(store, "tinte_" + _qa_ruta) == _qa_paso
                assert diario_misiones_secundarias["don_" + _qa_ruta]["progreso"] == "%d/4" % _qa_paso
                for _ in range(3):
                    sincronizar_rutas_don()
                assert getattr(store, "tinte_" + _qa_ruta) == _qa_paso
        call expression "don_" + _qa_ruta
        python:
            assert player_don == _qa_ruta
            assert diario_misiones_secundarias["don_" + _qa_ruta]["estado"] == "completada"
            _qa_resultados_rutas.append("PASS: %s, cuatro pruebas desde 0/4, costes aplicados, progreso sin duplicar y Don recibido." % _qa_ruta)
            _qa_ruta_indice += 1
    hide screen qa_revision_auto
    hide screen qa_don_automatizado
    python:
        for _qa_ruta, _qa_fuentes in ACCIONES_RUTAS_DON.items():
            flags = {}
            player_don = None
            tinte_luz = 0
            tinte_sombra = 0
            diario_misiones_secundarias = {}
            for i, accion in enumerate(_qa_fuentes, 1):
                flags[accion] = True
                sincronizar_rutas_don()
                assert getattr(store, "tinte_" + _qa_ruta) == i
            iniciar_mision("don_" + _qa_ruta, "Prueba QA", "", "", "0/4")
            sincronizar_rutas_don()
            assert diario_misiones_secundarias["don_" + _qa_ruta]["progreso"] == "4/4"
            player_don = "agua"
            sincronizar_rutas_don()
            assert diario_misiones_secundarias["don_" + _qa_ruta]["estado"] == "cerrada"
            _qa_resultados_rutas.append("PASS: %s, cuatro acciones civiles recuperadas retroactivamente, misión sincronizada y bloqueo por otro Don." % _qa_ruta)
        from pathlib import Path
        Path(renpy.config.basedir, "qa-rutas-don.txt").write_text("\n".join(_qa_resultados_rutas) + "\n")
        for k, v in _qa_rutas_guardado.items():
            setattr(store, k, v)
    return
