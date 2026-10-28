# Regla común para encuentros aleatorios; no modifica batallas del guion.
init 900 python:
    _formaciones_ciudadela_anterior = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        enemigos = _formaciones_ciudadela_anterior(zona)
        if not enemigos or not (store.flags.get("llegada_ciudadela") or campana_activa()):
            return enemigos
        # Jefes y parejas de roca reforzadas son las excepciones expresas.
        if any(getattr(e,"es_jefe",False) or getattr(e,"resistencia_roca",False) for e in enemigos):
            return enemigos
        originales = tuple(enemigos)
        while len(enemigos) < 3:
            modelo = renpy.random.choice(originales)
            eid = getattr(modelo,"db_id",None)
            if eid not in ENEMIGOS_DB:
                return enemigos
            nuevo = crear_enemigo_db(eid, modelo.nivel)
            if getattr(modelo,"elite_bosque",False):
                reforzar_elite_bosque(nuevo)
            enemigos.append(nuevo)
        return enemigos
