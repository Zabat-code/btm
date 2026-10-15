# renpy
# BRAVIESTALE — 05_niveles.rpy
# Nivel compartido del grupo + stats del protagonista.

init python:
    STAT_ATTRS = {
        "fue": "fuerza", "def": "defensa", "agi": "agilidad",
        "vit": "vitalidad", "int": "intelecto", "sab": "sabiduria",
        "per": "percepcion", "sue": "suerte", "car": "carisma",
        "vol": "voluntad",
    }

    def exp_requerida(niv):
        niv = max(1, min(int(niv), LEVEL_MAX))
        return int(50 + 22 * (niv ** 1.55))

    def ganar_exp(cantidad):
        if store.nivel >= LEVEL_MAX:
            store.nivel = LEVEL_MAX
            store.exp_actual = 0
            return False
        cantidad = max(0, int(cantidad))
        cantidad = int(cantidad * getattr(store, "exp_multiplicador", 1.0))
        store.exp_actual += cantidad
        subio = False
        while store.nivel < LEVEL_MAX and store.exp_actual >= exp_requerida(store.nivel):
            store.exp_actual -= exp_requerida(store.nivel)
            store.nivel += 1
            store.puntos_stat += 1
            subio = True
            _msgs = revisar_desbloqueos_nivel(store.nivel) if "revisar_desbloqueos_nivel" in globals() else []
            _txt = "¡El grupo subió a nivel %d!" % store.nivel
            if _msgs:
                _txt += " " + " / ".join(_msgs[:2])
            renpy.notify(_txt)
        if store.nivel >= LEVEL_MAX:
            store.nivel = LEVEL_MAX
            store.exp_actual = 0
        return subio

    def repartir_punto(stat):
        if store.puntos_stat <= 0:
            return False
        attr = STAT_ATTRS.get(stat)
        if attr is None:
            return False
        valor = getattr(store, attr)
        valor_total = stat_prota(stat, incluir_arma=False)
        if valor_total >= STAT_MAX:
            return False
        setattr(store, attr, min(STAT_MAX, valor + 1))
        store.puntos_stat -= 1
        return True

    def cumple_stat(stat, minimo):
        attr = STAT_ATTRS.get(stat, stat)
        return valor_stat(stat) >= int(minimo)

    def valor_stat(stat):
        attr = STAT_ATTRS.get(stat, stat)
        codigo = stat if stat in STAT_ATTRS else next((k for k, v in STAT_ATTRS.items() if v == stat), None)
        return stat_prota(codigo, incluir_arma=False) if codigo else getattr(store, attr, 0)
