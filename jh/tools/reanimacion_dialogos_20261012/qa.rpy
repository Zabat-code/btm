init 999 python:
    from pathlib import Path as QAPath
    import json as qa_json
    QA_DIR=QAPath('/home/gerardo/Desktop/btm/jh/docs/reanimacion_dialogos_20261012/qa')
    config.label_overrides['start']='qa_reanimacion'
    config.label_overrides['_main_menu']='qa_menu'
    config.save_directory='jh-reanimacion-dialogos-aislada'
    class QaMenuEntry:
        def __init__(self,caption):self.caption=caption;self.action=NullAction()
    def qa_foto(name):renpy.screenshot(str(QA_DIR/(name+'.png')))
    def qa_pulso():
        if renpy.get_screen('say'):return True
    def qa_cargar():
        if getattr(store,'qa_save',False):renpy.jump('qa_reanimacion_cargada')
    config.after_load_callbacks.append(qa_cargar)
screen qa_pausa():
    timer .3 action Return()
screen qa_lectura():
    zorder 500
    timer .5 repeat True action Function(qa_pulso)
label qa_menu:
    return
label qa_reanimacion:
    python:
        nivel=12;player_name='Kael';player_don=None;party_activa=['mira'];recursos_party={};caidos={};flags={};estados_party={};inventario={'bateria':10,'estimulante':10}
        r,hm,mm=asegurar_recursos('mira');r['hp']=0;caidos['mira']=1
        assert not tiene_desfibrilador()
        usar_item_fuera('bateria','mira');assert inventario['bateria']==10 and r['hp']==0
        usar_item_fuera('estimulante','mira');assert r['hp']==1 and inventario['estimulante']==9 and 'mira' not in caidos
        usar_item_fuera('estimulante','mira');assert inventario['estimulante']==9
        oro=999;assert not comprar_desfibrilador()
        oro=1100;assert comprar_desfibrilador() and oro==100
        assert not comprar_desfibrilador()
        r['hp']=0;caidos['mira']=1
        usar_item_fuera('bateria','mira');assert r['hp']==min(hm,recuperacion_objeto('pocion',hm)) and inventario['bateria']==9
        inventario.pop('desfibrilador');party_activa=['wren'];flags['wren_combates_restantes']=2
        assert tiene_desfibrilador()
        caidos['wren']=1;assert tiene_desfibrilador()
        party_activa=[];assert not tiene_desfibrilador()
        flags['wren_combates_restantes']=0;flags['wren_reclutada']=True;party_activa=['mira'];party_reserva=['wren']
        assert not tiene_desfibrilador()
        flags['wren_muerto']=True;assert tiene_desfibrilador() and inventario['desfibrilador']==1
        flags={};party_activa=['mira'];caidos={};recursos_party={}
        b=preparar_batalla([crear_enemigo_db('goblin_ratero')]);b.turno=b.heroes[0];h=b.heroes[1]
        h.hp=0;h.vivo=False;caidos['mira']=1;h.estados={'veneno':3}
        ok,msg=usar_item_batalla('estimulante',h);assert ok and h.hp==1 and h.vivo and not h.estados and h.ctb>b.turno.ctb
        h.hp=0;h.vivo=False;ok,msg=usar_item_batalla('bateria',h);assert ok and h.hp==min(h.hp_max,recuperacion_objeto('pocion',h.hp_max))
        inventario.pop('desfibrilador');h.hp=0;h.vivo=False;n=inventario['bateria'];ok,msg=usar_item_batalla('bateria',h);assert not ok and inventario['bateria']==n
        h.ultimo_comando={'accion':'objeto','detalle':'bateria'};assert comando_auto(h)=='atacar'
        assert item_combate_valido('estimulante') and not item_combate_valido(True)
        inventario['reanimador']=4;inventario['bateria']=9;reanimacion_migrar();assert inventario['bateria']==10 and flags['baterias_reserva_migracion']==3
        reanimacion_migrar();assert flags['baterias_reserva_migracion']==3
        inventario['bateria']=6;assert retirar_baterias_anteriores()==3
        assert comprar_cantidad('estimulante',70,20)<=1
        inventario['estimulante']=10;r,hm,mm=asegurar_recursos('mira');r['hp']=0;caidos['mira']=1
        bateria_regalada_karmilla('mira');assert r['hp']==1 and inventario['estimulante']==10 and flags['karmilla_bateria_regalada']
        bateria_regalada_karmilla('mira');assert inventario['estimulante']==10
        assert len(EXAMEN_ALDRIC)==10 and 'estimulante' in EXAMEN_ALDRIC[-1][3]
        assert '1000' in next(t for n,t in MANUAL_SECCIONES if n=='Caídos y derrota')
        combate_actual=None;caidos={};reparto_conversacion=[]
    scene bg_forja_interior
    $ iniciar_conversacion_nodo('bram')
    $ qa_i=0
    while qa_i<len(COMBATE_DONES):
        $ player_don=COMBATE_DONES[qa_i]
        show screen say('Bram','El estimulante devuelve un punto de vida. La batería necesita una máquina; si Wren nos acompaña podemos usar la suya.')
        call screen qa_pausa
        $ qa_foto(player_don or 'sin-don')
        hide screen say
        $ qa_i+=1
    show screen say('Miranda','El estimulante alquímico cuesta setenta monedas y devuelve un punto de vida. La batería necesita un desfibrilador propio o a Wren en el equipo. No confundas una caída en combate con una muerte definitiva. Si el compañero cae, primero debes reanimarlo y después curarlo. Puedes llevar diez estimulantes y diez baterías. La máquina no se consume al usarla y puedes comprarla en Ciudadela por mil monedas.')
    call screen qa_pausa
    $ qa_foto('texto-largo')
    hide screen say
    show screen choice([QaMenuEntry('Una respuesta sencilla'),QaMenuEntry('Una respuesta mucho más larga que debe caber dentro de su marco sin tapar el resto de la conversación.')])
    call screen qa_pausa
    $ qa_foto('opciones')
    hide screen choice
    show screen battle_hud
    show screen battle_item_menu(b.heroes[0])
    call screen qa_pausa
    $ qa_foto('objetos-sin-maquina')
    hide screen battle_item_menu
    hide screen battle_hud
    $ combate_actual=None
    show screen qa_lectura
    $ flags["aldric_examen_aceptado"]=True
    call examen_pista_miranda
    hide screen qa_lectura
    $ qa_save=True
    call screen qa_pausa
    $ renpy.save('reanimacion')
    $ inventario['estimulante']=0
    $ renpy.load('reanimacion')
label qa_reanimacion_cargada:
    $ assert inventario['estimulante']==10
    $ assert flags['karmilla_bateria_regalada']
    $ (QA_DIR/'RESULTADO.json').write_text(qa_json.dumps({'estado':'PASS','reanimacion':'estimulante1PV; batería como poción, exige máquina/Wren; caída Wren y muerte definitiva; fuera y dentro de combate; CTB sin turno inmediato','economia':'70/95/1000; máquina única; capacidad diez separada; objetos antiguos conservados','karmilla':'estimulante inmediato sin superar capacidad ni repetir','dialogos':'siete marcos; texto largo; pista Miranda real; guardar/cargar','nota':'Pruebas aisladas, sin guardar ni modificar partida del autor.'},ensure_ascii=False,indent=2))
    $ renpy.quit()
