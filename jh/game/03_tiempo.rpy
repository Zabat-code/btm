# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 03_tiempo.rpy
#  Horarios, nodos por NPC, avance de bloque
# ════════════════════════════════════════════════════════════════

init python:
    HORARIOS = {
        "irene": ["mañana", "tarde", "noche"],
        "bram":     ["mañana", "tarde", "noche"],
        "greta":    ["mañana", "noche"],
        "aldric":   ["mañana", "tarde", "noche"],
        "perrin":   ["mañana", "tarde"],
        "lia":      ["mañana", "tarde"],
        "ysolda":   ["mañana", "tarde", "noche"],
        "miranda":  ["mañana", "tarde", "noche"],
        "mira":     ["mañana", "tarde", "noche"],
        "dorian":   ["mañana", "tarde", "noche"],
        "soldado":  ["mañana", "tarde"],
        "granjero": ["mañana", "tarde"],
        "hector":   ["mañana", "tarde", "noche"],
        "tomas":    ["mañana", "tarde", "noche"],
        "nadia":    ["mañana", "tarde", "noche"],
        "elric":    ["mañana", "tarde"],
        "forastero":["mañana", "tarde"],
        "thrain":    ["mañana", "tarde"],
        "lyanwe":    ["mañana", "tarde"],
        "old_nessa": ["mañana", "tarde"],
        "tobbin":    ["tarde", "noche"],
        "marta":     ["tarde", "noche"],
        "theron":    ["mañana", "tarde"],
        "wren":      ["mañana", "tarde"],
        "elyra":     ["tarde", "noche"],
        "sable":     ["mañana", "tarde", "noche"],
        "sacerdote_ciudadela": ["mañana", "tarde"],
        "greg": ["mañana", "tarde"],
        "occam": ["mañana", "tarde", "noche"],
        "gorrak":   ["tarde", "noche"],
    }

    NODOS_POR_NPC = {
        "irene": "gremio",
        "bram":     "forja",
        "greta":    "plaza",
        "elric":    "plaza",
        "forastero":"plaza",
        "aldric":   "escuela",
        "perrin":   "escuela",
        "lia":      "escuela",
        "ysolda":   "templo",
        "miranda":  "boticaria",
        "mira":     "casa_mira",
        "dorian":   "casa_dorian",
        "tomas":    "casa_dorian",
        "hector":   "casa_dorian",
        "nadia":    "casa_dorian",
        "soldado":  "claro_entrenamiento",
        "granjero": "huerto",
        "thrain":    "herreria_thrain",
        "lyanwe":    "biblioteca",
        "old_nessa": "botica_old_nessa",
        "tobbin":    "taberna_marta",
        "marta":     "taberna_marta",
        "theron":    "biblioteca",
        "wren":      "gremio",
        "elyra":     "templo_refugio",
        "sable":     "taberna_marta",
        "sacerdote_ciudadela": "templo_refugio",
        "greg": "gremio",
        "occam": "monasterio_eruditos",
        "gorrak": "coliseo",
    }

    def avanzar_bloque():
        """Avanza una tanda sin forzar historia: mañana → tarde → noche → mañana."""
        if store.bloque == "mañana":
            store.bloque = "tarde"
        elif store.bloque == "tarde":
            store.bloque = "noche"
        else:
            store.bloque = "mañana"
            store.dia += 1
        actualizar_fatiga()
        return store.bloque

    def npc_visible(npc):
        if npc == "forastero":
            return not store.flags.get("forastero_partio", False)
        if npc == "hector":
            return not store.flags.get("ataque_aldea", False) and (store.dia < 2 or (store.dia == 2 and store.bloque == "mañana"))
        if npc == "dorian":
            if store.flags.get("llegada_ciudadela", False) and store.flags.get("dorian_perdido", False) and not store.flags.get("dorian_recuperado", False):
                return False
            if store.flags.get("dorian_recuperado", False) and not store.flags.get("llegada_ciudadela", False):
                return False
        # Las tandas vuelven a formar parte de la vida del mundo.
        # Un NPC solo aparece si trabaja/descansa en esta franja, salvo escenas narrativas.
        return store.bloque in HORARIOS.get(npc, ["mañana", "tarde", "noche"])

    def nodo_de_npc(npc):
        # Ciudadela: horarios propios para que el refugio y la ciudad tengan vida.
        _ciudadela = getattr(store, "flags", {}).get("llegada_ciudadela", False) or str(getattr(store, "current_node", "")).startswith(("ciudadela", "puertas_", "templo_refugio", "gremio", "herreria_thrain", "biblioteca", "botica_old_nessa", "taberna_marta", "barrio_refugiados", "coliseo", "muralla", "avenida_principal", "distrito_artesanal", "monasterio_eruditos", "muelle_ciudadela", "camino_exterior_ciudadela"))
        if _ciudadela:
            if npc == "theron":
                return "biblioteca" if store.bloque == "mañana" or not store.flags.get("acceso_monasterio") else "monasterio_eruditos"
            if npc == "soldado":
                return "coliseo" if store.bloque == "tarde" else "muralla"
            if npc == "sable":
                return {"mañana":"coliseo", "tarde":"gremio", "noche":"taberna_marta"}[store.bloque]
            if npc in ("perrin", "lia"):
                return "ciudadela_plaza"
            if npc == "ysolda":
                return "barrio_refugiados"
            if npc == "bram":
                if store.flags.get("bram_trabajo_thrain", False):
                    return "barrio_refugiados" if store.bloque == "noche" else "herreria_thrain"
                return "barrio_refugiados"
            if npc == "mira":
                return "barrio_refugiados" if store.bloque == "mañana" else "templo_refugio"
            if npc == "dorian":
                if store.bloque == "mañana":
                    return "ciudadela_plaza"
                if store.bloque == "tarde":
                    return "barrio_refugiados"
                return "taberna_marta"
            if npc == "elyra":
                return "muralla"
            if npc == "sacerdote_ciudadela":
                return "templo_refugio"

        # Aldenbrock y resto del mundo.
        if npc in ("aldric", "miranda") and store.bloque == "noche":
            return "casa_mira"
        if npc == "tomas" and store.flags.get("aldric_examen_aceptado", False) and not store.flags.get("tomas_examen_hecho", False) and store.dia >= store.flags.get("aldric_examen_dia", store.dia) and store.bloque in ("mañana", "tarde"):
            return "escuela"

        if npc == "ysolda" and store.bloque == "mañana":
            return "plaza"
        if npc == "tomas" and store.bloque == "tarde":
            return "huerto"
        if npc == "hector" and store.bloque == "tarde":
            return "huerto"
        if npc == "mira":
            return "boticaria" if store.bloque == "tarde" else "casa_mira"
        if npc == "dorian" and store.bloque == "mañana":
            return "casa_dorian"
        if npc == "nadia" and store.bloque == "tarde":
            return "huerto"
        return NODOS_POR_NPC.get(npc)

init python:
    def avanzar_hasta_manana():
        store.dia += 1
        store.bloque = "mañana"
        actualizar_fatiga()
        return store.bloque

    def dormir_una_tanda():
        """Todo descanso cuesta una tanda: nunca un día completo ni cero."""
        return avanzar_bloque()

    def nombre_tanda():
        return "Día %d — %s"%(store.dia,store.bloque.capitalize())
