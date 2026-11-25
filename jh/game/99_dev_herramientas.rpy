# Centro F10 y simulador. Este archivo no se incluye en ninguna demo.
init 800 python:
    import copy as _dev_copy
    import types as _dev_types

    DEV_ARTE_ARCHIVOS = sorted(f for f in renpy.list_files() if f.lower().endswith(('.webp', '.webp', '.webp', '.webp')) and f.startswith('images/'))
    DEV_ARTE_EXPRESIONES = sorted(n for n in renpy.list_images() if ' ' in n and n.split()[0] in ('prota','mira','dorian','bram','wren','theron','sable','elyra'))
    DEV_ARTE_AUDIO = sorted(f for f in renpy.list_files() if f.startswith('audio/') and f.lower().endswith(('.ogg','.ogg','.mp3','.opus')))

    def dev_lista_arte(categoria, filtro):
        archivos = DEV_ARTE_AUDIO if categoria == 'Audio' else DEV_ARTE_EXPRESIONES if categoria == 'Expresiones' else DEV_ARTE_ARCHIVOS
        prefijos = {'Fondos':'images/bg/', 'Personajes':'images/sprites/', 'Enemigos':'images/enemigos/', 'Bocetos':'images/bestiario/', 'Interfaz':'images/ui/'}
        prefijo = prefijos.get(categoria)
        return [a for a in archivos if (not prefijo or a.startswith(prefijo)) and filtro.casefold() in a.casefold()]

    def dev_audio_previa(archivo):
        if config.developer:
            renpy.music.play(archivo, channel='dev_preview', loop=True)

    renpy.music.register_channel('dev_preview', mixer='sound', loop=True)

    def dev_abrir_prueba(label):
        if not config.developer or store.combate_actual is not None:
            return
        # Contexto de pantalla independiente y copia de datos de juego/restauración.
        datos = {}
        originales = set(vars(store))
        for nombre, valor in list(vars(store).items()):
            if isinstance(valor, (str, int, float, bool, list, dict, set, tuple, type(None))) and not nombre.startswith('__'):
                try:
                    datos[nombre] = _dev_copy.deepcopy(valor)
                except Exception:
                    pass
        azar = renpy.random.getstate()
        pagina = getattr(persistent, "_file_page", None)
        guardar_original = renpy.save
        def guardar_temporal(nombre, *args, **kwargs):
            return guardar_original(nombre if nombre.startswith("F10-") else "F10-" + nombre, *args, **kwargs)
        try:
            renpy.save = guardar_temporal
            renpy.hide_screen('dev_herramientas')
            renpy.hide_screen('gameshark_panel')
            renpy.call_in_new_context(label)
        finally:
            renpy.save = guardar_original
            for nombre, valor in datos.items():
                setattr(store, nombre, valor)
            for nombre in set(vars(store)) - originales:
                if not nombre.startswith('__'):
                    delattr(store, nombre)
            renpy.random.setstate(azar)
            persistent._file_page = pagina
            audio_sync_world() if not main_menu else audio_main_menu()
            renpy.show_screen('dev_herramientas')
            renpy.restart_interaction()

screen dev_herramientas():
    modal True
    zorder 230
    if config.developer:
        key "K_F10" action Hide("dev_herramientas")
        key "game_menu" action Hide("dev_herramientas")
        add Solid("#071019dd")
        frame:
            xalign .5 yalign .5
            xsize 850
            padding (30, 26)
            background Solid("#15202bf5")
            vbox:
                spacing 10
                text "HERRAMIENTAS DE DESARROLLO · F10" size 28 color "#f4dfad"
                text "Battle Lab y expresiones restauran la partida al volver. GameShark modifica la partida actual." size 18 xmaximum 780
                textbutton "Simulador de arte · fondos, sprites, expresiones y audio" action [Hide("dev_herramientas"), Show("dev_simulador_arte")]
                textbutton "Fondos y personajes provisionales · desarrollar el guion" action [Hide("dev_herramientas"), Show("dev_placeholders")] sensitive bool(DEV_PLACEHOLDERS)
                textbutton "Recorrido y mochila · pruebas temporales" action Function(dev_abrir_prueba, "dev_revision_inicio") sensitive (combate_actual is None)
                textbutton "Todos los diálogos · catálogo de lectura" action Function(dev_abrir_prueba, "dev_catalogo_inicio") sensitive (combate_actual is None)
                textbutton "Battle Lab · enemigos y duelos de Gorrak / Sable" action Function(dev_abrir_prueba, "battle_lab_start") sensitive (combate_actual is None)
                textbutton "Rey de los ladrones · Probar misión completa (partida temporal)" action Function(dev_abrir_prueba, "ld_prueba_inicio") sensitive (combate_actual is None)
                textbutton "GameShark · atributos, objetos, mundo y auditoría" action [Hide("dev_herramientas"), Show("gameshark_panel")]
                text "Pruebas de conversación y expresiones" size 20 color "#f4dfad"
                hbox:
                    spacing 8
                    for _nombre, _label in [("Mira","prueba_expresiones_mira"),("Dorian","prueba_expresiones_dorian"),("Bram","probar_expresiones_bram")]:
                        textbutton _nombre action Function(dev_abrir_prueba, _label) sensitive (combate_actual is None)
                hbox:
                    spacing 8
                    for _nombre in ("Sable", "Theron", "Wren", "Elyra"):
                        textbutton _nombre action Function(dev_abrir_prueba, "probar_expresiones_" + _nombre.lower()) sensitive (combate_actual is None)
                textbutton "Cerrar herramientas" action Hide("dev_herramientas") xalign .5

screen dev_simulador_arte():
    modal True
    zorder 240
    default categoria = "Fondos"
    default filtro = ""
    default fondo = "images/bg/bg_plaza_aldenbrock.webp"
    default sprite1 = "prota neutral"
    default sprite2 = None
    default capa = 1
    default x1 = 430
    default x2 = 920
    default y1 = 720
    default y2 = 720
    default escala1 = .35
    default escala2 = .35
    default giro1 = False
    default giro2 = False
    if config.developer:
        on "hide" action Stop('dev_preview')
        key "K_F10" action [Hide("dev_simulador_arte"), Show("dev_herramientas")]
        key "game_menu" action [Hide("dev_simulador_arte"), Show("dev_herramientas")]
        add Solid("#071019")
        fixed:
            xpos 0 ypos 0
            xsize 930 ysize 523
            clipping True
            add fondo xysize (930,523)
            if sprite1:
                add sprite1 zoom escala1 xzoom (-1 if giro1 else 1) xpos int(x1 * 930 / 1280) xanchor .5 ypos int(y1 * 523 / 720) yanchor 1.0
            if sprite2:
                add sprite2 zoom escala2 xzoom (-1 if giro2 else 1) xpos int(x2 * 930 / 1280) xanchor .5 ypos int(y2 * 523 / 720) yanchor 1.0
        frame:
            xpos 0 ypos 525 xsize 930 ysize 195
            background Solid("#15202b")
            padding (14, 10)
            vbox:
                spacing 6
                text "SIMULADOR DE ARTE · F10 vuelve a herramientas" size 20 color "#f4dfad"
                hbox:
                    spacing 8
                    textbutton "Personaje 1" text_size 15 action SetScreenVariable("capa", 1)
                    textbutton "Personaje 2" text_size 15 action SetScreenVariable("capa", 2)
                    textbutton "Voltear" text_size 15 action ToggleScreenVariable("giro1" if capa == 1 else "giro2")
                    textbutton "Quitar personaje" text_size 15 action SetScreenVariable("sprite1" if capa == 1 else "sprite2", None)
                    textbutton "Detener audio" text_size 15 action Stop('dev_preview')
                    textbutton "Herramientas" text_size 15 action [Hide("dev_simulador_arte"), Show("dev_herramientas")]
                hbox:
                    spacing 14
                    text "Posición X" size 16
                    bar value ScreenVariableValue("x1" if capa == 1 else "x2", 1280) xsize 260 ysize 20
                    text "Escala" size 16
                    bar value ScreenVariableValue("escala1" if capa == 1 else "escala2", 1.95, offset=.05) xsize 240 ysize 20
                hbox:
                    spacing 14
                    text "Posición Y" size 16
                    bar value ScreenVariableValue("y1" if capa == 1 else "y2", 720) xsize 260 ysize 20
                text (sprite1 if capa == 1 else sprite2) or "Sin personaje" size 14 xmaximum 900
        frame:
            xpos 932 ypos 0 xsize 348 ysize 720
            background Solid("#15202b")
            padding (12, 10)
            vbox:
                spacing 8
                for _fila in (("Fondos","Personajes"),("Enemigos","Bocetos"),("Interfaz","Expresiones"),("Audio","Todos")):
                    hbox:
                        spacing 5
                        for _cat in _fila:
                            textbutton _cat text_size 15 action SetScreenVariable("categoria", _cat)
                text "Buscar recurso" size 16
                input value ScreenVariableInputValue("filtro") length 80 size 16 xsize 310
                text "[categoria] · selecciona para probar" size 16 color "#f4dfad"
                viewport:
                    xsize 320 ysize 465
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 4
                        for _archivo in dev_lista_arte(categoria, filtro):
                            textbutton (_archivo.split('/')[-1] if categoria != "Expresiones" else _archivo):
                                text_size 13
                                xsize 302
                                action (Function(dev_audio_previa, _archivo) if categoria == "Audio" else SetScreenVariable("fondo" if _archivo.startswith("images/bg/") else ("sprite1" if capa == 1 else "sprite2"), _archivo))

# Prueba manual de la misión; dev_abrir_prueba restaura el estado al salir.
default ld_prueba_activa = False

screen ld_prueba_control():
    zorder 245
    if ld_prueba_activa:
        key "K_F10" action Jump("ld_prueba_fin")
        frame:
            xpos 18 ypos 675 padding (10,5) background Solid("#17130ddd")
            textbutton "Terminar prueba y restaurar partida · F10" text_size 16 action Jump("ld_prueba_fin")

label ld_prueba_inicio:
    if not config.developer:
        return
    "Esta prueba es temporal. Al terminar con F10 se restaura la partida desde la que abriste Herramientas. Elige el compañero cuyo plan quieres probar; podrás decidir quién queda retenido."
    call screen campana_lista_opciones("Plan que quieres tener disponible",[(pid,nombre_personaje(pid)) for pid in ("elyra","sable","theron","mira","wren","dorian")])
    if _return not in ("elyra","sable","theron","mira","wren","dorian"):
        return
    $ _ld_prueba_plan=_return
    python:
        # Conservar las claves base que los horarios antiguos consultan directamente.
        flags.update(llegada_ciudadela=True,dorian_recuperado=True,dorian_perdido=False,acceso_monasterio=True,
            tutorial_don_obtenido=True,forastero_partio=True,asalto_ciudadela_iniciado=False,
            demo_destigio_resuelto=False,dorian_en_formacion=False,companeros_capturados=[],
            reunion_base_ladrones=False,ladrones_base_conseguida=False)
        for _pid in ("mira","dorian","theron","wren","elyra","sable"):
            flags[_pid+"_muerto"]=False
            flags[_pid+"_muerta"]=False
            flags[_pid+"_reclutado"]=False
            flags[_pid+"_reclutada"]=False
        caidos.clear()
        continuidad_personajes.clear()
        personajes_muertos.clear() if hasattr(store,"personajes_muertos") else None
        campana_etapa="previa"
        asalto={}
        fugitivo_estado="rescatado"
        dia=10;dia_ciudadela=10;bloque="mañana"
        nivel=12;player_don="luz";arma_elegida="manolimpia"
        _f=fila_progresion("prota",12)
        fuerza=_f["fue"];defensa=_f["def"];agilidad=_f["agi"];vitalidad=_f["vit"]
        intelecto=_f["int"];sabiduria=_f["sab"];voluntad=_f["vol"];percepcion=_f["per"];suerte=_f["sue"]
        oro=100
        inventario.update(pocion=10,antidoto=10,eter=5,reanimador=3)
        ladrones_historia={"version":1,"fase":"cerrada","rehen":None,"salieron":[],"plan":None,"limite":None,"entrada":False,"base":False,"oleadas":0,"piratas":False,"encuentros_mar":0,"ultimo_viaje":-1,"ultimo_nodo":None,"aviso":None,"premios":[],"grupo_antes":[]}
        _crew=list(dict.fromkeys([_ld_prueba_plan,"mira","wren","sable"]))[:3]
        party_activa[:]=_crew[:2];party_reserva[:]=_crew[2:]
        for _pid in _crew: flags[_pid+"_reclutado"]=True
        flags["wren_combates_restantes"]=0
        flags["wren_reclutada"]="wren" in _crew
        estados_party.clear()
        restaurar_grupo()
        gameshark_god_mode=False;gameshark_one_hit=False
        current_node="costa_barranco"
        ld_prueba_activa=True
    show screen ld_prueba_control
    call ciudadela_loop
    jump ld_prueba_fin

label ld_prueba_fin:
    hide screen ld_prueba_control
    hide screen battle_hud
    hide screen ritual_ritmo
    hide screen ritual_secuencia
    $ combate_actual=None
    $ ld_prueba_activa=False
    return
