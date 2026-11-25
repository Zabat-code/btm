# Face crops from the existing character art; no new identities or party rules.
init 1215 python:
    RETRATOS_GRUPO={pid:'images/sprites/retratos_grupo/'+pid+'.webp' for pid in ('prota','mira','dorian','theron','wren','elyra','sable')}
    def retrato_grupo_activo(pid):
        return RETRATOS_GRUPO.get(pid)
