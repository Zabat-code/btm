init 260 python:
    if renpy.os.environ.get("BTM_QA") == "tonicos07":
        config.label_overrides["start"] = "qa_tonicos07"

    def qa_tonicos07_tick():
        if renpy.get_screen("compra_cantidad"):
            return renpy.end_interaction(2)
        return qa_silvan07_tick()

screen qa_tonicos07_auto():
    timer .03 repeat True action Function(qa_tonicos07_tick)

label qa_tonicos07:
    show screen qa_tonicos07_auto
    python:
        from pathlib import Path
        from types import SimpleNamespace
        nivel = 8
        flags["llegada_ciudadela"] = True
        party_activa[:] = ["mira", "dorian"]
        tonico_nessa_estado = "sin_aceptar"
        tonico_nessa_ents = 0
        assert nombre_item_visible("eter") == "Tónico"
        _ent_previo = crear_enemigo_db("ent_joven")
        _ent_previo.vivo = False
        _b_previo = SimpleNamespace(ganada=True, nonlethal=False, enemies=[_ent_previo])
        assert registrar_ents_tonico_nessa(_b_previo) == 0
        assert not completar_tonicos_nessa()
    call encargo_tonicos_nessa
    python:
        assert tonico_nessa_estado == "en_curso" and tonico_nessa_ents == 0
        assert not aceptar_tonicos_nessa()
        assert not any(etiqueta == "buscar_ent_tonicos" for texto, etiqueta in acciones_arcos_nodo("sendero_karmilla"))
        _ent_fallido = crear_enemigo_db("ent_joven")
        _ent_fallido.vivo = False
        assert registrar_ents_tonico_nessa(SimpleNamespace(ganada=False, nonlethal=False, enemies=[_ent_fallido])) == 0
        assert registrar_ents_tonico_nessa(SimpleNamespace(ganada=True, nonlethal=True, enemies=[_ent_fallido])) == 0
        _ent_fallido.sin_recompensa = True
        assert registrar_ents_tonico_nessa(SimpleNamespace(ganada=True, nonlethal=False, enemies=[_ent_fallido])) == 0
        _goblin = crear_enemigo_db("goblin_ratero")
        _goblin.vivo = False
        assert registrar_ents_tonico_nessa(SimpleNamespace(ganada=True, nonlethal=False, enemies=[_goblin])) == 0
        _muestras = [crear_enemigo_db("ent_joven") for _ in range(19)]
        for e in _muestras:
            e.vivo = False
        _b_muestras = SimpleNamespace(ganada=True, nonlethal=False, enemies=_muestras)
        assert registrar_ents_tonico_nessa(_b_muestras) == 19
        assert registrar_ents_tonico_nessa(_b_muestras) == 0
        assert tonico_nessa_estado == "en_curso" and tonico_nessa_ents == 19
        gameshark_one_hit = True
        gameshark_god_mode = True
        caidos.clear()
        restaurar_grupo()
        current_node = "sendero_karmilla"
    $ _qa_ent_aleatorio = []
    while not _qa_ent_aleatorio or len(_qa_ent_aleatorio) != 3 or not all(getattr(e,"db_id","") == "ent_joven" for e in _qa_ent_aleatorio):
        $ _qa_ent_aleatorio = generar_encuentro_zona("ciudadela")
    call iniciar_batalla(_qa_ent_aleatorio, "bg_bosque_gris")
    $ assert tonico_nessa_ents == 20 and tonico_nessa_estado == "listas"
    $ assert not any(etiqueta == "buscar_ent_tonicos" for texto, etiqueta in acciones_arcos_nodo(current_node))
    $ current_node = "botica_old_nessa"
    call encargo_tonicos_nessa
    $ assert tonico_nessa_estado == "completada" and not completar_tonicos_nessa()
    $ assert diario_misiones_secundarias["tonicos_nessa"]["estado"] == "completada"
    $ inventario["eter"] = 0
    $ oro = 200
    call compra_old_nessa("eter", 45)
    $ assert inventario["eter"] == 2 and oro == 110
    $ inventario["eter"] = 10
    $ assert limite_compra("eter",45) == 0
    $ inventario["eter"] = 1
    $ asegurar_recursos("prota")[0]["mp"] = 0
    $ usar_item_fuera("eter", "prota")
    $ assert inventario["eter"] == 0 and asegurar_recursos("prota")[0]["mp"] >= 20
    $ Path(config.basedir, "qa-tonicos07.txt").write_text("PASS: nombre Tónico, encargo aceptado una vez, sin crédito anterior/huida/exhibición/sin recompensa/goblin; sin botón de cacería; 19 ents únicos y sin doble conteo; último encuentro aleatorio real de tres ents llega a20 sin desbloqueo prematuro; entrega/refinado único y diario completado; compra real 2x45, límite10 y recuperación PM preservada. Combate abreviado con GameShark.\n")
    $ renpy.quit()
