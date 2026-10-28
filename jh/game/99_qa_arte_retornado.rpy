# Verificación nativa de los PNG y del selector de poses.
screen qa_arte_retornado(poses, fondo="bg_combate_bosque"):
    add fondo xysize (1280,720)
    for i, nombre in enumerate(poses):
        add imagen_combate(nombre, min(300, 1000 // len(poses)), 520) xpos (1280 * (i+1) // (len(poses)+1)) ypos 620 xanchor .5 yanchor 1.
        text nombre xpos (1280 * (i+1) // (len(poses)+1)) ypos 640 xanchor .5 size 16 color "#fff"

label qa_arte_retornado:
    python:
        from pathlib import Path
        _qa_arte_path = Path(config.basedir, "docs/arte/produccion_20261004")
        _qa_arte_msgs = []
        for _pid in ("prota", "mira", "dorian", "sable", "wren", "elyra", "theron"):
            _heroe = Combatiente(_pid,100,10,10,10,10,arma="corte",img="combate_"+_pid,pid=_pid)
            assert sprite_pose_combate(_heroe) == "combate_"+_pid
            for _pose in ("ataque", "defensa", "dano"):
                _nombre = "combate_"+_pid+"_"+_pose
                assert renpy.has_image(_nombre), _nombre
                renpy.load_surface(renpy.get_registered_image(_nombre))
                _heroe.pose_arte = _pose
                assert sprite_pose_combate(_heroe) == _nombre
            _heroe.pose_arte = None
            _heroe.defendiendo = True
            assert sprite_pose_combate(_heroe) == "combate_"+_pid+"_defensa"
            _heroe.recibir_dano(10)
            assert _heroe.hp == 95 and not _heroe.defendiendo
            assert sprite_pose_combate(_heroe) == "combate_"+_pid+"_dano"
            from types import SimpleNamespace
            limpiar_poses_combate(SimpleNamespace(heroes=[_heroe]))
            assert sprite_pose_combate(_heroe) == "combate_"+_pid
            _qa_arte_msgs.append("PASS: carga, ataque, defensa, daño y limpieza: "+_pid)
        _otro = Combatiente("otro",100,10,10,10,10,img="soldado1",pid="otro")
        _otro.pose_arte = "ataque"
        assert sprite_pose_combate(_otro) == "soldado1"
        _qa_arte_msgs.append("PASS: personaje sin nuevas poses conserva su imagen")
    $ _qa_bloque_anterior = bloque
    $ _qa_tanda_anterior = karmilla_tanda
    $ bloque = "manana"
    $ karmilla_tanda = "manana"
    python:
        _qa_sin_banderas = Path(config.basedir, "docs/arte/produccion_sin_banderas_20261004")
        for _qa_hora in ("manana", "tarde", "noche"):
            bloque = _qa_hora
            for _qa_fondo in ("bg_ciudadela_plaza", "bg_avenida_principal", "bg_botica", "bg_puerta_norte", "bg_muralla_ciudadela", "bg_barrio_refugiados", "bg_taberna", "bg_herreria_thrain", "bg_templo_refugio", "bg_biblioteca", "bg_monasterio", "bg_coliseo", "bg_gremio_aventureros", "bg_camino_ciudadela", "bg_muelle_ballenar"):
                renpy.show_screen("qa_arte_retornado", [], _qa_fondo)
                renpy.pause(.2, hard=True)
                renpy.screenshot(str(_qa_sin_banderas/(_qa_fondo+"-"+_qa_hora+".png")))
        bloque = "manana"
    show screen qa_arte_retornado(["combate_prota_ataque","combate_mira_ataque","combate_dorian_ataque"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-ataque.png"))
    show screen qa_arte_retornado(["combate_prota_defensa","combate_mira_defensa","combate_dorian_defensa"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-defensa.png"))
    show screen qa_arte_retornado(["combate_prota_dano","combate_mira_dano","combate_dorian_dano"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-dano.png"))
    show screen qa_arte_retornado(["combate_sable","combate_wren","combate_elyra","combate_theron"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-companeros-base.png"))
    show screen qa_arte_retornado(["combate_sable_ataque","combate_wren_ataque","combate_elyra_ataque","combate_theron_ataque"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-companeros-ataque.png"))
    show screen qa_arte_retornado(["combate_sable_defensa","combate_wren_defensa","combate_elyra_defensa","combate_theron_defensa"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-companeros-defensa.png"))
    show screen qa_arte_retornado(["combate_sable_dano","combate_wren_dano","combate_elyra_dano","combate_theron_dano"])
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-companeros-dano.png"))
    show screen qa_arte_retornado(["combate_prota","combate_mira","combate_dorian"], "bg_casa_karmilla_exterior")
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-karmilla-exterior-dia.png"))
    $ bloque = "noche"
    show screen qa_arte_retornado([], "bg_casa_karmilla_exterior")
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-karmilla-exterior-noche.png"))
    $ karmilla_tanda = "cena"
    show screen qa_arte_retornado([], "bg_casa_karmilla_interior")
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-karmilla-interior-noche.png"))
    $ bloque = "manana"
    $ karmilla_tanda = "manana"
    show screen qa_arte_retornado([], "bg_casa_karmilla_interior")
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(_qa_arte_path/"qa-karmilla-interior-dia.png"))
    hide screen qa_arte_retornado
    $ bloque = _qa_bloque_anterior
    $ karmilla_tanda = _qa_tanda_anterior
    $ _qa_arte_path.joinpath("QA_RENPY.txt").write_text("\n".join(_qa_arte_msgs)+"\nPASS: once capturas nativas guardadas.\n")
    return
