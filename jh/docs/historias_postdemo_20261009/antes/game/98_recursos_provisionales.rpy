# Sustitutos visibles para recursos todavía no entregados. No escribe imágenes.
init 900 python:
    for _nombre in renpy.list_images():
        _img = renpy.get_registered_image(_nombre)
        _ruta = getattr(_img, "filename", None)
        if _ruta and _ruta.startswith("images/") and not renpy.loadable(_ruta):
            _etiqueta = " ".join(_nombre) if isinstance(_nombre, tuple) else _nombre
            if _ruta.startswith("images/bg/"):
                _sustituto = Composite((1280, 720), (0, 0), Solid("#263343"),
                    (30, 80), Text("Escenario provisional: " + _etiqueta, size=24))
            elif _ruta.startswith("images/ui/"):
                _sustituto = Text({"flecha_n":"↑", "flecha_s":"↓", "flecha_e":"→", "flecha_o":"←"}.get(_etiqueta, "?"), size=36)
            else:
                _sustituto = Composite((300, 450), (0, 0), Solid("#445367"),
                    (15, 140), Text("Sprite provisional\n" + _etiqueta, size=22))
            renpy.image(_nombre, _sustituto)
