init 1002 python:
    import os as cq_smoke_os
    if cq_smoke_os.environ.get('CQ_SMOKE')=='1':
        config.label_overrides['start']='cq_smoke_inicio'
        config.label_overrides['asalto_inicio_ciudadela']='cq_smoke_disparo'
    def cq_smoke_click():
        if renpy.get_screen('say') and not renpy.get_screen('nodo_screen'):renpy.end_interaction(True)
screen cq_smoke_clicker():
    timer .05 repeat True action Function(cq_smoke_click)
screen nodo_screen(nodo_id):
    timer .05 action Return(('salir',None))
label cq_smoke_disparo:
    $ renpy.session['cq_dia30_detectado']=True
    return
label cq_smoke_inicio:
    $ renpy.pause(.1,hard=True)
    show screen cq_smoke_clicker
    python:
        cq_smoke_base=cq_snapshot()
        cq_reset(cq_smoke_base,'fuego',0)
        dia=29;dia_ciudadela=29;current_node='ciudadela_plaza'
        tiempo_arcos_snapshot=None;tiempo_reloj_snapshot=None;tiempo_dias_snapshot=None
        tiempo_iniciar()
        renpy.session['cq_dia30_detectado']=False
    call ciudadela_loop
    $ assert not renpy.session['cq_dia30_detectado']
    python:
        dia=30;dia_ciudadela=30
        tiempo_arcos_snapshot=None;tiempo_reloj_snapshot=None;tiempo_dias_snapshot=None
        tiempo_iniciar()
    call ciudadela_loop
    $ assert renpy.session['cq_dia30_detectado']
    python:
        (CQ_OUT/'disparador_nativo.json').write_text(cq_json.dumps({'dia29_no_dispara':True,'dia30_dispara':True,'label_real':'ciudadela_loop','captura_solo_inicio_asalto':True},indent=2))
        print('DISPARADOR NATIVO PASS',flush=True)
    $ renpy.quit()
