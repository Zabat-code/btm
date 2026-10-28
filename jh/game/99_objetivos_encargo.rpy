# Unique guild targets live in their existing world locations, not a text menu.
init 1270 python:
    from collections.abc import MutableMapping as _enc_mutable_mapping
    OBJETIVOS_ENCARGO_UNICOS={'manticora':'manticora_alfa','ciclope':'ciclope_acorazado','sirena':'sirena_matriarca'}
    _SIRENA_ENCARGO_ANTERIOR=dict(ENCARGOS_GREMIO['sirena'])
    ENCARGOS_GREMIO['sirena'].update(
        nodo='muelle_ciudadela',
        descripcion='Encargo especial para grupos experimentados: localizar y derrotar a la Sirena Matriarca en el muelle de la Ciudadela.',
        contexto='Los testimonios hablan de una criatura marina que atrae a quienes se alejan del grupo cerca del muelle. No tenemos una imagen clara de su canto; sólo sabemos que quienes intentaron enfrentarse solos no volvieron con un informe útil.',
        condiciones='La Matriarca se encuentra en el muelle de la Ciudadela. Mantengan al grupo junto y preparen una respuesta si su canto altera sus sentidos.',
        objetivo='Localiza a la Sirena Matriarca en el muelle de la Ciudadela, acaba con ella y regresa a informar.',
        respuesta='Voy a adjuntar su informe a los avisos del muelle. Saber cómo actúa una amenaza ayuda incluso después de derrotarla: los viajeros deben reconocer las señales.')
    PRESENTACION_OBJETIVO_ENCARGO={
        'sirena':('La Matriarca. Mejor no separarnos ni seguir ninguna voz que no venga del grupo.','The Matriarch. We should stick together and ignore any voice that is not one of ours.'),
        'manticora':('Esa debe ser la Mantícora Alfa. Con ese aguijón, entiendo que pidieran un grupo.','That must be the Alpha Manticore. With a stinger like that, I can see why they wanted a group.'),
        'ciclope':('El Cíclope Acorazado. Sí, desde aquí también parece una mala idea golpearlo sin pensar.','The Armored Cyclops. Yes, even from here, hitting it without a plan looks like a bad idea.')}

    def actualizar_diario_ubicacion_sirena():
        if store.gremio_encargos.get('sirena')!='aceptado':return
        m=store.diario_misiones_secundarias.get('gremio_sirena')
        if not isinstance(m,_enc_mutable_mapping) or m.get('estado')!='activa':return
        old=_SIRENA_ENCARGO_ANTERIOR;new=ENCARGOS_GREMIO['sirena']
        if m.get('objetivo')==old['objetivo']:m['objetivo']=new['objetivo']
        if m.get('prosa')==old['descripcion']+' '+old['contexto']:
            m['prosa']=new['descripcion']+' '+new['contexto']

    config.after_load_callbacks.append(actualizar_diario_ubicacion_sirena)
    config.after_default_callbacks.append(actualizar_diario_ubicacion_sirena)
    _enc_asegurar_progreso=asegurar_estado_progreso
    def asegurar_estado_progreso(*args,**kwargs):
        resultado=_enc_asegurar_progreso(*args,**kwargs)
        actualizar_diario_ubicacion_sirena()
        return resultado

    def objetivos_encargo_unicos(nodo):
        return [mid for mid in OBJETIVOS_ENCARGO_UNICOS
            if ENCARGOS_GREMIO[mid]['nodo']==nodo and estado_encargo_gremio(mid)=='aceptado'
            and not store.flags.get(ENCARGOS_GREMIO[mid]['flag'])]

    def posiciones_objetivos_encargo(nodo,cantidad):
        if not cantidad:return []
        npcs=npcs_visibles_nodo(nodo)
        if not npcs:return [640] if cantidad==1 else [410,830]
        centros=[posicion_npc_nodo(nodo,pid,i,len(npcs))[0] for i,pid in enumerate(npcs)]
        candidatos=sorted((270,430,640,850,1010),key=lambda x:(-min(abs(x-c) for c in centros),abs(x-640)))
        elegidos=[]
        for x in candidatos:
            if all(abs(x-prev)>=280 for prev in elegidos):elegidos.append(x)
            if len(elegidos)==cantidad:break
        return sorted(elegidos)

    def encargo_presentacion_pendiente(nodo):
        return any(not store.flags.get('encargo_presentado_'+mid) for mid in objetivos_encargo_unicos(nodo))

    def fondo_objetivo_encargo(mid):
        return NODOS[ENCARGOS_GREMIO[mid]['nodo']]['bg']

    _acciones_antes_objetivos=acciones_contextuales_nodo
    def acciones_contextuales_nodo(nodo):
        return [a for a in _acciones_antes_objetivos(nodo)
            if not (a['command'][0]=='encargo_gremio' and a['command'][1] in OBJETIVOS_ENCARGO_UNICOS)]

    def tandas_hasta_manana():
        return len(('mañana','tarde','noche'))-('mañana','tarde','noche').index(store.bloque)

    def texto_dormir_actual():
        n=tandas_hasta_manana()
        return ayuda_idioma('Dormir hasta mañana · %d tanda%s','Sleep until tomorrow · %d time block%s') % (n,'' if n==1 else 's')

    MANUAL_SECCIONES.append(('Descanso hasta la mañana',
        'Dormir mantiene la regla de despertar a la mañana siguiente, no en la siguiente tanda: desde la mañana pasan tres tandas, desde la tarde dos y desde la noche una. Esperar avanza una tanda. Cada diez peleas terminadas cuentan una tanda y los pasos nuevos de arco conservan su coste; caminar, comprar y revisar la mochila no consumen tandas. El precio de la cama depende del alojamiento. Las charlas nocturnas son ocasionales: un 35% cuando hay una escena elegible, con al menos dos días entre ellas. Dependen de los personajes disponibles y sus historias; no se garantiza una charla cada vez que duermes.'))

screen objetivos_encargo(nodo, interactivo=True, solo=None):
    $ _objetivos=objetivos_encargo_unicos(nodo)
    if solo is not None:
        $ _objetivos=[mid for mid in _objetivos if mid==solo]
    $ _obj_posiciones=posiciones_objetivos_encargo(nodo,len(_objetivos))
    for _oi,_mid_obj in enumerate(_objetivos):
        $ _obj_sprite=ENEMIGOS_DB[OBJETIVOS_ENCARGO_UNICOS[_mid_obj]]['sprite']
        $ _obj_disp=imagen_combate(_obj_sprite,260,330)
        $ _obj_x=320 if solo is not None else _obj_posiciones[_oi]
        if interactivo:
            imagebutton:
                id ('encargo-objetivo-'+_mid_obj)
                idle _obj_disp
                hover Transform(_obj_disp,alpha=.8)
                xpos _obj_x ypos 515 xanchor .5 yanchor 1.0
                focus_mask True
                tooltip ENCARGOS_GREMIO[_mid_obj]['titulo']
                action Return(('encargo_gremio',_mid_obj))
        else:
            add _obj_disp id ('encargo-objetivo-'+_mid_obj) xpos _obj_x ypos 515 xanchor .5 yanchor 1.0

label presentar_objetivos_encargo:
    $ renpy.dynamic('_enc_presentar','_enc_mid')
    $ _enc_presentar=[mid for mid in objetivos_encargo_unicos(current_node) if not flags.get('encargo_presentado_'+mid)]
    while _enc_presentar:
        $ _enc_mid=_enc_presentar.pop(0)
        $ flags['encargo_presentado_'+_enc_mid]=True
        show prota neutral at sprite_prota_dialogo
        show screen objetivos_encargo(current_node,False,_enc_mid)
        $ p(ayuda_idioma(*PRESENTACION_OBJETIVO_ENCARGO[_enc_mid]))
        $ p(ayuda_idioma('Podemos revisar los recursos antes de acercarnos, o seguir y volver luego. No hace falta empezar esta pelea ahora.','We can check our supplies before getting closer, or move on and come back later. We do not have to fight it now.'))
        hide screen objetivos_encargo
        hide prota
    return
