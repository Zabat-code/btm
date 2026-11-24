# A08: location/background correspondence only, not approval of sprite finish.
# Reuse this node's existing medical/apothecary interior. No PNG is replaced,
# no deity/rank is named, no global city background or node ID is changed.
init 999 python:
    _fdbg_asset_31 = 'images/bg/ciudades_20261011/lum_boticaria-dia-v1.webp'
    _fdbg_tag_31 = 'bg_lum_boticaria_interior_20261031'
    if not renpy.loadable(_fdbg_asset_31):
        raise Exception('Missing existing Lumensia apothecary interior: '+_fdbg_asset_31)
    renpy.image(_fdbg_tag_31,Transform(_fdbg_asset_31,xysize=(1280,720)))
    def _fdbg_apply_31():
        entries=[m.get('lum_boticaria') for m in (NODOS,CAMPANA_MUNDO['nodos'])]
        # Do not overwrite a later deliberate non-generic assignment.
        if any(e and e.get('bg') not in ('bg_lumenia',_fdbg_tag_31,None) for e in entries):
            return
        for entry in entries:
            if entry and entry.get('bg') in ('bg_lumenia',_fdbg_tag_31):
                entry['bg']=_fdbg_tag_31

    def _fdbg_loaded_31():
        _fdbg_apply_31()
        # Restore only the old generic world backdrop at this specific node.
        # Keep story/CG screens and all other city backgrounds untouched.
        if (getattr(store,'current_node',None)=='lum_boticaria'
                and NODOS.get('lum_boticaria',{}).get('bg')==_fdbg_tag_31
                and renpy.get_screen('nodo_screen')
                and renpy.showing('bg_lumenia')):
            renpy.hide('bg_lumenia')
            renpy.show(_fdbg_tag_31,zorder=-100)

    _fdbg_apply_31()
    config.after_load_callbacks.append(_fdbg_loaded_31)
    # A single existing day image uses the game's existing ambiente night
    # treatment. It is not represented as a newly painted night variant.
