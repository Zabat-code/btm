# Requisito autoral 2026-11-03: alternancia de boca por NPC y expresión.
# Registro opt-in y conservador: hasta que una variante sea revisada e
# integrada, se conserva exactamente el sprite original.

default npc_boca_hablante = None

init 610 python:
    from btm_npc_bocas import seleccionar_variante as _seleccionar_boca_npc

    # No se promocionan los pilotos rechazados. Las entradas se añadirán solo
    # con PNG alineado, revisado y probado; no hay fallback a otra identidad.
    NPC_BOCAS_VARIANTES = {}
    NPC_BOCAS_IDENTIDADES = (
        "mira", "dorian", "theron", "wren", "elyra", "sable", "bram",
    )

    def imagen_boca_npc(pid, imagen):
        hablando = getattr(store, "npc_boca_hablante", None) == pid
        resultado = _seleccionar_boca_npc(pid, imagen, hablando, NPC_BOCAS_VARIANTES)
        # El piloto anterior de Mira se consulta solo después del registro
        # seguro; su propio flag también debe validar el recurso.
        if resultado == imagen and "imagen_mira_piloto" in globals():
            resultado = imagen_mira_piloto(pid, imagen)
        return resultado

    def activar_boca_npc(pid):
        store.npc_boca_hablante = pid

    def resetear_boca_npc():
        store.npc_boca_hablante = None
