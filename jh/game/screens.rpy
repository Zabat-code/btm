init python:
    # Fondos visibles en Opciones según el progreso real del mapa.
    FONDOS_GALERIA = [
        ("habitacion_kael", "Tu habitación", "images/bg/bg_habitacion_kael.png"),
        ("forja", "Forja de Bram", "images/bg/bg_forja_interior.png"),
        ("plaza", "Plaza de Aldenbrock", "images/bg/bg_plaza_aldenbrock.png"),
        ("casa_mira", "Casa de Mira", "images/bg/bg_casa_mira.png"),
        ("casa_dorian", "Casa de Dorian", "images/bg/bg_casa_dorian.png"),
        ("boticaria", "Boticaria", "images/bg/bg_boticaria_revision.png"),
        ("templo", "Templo", "images/bg/bg_templo.png"),
        ("bosque_gris", "Bosque Gris", "images/bg/bg_bosque_gris.png"),
        ("puente_troll", "Puente del Troll", "images/bg/bg_puente_troll.png"),
        ("ciudadela", "Plaza de la Ciudadela", "images/bg/bg_ciudadela_plaza-sin-banderas-dia-v1.png"),
        ("puerto_ballenar", "Puerto Ballenar", "images/bg/bg_puerto_ballenar.png"),
        ("quazelia", "Quazelia", "images/bg/bg_quazelia.png"),
        ("continente_olvidado", "Continente Olvidado", "images/bg/bg_continente_olvidado.png"),
    ]

    def fondo_galeria_desbloqueado(nodo_id):
        return nodo_id in getattr(store, "nodos_visitados", [])

screen say(who, what, dialogue_color="#9da7b5"):
    $ _dialogo_alto = alto_caja_dialogo(what)
    style_prefix "say"
    window:
        id "window"
        ysize _dialogo_alto
        background marco_combate_don(1280, _dialogo_alto)
        if who is not None:
            window:
                style "namebox"
                text who id "who" style "say_label" color dialogue_color
        text what id "what" style "say_dialogue"

style window xalign 0.5 xfill True yalign 1.0 ysize 140 background marco_interfaz_don() padding (34, 12)
style say_label font "gui/battle_serif.ttf" xalign 0.0 size 20 color "#f4dfad" outlines [(1, "#171923", 0, 0)]
style namebox xpos 0 xanchor 0.0 ypos 0 xmaximum 450 ysize 26 background None padding (0, 0)
style say_dialogue font "gui/battle_serif.ttf" xpos 0 ypos 28 xmaximum 1212 size 20 line_spacing 3
style namebox_window background None

style default:
    font "gui/battle_serif.ttf"
    size 22
    color "#eeeeee"
style frame:
    background marco_interfaz_don()
style button:
    padding (12, 8)
    background marco_interfaz_don("boton")
    hover_background marco_interfaz_don("activo")
    selected_background marco_interfaz_don("activo")
    insensitive_background marco_interfaz_don("inactivo")
style button_text:
    color "#eeeeee"
    hover_color "#ffffff"
    insensitive_color "#777777"
style main_menu_title is text:
    size 52
style navigation_button is button:
    ysize 46
style navigation_button_text is button_text:
    size 20
style main_menu_version is text
style page_label is button
style page_label_text is button_text
style confirm_prompt is label
style confirm_prompt_text is text
style skip is text
style bar:
    xmaximum 600
    ysize 24
    left_bar Solid("#bc9a60")
    right_bar Solid("#394350")
    thumb Solid("#ffffff")
    thumb_offset 0

screen choice(items):
    style_prefix "choice"
    viewport:
        xalign .5 yalign .5 xsize 1120 ysize min(550, sum(alto_opcion_dialogo(i.caption) + 10 for i in items))
        mousewheel True scrollbars "vertical"
        vbox:
            xfill True spacing 10
            for i in items:
                $ _alto_opcion=alto_opcion_dialogo(i.caption)
                $ _ancho_opcion=ancho_opcion_dialogo(i.caption)
                textbutton i.caption:
                    xalign .5 xsize _ancho_opcion ysize _alto_opcion padding (34,12)
                    background marco_combate_don(_ancho_opcion,_alto_opcion,"boton")
                    hover_background marco_combate_don(_ancho_opcion,_alto_opcion,"activo")
                    text_xalign .5 text_font "gui/battle_serif.ttf" text_size 20 text_color "#f3f0e8"
                    action i.action

init python:
    config.overlay_screens.append("quick_menu")

    def detener_salto():
        config.skipping = None
        renpy.restart_interaction()

screen quick_menu():
    zorder 200
    if not main_menu and not renpy.get_screen("elegir_nombre"):
        if combate_actual is not None and renpy.get_screen("battle_hud"):
            use controles_rapidos_combate_don
        else:
            use controles_rapidos_dialogo_don

screen controles_rapidos():
    hbox:
        xalign 0.5
        yalign 1.0
        spacing 4
        textbutton "Atrás" text_size 14 action Rollback()
        textbutton "Historial" text_size 14 action ShowMenu("history")
        textbutton ("Detener salto" if renpy.is_skipping() else "Saltar") text_size 14 action (Function(detener_salto) if renpy.is_skipping() else Skip())
        if combate_actual is not None:
            textbutton ("Combate auto: sí" if getattr(combate_actual, "auto", False) else "Combate auto: no") text_size 14 action Function(alternar_auto_combate)
        else:
            textbutton ("Diálogo auto: sí" if preferences.afm_enable else "Diálogo auto: no") text_size 14 action Preference("auto-forward", "toggle")
        textbutton "Guardar" text_size 14 action ShowMenu("save") sensitive (combate_actual is None)
        textbutton "Cargar" text_size 14 action ShowMenu("load")
        textbutton "Opciones" text_size 14 action ShowMenu("preferences")

# Presentación de fondos existentes para la portada. Cada imagen permanece 7 s.
image bta_main_menu_slideshow = DynamicDisplayable(lambda st,at: (fondo_menu_contextual(),1.0))

screen navigation():
    vbox:
        style_prefix "navigation"
        xfill True
        spacing 10
        if main_menu:
            textbutton _("Nueva partida") action Start() xfill True
        else:
            textbutton _("Guardar") action ShowMenu("save") sensitive (combate_actual is None) xfill True
        textbutton _("Cargar") action ShowMenu("load") xfill True
        textbutton _("Opciones") action ShowMenu("preferences") xfill True
        textbutton _("Historial") action ShowMenu("history") xfill True
        textbutton _("Ayuda") action ShowMenu("help") xfill True
        textbutton "Manual del jugador" action ShowMenu("manual_jugador") xfill True
        textbutton _("Salir") action Quit(confirm=True) xfill True

screen main_menu():
    tag menu
    if config.developer and renpy.has_screen("dev_herramientas"):
        key "K_F10" action Show("dev_herramientas")
        textbutton "Pruebas · F10":
            xpos 1000 ypos 650
            action Show("dev_herramientas")
    if renpy.os.environ.get("BTM_QA") in ("1", "revision", "wren_gorrak", "pendientes", "asalto", "revision06", "silvan07", "ren07", "duelos07", "troll07", "bosque07", "tonicos07", "irene07", "puesta07", "ajustes08", "orfanato08"):
        timer .2 action Start()
    on "show" action Function(audio_main_menu)
    add "bta_main_menu_slideshow" xysize (1280, 720)
    add Solid("#07101966")
    frame:
        xalign 0.095
        yalign 0.56
        xsize 320
        ysize 440
        padding (22, 24)
        background marco_interfaz_don(neutro=True)
        use navigation
    if gui.show_name:
        vbox:
            xalign 0.72
            yalign 0.20
            text "[config.name!t]":
                style "main_menu_title"
                xalign 0.5
                outlines [(2, "#000000aa", 0, 2)]
            text "[config.version]":
                style "main_menu_version"
                xalign 0.5
                outlines [(1, "#000000aa", 0, 1)]

screen game_menu(title, scroll=None, yinitial=0.0):
    # Menús ilustrados: conservar contexto visual y usar un panel compacto translúcido.
    add "images/bg/bg_plaza_aldenbrock.png" xysize (1280, 720)
    add Solid("#07101999")
    frame:
        xalign 0.5
        yalign 0.50
        xsize 1030
        ysize 520
        padding (28, 24)
        background marco_interfaz_don()
        viewport:
            xsize 974
            ysize 472
            yinitial yinitial
            scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True
            xfill True
            yfill True
            vbox:
                spacing 14
                transclude
    label title:
        xalign 0.5
        ypos 28
    textbutton _("Volver"):
        action Return()
        xalign 0.5
        ypos 628
        text_size 18

screen about():
    tag menu
    use game_menu(_("Acerca del juego"), scroll="viewport"):
        vbox:
            label "[config.name!t]"
            text _("Versión [config.version!t]\n")

screen save():
    tag menu
    use file_slots(_("Guardar"), saving=True)

screen load():
    tag menu
    use file_slots(_("Cargar"))

screen file_slots(title, saving=False):
    default page_name_value = FilePageNameInputValue(pattern=_("Página {}"), auto=_("Guardados automáticos"), quick=_("Guardados rápidos"))
    use game_menu(title):
        vbox:
            spacing 12
            hbox:
                spacing 18
                text "Elige una ranura. La fecha indica el último guardado." size 18 color "#d8c39a" xsize 730
                textbutton btm_ui("Progreso JSON","JSON progress") id "btm-json-abrir" text_size 18 xsize 208 action ShowMenu("btm_progreso_json")
            button:
                style "page_label"
                key_events True
                action page_name_value.Toggle()
                input:
                    style "page_label_text"
                    value page_name_value
            grid 3 2:
                spacing 12
                for i in range(1, 7):
                    button:
                        id ("partida-ranura-" + str(i))
                        xsize 310
                        ysize 130
                        background marco_guardada(i,"boton")
                        hover_background marco_guardada(i,"activo")
                        action (FileSave(i, action=Notify(_("Partida guardada correctamente en la ranura %d.") % i)) if saving else FileLoad(i))
                        sensitive (not saving or combate_actual is None)
                        vbox:
                            spacing 8
                            text (("Slot %d · %s" if _preferences.language == "english" else "Ranura %d · %s") % (i,nombre_don_guardada(i))) size 18 color color_guardada(i)
                            hbox:
                                spacing 10
                                if FileLoadable(i):
                                    add FileScreenshot(i) xysize (96, 54)
                                vbox:
                                    xsize 176
                                    spacing 5
                                    text FileTime(i, empty=_("Vacía"), format="%d/%m/%Y · %H:%M") size 16 color "#eeeeee"
                                    if FileLoadable(i):
                                        text ("Último guardado" if FileNewest(i) else "Partida disponible") size 14 color "#b9c7d8"
            hbox:
                spacing 6
                textbutton "Anterior" text_size 16 action FilePagePrevious()
                for i in range(1, 7):
                    textbutton "[i]" text_size 16 action FilePage(i)
                textbutton "Siguiente" text_size 16 action FilePageNext()
                if config.has_autosave:
                    textbutton "Automáticos" text_size 16 action FilePage("auto")
                if config.has_quicksave:
                    textbutton "Rápidos" text_size 16 action FilePage("quick")

screen preferences():
    tag menu
    use game_menu("OPCIONES"):
        hbox:
            spacing 44
            vbox:
                xsize 435
                spacing 14
                text "PANTALLA Y DIÁLOGO" size 23 color "#d8c39a"
                hbox:
                    spacing 10
                    textbutton "Ventana" text_size 17 action Preference("display", "window")
                    textbutton "Pantalla completa" text_size 17 action Preference("display", "fullscreen")
                text "Velocidad del texto" size 18 color "#eeeeee"
                bar style "bar" value Preference("text speed") xsize 420 ysize 22
                textbutton ("Diálogo automático: ACTIVADO" if preferences.afm_enable else "Diálogo automático: DESACTIVADO") text_size 18 action Preference("auto-forward", "toggle")
                text "Tiempo de avance automático" size 18 color "#eeeeee"
                bar style "bar" value Preference("auto-forward time") xsize 420 ysize 22
                text "Auto avanza las frases. Las decisiones esperan tu elección." size 15 color "#b9b3a8" xsize 420
                text "IDIOMA" size 21 color "#d8c39a"
                hbox:
                    spacing 12
                    textbutton "Español" text_size 17 action Language("spanish")
                    textbutton "English" text_size 17 action Language("english")
                textbutton "Manual del jugador" text_size 17 action ShowMenu("manual_jugador")
                textbutton "Fondos descubiertos" text_size 17 action ShowMenu("fondos_galeria")
                if not main_menu:
                    textbutton "Ir a la pantalla de inicio" text_size 17 action MainMenu(confirm=True)
            vbox:
                xsize 435
                spacing 10
                text "SONIDO" size 23 color "#d8c39a"
                text "Volumen general" size 18 color "#eeeeee"
                bar style "bar" value Preference("main volume") xsize 420 ysize 22
                textbutton "Silenciar todo" text_size 16 action Preference("all mute", "toggle")
                text "Música" size 18 color "#eeeeee"
                bar style "bar" value Preference("music volume") xsize 420 ysize 22
                textbutton "Silenciar música" text_size 16 action Preference("music mute", "toggle")
                text "Efectos y ambiente" size 18 color "#eeeeee"
                bar style "bar" value Preference("sound volume") xsize 420 ysize 22
                textbutton "Silenciar efectos" text_size 16 action Preference("sound mute", "toggle")

screen fondos_galeria():
    tag menu
    use game_menu("Fondos descubiertos", scroll="viewport"):
        vbox:
            spacing 12
            text "Los escenarios aparecen al visitar su ubicación." size 18 color "#b9c7d8"
            for _nodo, _nombre, _ruta in FONDOS_GALERIA:
                if fondo_galeria_desbloqueado(_nodo) and renpy.loadable(_ruta):
                    frame:
                        xfill True
                        background marco_interfaz_don()
                        padding (10, 8)
                        hbox:
                            spacing 14
                            add _ruta xysize (180, 100)
                            text _nombre size 20 color "#d8c39a" yalign 0.5
                else:
                    frame:
                        xfill True
                        background marco_interfaz_don()
                        padding (10, 18)
                        text "Escenario no descubierto" size 18 color "#666677"

screen history():
    tag menu
    use game_menu(_("Historial"), scroll="viewport"):
        for h in _history_list:
            if h.who:
                text h.who substitute False
            text h.what substitute False

screen manual_jugador():
    tag menu
    use game_menu("Manual del jugador", scroll="viewport"):
        vbox:
            spacing 18
            text "Primeros pasos y reglas de la demo. Desplázate para ver todas las entradas." size 18
            for _titulo, _texto in MANUAL_SECCIONES:
                vbox:
                    spacing 5
                    text _titulo size 22 color "#d8c39a"
                    text _texto size 18

screen help():
    tag menu
    use game_menu(_("Ayuda"), scroll="viewport"):
        vbox:
            spacing 16
            text "CÓMO JUGAR" color "#d8c39a"
            text "Escribe tu nombre y pulsa Continuar. Si lo dejas vacío, se usará Kael." size 19
            text "Haz clic en el diálogo, o pulsa Espacio o Enter, para avanzar. En las decisiones, pulsa la opción que quieras." size 19
            text "Usa los botones del mapa para viajar y hablar con los personajes. Revisa la mochila, el grupo y el diario para preparar tus aventuras." size 19
            text "En combate, elige una acción y su objetivo. Revisa la salud y los puntos de magia de tu grupo." size 19
            text "CONTROLES" color "#d8c39a"
            text "Esc o clic derecho: abrir el menú. F11: pantalla completa. H: ocultar o mostrar el diálogo." size 19
            text "Atrás o RePág: volver a un diálogo anterior. Historial: consultar lo que se ha dicho." size 19
            text "Diálogo auto: sí/no permite activar o detener el avance automático. Saltar: pasar texto ya leído; pulsa Detener salto para parar." size 19
            text "Guarda desde el menú o la barra inferior. Durante los combates no se puede guardar. Cargar permite retomar una partida." size 19

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"
    add Solid("#000000bb")
    frame:
        xalign 0.5 yalign 0.5
        xsize 840
        padding (34, 30)
        background marco_interfaz_don()
        vbox:
            xalign .5 yalign .5
            spacing 30
            label _(message):
                style "confirm_prompt"
                xalign 0.5
                text_xmaximum 772
                text_text_align .5
            hbox:
                xalign 0.5
                spacing 100
                textbutton _("Sí") id "confirm-yes" action yes_action
                textbutton _("No") id "confirm-no" action no_action

screen elegir_dificultad():
    modal True
    add "images/bg/bg_habitacion_kael.png" xysize (1280, 720)
    add Solid("#07101999")
    frame:
        xalign 0.5 yalign 0.5
        xsize 620 ysize 560
        background marco_interfaz_don()
        padding (40, 30)
        vbox:
            spacing 20
            xalign 0.5
            text "ELIGE LA DIFICULTAD" size 36 color "#f1e5c8" xalign 0.5
            text "Elige cómo quieres jugar." size 18 color "#c9b582" xalign 0.5
            vbox:
                spacing 12
                textbutton "FÁCIL" text_size 24 action [SetVariable("dificultad", "facil"), SetVariable("exp_multiplicador", 2.0), SetVariable("oro_multiplicador", 2.0), Return()] xsize 220 ysize 60
                textbutton "NORMAL" text_size 24 action [SetVariable("dificultad", "normal"), SetVariable("exp_multiplicador", 1.5), SetVariable("oro_multiplicador", 1.5), Return()] xsize 220 ysize 60
                textbutton "DIFÍCIL" text_size 24 action [SetVariable("dificultad", "dificil"), SetVariable("exp_multiplicador", 1.0), SetVariable("oro_multiplicador", 1.0), Return()] xsize 220 ysize 60

screen elegir_idioma():
    modal True
    add "images/bg/bg_habitacion_kael.png" xysize (1280, 720)
    add Solid("#07101999")
    frame:
        xalign 0.5 yalign 0.5
        xsize 620 ysize 380
        background marco_interfaz_don(neutro=True)
        padding (40, 30)
        vbox:
            spacing 20
            xalign 0.5
            text "IDIOMA / LANGUAGE" size 36 color "#f1e5c8" xalign 0.5
            text "Elige el idioma del juego. / Choose the game language." size 18 color "#c9b582" xalign 0.5
            hbox:
                spacing 20
                xalign 0.5
                vbox:
                    spacing 8
                    textbutton "ESPAÑOL" text_size 24 action [Language("spanish"), Return()] xsize 220 ysize 80
                    text "Juego completo en español." size 14 color "#c9b582" xalign 0.5
                vbox:
                    spacing 8
                    textbutton "ENGLISH" text_size 24 action [Language("english"), Return()] xsize 220 ysize 80
                    text "Full game in English." size 14 color "#c9b582" xalign 0.5

screen elegir_nombre():
    modal True
    default nombre = "Kael"
    add "images/bg/bg_habitacion_kael.png" xysize (1280, 720)
    add Solid("#07101999")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 650
        padding (32, 28)
        background marco_interfaz_don()
        vbox:
            spacing 20
            text "¿Cómo te llamas?" size 32
            text "Escribe el nombre de tu personaje y pulsa Continuar." size 19
            input:
                value ScreenVariableInputValue("nombre")
                length 24
                exclude "{}[]\\"
                xsize 580
            text "Si lo dejas vacío, tu personaje se llamará Kael." size 17
            textbutton "Continuar" id "continuar_nombre" action Return(nombre.strip() or "Kael") xalign 0.5
    key "K_RETURN" action Return(nombre.strip() or "Kael")
    key "K_KP_ENTER" action Return(nombre.strip() or "Kael")

screen input(prompt):
    window:
        vbox:
            spacing 15
            text prompt
            input id "input"

screen skip_indicator():
    zorder 100
    hbox:
        text _("Saltando") style "skip"

screen notify(message):
    zorder 100
    timer 4.0 action Hide("notify")
    if not renpy.get_screen("pantalla_mochila"):
        $ _aviso_ancho, _aviso_alto = medidas_aviso_don(message)
        frame:
            xpos 18
            ypos (184 if combate_actual is not None else 114)
            xsize _aviso_ancho ysize _aviso_alto
            background marco_combate_don(_aviso_ancho, _aviso_alto)
            padding (34, 14)
            text "[message!tq]" size 18 font "gui/battle_serif.ttf" color "#f4dfad" xmaximum (_aviso_ancho - 68)

transform notify_appear:
    on appear:
        alpha 0.0
        linear 0.25 alpha 1.0
        pause 3.0
        linear 0.5 alpha 0.0

screen nvl(dialogue, items=None):
    window:
        style "nvl_window"
        has vbox:
            style "nvl_vbox"
        for d in dialogue:
            window:
                id d.window_id
                fixed:
                    if d.who is not None:
                        text d.who id d.who_id
                    text d.what id d.what_id
        if items is not None:
            vbox:
                for i in items:
                    textbutton i.caption:
                        action i.action
                        style "nvl_button"

screen nvl_dialogue(dialogue):
    window:
        style "nvl_window"
        has vbox:
            style "nvl_vbox"
        for d in dialogue:
            window:
                id d.window_id
                fixed:
                    if d.who is not None:
                        text d.who id d.who_id
                    text d.what id d.what_id

# Las barras verticales necesitan ancho propio: sin esto consumen todo el
# contenedor lateral y dejan el viewport con ancho cero.
style vscrollbar:
    xsize 12
    yfill True
    bar_vertical True
    bar_invert True
    base_bar Solid("#302b24")
    thumb Solid("#a28c60")
    thumb_offset 0
    unscrollable "hide"

style scrollbar:
    ysize 12
    xfill True
    base_bar Solid("#302b24")
    thumb Solid("#a28c60")
    thumb_offset 0
    unscrollable "hide"
