# A26b: existing node-specific interiors, not newly generated/approved art.
# Do not replace deliberate later assignments or touch any other city/CG.
init 999 python:
    _nclbg_nodes={
        'lum_archivo':('bg_lum_archivo_interior_20261101','images/bg/ciudades_20261011/lum_archivo-dia-v1.webp'),
        'lum_taberna':('bg_lum_taberna_interior_20261101','images/bg/ciudades_20261011/lum_taberna-dia-v1.webp'),
        'lum_posada':('bg_lum_posada_interior_20261101','images/bg/ciudades_20261011/lum_posada-dia-v1.webp'),
    }
    for _nclbg_node,(_nclbg_tag,_nclbg_file) in _nclbg_nodes.items():
        if not renpy.loadable(_nclbg_file):raise Exception('Missing existing Lumensia interior: '+_nclbg_file)
        renpy.image(_nclbg_tag,Transform(_nclbg_file,xysize=(1280,720)))
    def _nclbg_apply():
        for node,(tag,asset) in _nclbg_nodes.items():
            entries=[mapping.get(node) for mapping in (NODOS,CAMPANA_MUNDO['nodos'])]
            if any(entry and entry.get('bg') not in ('bg_lumenia',tag,None) for entry in entries):continue
            for entry in entries:
                if entry and entry.get('bg') in ('bg_lumenia',tag):entry['bg']=tag
    def _nclbg_loaded():
        _nclbg_apply()
        node=getattr(store,'current_node',None)
        if node not in _nclbg_nodes:return
        tag=_nclbg_nodes[node][0]
        if NODOS.get(node,{}).get('bg')==tag and renpy.get_screen('nodo_screen') and renpy.showing('bg_lumenia'):
            renpy.hide('bg_lumenia');renpy.show(tag,zorder=-100)
    _nclbg_apply()
    config.after_load_callbacks.append(_nclbg_loaded)
# Existing day images use existing ambient treatment; no painted night variant claimed.
