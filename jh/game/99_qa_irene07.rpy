init 270 python:
    if renpy.os.environ.get("BTM_QA") == "irene07":
        config.label_overrides["start"] = "qa_irene07"

    def qa_irene07_tick():
        if renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope["items"]
            modo = store.flags.get("qa_irene_modo")
            prioridades = {
                "wren": ["¿Quién es Wren?", "Nos vemos"],
                "aceptar": ["Encargo disponible: Limpiar el sendero de goblins", "Aceptar el encargo", "Nos vemos"],
                "cobrar": ["Cobrar: Limpiar el sendero de goblins", "Nos vemos"],
            }.get(modo, ["Nos vemos"])
            for texto in prioridades:
                elegido = next((i for i in items if i.caption == texto), None)
                if elegido:
                    return renpy.run(elegido.action)
            raise AssertionError("Menú inesperado en prueba de Irene")
        if renpy.get_screen("say"):
            return renpy.end_interaction(True)

screen qa_irene07_auto():
    timer .03 repeat True action Function(qa_irene07_tick)

label qa_irene07:
    show screen qa_irene07_auto
    scene bg_gremio_aventureros
    python:
        from pathlib import Path
        flags["irene_wren_explicada"] = False
        flags["wren_reclutada"] = False
        flags["wren_combates_restantes"] = 0
        flags["wren_contrataciones"] = 0
        flags["qa_irene_modo"] = "wren"
        assert any(accion == ("wren",None) for txt, accion in opciones_irene())
    call irene_tablon
    $ assert flags["irene_wren_explicada"]
    $ assert not any(accion == ("wren",None) for txt, accion in opciones_irene())
    python:
        flags["irene_wren_explicada"] = False
        flags["wren_combates_restantes"] = 3
        assert not any(accion == ("wren",None) for txt, accion in opciones_irene())
        flags["wren_combates_restantes"] = 0
        flags["irene_wren_explicada"] = True
        flags["qa_irene_modo"] = "aceptar"
        gremio_encargos.clear()
    call irene_tablon
    $ assert estado_encargo_gremio("goblins") == "aceptado"
    $ assert diario_misiones_secundarias["gremio_goblins"]["prosa"] == ENCARGOS_GREMIO["goblins"]["descripcion"] + " " + ENCARGOS_GREMIO["goblins"]["contexto"]
    $ resolver_encargo_gremio("goblins")
    $ _qa_irene_oro = oro
    $ flags["qa_irene_modo"] = "cobrar"
    call irene_tablon
    $ assert estado_encargo_gremio("goblins") == "cobrado" and oro == _qa_irene_oro + 20
    $ assert not cobrar_encargo_gremio("goblins")
    $ assert encargo_gremio_disponible("escolta")
    $ Path(config.basedir,"qa-irene07.txt").write_text("PASS: tablón real explica Wren una vez y retira opción; guardados con contrato activo no ofrecen presentación redundante; lectura/aceptación real con motivo y objetivo en diario; cobro real con cierre específico, pago único20 y escolta desbloqueada.\n")
    $ renpy.quit()
