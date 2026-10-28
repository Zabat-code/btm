# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 06_afinidad.rpy
#  Afinidad 0-100, umbrales, romance, heartbreak
# ════════════════════════════════════════════════════════════════

init python:
    def modificar_afinidad(pid, delta):
        afinidad[pid] = max(0, min(100, afinidad.get(pid, 0) + delta))
        return afinidad[pid]

    def umbral_afinidad(pid):
        a = afinidad.get(pid, 0)
        if a < 25:
            return "bloqueada"
        elif a < 50:
            return "basica"
        elif a < 75:
            return "mejorada"
        else:
            return "fuerte"

    def puede_romance(pid):
        if afinidad.get(pid, 0) < 80:
            return False
        if pid not in party_activa:
            return False
        return True

    def iniciar_romance(pid):
        if not puede_romance(pid):
            return False
        if pid == "wren":
            for otro, estado in romance_state.items():
                if otro != pid and estado == "pareja":
                    return False
        romance_state[pid] = "pareja"
        return True

    def romper_romance(pid):
        romance_state[pid] = "roto"
        heartbroken[pid] = True
        if afinidad.get(pid, 0) > 75:
            afinidad[pid] = 75

    def poliamor_mira_elyra():
        if romance_state.get("mira") == "pareja" and romance_state.get("elyra") == "pareja":
            return True
        return False

    def poliamor_fallido():
        parejas = [p for p, e in romance_state.items() if e == "pareja"]
        if len(parejas) >= 3:
            for p in parejas:
                if p == "mira":
                    romance_state["mira"] = "roto"
                elif p == "wren":
                    romance_state["wren"] = "roto"
                elif p == "sable":
                    romance_state["sable"] = "roto"
            return True
        return False
