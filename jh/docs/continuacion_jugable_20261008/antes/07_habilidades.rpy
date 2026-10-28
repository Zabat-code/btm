# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 07_habilidades.rpy
#  Habilidades especiales de compañeros según afinidad
# ════════════════════════════════════════════════════════════════

init python:
    def usar_habilidad(pid):
        nivel_af = umbral_afinidad(pid)
        if nivel_af == "bloqueada":
            return False, "Afinidad insuficiente."

        if pid == "theron":
            if nivel_af == "basica":
                return True, "Theron analiza al enemigo. Revela su tipo elemental."
            else:
                return True, "Theron analiza a fondo. Revela tipo y debilidad de arma."

        elif pid == "dorian":
            if nivel_af == "basica":
                return True, "Dorian se interpone. Absorbe gran parte del daño."
            else:
                return True, "Dorian protege al grupo por 2 turnos."

        elif pid == "sable":
            if nivel_af == "basica":
                return True, "Sable entra en frenesí. Crítico aumentado."
            else:
                return True, "Frenesí mayor. Crítico y duración aumentados."

        elif pid == "mira":
            if nivel_af == "basica":
                return True, "Mira crea una barrera. Defensa mágica del grupo aumenta."
            else:
                return True, "Barrera mayor. Defensa mágica aumentada por más turnos."

        elif pid == "wren":
            if nivel_af == "basica":
                return True, "Wren cura al grupo."
            else:
                return True, "Curación mayor. Más HP curado."

        elif pid == "elyra":
            if nivel_af == "basica":
                return True, "Elyra debilita a un enemigo."
            else:
                return True, "Debilitar a todos los enemigos."

        return False, "Sin habilidad."
