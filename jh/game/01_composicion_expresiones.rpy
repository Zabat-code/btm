# Una sola base por personaje. Solo ojos, cejas y boca se superponen.
init -5 python:
    import json as _json_gestos
    with renpy.file("images/sprites/composicion_expresiones.json") as _f_gestos:
        COMPOSICION_GESTOS = _json_gestos.load(_f_gestos)

    def expresion_compuesta(pid, gesto="neutral"):
        gesto = {"enojada": "enojado", "sorprendida": "sorprendido"}.get(gesto, gesto)
        d = COMPOSICION_GESTOS[pid]
        partes = [(0, 0), d["base"]]
        if gesto != "neutral":
            g = d["gestos"][gesto]
            x, y, w, h = d["rect"]
            dx, dy = g["desplazamiento"]
            r, verde, b = g["color_gain"]
            correccion = (r,0,0,0,0, 0,verde,0,0,0, 0,0,b,0,0, 0,0,0,1,0)
            cara = im.Crop(g["fuente"], (x+dx, y+dy, w, h))
            cara = im.MatrixColor(cara, correccion)
            cara = im.AlphaMask(cara, d["mascara"])
            partes += [(x, y), cara]
        return im.Composite((1024, 1536), *partes)

label qa_exportar_expresiones:
    python:
        from pathlib import Path
        raiz = Path(config.gamedir) / "images/sprites/expresiones_corregidas"
        for _pid in COMPOSICION_GESTOS:
            _carpeta = raiz / _pid
            _carpeta.mkdir(parents=True, exist_ok=True)
            for _expr in ("neutral", "feliz", "triste", "enojado", "sorprendido"):
                _composicion = expresion_compuesta(_pid, _expr)
                _superficie = renpy.load_surface(_composicion)
                renpy.pygame.image.save(_superficie, str(_carpeta / (_expr + ".png")))
    $ renpy.quit()
