# Identidad visual del hablante: paleta de sus colores ya establecidos.
init 700 python:
    import colorsys as _dialogo_colorsys

    COLORES_DIALOGO = {}
    _colores_usados = set()
    _paleta_principal = {
        "p": "#dfbd78", "mira": "#4fc3f7", "dorian": "#b58c70",
        "theron": "#e88648", "wren": "#e4d769", "elyra": "#79bfa8",
        "sable": "#a5adcc", "gorrak": "#c99e61", "bram": "#c47b53",
        "ysolda": "#f3e8af", "destigio": "#9278aa", "forastero": "#8b809d",
        "old_nessa": "#a5d6a7", "karmilla": "#ce93d8",
    }

    def asignar_color_dialogo(pid, personaje):
        base = _paleta_principal.get(pid, personaje.who_args.get("color", "#c3b594"))
        # Los tonos repetidos conservan la familia del personaje pero se distinguen.
        color = base.lower()
        if color in _colores_usados:
            rgb = tuple(int(base[i:i+2], 16) / 255.0 for i in (1, 3, 5))
            h, claridad, saturacion = _dialogo_colorsys.rgb_to_hls(*rgb)
            for intento in range(1, 80):
                rgb = _dialogo_colorsys.hls_to_rgb((h + intento * .013) % 1.0, max(.52, min(.78, claridad + (intento % 3 - 1) * .045)), max(.24, saturacion))
                color = "#" + "".join("%02x" % int(c * 255) for c in rgb)
                if color not in _colores_usados:
                    break
        _colores_usados.add(color)
        COLORES_DIALOGO[pid] = color
        personaje.show_args = dict(personaje.show_args, dialogue_color=color)
        personaje.who_args = dict(personaje.who_args, color=color)

    for _pid, _personaje in sorted(list(vars(store).items())):
        if isinstance(_personaje, renpy.character.ADVCharacter) and _personaje.name is not None and not _pid.startswith('_'):
            asignar_color_dialogo(_pid, _personaje)
    for _pid, _personaje in sorted(PERSONAJES_TRANSEUNTES.items()):
        # Vestuario de los vecinos: verde élfico, cobre enano y azul del archivo.
        _ruta = POBLACION_CIUDADELA[_pid][2]
        _paleta_principal[_pid] = "#9fb886" if "elfa" in _ruta else "#c69d76" if "artesano" in _ruta else "#91b2c5" if "archivero" in _ruta else "#b0bec5" if "soldado" in _ruta else "#cfacc1"
        asignar_color_dialogo(_pid, _personaje)
