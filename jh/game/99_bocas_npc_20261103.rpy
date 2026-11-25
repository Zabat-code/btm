# Requisito autoral 2026-11-03: alternancia de boca por NPC y expresión.
# Registro opt-in y conservador: hasta que una variante sea revisada e
# integrada, se conserva exactamente el sprite original.

default npc_boca_hablante = None

init 610 python:
    from btm_npc_bocas import seleccionar_variante as _seleccionar_boca_npc

    # No se promocionan los pilotos rechazados. Las entradas se añadirán solo
    # con PNG alineado, revisado y probado; no hay fallback a otra identidad.
    # Cada entrada mapea (personaje, expresion) -> nombre de imagen de boca.
    NPC_BOCAS_VARIANTES = {
        ("dorian", "neutral"): "expresiones_abiertas_piloto dorian neutral_boca_abierta",
        ("theron", "neutral"): "expresiones_abiertas_piloto theron neutral_boca_abierta",
        ("wren", "neutral"): "expresiones_abiertas_piloto wren neutral_boca_abierta",
        ("elyra", "neutral"): "expresiones_abiertas_piloto elyra neutral_boca_abierta",
        ("sable", "neutral"): "expresiones_abiertas_piloto sable neutral_boca_abierta",
        ("bram", "neutral"): "expresiones_abiertas_piloto bram neutral_boca_abierta",
    }
    NPC_BOCAS_IDENTIDADES = (
        "mira", "dorian", "theron", "wren", "elyra", "sable", "bram",
    )

    def imagen_boca_npc(pid, imagen):
        hablando = getattr(store, "npc_boca_hablante", None) == pid
        resultado = _seleccionar_boca_npc(pid, imagen, hablando, NPC_BOCAS_VARIANTES)
        # Las variantes del piloto viven en disco pero no están registradas como
        # imagen: sin esta comprobación Ren'Py dibuja su marcador de imagen
        # ausente (la cajita negra) en lugar del personaje. Hasta que una boca
        # esté revisada e instalada, se conserva el sprite original.
        if resultado != imagen and not renpy.has_image(resultado, exact=True):
            resultado = imagen
        # El piloto anterior de Mira se consulta solo después del registro
        # seguro; su propio flag también debe validar el recurso.
        if resultado == imagen and "imagen_mira_piloto" in globals():
            resultado = imagen_mira_piloto(pid, imagen)
        return resultado

    def activar_boca_npc(pid):
        store.npc_boca_hablante = pid

    def resetear_boca_npc():
        store.npc_boca_hablante = None
