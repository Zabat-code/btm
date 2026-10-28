# Presentation-only battle controls. Damage, MP and CTB rules are unchanged.
default persistent.ritmo_rituales_previo = 'completa'

init 1210 python:
    import builtins as _controles_types
    HISTORIAL_COMBATE_LIMITE = 100

    def historial_mensajes_combate(b):
        data = b.__dict__
        history = data.get('_mensajes_historial')
        if not isinstance(history, _controles_types.list):
            history = []
            actual = data.get('mensaje', '')
            if isinstance(actual, str) and actual:
                history.append(actual)
            data['_mensajes_historial'] = history
        index = data.get('_mensaje_indice', len(history)-1)
        if not isinstance(index, int):
            index = len(history)-1
        data['_mensaje_indice'] = max(0, min(index, len(history)-1))
        return history

    def _mensaje_combate_get(b):
        # Keep the original field name compatible with existing battle objects.
        return b.__dict__.get('mensaje', '')

    def _mensaje_combate_set(b, value):
        history = historial_mensajes_combate(b)
        b.__dict__['mensaje'] = value
        if isinstance(value, str) and value:
            history.append(value)
            if len(history) > HISTORIAL_COMBATE_LIMITE:
                del history[:-HISTORIAL_COMBATE_LIMITE]
        b.__dict__['_mensaje_indice'] = max(0, len(history)-1)

    BattleState.mensaje = property(_mensaje_combate_get, _mensaje_combate_set)

    def mensaje_visible_combate(b):
        history = historial_mensajes_combate(b)
        return history[b.__dict__['_mensaje_indice']] if history else (b.mensaje or ayuda_idioma('Elige tu próxima acción.','Choose your next action.'))

    def mover_historial_combate(b, paso):
        history = historial_mensajes_combate(b)
        b.__dict__['_mensaje_indice'] = max(0, min(len(history)-1, b.__dict__['_mensaje_indice']+paso))
        renpy.restart_interaction()

    def mensaje_actual_combate(b):
        history = historial_mensajes_combate(b)
        b.__dict__['_mensaje_indice'] = max(0, len(history)-1)
        renpy.restart_interaction()

    def historial_combate_disponible(b):
        return bool(b and b.turno in b.heroes and not getattr(b,'auto',False)
            and store.ritual_actor_activo is None and not store.combo_actores_activos)

    _mensajes_consumir_turno = consumir_turno
    def consumir_turno(actor, accion):
        result = _mensajes_consumir_turno(actor, accion)
        b = store.combate_actual
        if b:
            history = historial_mensajes_combate(b)
            b.__dict__['_mensaje_indice'] = max(0, len(history)-1)
        return result

    def alternar_animaciones_combate():
        current = persistent.ritmo_rituales
        if current == 'instantanea':
            previous = persistent.ritmo_rituales_previo
            persistent.ritmo_rituales = previous if previous in ('completa','rapida') else 'completa'
        else:
            persistent.ritmo_rituales_previo = current if current in ('completa','rapida') else 'completa'
            persistent.ritmo_rituales = 'instantanea'
        renpy.restart_interaction()

    if 'herramientas_turno_combate' not in config.overlay_screens:
        config.overlay_screens.append('herramientas_turno_combate')

screen herramientas_turno_combate():
    # Above command/target modals; below full game menus and the general quick bar.
    zorder 45
    style_prefix 'combate_don'
    if not main_menu and combate_actual is not None and renpy.get_screen('battle_hud'):
        $ _hb = combate_actual
        textbutton (ayuda_idioma('Animaciones: no','Animations: off') if persistent.ritmo_rituales == 'instantanea' else ayuda_idioma('Animaciones: sí','Animations: on')):
            id 'animaciones-alternar'
            xpos 1090 ypos 18 xsize 160 ysize 36
            text_size 13 text_xalign .5
            background marco_combate_don(160,36,'boton')
            hover_background marco_combate_don(160,36,'activo')
            action Function(alternar_animaciones_combate)
            sensitive (ritual_actor_activo is None and not combo_actores_activos)
        if historial_combate_disponible(_hb):
            $ _h = historial_mensajes_combate(_hb)
            $ _hi = _hb.__dict__['_mensaje_indice']
            hbox:
                xpos 1064 ypos 80 spacing 5
                textbutton '<':
                    id 'mensaje-anterior'
                    xsize 26 ysize 24 padding (0,0)
                    text_size 16 text_xalign .5
                    sensitive _hi > 0
                    action Function(mover_historial_combate,_hb,-1)
                textbutton '>':
                    id 'mensaje-siguiente'
                    xsize 26 ysize 24 padding (0,0)
                    text_size 16 text_xalign .5
                    sensitive _hi < len(_h)-1
                    action Function(mover_historial_combate,_hb,1)
                textbutton ayuda_idioma('Actual','Latest'):
                    id 'mensaje-actual'
                    xsize 62 ysize 24 padding (0,0)
                    text_size 12 text_xalign .5
                    sensitive _hi < len(_h)-1
                    action Function(mensaje_actual_combate,_hb)
                text ('%d/%d' % (_hi+1,len(_h))) size 12 color '#d8c39a' yalign .5
