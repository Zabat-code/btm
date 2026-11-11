# Propuesta12: explicación diferida al mundo libre, nunca desde un reclutamiento.
init 1948 python:
    import builtins as _rt_bt
    from retaguardia_plan import formacion as _rt_formacion, LINEAS_ES as RT_LINEAS_ES

    def retaguardia_contexto():
        activos = getattr(store, 'party_activa', None)
        reserva = getattr(store, 'party_reserva', None)
        if not isinstance(activos, (_rt_bt.list, _rt_bt.tuple)) or not isinstance(reserva, (_rt_bt.list, _rt_bt.tuple)):
            return None
        bloqueada = bool(store.combate_actual is not None or asalto_en_curso())
        if campana_activa() and CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa, {}).get(store.current_node):
            bloqueada = True
        roster = tuple(p for p in tuple(store.party_activa) + tuple(store.party_reserva) if isinstance(p, str) and p in ARQUETIPOS and p != 'prota')
        disponibles = {pid for pid in roster if campana_disponible(pid) and not store.caidos.get(pid, 0) and store.recursos_party.get(pid, {}).get('hp', 1) > 0}
        return _rt_formacion(list(store.party_activa), list(store.party_reserva), disponibles,
            explicada=store.flags.get('retaguardia_explicada'), bloqueada=bloqueada)

label retaguardia_explicar_si_procede:
    if retaguardia_contexto() is None:
        return
    $ renpy.dynamic('sesion_conversacion', '_rt_voice', '_rt_text')
    $ sesion_conversacion = None
    $ flags['retaguardia_explicada'] = True
    $ limpiar_reparto()
    $ audio_dialogue_mode(True)
    $ _rt_text = RT_LINEAS_ES[0][1]
    "[_rt_text]"
    $ _rt_text = RT_LINEAS_ES[1][1]
    p "[_rt_text]"
    $ _rt_text = RT_LINEAS_ES[2][1]
    "[_rt_text]"
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return
