# Sistema global de emergencia por KO de Kael y reglas de wipe (preparación 1.9).
# Kael KO: temporizador de emergencia; expira a misma tanda +2 días sin revivir = game over.
# Wipe: todos los héroes a 0 HP en batalla = game over (ya cubierto por combate).
# Kael KO con algún compañero vivo/sobreviviente = emergencia, no game over inmediato.

default kael_ko_emergencia = None

init 995 python:
    BLOQUES_TANDA = ("mañana", "tarde", "noche")
    KAEL_PORTAVOZ_ORDEN = ("mira", "dorian", "wren", "theron", "sable", "elyra")

    def _bloque_indice(b):
        try:
            return BLOQUES_TANDA.index(b)
        except Exception:
            return 0

    def _tanda_valor(dia, bloque):
        return int(dia or 1) * 10 + _bloque_indice(bloque or "mañana")

    def kael_emergencia_activa():
        # Activa si Kael está caído/revivible y hay plazo vigente, o si hay plazo pendiente.
        ko = bool(store.caidos.get("prota", 0)) or (asegurar_recursos("prota")[0].get("hp", 1) <= 0)
        return bool(store.kael_ko_emergencia) and ko

    def kael_emergencia_estado():
        return store.kael_ko_emergencia if isinstance(store.kael_ko_emergencia, dict) else None

    def kael_portavoz_disponible():
        for pid in KAEL_PORTAVOZ_ORDEN:
            if pid == "prota":
                continue
            # Debe estar vivo/disponible en el grupo/roster conocido.
            datos, hm, mm = asegurar_recursos(pid)
            if datos.get("hp", 0) <= 0 or store.caidos.get(pid, 0):
                continue
            if pid in getattr(store, "party_activa", []) or pid in getattr(store, "party_reserva", []):
                return pid
            if store.flags.get(pid + "_reclutado") or store.flags.get(pid + "_reclutada") or store.flags.get(pid + "_disponible"):
                return pid
        return None

    def kael_ko_iniciar(causa="combate"):
        if not isinstance(store.kael_ko_emergencia, dict):
            store.kael_ko_emergencia = {}
        # No reiniciar si ya hay emergencia activa para la misma caída.
        if store.kael_ko_emergencia.get("activo"):
            return store.kael_ko_emergencia
        dia = getattr(store, "dia", getattr(store, "dia_ciudadela", 1)) or 1
        bloque = getattr(store, "bloque", "mañana") or "mañana"
        store.kael_ko_emergencia.update({
            "activo": True,
            "causa": causa,
            "inicio_dia": int(dia),
            "inicio_bloque": bloque,
            "limite_dia": int(dia) + 2,
            "limite_bloque": bloque,
        })
        return store.kael_ko_emergencia

    def kael_ko_limpiar(motivo="revivido"):
        store.kael_ko_emergencia = None
        if motivo == "revivido":
            store.flags.pop("kael_emergencia_vencida", None)

    def kael_ko_comprobar_vencimiento():
        est = kael_emergencia_estado()
        if not est or not est.get("activo"):
            # Si Kael ya no está caído, limpiar residuo.
            if not store.caidos.get("prota", 0) and asegurar_recursos("prota")[0].get("hp", 1) > 0:
                kael_ko_limpiar("estable")
            return False
        # Solo aplica si Kael sigue KO.
        ko = bool(store.caidos.get("prota", 0)) or (asegurar_recursos("prota")[0].get("hp", 1) <= 0)
        if not ko:
            kael_ko_limpiar("revivido")
            return False
        dia = getattr(store, "dia", getattr(store, "dia_ciudadela", 1)) or 1
        bloque = getattr(store, "bloque", "mañana") or "mañana"
        ahora = _tanda_valor(dia, bloque)
        limite = _tanda_valor(est.get("limite_dia", dia + 2), est.get("limite_bloque", bloque))
        if ahora > limite:
            store.flags["kael_emergencia_vencida"] = True
            return True
        return False

    def kael_ko_sincronizar():
        if "comprobar_muertes_definitivas_dificil" in globals():
            comprobar_muertes_definitivas_dificil()
        ko = bool(store.caidos.get("prota", 0)) or (asegurar_recursos("prota")[0].get("hp", 1) <= 0)
        if ko:
            kael_ko_iniciar()
            return kael_ko_comprobar_vencimiento()
        kael_ko_limpiar("estable")
        return False

    def kael_emergencia_puede_aceptar_misiones():
        kael_ko_sincronizar()
        return not kael_emergencia_activa()

    def kael_emergencia_puede_entrar_forja():
        kael_ko_sincronizar()
        return not kael_emergencia_activa()

    # Hooks de tiempo: comprobar vencimiento al avanzar tanda.
    _kael_avanzar_bloque = avanzar_bloque
    def avanzar_bloque():
        res = _kael_avanzar_bloque()
        if "comprobar_muertes_definitivas_dificil" in globals():
            comprobar_muertes_definitivas_dificil()
        if kael_ko_sincronizar():
            renpy.jump("kael_emergencia_game_over")
        return res

    _kael_avanzar_hasta_manana = avanzar_hasta_manana
    def avanzar_hasta_manana():
        res = _kael_avanzar_hasta_manana()
        if "comprobar_muertes_definitivas_dificil" in globals():
            comprobar_muertes_definitivas_dificil()
        if kael_ko_sincronizar():
            renpy.jump("kael_emergencia_game_over")
        return res

    config.after_default_callbacks.append(kael_ko_sincronizar)
    config.after_load_callbacks.append(kael_ko_sincronizar)
    config.interact_callbacks.append(kael_ko_sincronizar)

label kael_emergencia_game_over:
    scene black
    "Kael no recibió ayuda a tiempo."
    "La emergencia terminó en pérdida definitiva."
    jump game_over
