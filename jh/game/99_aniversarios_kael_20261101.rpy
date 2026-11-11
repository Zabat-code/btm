# P03a: reconocimiento anual, NO fiesta ni puerta de final.
default aniversarios_kael_estado = {}

init 1930 python:
    import builtins as _ak_bt
    from collections.abc import Mapping as _ak_Mapping
    from renpy.revertable import RevertableDict as _ak_RD, RevertableList as _ak_RL
    from aniversarios_kael import calendario as _ak_calendario, reconocer as _ak_reconocer

    def _ak_revertible(valor):
        if isinstance(valor, _ak_Mapping):
            return _ak_RD((k, _ak_revertible(v)) for k, v in valor.items())
        if isinstance(valor, (_ak_bt.list, _ak_bt.tuple, _ak_RL)):
            return _ak_RL(_ak_revertible(v) for v in valor)
        return valor

    def aniversario_calendario():
        return _ak_calendario(store.dia)

    def aniversario_actualizar():
        if getattr(renpy.context(), '_main_menu', False):
            return None
        if not hasattr(store, 'DIARIO_EVENTOS'):
            return None
        try:
            resultado = _ak_reconocer(getattr(store, 'aniversarios_kael_estado', {}), store.dia)
        except ValueError:
            # Reloj inválido: no reparar datos ajenos ni inventar una fecha.
            return None
        if not resultado['ok']:
            return resultado
        if resultado['estado'] != store.aniversarios_kael_estado:
            store.aniversarios_kael_estado = _ak_revertible(resultado['estado'])
        if resultado['aviso']:
            # Guardar primero el reconocimiento: restart_interaction no duplica.
            agregar_diario({'texto': resultado['aviso']['texto'], 'tipo': 'aniversario'})
        return resultado

    config.start_callbacks.append(aniversario_actualizar)
    config.after_load_callbacks.append(aniversario_actualizar)
    config.interact_callbacks.append(aniversario_actualizar)
    if 'aniversarios_kael_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS = tuple(BTM_PROGRESO_CAMPOS) + ('aniversarios_kael_estado',)
        BTM_PROGRESO_TIPOS['aniversarios_kael_estado'] = 'dict'
