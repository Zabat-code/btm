# renpy
# BRAVIESTALE — Battle Lab · playtest aislado

label battle_lab_start:
    if not config.developer:
        return
    $ player_name = player_name or "Kael"
    $ oro = max(oro, 999)
    $ flags["arma_inicial"] = True
    $ arma_elegida = arma_elegida or "corte"
    $ party_activa[:] = ["mira", "dorian"]
    $ restaurar_grupo()
    scene bg_combate_bosque
    menu:
        "BATTLE LAB · F10 sigue disponible durante las pruebas."
        "Goblin Ratero":
            $ _e = crear_enemigo_db("goblin_ratero")
            call iniciar_batalla([_e], "bg_combate_bosque")
            jump battle_lab_start
        "Goblin Merodeador":
            $ _e = crear_enemigo_db("goblin_merodeador")
            call iniciar_batalla([_e], "bg_combate_bosque")
            jump battle_lab_start
        "Lobo de Ceniza":
            $ _e = crear_enemigo_db("lobo_ceniza")
            call iniciar_batalla([_e], "bg_combate_bosque")
            jump battle_lab_start
        "Troll de prueba":
            $ _e = crear_enemigo("Troll del Bosque", 520, 0, 26, 18, 12, "tierra", "impacto", True, "troll1")
            $ _e.ai_profile = "troll"
            call iniciar_batalla([_e], "bg_combate_bosque")
            jump battle_lab_start
        "Destigio de prueba":
            $ _e = crear_enemigo("Destigio", 760, 90, 20, 14, 24, "sombra", "impacto", True, "destigio1")
            $ _e.ai_profile = "destigio_ciudadela"
            $ _e.mag = 24
            call iniciar_batalla([_e], "bg_combate_ciudadela")
            jump battle_lab_start
        "Animaciones de personajes e invocaciones":
            call ritual_lab_animaciones
            jump battle_lab_start
        "Espíritus y mundos elementales":
            call ritual_lab_espiritus
            jump battle_lab_start
        "Cambiar Don":
            menu:
                "Fuego":
                    $ player_don = "fuego"
                "Agua":
                    $ player_don = "agua"
                "Tierra":
                    $ player_don = "tierra"
                "Aire":
                    $ player_don = "aire"
                "Luz":
                    $ player_don = "luz"
                "Sombra":
                    $ player_don = "sombra"
                "Sin Don":
                    $ player_don = None
            jump battle_lab_start
        "Gorrak V1, Gorrak V2 y Sable":
            call pruebas_duelos_coliseo
            jump battle_lab_start
        "Volver a Herramientas":
            return
