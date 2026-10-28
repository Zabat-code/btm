# Visible, queued world notices. No reward or level calculations are changed.
default avisos_laterales = []
default avisos_laterales_version = 0
default aviso_inventario_anterior = None
default aviso_nivel_anterior = None

init 1100 python:
    import time as avisos_clock
    import notice_queue as avisos_queue
    def encolar_aviso_lateral(message):
        store.avisos_laterales_version += 1
        avisos_queue.enqueue(store.avisos_laterales,message,store.avisos_laterales_version,avisos_clock.monotonic())

    def quitar_aviso_lateral(version):
        if store.avisos_laterales and store.avisos_laterales[0]['id']==version:
            store.avisos_laterales.pop(0)
            renpy.restart_interaction()
        # Function callbacks must return None, never the removed notification.

    def actualizar_caducidad_avisos():
        if avisos_queue.expire(store.avisos_laterales,avisos_clock.monotonic()):
            renpy.restart_interaction()

    def actualizar_aviso_combate(b=None):
        b = b or getattr(store,'combate_actual',None)
        if not b or b is not getattr(store,'combate_actual',None):
            return
        text = getattr(b,'aviso','')
        key = (getattr(b,'aviso_version',0),text)
        if not text:
            b.aviso_clave_reloj = None
            return
        now = avisos_clock.monotonic()
        if getattr(b,'aviso_clave_reloj',None)!=key:
            b.aviso_clave_reloj = key
            b.aviso_vence_reloj = now+avisos_queue.LIFETIME_SECONDS
        elif now>=b.aviso_vence_reloj:
            b.aviso = ''
            b.aviso_clave_reloj = None
            renpy.restart_interaction()

    def avisos_ui_ocultos():
        return store.main_menu or any(renpy.get_screen(n) for n in (
            'pantalla_mochila','comercio_boticaria','tienda_botica',
            'danques_tienda','save','load','preferences'))

    _avisos_notify_anterior = config.notify
    def notificar_con_cola(message):
        if getattr(store,'combate_actual',None) is not None and renpy.get_screen('battle_hud'):
            _avisos_notify_anterior(message)
        else:
            renpy.hide_screen('notify')
            encolar_aviso_lateral(message)
            renpy.restart_interaction()
    config.notify = notificar_con_cola

    def detectar_entregas_visibles():
        inv = getattr(store,'inventario',None)
        if not isinstance(inv,dict):
            return
        current = {k:v for k,v in inv.items() if isinstance(v,int) and not isinstance(v,bool)}
        level = getattr(store,'nivel',1)
        previous = store.aviso_inventario_anterior
        old_level = store.aviso_nivel_anterior
        store.aviso_inventario_anterior = dict(current)
        store.aviso_nivel_anterior = level
        # First interaction/load establishes a baseline; never announce a loaded bag.
        if previous is None or store.main_menu:
            return
        english = _preferences.language == 'english'
        pending = ' '.join(a['texto'] for a in store.avisos_laterales).casefold()
        for item,count in current.items():
            delta = count-previous.get(item,0)
            if delta>0:
                name=nombre_item_visible(item)
                if name.casefold() not in pending:
                    visible=localize_presentation(name)
                    encolar_aviso_lateral(('Received: ' if english else 'Recibido: ')+visible+' x'+str(delta))
        if old_level is not None and level>old_level:
            if not (('nivel' in pending or 'level' in pending) and str(level) in pending):
                encolar_aviso_lateral(('Party reached level ' if english else 'El grupo alcanzó el nivel ')+str(level)+'!')

    def limpiar_avisos_al_cargar():
        store.avisos_laterales=[]
        store.aviso_inventario_anterior=None
        store.aviso_nivel_anterior=None
        b=getattr(store,"combate_actual",None)
        if b:
            b.aviso=""
            b.aviso_clave_reloj=None
    config.interact_callbacks.append(detectar_entregas_visibles)
    config.interact_callbacks.append(actualizar_caducidad_avisos)
    config.interact_callbacks.append(actualizar_aviso_combate)
    config.after_load_callbacks.append(limpiar_avisos_al_cargar)
    config.overlay_screens.append('avisos_laterales')

screen avisos_laterales():
    zorder 150
    if avisos_laterales:
        timer .15 repeat True action Function(actualizar_caducidad_avisos) id 'aviso-reloj'
    if avisos_laterales and not avisos_ui_ocultos():
        $ _aviso = avisos_laterales[0]
        $ _aviso_texto = localize_presentation(_aviso['texto'])
        $ _aviso_w, _aviso_h = medidas_aviso_don(_aviso_texto)
        frame:
            id 'aviso-lateral'
            xpos 18 ypos 114
            xsize _aviso_w ysize _aviso_h
            background marco_combate_don(_aviso_w,_aviso_h)
            padding (34,14)
            text _aviso_texto id 'aviso-lateral-txt' size 18 color '#f4dfad' xmaximum (_aviso_w-68)

