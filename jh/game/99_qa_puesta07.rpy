init 280 python:
    if renpy.os.environ.get("BTM_QA") == "puesta07":
        config.label_overrides["start"] = "qa_puesta07"

    def qa_puesta07_tick():
        if renpy.get_screen("say"):
            if store.flags.get("qa_foto_puesta"):
                renpy.screenshot(config.basedir + "/qa-puesta-" + store.flags.pop("qa_foto_puesta") + ".png")
            if store.flags.get("qa_ysolda_puesta"):
                assert posiciones_conversacion["ysolda"] == 640
                assert posiciones_conversacion["p"] == 1090
                assert posiciones_conversacion["sacerdote_ciudadela"] == 230
            return renpy.end_interaction(True)
        if renpy.get_screen("battle_menu"):
            assert not reparto_conversacion
            assert not renpy.showing("mira") and not renpy.showing("prota")
            return renpy.end_interaction("atacar")

screen qa_puesta07_auto():
    timer .03 repeat True action Function(qa_puesta07_tick)

label qa_puesta07:
    show screen qa_puesta07_auto
    scene bg_combate_cueva
    show karmilla_alterada at sprite_dialogo
    show mira triste at sprite_nodo(850)
    $ flags["qa_foto_puesta"] = "karmilla"
    karmilla "No os acerquéis."
    $ assert posiciones_conversacion["mira"] > 550 and posiciones_conversacion["p"] > posiciones_conversacion["mira"]
    mira "Nos quedaremos aquí. Déjanos salir."
    $ assert posiciones_conversacion["karmilla"] < 550 and posiciones_conversacion["mira"] > 550
    $ flags["qa_foto_puesta"] = "kael-sorprendido"
    p sorprendido "¿Lo sabías antes de traernos?"
    $ assert imagen_interlocutor("p") == "prota sorprendido"
    $ flags["qa_foto_puesta"] = "kael-enojado"
    p enojado "No estoy de acuerdo con este negocio."
    $ assert imagen_interlocutor("p") == "prota enojado"
    $ flags["qa_foto_puesta"] = "kael-triste"
    p triste "Nosotros pensamos lo mismo de vos."
    $ assert imagen_interlocutor("p") == "prota triste"
    $ flags["qa_foto_puesta"] = "kael-feliz"
    p feliz "Vamos. Esta vez volvemos juntos."
    $ assert imagen_interlocutor("p") == "prota feliz"
    scene bg_templo_refugio
    $ flags["qa_ysolda_puesta"] = True
    $ flags["qa_foto_puesta"] = "ysolda"
    call evento_sacerdote_clasista
    $ flags["qa_ysolda_puesta"] = False
    $ assert not puesta_dialogo
    scene bg_puente_troll
    $ puesta_dialogo = {"mira": 850, "dorian": 650, "p": 1060}
    $ flags["qa_foto_puesta"] = "puente"
    mira sorprendida "Creo que nos detectó. Viene hacia acá. ¡Preparaos!"
    $ assert posiciones_conversacion["mira"] == 850 and posiciones_conversacion["p"] == 1060
    python:
        from pathlib import Path
        gameshark_god_mode = True
        gameshark_one_hit = True
        party_activa[:] = ["mira", "dorian"]
        restaurar_grupo()
    call iniciar_batalla([crear_troll_puente()], "bg_puente_troll")
    $ assert _return
    scene bg_taberna
    mira feliz "Podemos descansar."
    $ assert posiciones_conversacion["mira"] == 280 and posiciones_conversacion["p"] == 1060
    python:
        import re
        revisados = []
        for archivo in Path(config.gamedir).glob("*.rpy"):
            if "qa" in archivo.name or archivo.name.startswith(("96", "97", "98", "99", "screens", "gui")):
                continue
            etiqueta = "inicio"
            for num, linea in enumerate(archivo.read_text().splitlines(), 1):
                m = re.match(r"label ([\w]+)", linea)
                if m: etiqueta = m.group(1)
                m = re.match(r'\s+([a-z_][\w]*)(?: [a-z_][\w]*)? "', linea)
                if m and isinstance(getattr(store,m.group(1),None), renpy.character.ADVCharacter):
                    pid = m.group(1)
                    if imagen_interlocutor(pid):
                        posiciones = posiciones_reparto_dialogo(["p", pid])
                        assert pid in posiciones and "p" in posiciones
                    revisados.append("%s:%s | %s | %s" % (archivo.name,num,etiqueta,pid))
        Path(config.basedir,"qa-puesta-inventario.txt").write_text("\n".join(revisados))
        Path(config.basedir,"qa-puesta07.txt").write_text("PASS: cuatro atributos de Kael en diálogo real; Kael oyente; Mira con Kael frente a Karmilla; sacerdote230/Ysolda640/Kael1090; puente Mira850/Kael1060; batalla limpia reparto; charla personal frente a frente; inventario de %d líneas de personaje en scripts narrativos, sin recorrer todas las ramas jugando.\n" % len(revisados))
        renpy.quit()
