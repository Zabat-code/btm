# Reacciones del objetivo: esquiva, impacto normal y crítico.
init 150 python:
    import math as _math_reaccion

    def registrar_reaccion(objetivo, tipo):
        objetivo.reaccion_tipo = tipo
        objetivo.reaccion_inicio = renpy.display.core.get_time()
        renpy.restart_interaction()

    def reaccion_activa(objetivo):
        return renpy.display.core.get_time() - getattr(objetivo, "reaccion_inicio", -100) < .24

    def animar_reaccion(trans, st, at, objetivo):
        tiempo = renpy.display.core.get_time() - getattr(objetivo, "reaccion_inicio", -100)
        tipo = getattr(objetivo, "reaccion_tipo", None)
        trans.xoffset = 0
        trans.yoffset = 0
        if 0 <= tiempo < .24:
            if tipo == "fallo":
                trans.xoffset = 26 * _math_reaccion.sin(tiempo / .24 * 2 * _math_reaccion.pi)
            elif tipo in ("normal", "critico"):
                intensidad = 14 if tipo == "critico" else 4
                trans.xoffset = intensidad * _math_reaccion.sin(tiempo * 110) * (1 - tiempo / .24)
                trans.yoffset = intensidad * .35 * _math_reaccion.sin(tiempo * 140) * (1 - tiempo / .24)
            return .016
        return .05

    def transform_reaccion(objetivo):
        return Transform(function=renpy.curry(animar_reaccion)(objetivo=objetivo))

    _recibir_dano_reaccion_base = Combatiente.recibir_dano
    def recibir_dano_reaccion(self, dano, atacante=None):
        critico = getattr(self, "impacto_critico", False)
        self.impacto_critico = False
        if dano <= 0:
            self.dano_flotante = 0
            registrar_reaccion(self, "fallo")
            return 0
        real = _recibir_dano_reaccion_base(self, dano, atacante)
        if real > 0:
            registrar_reaccion(self, "critico" if critico else "normal")
        return real
    Combatiente.recibir_dano = recibir_dano_reaccion

init 160 python:
    for _pid in COMPOSICION_GESTOS:
        for _alias, _gesto in (("enojada", "enojado"), ("enojado", "enojado"), ("sorprendida", "sorprendido"), ("sorprendido", "sorprendido")):
            renpy.image(_pid + " " + _alias, expresion_compuesta(_pid, _gesto))
