# Una sola base por personaje. Solo ojos, cejas y boca se superponen.
init -5 python:
    import json as _json_gestos
    with renpy.file("images/sprites/composicion_expresiones.json") as _f_gestos:
        COMPOSICION_GESTOS = _json_gestos.load(_f_gestos)

    def expresion_compuesta(pid, gesto="neutral"):
        gesto = {"enojada": "enojado", "sorprendida": "sorprendido"}.get(gesto, gesto)
        ruta = "images/sprites/personajes/%s/expresiones/%s.webp" % (pid, gesto)
        if renpy.loadable(ruta):
            return ruta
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
