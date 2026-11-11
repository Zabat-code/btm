# Repair the old initial flag; preserve real endings and every actual death.
init 1992 python:
    from wren_estado_inicial import updates as wrn_initial_updates
    _wrn_previous_ensure = asegurar_estado_progreso
    def asegurar_estado_progreso():
        result = _wrn_previous_ensure()
        change = wrn_initial_updates(flags, arc_stage, campana_escenas, campana_vivo("ralf"))
        if change:
            flags.update(change)
        return result

    def wrn_recipe_available(nodo):
        return (nodo == "rov_casa_wren" and campana_disponible("wren")
                and campana_vivo("ralf") and flags.get("ralf_vivo") is True
                and flags.get("ralf_traslado_rovena") is True
                and not flags.get("wren_medicina_preparada")
                and esencia_disponible_wren() > 0)

    _wrn_previous_actions = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        rows = list(_wrn_previous_actions(nodo))
        if wrn_recipe_available(nodo):
            rows.append(("Wren · Preparar la medicina de Ralf", "campana_wren_preparar_medicina"))
        return rows

label campana_wren_preparar_medicina:
    if not wrn_recipe_available(current_node):
        return
    call wren_preparar_medicina
    return
