# OG conserva potencia y duración de las runas individuales: solo cambia el alcance.
default danques_estado = {'fase':'nueva','ensayos':{},'cola':[],'granada_resuelta':False,'debate':False}
default danques_en_prueba = 0

init 1002 python:
    from alquimia_og import RUNAS_OG, APOYO_OG, ELEMENTOS_OG, MEDICINAS as MEDICINAS_OG, PROTOTIPOS as PROTOTIPOS_DANQUES, restauracion as _og_restauracion, dano_granada as _dq_dano_granada, texto_companero as _dq_texto
    from comercio_regional import runas_og as _og_catalogo
    import copy as _dq_copy
    import functools as _dq_func
    for _it,_datos in RUNAS_OG.items():
        NOMBRES_ITEMS[_it]=_datos['nombre']
        DESCRIPCIONES_ITEMS_NARRATIVOS[_it]=_datos['descripcion']
    for _it,(_nombre,_descripcion) in dict(MEDICINAS_OG,**PROTOTIPOS_DANQUES).items():
        NOMBRES_ITEMS[_it]=_nombre
        DESCRIPCIONES_ITEMS_NARRATIVOS[_it]=_descripcion
    danques=Character('Danques',color='#d6b779',callback=_dq_func.partial(mostrar_interlocutor,'danques_extenia'))
    renpy.image('danques_extenia1','danques_assets/danques-sprite-v2.webp')
    NODOS_POR_NPC['danques_extenia']='ext_boticaria'
    NODOS['ext_boticaria']['npcs']=list(dict.fromkeys(NODOS['ext_boticaria'].get('npcs',[])+['danques_extenia']))
    _dq_nombre_antes=nombre_personaje
    def nombre_personaje(pid):return 'Danques' if pid=='danques_extenia' else _dq_nombre_antes(pid)
    _dq_nodo_antes=nodo_de_npc
    def nodo_de_npc(pid):return 'ext_boticaria' if pid=='danques_extenia' and campana_activa() else _dq_nodo_antes(pid)
    _dq_visible_antes=npc_visible
    def npc_visible(pid):
        if pid=='danques_extenia':return campana_activa() and nodo_abierto_por_horario('ext_boticaria')
        return _dq_visible_antes(pid)

    def objeto_og_especial(item):return isinstance(item,str) and (item in RUNAS_OG or item in MEDICINAS_OG or item in PROTOTIPOS_DANQUES)
    def objeto_og_grupal(item):return isinstance(item,str) and (item in RUNAS_OG or item in ('berrodio_triple','danques_pocion'))
    def _og_aliado_vivo(h):return h.vivo and h.hp>0 and not h.es_enemigo and not asalto_muerto(h.pid)
    def objetivos_objeto_og(item):
        b=store.combate_actual
        if not b:return []
        if item in ELEMENTOS_OG or item in ('danques_senuelo','danques_granada'):return [e for e in b.enemies if e.vivo and e.hp>0]
        return [h for h in b.heroes if _og_aliado_vivo(h) and (item!='danques_pocion' or h.pid=='prota')]

    _og_valido_antes=item_combate_valido
    def item_combate_valido(item):
        if not isinstance(item,str):return False
        if item in PROTOTIPOS_DANQUES:
            return bool(store.danques_en_prueba==(2 if item=='danques_pocion' else 1))
        return item in RUNAS_OG or item in MEDICINAS_OG or _og_valido_antes(item)

    _og_batalla_antes=usar_item_batalla
    def usar_item_batalla(item,objetivo):
        if not objeto_og_especial(item):return _og_batalla_antes(item,objetivo)
        b=store.combate_actual
        if not b or store.inventario.get(item,0)<=0:return False,'No queda ese objeto o no hay combate activo.'
        objetivos=objetivos_objeto_og(item)
        if not objetivos:return False,'No hay destinatarios válidos.'
        if not objeto_og_grupal(item) and not any(objetivo is x for x in objetivos):return False,'Elige un destinatario válido.'
        if item in APOYO_OG:
            for h in objetivos:aplicar_estado_obj(h,APOYO_OG[item],3)
            mensaje=nombre_item_visible(item)+': efecto sobre todo el equipo activo durante tres turnos.'
        elif item in ELEMENTOS_OG:
            elemento=ELEMENTOS_OG[item]; detalles=[]
            for e in list(objetivos):
                dano,absorbe=dano_magico(b.turno,e,16,elemento)
                if dano>0:
                    e.recibir_dano(dano,b.turno)
                    aplicar_estado_elemental(e,elemento,{'fuego':'quemadura','agua':'mojado','tierra':'pesado','aire':'desorientado','sombra':'maldicion'}.get(elemento))
                detalles.append('%s: %s'%(e.nombre,'absorbe' if absorbe else 'anula' if dano==0 else str(dano)))
            mensaje=nombre_item_visible(item)+' · '+'; '.join(detalles)
        elif item in MEDICINAS_OG:
            afectados=objetivos if item=='berrodio_triple' else [objetivo]
            cambios=0
            for h in afectados:
                hp,mp=_og_restauracion(item,h.hp,h.mp,h.hp_max,h.mp_max)
                cambios+=int((hp,mp)!=(h.hp,h.mp));h.hp,h.mp=hp,mp
            if not cambios:return False,'Los destinatarios ya tienen esos recursos completos.'
            mensaje=nombre_item_visible(item)+': recuperación aplicada.'
        else:
            return False,'Los prototipos los utiliza Danques durante su escolta.'
        store.inventario[item]-=1;audio_sfx('potion',.55)
        return True,mensaje

    _og_fuera_antes=usar_item_fuera
    def usar_item_fuera(item,pid):
        if item in RUNAS_OG or item in PROTOTIPOS_DANQUES:return 'Este objeto se utiliza durante el combate correspondiente.'
        if item not in MEDICINAS_OG:return _og_fuera_antes(item,pid)
        if store.inventario.get(item,0)<=0:return 'No queda ese objeto.'
        activos=list(dict.fromkeys(['prota']+list(store.party_activa)))
        objetivos=activos if item=='berrodio_triple' else [pid] if pid in activos else []
        cambios=0
        for miembro in objetivos:
            if asalto_muerto(miembro) or (miembro!='prota' and not campana_disponible(miembro)):continue
            datos,hm,mm=asegurar_recursos(miembro)
            if store.caidos.get(miembro,0) or datos['hp']<=0:continue
            hp,mp=_og_restauracion(item,datos['hp'],datos['mp'],hm,mm)
            cambios+=int((hp,mp)!=(datos['hp'],datos['mp']));datos.update(hp=hp,mp=mp)
        if not cambios:return 'No hay recursos que recuperar en los aliados activos que siguen en pie.'
        store.inventario[item]-=1
        return nombre_item_visible(item)+': recuperación aplicada. No reanima compañeros caídos.'

    def og_stock():return _og_catalogo(comercio_region()) if comercio_abierto('botica') else {}
    def og_comprar(item):
        stock=og_stock()
        if item not in stock or store.inventario.get(item,0)>=10:return 0
        precio=precio_con_carisma(stock[item])
        if store.oro<precio:return 0
        return comprar_cantidad(item,precio,1)

    from alquimia_og import repulsivo as _dq_repulsivo, VOCES_UNICA as DANQUES_VOCES_UNICA
    def danques_activos():
        return [pid for pid in dict.fromkeys(['prota']+list(store.party_activa)) if not asalto_muerto(pid) and (pid=='prota' or campana_disponible(pid)) and asegurar_recursos(pid)[0]['hp']>0]
    def danques_candidatos():
        return [pid for pid in ('mira','dorian','wren','theron','elyra','sable') if campana_disponible(pid) and asegurar_recursos(pid)[0]['hp']>0]
    def danques_hablar(pid,texto):
        nombre=None if pid is None else store.player_name if pid=='prota' else 'Danques' if pid=='danques' else 'Enriqueta' if pid=='boticaria' else nombre_personaje(pid)
        renpy.say(Character(nombre),localize_presentation(texto,protect_name=False))
    def danques_reaccion(evento):
        pid=store.danques_estado['companero']
        danques_hablar(pid,DANQUES_VOCES_UNICA[pid][evento])
    def danques_elegir(pid):
        if pid not in danques_candidatos():return False
        store.danques_estado.update(companero=pid,fase='lista')
        iniciar_mision('ext_danques','Danques · Tres ideas y un seguro','Una sola escolta con tres ensayos y un acompañante.','Reúnete con Danques en el camino de Extenia.','Escolta preparada')
        return True
    def danques_iniciar_grupo():
        pid=store.danques_estado.get('companero')
        if pid not in danques_candidatos():return False
        if store.danques_estado.get('grupo_previo') is None:
            store.danques_estado['grupo_previo']=(list(store.party_activa),list(store.party_reserva))
        store.party_activa[:]=[pid]
        return True
    def danques_restaurar_grupo():
        anterior=store.danques_estado.get('grupo_previo')
        if anterior is None:return
        store.party_activa[:]=[pid for pid in anterior[0] if campana_disponible(pid)]
        store.party_reserva[:]=[pid for pid in anterior[1] if campana_disponible(pid)]
        # A real capture or recruitment during the escort must not be undone.
        store.party_reserva[:]=list(dict.fromkeys(store.party_reserva+[pid for pid in campana_roster() if pid not in store.party_activa and campana_disponible(pid)]))
        store.danques_estado['grupo_previo']=None
    def danques_fase(fase,objetivo):
        store.danques_estado['fase']=fase
        actualizar_mision('ext_danques',objetivo=objetivo,progreso='Escolta en curso')
    def danques_encuentro():
        nivel_prueba=26
        return [crear_enemigo_db('dragontino_militar',nivel_prueba)]
    def danques_explosion():
        if store.danques_estado.get('granada_resuelta'):return 0
        datos,hm,mm=asegurar_recursos('prota')
        dano=_dq_dano_granada(datos['hp'],hm)
        datos['hp']-=dano
        store.danques_estado['granada_resuelta']=True
        return dano
    def danques_pocion():
        if store.danques_estado.get('pocion_probada'):return False
        pid=store.danques_estado['companero']
        if pid not in danques_candidatos():return False
        datos,hm,mm=asegurar_recursos(pid)
        datos['hp'],datos['mp']=_og_restauracion('danques_pocion',datos['hp'],datos['mp'],hm,mm)
        store.danques_estado['pocion_probada']=True
        return True
    def danques_cerrar_informe():
        if store.danques_estado['fase']!='informe' or store.flags.get('danques_tritonico'):return False
        store.flags['danques_tritonico']=True
        store.danques_estado['fase']='completada'
        store.danques_estado['prototipos']={'senuelo':True,'granada':True,'pocion':True}
        store.inventario['tritonico']=store.inventario.get('tritonico',0)+3
        completar_mision('ext_danques','Tres ensayos en una sola escolta. El repelente y la granada se descartan; el tritónico se distribuye desde Extenia hacia las regiones posteriores.')
        return True
    def danques_migrar():
        estado=store.danques_estado
        estado.setdefault('companero',None);estado.setdefault('grupo_previo',None);estado.setdefault('pocion_probada',False)
        estado.setdefault('granada_resuelta',False)
        if estado['fase'] in ('campo_uno','campo_dos'):estado['fase']='nueva'
    config.after_default_callbacks.append(danques_migrar)
    config.after_load_callbacks.append(danques_migrar)
    _dq_acciones_previas=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones=list(_dq_acciones_previas(nodo))
        if campana_activa() and nodo=='slv_boticaria' and nodo_abierto_por_horario(nodo):
            acciones.append(('Hugo · Comprar runas OG','tienda_runas_og'))
        if campana_activa() and nodo=='ext_boticaria' and nodo_abierto_por_horario(nodo):
            acciones.append(('Danques · Tres ideas y un seguro','danques_conversacion'))
        if campana_activa() and nodo=='ext_camino' and store.danques_estado['fase'] in ('lista','senuelo','granada','pocion'):
            acciones.append(('Danques · Una escolta, tres ensayos','danques_escolta_uno'))
        return acciones
    PERSONAJES_TRANSEUNTES['danques_extenia']=danques
    NODOS_POR_NPC['danques_extenia']='ext_boticaria'
    if 'danques_extenia' not in NODOS['ext_boticaria']['npcs']:NODOS['ext_boticaria']['npcs'].append('danques_extenia')
    HORARIOS['danques_extenia']=['mañana','tarde','noche']
    NODOS['slv_boticaria'].setdefault('nombres_npcs',{}).update(vec_slv_nesel='Dagmar · Medicina',vec_slv_irel='Hugo · Runas OG')

label boticaria_elfica_conversacion(npc):
    if npc=='vec_slv_nesel':
        vec_slv_nesel 'Yo preparo las medicinas. Para las runas, habla con Hugo, en la otra mesa.'
        call campana_boticaria
    else:
        vec_slv_irel 'Dagmar lleva la medicina. Yo reviso las inscripciones: estas runas OG abarcan a todo un grupo, no a una sola persona.'
        call tienda_runas_og
    return

label tienda_runas_og:
    if not og_stock():
        'La mesa de runas OG solo atiende en la boticaria abierta de Slevferia.'
        return
    while True:
        call screen runas_og_tienda
        if not _return:
            return
        $ og_comprar(_return)

screen runas_og_tienda():
    modal True
    zorder 65
    on 'show' action Hide('notify')
    add Solid('#080808a8')
    frame:
        align (.5,.5) xsize 1000 ysize 590 padding (28,22)
        background marco_combate_don(1000,590)
        vbox:
            spacing 10
            text 'Hugo · Runas OG de Slevferia' size 24 color '#eed8b2'
            text 'Una runa, una acción. Apoyo: todo el equipo. Elementales: todos los enemigos.' size 16
            viewport:
                ysize 365 mousewheel True draggable True scrollbars 'vertical'
                vbox:
                    spacing 12
                    for _runa,_base in og_stock().items():
                        hbox:
                            spacing 20
                            text nombre_item_visible(_runa) size 20 xsize 480
                            textbutton ('%d monedas · %d/10' % (precio_con_carisma(_base),inventario.get(_runa,0))) text_size 18 action Return(_runa) sensitive (oro>=precio_con_carisma(_base) and inventario.get(_runa,0)<10)
            text 'Monedas: [oro]' size 18
            textbutton 'Volver' action Return(False)
    key 'game_menu' action Return(False)

init 1003 python:
    def danques_imagen_enemigo(e):
        if e.img=='dragontino_militar1':
            return imagen_combate(e.img,330,240)
        return imagen_combate(e.img,180,270)

transform danques_humo:
    alpha 1.0
    pause .2
    linear .5 alpha 0.0

transform danques_bestia_avanza:
    xpos 160
    linear 1.0 xpos 620

screen danques_elegir_companero():
    modal True
    frame:
        xalign .5 yalign .45 padding (28,22) background "#15242df5"
        vbox:
            spacing 12
            text localize_presentation('Elige un solo acompañante para la escolta') size 26 color '#eed8b2'
            for pid in danques_candidatos():
                textbutton nombre_personaje(pid) action Return(pid)
            textbutton localize_presentation('Volver') action Return(False)

screen danques_escena(enemigos=(),granada=False,marcha=False,quemado=False,danques_izquierda=False,cierre=False,retirada=False):
    zorder 5
    for i,e in enumerate(enemigos):
        if marcha:
            add danques_imagen_enemigo(e) at danques_bestia_avanza ypos 440 anchor (.5,1.0)
        else:
            add danques_imagen_enemigo(e) xpos (120+i*180) ypos 440 anchor (.5,1.0) matrixcolor (TintMatrix('#ff8877') if getattr(e,'danques_berserk',False) else IdentityMatrix())
        if getattr(e,'danques_berserk',False):
            frame:
                xpos (120+i*180) ypos 452 xanchor .5 padding (5,3) background '#17242de6'
                text localize_presentation('Berserk · DEF ×2') size 16 color '#ffb09b'
    if granada:
        add 'danques_assets/granada.webp' xpos 410 ypos 435 anchor (.5,1.0)
    if retirada:
        add imagen_combate('danques_extenia1',170,240) at danques_corre_derecha(90 if danques_izquierda else 760) id 'danques-salida'
    else:
        add imagen_combate('danques_extenia1',170,240) xpos (90 if danques_izquierda else 760) ypos 450 anchor (.5,1.0)
    add imagen_combate('combate_prota',160,300) xpos (420 if quemado else 980) ypos 450 anchor (.5,1.0) matrixcolor (TintMatrix('#756754') if quemado else IdentityMatrix())
    if quemado:
        add 'danques_assets/estallido.webp' at danques_humo xpos 420 ypos 270 anchor (.5,.5)
    if danques_estado.get('companero'):
        add imagen_combate('combate_'+danques_estado['companero'],160,300) xpos 1160 ypos 450 anchor (.5,1.0)
    if cierre:
        add imagen_combate('vec_ext_ruma1',160,300) xpos 180 ypos 450 anchor (.5,1.0)

transform danques_corre_derecha(inicio=760):
    subpixel True
    xpos inicio ypos 450 xanchor .5 yanchor 1.0
    xzoom -1.0 rotate 8
    parallel:
        easein .90 xpos 1400
    parallel:
        linear .07 yoffset -7
        linear .07 yoffset 0
        repeat 7

label danques_salir_corriendo(enemigos,granada=False,izquierda=False):
    show screen danques_escena(enemigos,granada=granada,danques_izquierda=izquierda,retirada=True)
    $ renpy.pause(1.1,hard=True)
    hide screen danques_escena
    return
