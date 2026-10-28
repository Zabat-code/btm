# renpy
# BRAVIESTALE — mejoras permanentes por completar arcos.

init python:
    def arco_bonus(pid, clave):
        completo = store.flags.get("arco_%s_completado" % pid, False)
        if not completo:
            return 0.0
        tabla = {
            "dorian":{"proteccion":.15},
            "mira":{"cura":.15,"frio":.10},
            "wren":{"cura":.20,"mp":.10},
            "elyra":{"debuff":.15,"crit":.05},
            "sable":{"crit":.10,"evasion":.08},
            "theron":{"maquina":.15,"analisis":1.0},
        }
        return tabla.get(pid,{}).get(clave,0.0)
