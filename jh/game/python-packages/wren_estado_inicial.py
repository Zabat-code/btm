"""Versioned repair of the historical false initial Ralf flag, not resurrection."""
VERSION = 1

def updates(flags, arcs, scenes, alive):
    version = flags.get("ralf_initial_state_version", 0)
    if not isinstance(version, int) or version >= VERSION:
        return {}
    result = {"ralf_initial_state_version": VERSION}
    explicit_ending = (not alive or flags.get("ralf_muerto") is True
                       or flags.get("arco_wren_completado") is True
                       or arcs.get("wren", 0) >= 4
                       or flags.get("ralf_destino_arco") in ("descanso", "vida")
                       or "wren_final" in scenes)
    if explicit_ending:
        return result
    if flags.get("ralf_vivo") is False:
        result["ralf_vivo"] = True
        result["ralf_legacy_initial_false_repaired"] = True
        if ("barco_obtenido" in scenes
                and (flags.get("wren_reclutada") or flags.get("wren_reclutado"))
                and not flags.get("ralf_traslado_rovena")):
            result["ralf_traslado_rovena"] = True
    return result
