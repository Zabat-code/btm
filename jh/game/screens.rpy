init python:
    # Fondos visibles en Opciones según el progreso real del mapa.
    FONDOS_GALERIA = [
        ("habitacion_kael", "Habitación de Kael", "images/bg/bg_habitacion_kael.png"),
        ("forja", "Forja de Bram", "images/bg/bg_forja_interior.png"),
        ("plaza", "Plaza de Aldenbrock", "images/bg/bg_plaza_aldenbrock.png"),
        ("casa_mira", "Casa de Mira", "images/bg/bg_casa_mira.png"),
        ("casa_dorian", "Casa de Dorian", "images/bg/bg_casa_dorian.png"),
        ("boticaria", "Boticaria", "images/bg/bg_boticaria_interior.png"),
        ("templo", "Templo", "images/bg/bg_templo.png"),
        ("bosque_gris", "Bosque Gris", "images/bg/bg_bosque_gris.png"),
        ("puente_troll", "Puente del Troll", "images/bg/bg_puente_troll.png"),
        ("ciudadela", "Plaza de la Ciudadela", "images/bg/bg_ciudadela_plaza.png"),
        ("puerto_ballenar", "Puerto Ballenar", "images/bg/bg_puerto_ballenar.png"),
        ("quazelia", "Quazelia", "images/bg/bg_quazelia.png"),
        ("continente_olvidado", "Continente Olvidado", "images/bg/bg_continente_olvidado.png"),
    ]

    def fondo_galeria_desbloqueado(nodo_id):
        return nodo_id in getattr(store, "nodos_visitados", [])

screen say(who, what):
    style_prefix "say"
    window:
        id "window"
        ysize alto_caja_dialogo(what)
        if who is not None:
            window:
                style "namebox"
                text who id "who"
        text what id "what"
    use quick_menu

style window xalign 0.5 xfill True yalign 1.0 ysize 140 background Solid("#171923ee") padding (26, 12)
style say_label xalign 0.0 size 20 color "#f4dfad" outlines [(1, "#171923", 0, 0)]
style namebox xpos 0 xanchor 0.0 ypos 0 xmaximum 450 ysize 26 background None padding (0, 0)
style say_dialogue xpos 0 ypos 28 xmaximum 1228 size 20 line_spacing 3
style namebox_window background None

style default:
    font "DejaVuSans.ttf"
    size 22
    color "#eeeeee"
style button:
    padding (12, 8)
    background Solid("#263343")
    hover_background Solid("#405873")
style button_text:
    color "#eeeeee"
    hover_color "#ffd700"
    insensitive_color "#777777"
style main_menu_title is text:
    size 52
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
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 10
        for i in items:
            textbutton i.caption action i.action

screen quick_menu():
    zorder 100
    hbox:
        xalign 0.5
        yalign 1.0
        spacing 4
        textbutton "Atrás" text_size 14 action Rollback()
        textbutton "Historial" text_size 14 action ShowMenu("history")
        textbutton "Saltar" text_size 14 action Skip() alternate Skip(fast=True, confirm=True)
        textbutton "Auto" text_size 14 action Preference("auto-forward", "toggle")
        textbutton "Guardar" text_size 14 action ShowMenu("save") sensitive (combate_actual is None)
        textbutton "Opciones" text_size 14 action ShowMenu("preferences")

# Presentación de fondos existentes para la portada. Cada imagen permanece 7 s.
image bta_main_menu_slideshow = Animation(
    "images/bg/bg_plaza_aldenbrock.png", 7.0,
    "images/bg/bg_bosque_gris.png", 7.0,
    "images/bg/bg_ciudadela_plaza.png", 7.0,
    "images/bg/bg_puerto_ballenar.png", 7.0,
    "images/bg/bg_quazelia.png", 7.0,
    "images/bg/bg_continente_olvidado.png", 7.0,
    repeat=True
)

screen navigation():
    vbox:
        style_prefix "navigation"
        xfill True
        spacing 10
        if main_menu:
            textbutton _("Nueva partida") action Start() xfill True
            textbutton _("Battle Lab") action Start("battle_lab_start") xfill True
        else:
            textbutton _("Save") action ShowMenu("save") sensitive (combate_actual is None) xfill True
        textbutton _("Load") action ShowMenu("load") xfill True
        textbutton _("Preferences") action ShowMenu("preferences") xfill True
        textbutton _("History") action ShowMenu("history") xfill True
        textbutton _("Help") action ShowMenu("help") xfill True
        textbutton _("Salir") action Quit(confirm=True) xfill True

screen main_menu():
    tag menu
    if renpy.os.environ.get("BTM_QA") in ("1", "revision", "wren_gorrak", "pendientes", "asalto"):
        timer .2 action Start()
    on "show" action Function(audio_main_menu)
    add "bta_main_menu_slideshow" xysize (1280, 720)
    # Capa suave de contraste para conservar legibilidad sin ocultar el arte.
    add Solid("#07101966")
    frame:
        xalign 0.095
        yalign 0.56
        xsize 305
        padding (20, 24)
        background Solid("#101923c9")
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
        background Solid("#15202bd9")
        viewport:
            xsize 974
            ysize 472
            yinitial yinitial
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
    textbutton _("Return"):
        action Return()
        xalign 0.5
        ypos 650

screen about():
    tag menu
    use game_menu(_("About"), scroll="viewport"):
        vbox:
            label "[config.name!t]"
            text _("Version [config.version!t]\n")

screen save():
    tag menu
    use file_slots(_("Save"), saving=True)

screen load():
    tag menu
    use file_slots(_("Load"))

screen file_slots(title, saving=False):
    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))
    use game_menu(title):
      vbox:
        style_prefix "page"
        hbox:
            button:
                style "page_label"
                key_events True
                xalign 0.5
                action page_name_value.Toggle()
                input:
                    style "page_label_text"
                    value page_name_value
            if config.has_autosave:
                null width 20
                textbutton _("{#auto_page}A") action FilePage("auto")
            if config.has_quicksave:
                null width 20
                textbutton _("{#quick_page}Q") action FilePage("quick")
        for i in range(1, 7):
            textbutton _("Page [i]") action FilePage(i)
      for i in range(1, 7):
        button:
            action (FileSave(i) if saving else FileLoad(i))
            sensitive (not saving or combate_actual is None)
            hbox:
                spacing 20
                text "Ranura [i]"
                text FileTime(i, empty="Vacía", format="%d/%m/%Y %H:%M")
                text FileSaveName(i)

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
                text "Velocidad del texto" size 18
                bar style "bar" value Preference("text speed") xsize 420 ysize 22
                textbutton "Diálogo automático" text_size 18 action Preference("auto-forward", "toggle")
                text "Tiempo de avance automático" size 18
                bar style "bar" value Preference("auto-forward time") xsize 420 ysize 22
                text "Auto avanza las frases. Las decisiones esperan tu elección." size 15 color "#b9b3a8" xsize 420
                textbutton "Fondos descubiertos" text_size 17 action ShowMenu("fondos_galeria")
            vbox:
                xsize 435
                spacing 10
                text "SONIDO" size 23 color "#d8c39a"
                text "Volumen general" size 18
                bar style "bar" value Preference("main volume") xsize 420 ysize 22
                textbutton "Silenciar todo" text_size 16 action Preference("all mute", "toggle")
                text "Música" size 18
                bar style "bar" value Preference("music volume") xsize 420 ysize 22
                textbutton "Silenciar música" text_size 16 action Preference("music mute", "toggle")
                text "Efectos y ambiente" size 18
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
                        background Solid("#14142a")
                        padding (10, 8)
                        hbox:
                            spacing 14
                            add _ruta xysize (180, 100)
                            text _nombre size 20 color "#d8c39a" yalign 0.5
                else:
                    frame:
                        xfill True
                        background Solid("#101020")
                        padding (10, 18)
                        text "Escenario no descubierto" size 18 color "#666677"

screen history():
    tag menu
    use game_menu(_("History"), scroll="viewport"):
        for h in _history_list:
            if h.who:
                text h.who substitute False
            text h.what substitute False

screen help():
    tag menu
    use game_menu(_("Help"), scroll="viewport"):
        text _("Keyboard Help")
        text _("Mouse Help")

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"
    add Solid("#000000bb")
    frame:
        xalign 0.5 yalign 0.5
        vbox:
            xalign .5 yalign .5
            spacing 30
            label _(message):
                style "confirm_prompt"
                xalign 0.5
            hbox:
                xalign 0.5
                spacing 100
                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

screen input(prompt):
    window:
        vbox:
            spacing 15
            text prompt
            input id "input"

screen skip_indicator():
    zorder 100
    hbox:
        text _("Skipping") style "skip"

screen notify(message):
    zorder 100
    style_prefix "notify"
    timer 4.0 action Hide("notify")
    if not renpy.get_screen("pantalla_mochila"):
        frame:
            xpos 18
            ypos (114 if combate_actual is not None else 170)
            xmaximum 1000
            background Solid("#17130df2")
            padding (14, 10)
            text "[message!tq]" size 18 color "#f4dfad"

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
    use quick_menu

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
