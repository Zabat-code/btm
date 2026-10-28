screen stats_companero_panel(pid):
    modal True
    zorder 60
    $ _stats = stats_companero(pid)
    $ _nombres = {"fue":"Fuerza", "def":"Defensa", "agi":"Agilidad", "vit":"Vitalidad", "int":"Intelecto", "sab":"Sabiduría", "per":"Percepción", "sue":"Suerte", "car":"Carisma", "vol":"Voluntad"}
    add Solid("#000000b0")
    frame:
        xalign .5 yalign .5 xsize 660
        background marco_combate_don(660, 500) padding (22,18)
        vbox:
            spacing 12
            text (nombre_personaje(pid) + " · Nivel " + str(nivel)) size 24 color "#f2dca9"
            text ARQUETIPOS[pid]["nombre"] size 17 color "#d0c2a3"
            use tarjeta_recursos(pid)
            text "Atributos con los bonos del arma incluida" size 15 color "#aaa28f"
            grid 2 5:
                spacing 12
                for _codigo in _nombres:
                    text (_nombres[_codigo] + ": " + str(_stats[_codigo])) size 18 xsize 280 color "#eee2cc"
            text "Crecimiento automático por clase: HP, PM y atributos en cada nivel." size 14 color "#c6b596" xmaximum 610
            textbutton "Continuar" action Return()
    key "game_menu" action Return()
