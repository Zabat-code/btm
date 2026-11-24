# Arte propio del trío; conservar los marcadores históricos y los IDs de guardadas.
init 900 python:
    for _pid in TRIO_JOVENES:
        _archivo_trio = "images/sprites/" + _pid + "-v1.webp"
        renpy.image(_pid + "1", _archivo_trio)
        renpy.image(_pid + "_zombi1", Transform(_archivo_trio,
            matrixcolor=SaturationMatrix(.12) * TintMatrix("#a0b9ab")))
        PERSONAJES_POSTDEMO[_pid]["arte"] = _archivo_trio
