# Curvas propias JH basadas en referencias numéricas FFIV PSP.
init -1 python:
    import json
    with renpy.file("data/progresion_ff4_jh.json") as _curvas_archivo:
        PROGRESION_JH = json.load(_curvas_archivo)

    def fila_progresion(pid, nivel_curva=None):
        lv = store.nivel if nivel_curva is None else nivel_curva
        return PROGRESION_JH["curvas"][pid][max(1, min(100, int(lv))) - 1]

    def cantidad_curacion(magia, sab, hpmax):
        poder = magia.get("poder", 13)
        if magia["tipo"] == "cura_fija":
            return max(poder, int(hpmax * .15))
        return max(poder, int(hpmax * min(.65, poder / 100.0) + sab * (.85 if magia["tipo"] == "cura_grupo" else 1.2)))

    def recuperacion_objeto(item, maximo):
        return max(30, int(maximo * .30)) if item == "pocion" else max(20, int(maximo * .25))
