init 999 python:
    import json as fqa_json
    from pathlib import Path as FqaPath
    FQA_OUT=FqaPath('/home/gerardo/Desktop/Braviestale-Interfaz-revision-20261012')
    config.label_overrides['start']='fqa_inicio'
    config.label_overrides['_main_menu']='fqa_menu'
    def fqa_foto(nombre):
        renpy.screenshot(str(FQA_OUT/(nombre+'.png')))
screen fqa_pausa():
    timer .5 action Return()
screen fqa_dialogo_auto():
    timer .6 repeat True action Function(renpy.end_interaction, True)
label fqa_menu:
    return
label fqa_prueba_hija:
    $ oro=123456
    $ flags['fqa_temporal']=True
    $ renpy.random.random()
    $ persistent._file_page='F10'
    $ renpy.save('F10-qa')
    $ assert renpy.can_load('F10-qa')
    return
label fqa_inicio:
    $ config.developer=True
    $ fqa_oro=oro
    $ fqa_flags=dict(flags)
    $ fqa_azar=renpy.random.getstate()
    $ fqa_pagina=persistent._file_page
    $ dev_abrir_prueba('fqa_prueba_hija')
    $ assert oro==fqa_oro and flags==fqa_flags and renpy.random.getstate()==fqa_azar and persistent._file_page==fqa_pagina
    hide screen dev_herramientas
    show screen main_menu
    call screen fqa_pausa
    $ fqa_foto('f10-menu-inicial')
    hide screen main_menu
    show screen dev_herramientas
    call screen fqa_pausa
    $ fqa_foto('f10-herramientas')
    hide screen dev_herramientas
    show screen dev_revision_selector
    call screen fqa_pausa
    $ fqa_foto('f10-recorrido')
    hide screen dev_revision_selector
    show screen dev_dialogos_selector
    call screen fqa_pausa
    $ fqa_foto('f10-dialogos')
    hide screen dev_dialogos_selector
    $ dev_revision_preparar('cueva')
    $ current_node='ciudadela_plaza'
    $ iniciar_conversacion_nodo('mira')
    show screen fqa_dialogo_auto
    python:
        for voz,texto in dev_dialogo_lineas('aprender_combo_kael_mira')[:3]:
            renpy.say(renpy.python.py_eval(voz) if voz else None,dev_dialogo_texto(texto))
    hide screen fqa_dialogo_auto
    $ limpiar_reparto()
    python:
        fqa_catalogos={p:len(dev_dialogos_catalogo(p)) for p in ('mira','dorian','theron','wren','elyra','sable')}
        assert all(fqa_catalogos.values()),fqa_catalogos
        for clave,*otros in DEV_RECORRIDO:
            dev_revision_preparar(clave)
            assert current_node in NODOS
            assert nivel==otros[1]
        dev_revision_preparar('cueva')
        equipo_equipar('dorian','martillo_acorazado')
        assert equipo_objeto('dorian')=='martillo_acorazado'
        cambiar_grupo_mochila('dorian',False)
        cambiar_grupo_mochila('dorian',True)
        assert 'dorian' in party_activa
        party_activa[:]=['theron','mira']
        restaurar_grupo()
        fqa_casos=['normal','conocido','jefe']
        fqa_indice=0
    while fqa_indice<len(fqa_casos):
        python:
            fqa_caso=fqa_casos[fqa_indice]
            bestiario_encuentros.clear()
            bestiario_theron.clear();bestiario_analizados.clear()
            fqa_id='gorrak' if fqa_caso=='jefe' else 'goblin_ratero'
            if fqa_caso=='conocido':bestiario_encuentros[fqa_id]=1
            b=preparar_batalla([crear_enemigo_db(fqa_id)],'bg_combate_coliseo')
            t=next(h for h in b.heroes if h.pid=='theron')
            b.turno=t
            antes=t.mp
            magia=next(m for m in magias_actor(t) if m.get('id')=='analizar')
            b.mensaje=ejecutar_magia(t,magia,b.enemies[0])
            assert "Theron:" in b.mensaje
            assert mensaje_analisis_theron(b.enemies[0]) in b.mensaje
            assert t.mp==antes-2
            assert bestiario_theron.get(fqa_id)
            assert mostrar_recursos_enemigo(b.enemies[0])==(fqa_caso=='conocido')
            b.enemies[0].estados.update(veneno=3,confusion=3)
            b.heroes[0].estados.update(prisa=3,proteger=3)
            assert len(iconos_estados_actor(b.enemies[0]))==2
        scene bg_combate_coliseo
        show screen battle_hud
        show screen ritual_ritmo
        show screen battle_menu(t)
        call screen fqa_pausa
        $ fqa_foto('theron-analizar-'+fqa_caso)
        hide screen battle_menu
        hide screen battle_hud
        hide screen ritual_ritmo
        $ combate_actual=None
        show screen pantalla_mochila('bestiario', True)
        call screen fqa_pausa
        $ fqa_foto('theron-notas-'+fqa_caso)
        hide screen pantalla_mochila
        $ fqa_indice+=1
    python:
        FqaPath('/home/gerardo/Desktop/btm/jh/docs/f10_recorrido_20261012/RESULTADO.json').write_text(fqa_json.dumps({'resultado':'PASS','catalogos':fqa_catalogos,'restauracion_estado_azar_pagina':True,'analizar_coste_pm':2,'casos':['normal','conocido','jefe'],'equipar_companero':True},indent=2))
        renpy.quit()
