# Pruebas accesibles exclusivamente desde F10. Excluidas de distribución.
init 210 python:
    import copy as _copia_duelos
    _wren_antes_duelos = cerrar_combate_wren
    def cerrar_combate_wren(b):
        if getattr(b, "practica_coliseo", False):
            return None
        return _wren_antes_duelos(b)

    _preparar_antes_duelos = preparar_batalla
    def preparar_batalla(lista_enemigos, bg="bg_combate_bosque"):
        b = _preparar_antes_duelos(lista_enemigos, bg)
        b.practica_coliseo = bool(lista_enemigos) and all(
            getattr(e, "practica_coliseo", False) for e in lista_enemigos)
        return b

    def guardar_practica_coliseo():
        nombres = ("flags", "inventario", "recursos_party", "caidos", "estados_party",
                   "bestiario_descubiertos", "bestiario_analizados", "bestiario_derrotados",
                   "bestiario_encuentros", "bestiario_theron", "frases_bajas_pendientes",
                   "ultima_batalla_huida", "ultima_recompensa_oro")
        return {n: _copia_duelos.deepcopy(getattr(store, n)) for n in nombres if hasattr(store, n)}

    def restaurar_practica_coliseo(datos):
        for nombre, valor in datos.items():
            setattr(store, nombre, valor)


label pruebas_duelos_coliseo:
    "Puedes repetir estos duelos con tu equipo actual. La práctica recupera al grupo al empezar y restaura tus recursos y objetos al terminar; no paga ni recluta compañeros."
    while True:
        menu:
            "Gorrak V1 · Defensa mágica 1":
                $ _duelo_prueba = "gorrak1"
            "Gorrak V2 · Defensa mágica 7":
                $ _duelo_prueba = "gorrak2"
            "Sable · Poción mística y runas":
                $ _duelo_prueba = "sable"
            "Volver":
                return
        call duelo_practica_coliseo(_duelo_prueba)
    return

label duelo_practica_coliseo(version):
    $ _practica_respaldo = guardar_practica_coliseo()
    $ caidos.clear()
    $ restaurar_grupo()
    scene bg_coliseo
    if version == "sable":
        call sable_preparar_duelo
        $ _practica_enemigo = enemigo_sable_coliseo()
    else:
        $ _practica_enemigo = enemigo_gorrak_revancha(2 if version == "gorrak2" else 1)
    $ _practica_enemigo.sin_recompensa = True
    $ _practica_enemigo.practica_coliseo = True
    call iniciar_batalla([_practica_enemigo], "bg_coliseo", True)
    $ _practica_resultado = _return
    $ restaurar_practica_coliseo(_practica_respaldo)
    if _practica_resultado:
        "Práctica ganada. Tus recursos y objetos vuelven a su estado anterior."
    else:
        "Práctica terminada. Puedes volver a intentarlo sin perder tus recursos ni objetos."
    return

label prueba_expresiones_mira:
    show mira neutral at sprite_dialogo
    mira "Bueno, te escucho."
    show mira feliz at sprite_dialogo
    mira feliz "¡Me alegra que hayas vuelto!"
    show mira triste at sprite_dialogo
    mira triste "Pensé que iba a ser más fácil."
    show mira enojada at sprite_dialogo
    mira enojada "La próxima vez, avisa antes de hacer algo así."
    show mira sorprendida at sprite_dialogo
    mira sorprendida "¿En serio? No me lo esperaba."
    show mira neutral at sprite_dialogo
    mira neutral "Ahora sí. ¿Qué necesitabas?"
    return

label prueba_expresiones_dorian:
    show dorian neutral at sprite_dialogo_orientado("dorian")
    dorian "¿Qué pasa? Te escucho."
    show dorian feliz at sprite_dialogo_orientado("dorian")
    dorian feliz "¡Eso sí que es una buena noticia!"
    show dorian triste at sprite_dialogo_orientado("dorian")
    dorian triste "A veces siento que todo esto me queda grande."
    show dorian enojado at sprite_dialogo_orientado("dorian")
    dorian enojado "No pienso quedarme de brazos cruzados."
    show dorian sorprendido at sprite_dialogo_orientado("dorian")
    dorian sorprendido "¿Cómo? ¿De verdad pasó eso?"
    show dorian neutral at sprite_dialogo_orientado("dorian")
    dorian neutral "Bueno. Sigamos."
    return

label probar_expresiones_sable:
    show sable neutral at sprite_dialogo
    sable neutral "Así me ves normalmente."
    show sable feliz at sprite_dialogo
    sable feliz "Eso salió mejor de lo que esperaba."
    show sable triste at sprite_dialogo
    sable triste "Necesito un momento."
    show sable enojado at sprite_dialogo
    sable enojado "Eso no estuvo bien."
    show sable sorprendido at sprite_dialogo
    sable sorprendido "¿De verdad?"
    show sable neutral at sprite_dialogo
    return



label probar_expresiones_theron:
    show theron neutral at sprite_dialogo
    theron neutral "Así me ves normalmente."
    show theron feliz at sprite_dialogo
    theron feliz "Eso salió mejor de lo que esperaba."
    show theron triste at sprite_dialogo
    theron triste "Necesito un momento."
    show theron enojado at sprite_dialogo
    theron enojado "Eso no estuvo bien."
    show theron sorprendido at sprite_dialogo
    theron sorprendido "¿De verdad?"
    show theron neutral at sprite_dialogo
    return



label probar_expresiones_wren:
    show wren neutral at sprite_dialogo
    wren neutral "Así me ves normalmente."
    show wren feliz at sprite_dialogo
    wren feliz "Eso salió mejor de lo que esperaba."
    show wren triste at sprite_dialogo
    wren triste "Necesito un momento."
    show wren enojado at sprite_dialogo
    wren enojado "Eso no estuvo bien."
    show wren sorprendido at sprite_dialogo
    wren sorprendido "¿De verdad?"
    show wren neutral at sprite_dialogo
    return



label probar_expresiones_elyra:
    show elyra neutral at sprite_dialogo
    elyra neutral "Así me ves normalmente."
    show elyra feliz at sprite_dialogo
    elyra feliz "Eso salió mejor de lo que esperaba."
    show elyra triste at sprite_dialogo
    elyra triste "Necesito un momento."
    show elyra enojado at sprite_dialogo
    elyra enojado "Eso no estuvo bien."
    show elyra sorprendido at sprite_dialogo
    elyra sorprendido "¿De verdad?"
    show elyra neutral at sprite_dialogo
    return



label probar_expresiones_bram:
    show bram neutral at sprite_dialogo
    bram neutral "Así me ves normalmente."
    show bram feliz at sprite_dialogo
    bram feliz "Eso salió mejor de lo que esperaba."
    show bram triste at sprite_dialogo
    bram triste "Necesito un momento."
    show bram enojado at sprite_dialogo
    bram enojado "Eso no estuvo bien."
    show bram sorprendido at sprite_dialogo
    bram sorprendido "¿De verdad?"
    show bram neutral at sprite_dialogo
    return

label qa_exportar_expresiones:
    python:
        from pathlib import Path
        raiz = Path(config.gamedir) / "images/sprites/personajes"
        for _pid in COMPOSICION_GESTOS:
            _carpeta = raiz / _pid / "expresiones"
            _carpeta.mkdir(parents=True, exist_ok=True)
            for _expr in ("neutral", "feliz", "triste", "enojado", "sorprendido"):
                _composicion = expresion_compuesta(_pid, _expr)
                _superficie = renpy.load_surface(_composicion)
                renpy.pygame.image.save(_superficie, str(_carpeta / (_expr + ".webp")))
    $ renpy.quit()
