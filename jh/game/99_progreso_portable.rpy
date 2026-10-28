# Portable progress is separate from Ren'Py's interpreter/rollback save.
default btm_progreso_mensaje = ''
init 1200 python:
    import portable_progress as btm_portable
    import builtins as btm_types
    import json as btm_json
    import os as btm_os
    import uuid as btm_uuid
    import datetime as btm_datetime
    from renpy.revertable import RevertableDict as BtmDict, RevertableList as BtmList

    with renpy.file('data/progreso_campos_v1.json') as _btm_fp:
        BTM_PROGRESO_CAMPOS = tuple(btm_json.load(_btm_fp))
    with renpy.file('data/progreso_tipos_v1.json') as _btm_fp:
        BTM_PROGRESO_TIPOS = btm_json.load(_btm_fp)

    def btm_ui(es, en):
        return en if _preferences.language == 'english' else es

    def btm_progreso_carpeta():
        return btm_os.path.join(config.savedir, 'progreso-json')

    def btm_progreso_marcar_origen():
        # Game-menu contexts can clear the node screen. Remember only the
        # immediately underlying gameplay interaction, not an arbitrary old save.
        if main_menu:
            renpy.session['btm_progreso_origen_nodo'] = False
        elif not getattr(renpy.context(), '_menu', False):
            renpy.session['btm_progreso_origen_nodo'] = bool(renpy.get_screen('nodo_screen'))

    config.interact_callbacks.append(btm_progreso_marcar_origen)

    def btm_progreso_seguro():
        en_nodo = bool(renpy.get_screen('nodo_screen'))
        if getattr(renpy.context(), '_menu', False):
            en_nodo = bool(renpy.session.get('btm_progreso_origen_nodo'))
        return bool(not main_menu and en_nodo
            and getattr(store, 'player_don', None) in ('fuego','agua','tierra','aire','luz','sombra')
            and getattr(store, 'combate_actual', None) is None
            and not renpy.get_screen('battle_hud')
            and not getattr(store, 'ritual_actor_activo', None))

    def btm_progreso_capturar():
        state = {key: getattr(store,key) for key in BTM_PROGRESO_CAMPOS if hasattr(store,key)}
        # The actor list and GUI are intentionally not copied. Resources already
        # live in recursos_party and are synchronized at the end of each fight.
        btm_progreso_validar(state)
        return btm_portable.make_document(state, config.version)

    def btm_progreso_validar(state):
        required = {'flags','inventario','oro','nivel','exp_actual','player_don','player_name','current_node','party_activa','party_reserva','recursos_party','misiones_activas','misiones_completadas'}
        if not required.issubset(state) or any(k not in BTM_PROGRESO_CAMPOS for k in state):
            raise ValueError('Faltan datos esenciales de progreso.')
        types = {'dict':btm_types.dict, 'list':btm_types.list, 'tuple':btm_types.tuple, 'str':btm_types.str, 'int':btm_types.int, 'float':(btm_types.int,btm_types.float), 'bool':btm_types.bool}
        for key,value in state.items():
            expected = BTM_PROGRESO_TIPOS[key]
            if expected in types and (not isinstance(value,types[expected]) or (expected in ('int','float') and isinstance(value,bool))):
                raise ValueError('Tipo de progreso incorrecto: '+key)
            if expected == 'NoneType' and value is not None and not isinstance(value,(btm_types.str,btm_types.int,btm_types.float,btm_types.list,btm_types.tuple,btm_types.dict)):
                raise ValueError('Valor de progreso incorrecto: '+key)
        if not isinstance(state['player_don'],str) or state['player_don'] not in ('fuego','agua','tierra','aire','luz','sombra'):
            raise ValueError('El progreso no tiene un Don reconocido.')
        if state['current_node'] not in NODOS:
            raise ValueError('La ubicacion necesita una migracion para esta version.')
        if state['nivel'] < 1 or state['nivel'] > 100 or state['oro'] < 0 or state['exp_actual'] < 0:
            raise ValueError('Progreso numerico fuera de rango.')
        if len(state['player_name']) > 100:
            raise ValueError('Nombre demasiado largo.')
        for key in ('inventario','armas_objetos_equipo'):
            for item,count in state.get(key,{}).items():
                if key == 'inventario' and (not isinstance(item,str) or type(count) is not int or count < 0):
                    raise ValueError('Inventario invalido.')
        active = state['party_activa']; reserve = state['party_reserva']
        known = set(ARQUETIPOS) - {"prota"}
        if len(active)>MAX_PARTY_SIZE or len(active)!=len(set(active)) or len(reserve)!=len(set(reserve)) or any(pid not in known for pid in active+reserve):
            raise ValueError('Grupo de personajes invalido.')
        # A round trip validates the nested structure, depth, size and types.
        btm_portable.encode(state)
        return state

    def btm_progreso_exportar(notificar=True, comprobar=True):
        if comprobar and not btm_progreso_seguro():
            renpy.notify(btm_ui('Exporta desde la exploracion, fuera de combate.','Export while exploring, outside combat.'))
            return None
        doc = btm_progreso_capturar()
        text = btm_json.dumps(doc,ensure_ascii=False,indent=2,allow_nan=False)
        if len(text.encode('utf-8')) > btm_portable.MAX_BYTES:
            raise ValueError('Progreso demasiado grande.')
        folder = btm_progreso_carpeta()
        btm_os.makedirs(folder,exist_ok=True)
        name = 'progreso-'+btm_datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'-'+btm_uuid.uuid4().hex[:8]+'.json'
        # Exclusive create never overwrites an earlier export.
        with open(btm_os.path.join(folder,name),'x',encoding='utf-8') as fp:
            fp.write(text)
            fp.flush()
            btm_os.fsync(fp.fileno())
        if notificar:
            renpy.notify(btm_ui('Progreso exportado: ','Progress exported: ')+name)
        return name

    def btm_progreso_exportar_ui():
        # Function actions propagate non-None return values to the interaction.
        # Keep the menu open; the lower-level API still returns its filename.
        try:
            name = btm_progreso_exportar(False)
            store.btm_progreso_mensaje = (btm_ui('Progreso exportado: ','Progress exported: ') + name) if name else btm_ui('Vuelve a la exploración para exportar.','Return to exploration before exporting.')
        except (ValueError,OSError,TypeError) as exc:
            renpy.log('Portable progress export rejected: '+str(exc))
            store.btm_progreso_mensaje = btm_ui('No se pudo exportar. Consulta log.txt; tus avances no cambiaron.','Could not export. Check log.txt; your progress has not changed.')
        renpy.restart_interaction()

    def btm_progreso_archivos():
        folder = btm_progreso_carpeta()
        if not btm_os.path.isdir(folder):
            return []
        return sorted((n for n in btm_os.listdir(folder) if n.startswith('progreso-') and n.endswith('.json') and btm_os.path.isfile(btm_os.path.join(folder,n))),reverse=True)

    def btm_progreso_leer(name):
        if name not in btm_progreso_archivos() or btm_os.path.basename(name)!=name:
            raise ValueError('Archivo de progreso no admitido.')
        with open(btm_os.path.join(btm_progreso_carpeta(),name),'r',encoding='utf-8') as fp:
            text = fp.read(btm_portable.MAX_BYTES+1)
        state = btm_portable.read_document(text,BTM_PROGRESO_CAMPOS)
        btm_progreso_validar(state)
        return text,state

    def btm_progreso_importar(name):
        try:
            text,state = btm_progreso_leer(name)
        except (ValueError,OSError,TypeError) as exc:
            renpy.log('Portable progress import rejected: '+str(exc))
            store.btm_progreso_mensaje = btm_ui('No se importó: archivo inválido, dañado o incompatible. Tus avances no cambiaron.','Not imported: the file is invalid, damaged, or incompatible. Your progress has not changed.')
            renpy.notify(store.btm_progreso_mensaje)
            renpy.restart_interaction()
            return
        # Session survives restart; store does not. Never start from the old stack.
        renpy.session['btm_importar_json'] = text
        renpy.full_restart(transition=None,label='btm_progreso_restaurar',save=False)

    def btm_progreso_revertible(value):
        if isinstance(value,btm_types.dict):
            return BtmDict((k,btm_progreso_revertible(v)) for k,v in value.items())
        if isinstance(value,btm_types.list):
            return BtmList(btm_progreso_revertible(v) for v in value)
        if isinstance(value,btm_types.tuple):
            return tuple(btm_progreso_revertible(v) for v in value)
        return value

    def btm_progreso_aplicar(state):
        # Validation completes before any store assignment.
        btm_progreso_validar(state)
        converted = {key:btm_progreso_revertible(value) for key,value in state.items()}
        for key,value in converted.items():
            setattr(store,key,value)
        store.combate_actual = None
        store.ritual_actor_activo = None
        store.ritual_bg_activo = None
        store.sesion_conversacion = None
        store.avisos_laterales = []
        store.aviso_inventario_anterior = None
        store.aviso_nivel_anterior = None
        reparar_equipo_guardado()
        if 'asegurar_estado_progreso' in globals():
            asegurar_estado_progreso()
        if 'asegurar_misiones' in globals():
            asegurar_misiones()
        registrar_contexto_menu()
        renpy.block_rollback()

    def btm_progreso_ranura_nueva():
        # Pick a fresh ordinary page, so the native load screen can reach it.
        for page in range(10,10000):
            if not any(renpy.can_load('%d-%d'%(page,i)) for i in range(1,7)):
                persistent._file_page = str(page)
                return '%d-1'%page
        raise ValueError('No hay una pagina libre para la importacion.')

label btm_progreso_restaurar:
    python:
        _btm_text = renpy.session.pop('btm_importar_json',None)
        if _btm_text is None:
            renpy.full_restart(save=False)
        _btm_state = btm_portable.read_document(_btm_text,BTM_PROGRESO_CAMPOS)
        btm_progreso_aplicar(_btm_state)
        _main_menu = False
        _btm_ranura = btm_progreso_ranura_nueva()
    # Save at this stable continuation label, not at the old interpreter point.
    jump btm_progreso_continuar

label btm_progreso_continuar:
    python:
        if getattr(store,'_btm_ranura',None):
            _btm_slot = _btm_ranura
            _btm_ranura = None
            # Loading this script checkpoint can replay the Python block.
            # The dedicated import slot must never be saved over on reload.
            if not renpy.can_load(_btm_slot):
                renpy.take_screenshot()
                renpy.save(_btm_slot,extra_info=btm_ui('Progreso importado','Imported progress'))
        renpy.block_rollback()
    if campana_activa():
        jump campana_loop
    if flags.get('llegada_ciudadela'):
        jump ciudadela_loop
    jump node_loop

screen btm_progreso_json():
    tag menu
    on "show" action SetVariable('btm_progreso_mensaje','')
    use game_menu(btm_ui('Progreso JSON','JSON progress'),scroll='viewport'):
        vbox:
            spacing 14
            text btm_ui('Transfiere tu personaje, inventario, misiones y decisiones. No conserva el instante exacto del diálogo ni del combate.','Transfer your character, inventory, quests and choices. Dialogue and battle positions are not preserved.') size 19
            textbutton btm_ui('Exportar progreso actual','Export current progress') id 'btm-json-exportar' action Function(btm_progreso_exportar_ui) sensitive btm_progreso_seguro()
            if not btm_progreso_seguro():
                text btm_ui('Para exportar, abre este menú desde la exploración; no durante conversaciones o combates.','To export, open this menu from exploration, not during conversations or battles.') size 17 color '#d8c39a'
            text btm_ui('Importar reinicia la partida desde el progreso elegido y crea otra ranura. Tus guardadas y exportaciones anteriores se conservan. Usa solo exportaciones tuyas.','Importing restarts the game from the selected progress and creates a new save slot. Existing saves and exports are preserved. Only import your own exports.') size 17
            text (btm_ui('Carpeta: ','Folder: ')+btm_progreso_carpeta()) size 15 substitute False
            if btm_progreso_mensaje:
                text btm_progreso_mensaje id 'btm-json-resultado' size 17 color '#d8c39a' substitute False
            $ _btm_files = btm_progreso_archivos()
            for _btm_name in _btm_files:
                button:
                    id ('btm-json-importar-'+_btm_name)
                    action Confirm(btm_ui('Se reiniciará la partida desde este progreso. Perderás los cambios actuales que no hayas guardado. Tus guardadas anteriores se conservan. ¿Continuar?','Restart the game from this progress? Current unsaved changes will be lost. Existing saves will be preserved.'),Function(btm_progreso_importar,_btm_name))
                    text _btm_name size 16 substitute False
            if not _btm_files:
                text btm_ui('Todavía no hay exportaciones en esta carpeta. Puedes copiar aquí tus JSON de otra versión.','There are no exports in this folder yet. You can copy your JSON files here from another version.') size 18
