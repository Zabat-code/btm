# A26d: correspondencia de dos nodos de Ballenar con interiores YA existentes.
# No arte nuevo, BG global, cambio de historia ni aprobación artística.
init 999 python:
    _ncbbg_nodes={
        'bal_herreria':('bg_bal_herreria_interior_20261101','images/bg/ciudades_20261011/bal_herreria-dia-v1.webp'),
        'bal_registro':('bg_bal_registro_interior_20261101','images/bg/ciudades_20261011/bal_registro-dia-v1.webp'),
        'bal_consejo':('bg_bal_consejo_interior_20261101','images/bg/ciudades_20261011/bal_consejo-dia-v1.webp'),
    }
    for _ncbbg_node,(_ncbbg_tag,_ncbbg_file) in _ncbbg_nodes.items():
        if not renpy.loadable(_ncbbg_file):raise Exception('Falta interior existente de Ballenar: '+_ncbbg_file)
        renpy.image(_ncbbg_tag,Transform(_ncbbg_file,xysize=(1280,720)))
    def _ncbbg_apply():
        for node,(tag,asset) in _ncbbg_nodes.items():
            entries=[mapping.get(node) for mapping in (NODOS,CAMPANA_MUNDO['nodos'])]
            if any(entry and entry.get('bg') not in ('bg_puerto_ballenar',tag,None) for entry in entries):continue
            for entry in entries:
                if entry and entry.get('bg') in ('bg_puerto_ballenar',tag):entry['bg']=tag
    def _ncbbg_loaded():
        _ncbbg_apply()
        node=getattr(store,'current_node',None)
        if node not in _ncbbg_nodes:return
        tag=_ncbbg_nodes[node][0]
        if NODOS.get(node,{}).get('bg')==tag and renpy.get_screen('nodo_screen') and renpy.showing('bg_puerto_ballenar'):
            renpy.hide('bg_puerto_ballenar');renpy.show(tag,zorder=-100)
    _ncbbg_apply()
    config.after_load_callbacks.append(_ncbbg_loaded)
# Recursos de día reutilizados. No se certifica una nueva variante nocturna.
