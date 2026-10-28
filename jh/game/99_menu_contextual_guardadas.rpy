# Per-playthrough menu context and per-slot metadata. No global Don swapping.
init 1110 python:
    from functools import lru_cache as _menu_lru_cache
    from collections.abc import Mapping as _menu_mapping

    def _don_valido_ui(value):
        return value if isinstance(value,str) and value in COMBATE_PALETAS else None

    def json_contexto_guardada(data):
        data['btm_don'] = _don_valido_ui(getattr(store,'player_don',None))
        data['btm_nodo'] = getattr(store,'current_node',None)
        data['btm_context_version'] = 1
    config.save_json_callbacks.append(json_contexto_guardada)

    @_menu_lru_cache(maxsize=32)
    def _don_legacy_verificado(slotname,mtime):
        try:
            payload,signature=renpy.loadsave.location.load(slotname)
            # Keep the SDK trust policy; never prompt for a new signing key in UI.
            if renpy.savetoken.token_dir is not None and renpy.savetoken.signing_keys and not renpy.savetoken.verify_data(payload,signature):return False,None
            data=renpy.get_save_data(slotname)
            if not isinstance(data,_menu_mapping) or 'player_don' not in data:return False,None
            value=data['player_don']
            if value is None:return True,None
            don=_don_valido_ui(value)
            return don is not None,don
        except Exception:
            return False,None

    config.after_load_callbacks.append(_don_legacy_verificado.cache_clear)

    def _nombre_slot_contextual(slot,page=None):
        # Same page/folder/linear/callback contract as SDK 8.5.3 FileJson.
        pagina=FileCurrentPage() if page is None else page
        try:pagina=int(pagina)+persistent._file_folder*config.file_pages_per_folder
        except (ValueError,TypeError):pass
        if config.linear_saves_page_size is not None:
            try:return str((int(pagina)-1)*config.linear_saves_page_size+int(slot))
            except (ValueError,TypeError):pass
        if config.file_slotname_callback is not None:
            return config.file_slotname_callback(str(pagina),str(slot))
        return str(pagina)+'-'+str(slot)

    def _contexto_don_guardada(slot,page=None):
        if FileJson(slot,'btm_context_version',missing=None,page=page) is not None:
            return True,_don_valido_ui(FileJson(slot,'btm_don',empty=None,missing=None,page=page))
        if renpy.predicting():return False,None
        slotname=_nombre_slot_contextual(slot,page)
        mtime=renpy.slot_mtime(slotname)
        if mtime is None:return False,None
        return _don_legacy_verificado(slotname,mtime)

    def don_guardada(slot,page=None):
        return _contexto_don_guardada(slot,page)[1]

    def nombre_don_guardada(slot,page=None):
        registrado,don=_contexto_don_guardada(slot,page)
        if not registrado and FileLoadable(slot,page=page):
            return 'Gift unrecorded' if _preferences.language=='english' else 'Don sin registrar'
        if don is None:
            return 'No Gift' if _preferences.language=='english' else 'Sin Don'
        return localize_presentation(don.capitalize())

    def marco_guardada(slot, variante='boton'):
        return _marco_combate_cache(310,130,don_guardada(slot),variante)

    def color_guardada(slot):
        return COMBATE_PALETAS[don_guardada(slot)][1]

    def registrar_contexto_menu():
        if getattr(store,'main_menu',True):
            return
        visited=list(getattr(store,'nodos_visitados',[]) or [])
        current=getattr(store,'current_node',None)
        if current in NODOS and current not in visited:
            visited.append(current)
        nodes=[n for n in visited if n in NODOS]
        snapshot={'version':1,'nodes':nodes,'current':current}
        if getattr(persistent,'btm_ultimo_contexto_menu',None)!=snapshot:
            persistent.btm_ultimo_contexto_menu=snapshot
            renpy.save_persistent()
    config.interact_callbacks.append(registrar_contexto_menu)
    config.after_load_callbacks.append(registrar_contexto_menu)

    def fondos_ultimo_contexto():
        snapshot=getattr(persistent,'btm_ultimo_contexto_menu',None)
        nodes=snapshot.get('nodes',[]) if isinstance(snapshot,dict) else []
        backgrounds=[]
        for node in nodes:
            bg=NODOS.get(node,{}).get('bg')
            if isinstance(bg,str) and bg.startswith('bg_') and renpy.has_image(bg) and bg not in backgrounds:
                backgrounds.append(bg)
        if not backgrounds:
            backgrounds=[NODOS['plaza']['bg']]
        return tuple(backgrounds)

    @_menu_lru_cache(maxsize=32)
    def _animacion_contexto_menu(backgrounds):
        if len(backgrounds)==1:
            return renpy.displayable(backgrounds[0])
        args=[]
        for bg in backgrounds:
            args.extend((bg,7.0))
        return Animation(*args,repeat=True)

    def fondo_menu_contextual():
        return _animacion_contexto_menu(fondos_ultimo_contexto())
