# Los avisos del encuentro usan su panel; los del mundo conservan notify.
init python:
    _notificacion_fuera_combate = config.notify

    def notificacion_contextual(message):
        b = getattr(store, "combate_actual", None)
        if b is not None and renpy.get_screen("battle_hud"):
            renpy.hide_screen("notify")
            b.aviso = str(message)
            b.aviso_version = getattr(b, "aviso_version", 0) + 1
            renpy.restart_interaction()
        else:
            _notificacion_fuera_combate(message)

    def limpiar_aviso_combate(b, version):
        # Un temporizador viejo no puede borrar un aviso más reciente ni otro combate.
        if store.combate_actual is b and getattr(b, "aviso_version", 0) == version:
            b.aviso = ""
            renpy.restart_interaction()

    config.notify = notificacion_contextual
