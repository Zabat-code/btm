# Author-approved guard variants: presentation only; original NPC IDs survive.
init 1306 python:
    from guardias_plan import GUARDIAS as GUARDIAS_CIUDADELA_31, variante as guardias_variante_31, filtrar as guardias_filtrar_31
    GUARDIAS_ARTE_31 = {}
    for _gv in ('original_sin_arma','mujer','corpulento','mujer_bronceada','rubio_alto'):
        _gtag = 'guardia_variante_31_' + _gv
        GUARDIAS_ARTE_31[_gv] = _gtag
        renpy.image(_gtag, 'images/enemigos/guardias_ciudadela_20261031/soldado_ciudadela_' + _gv + '.webp')

    def guardias_aplican_nodo(nodo):
        return any(nodo in _g for _g in MAPAS_CIUDADELA.values())

    def guardias_sprite_nodo(nodo, pid, anterior):
        if pid not in GUARDIAS_CIUDADELA_31 or not guardias_aplican_nodo(nodo):
            return anterior
        if dev_placeholders_activados():
            return anterior
        return GUARDIAS_ARTE_31[guardias_variante_31(nodo, store.dia, store.bloque)]

    _guardias_imagen_anterior31 = imagen_interlocutor
    def imagen_interlocutor(pid):
        anterior = _guardias_imagen_anterior31(pid)
        return guardias_sprite_nodo(getattr(store,'current_node',None), pid, anterior)

    _guardias_visibles_anterior31 = npcs_visibles_nodo
    def npcs_visibles_nodo(nodo):
        anteriores = _guardias_visibles_anterior31(nodo)
        return guardias_filtrar_31(anteriores) if guardias_aplican_nodo(nodo) else anteriores

    _guardias_adicionales_anterior31 = ciudadela_personas_adicionales
    def ciudadela_personas_adicionales(nodo):
        anteriores = _guardias_adicionales_anterior31(nodo)
        if not guardias_aplican_nodo(nodo):
            return anteriores
        ocupado = any(p in GUARDIAS_CIUDADELA_31 for p in npcs_visibles_nodo(nodo))
        return guardias_filtrar_31(anteriores, ocupado=ocupado)

translate english strings:
    old "Desde la muralla sube por la puerta de las montañas y la ladera hasta el paso; gira al este y luego al norte al campamento. Acampa y espera la caravana; también puedes denunciarlo a la guardia del Coliseo."
    new "From the city wall, head through the mountain gate and up the slope to the pass; turn east, then north to the camp. Camp there and wait for the caravan; you can also report him to the Coliseum guard."

    old "El guardia detiene a Ren, le retira la peluca y le ata las manos. No ofrece resistencia."
    new "The guard stops Ren, removes his wig, and binds his hands. He offers no resistance."
