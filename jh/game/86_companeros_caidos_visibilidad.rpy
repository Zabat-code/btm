# La salud persistente gobierna la presencia libre, no las escenas de historia.
init 1000 python:
    def companero_caido_exploracion(pid):
        if pid not in store.party_activa and pid not in store.party_reserva:
            return False
        return (store.caidos.get(pid,0) > 0 or
                store.recursos_party.get(pid,{}).get("hp",1) <= 0)

    _npc_visible_antes_caidos = npc_visible
    def npc_visible(npc):
        return not companero_caido_exploracion(npc) and _npc_visible_antes_caidos(npc)
