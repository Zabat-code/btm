# Laboratorio temporal: excluido de las demos junto a las herramientas F10.
default dev_revision_activa = False
default dev_revision_don = "sombra"

init 810 python:
    from functools import lru_cache as _dev_cache
    DEV_RECORRIDO = [
        ('aldea','Aldea · preparación inicial',1,1,'plaza',[]),
        ('puente','Antes del puente · los tres amigos',10,1,'bosque_gris',['mira','dorian']),
        ('ciudad','Llegada a Ciudadela',8,2,'puertas_ciudadela',['mira']),
        ('norte','Norte · primeras expediciones',10,5,'sendero_montana',['mira','theron']),
        ('cueva','Dorian recuperado · cueva',12,12,'cueva_dorian_ciudadela',['mira','dorian']),
        ('previa','Antes del asalto',18,29,'ciudadela_plaza',['mira','dorian']),
    ]
    def dev_revision_preparar(clave='cueva'):
        entrada=next(x for x in DEV_RECORRIDO if x[0]==clave)
        _,_,lv,d,nodo,grupo=entrada
        store.flags={}
        store.campana_etapa='previa'
        store.asalto={}
        store.current_node=nodo
        store.dia=store.dia_ciudadela=d
        store.bloque='mañana'
        store.player_name='Kael'
        store.player_don=store.dev_revision_don
        store.nivel=lv
        store.exp_actual=0
        fila=fila_progresion('prota',lv)
        for atributo,codigo in [('fuerza','fue'),('defensa','def'),('agilidad','agi'),('vitalidad','vit'),('intelecto','int'),('sabiduria','sab'),('voluntad','vol'),('percepcion','per'),('suerte','sue')]:
            setattr(store,atributo,fila[codigo])
        store.oro=1500
        store.inventario={'pocion':5,'eter':5,'antidoto':5,'estimulante':3,'espada_militar':1,'arco_curvo':1,'martillo_acorazado':1}
        store.armas_poseidas=['corte','punzante','mazas','impacto']
        store.arma_elegida='corte'
        store.armas_objetos_equipo={}
        store.armas_equipo={}
        store.party_activa=list(grupo)
        store.party_reserva=[p for p in GS_COMPANIONS if p not in grupo] if clave in ('cueva','previa') else []
        store.recursos_party={};store.estados_party={};store.caidos={}
        store.continuidad_personajes={}
        store.flags['arma_inicial']=True
        if clave not in ('aldea','puente'):
            store.flags.update(llegada_ciudadela=True,dorian_perdido=True,reencuentro_refugiados=True,irene_bienvenida=True)
        if clave in ('cueva','previa'):
            store.flags.update(dorian_recuperado=True,buscar_dorian=True)
        for pid in store.party_activa+store.party_reserva:
            store.flags[pid+'_reclutado']=True
        store.flags['wren_reclutada']='wren' in store.party_activa+store.party_reserva
        store.flags['wren_combates_restantes']=0
        store.nodos_visitados=[nodo]
        store.gameshark_god_mode=False;store.gameshark_one_hit=False
        store.gameshark_no_encounters=False;store.gameshark_bypass_locks=False
        restaurar_grupo()
        FilePage('F10')()

    def dev_revision_volver():
        for pantalla in ('battle_hud','battle_menu','ritual_ritmo','ritual_secuencia','pantalla_mochila','dev_revision_control','dev_herramientas','gameshark_panel'):
            renpy.hide_screen(pantalla)
        store.combate_actual=None
        renpy.set_return_stack([])
        renpy.jump('dev_revision_inicio')

    @_dev_cache(maxsize=2048)
    def dev_dialogo_lineas(label):
        # Lectura solamente: nunca ejecutar Python, premios, viajes ni llamadas.
        nodo=renpy.game.script.namemap.get(label)
        resultado=[]
        def visitar(bloque):
            for n in bloque:
                if isinstance(n,renpy.ast.Say):
                    resultado.append((n.who,n.what))
                elif isinstance(n,renpy.ast.If):
                    for condicion,rama in n.entries:
                        visitar(rama)
                elif isinstance(n,renpy.ast.While):
                    visitar(n.block)
                elif isinstance(n,renpy.ast.Menu):
                    for titulo,condicion,rama in n.items:
                        if rama:
                            visitar(rama)
        if isinstance(nodo,renpy.ast.Label):
            visitar(nodo.block)
        return resultado

    @_dev_cache(maxsize=1)
    def dev_catalogo_personajes():
        encontrados=set()
        for nodo in renpy.game.script.namemap.values():
            nombre=nodo.name
            if isinstance(nombre,str) and isinstance(nodo,renpy.ast.Label):
                for quien,texto in dev_dialogo_lineas(nombre):
                    if quien and quien.isidentifier():
                        try:
                            if isinstance(renpy.python.py_eval(quien),renpy.character.ADVCharacter):
                                encontrados.add(quien)
                        except Exception:
                            pass
        return sorted(encontrados)

    def dev_dialogos_catalogo(personaje, filtro=''):
        salida=[]
        for nodo in renpy.game.script.namemap.values():
            nombre=nodo.name
            if not isinstance(nombre,str) or not isinstance(nodo,renpy.ast.Label):continue
            archivo=nodo.filename.replace('\\','/').split('/')[-1]
            if archivo.startswith(('95','96','97','98','99')) or nombre.startswith('_'):continue
            lineas=dev_dialogo_lineas(nombre)
            if any(w==personaje for w,t in lineas) and filtro.casefold() in nombre.casefold():
                salida.append((nombre,archivo,len(lineas)))
        return sorted(salida)

    def dev_dialogo_texto(texto):
        try:
            return renpy.substitute(texto)
        except Exception:
            import re
            return re.sub(r'\[[^\]]+\]','…',texto)

screen dev_revision_control():
    zorder 250
    if dev_revision_activa:
        key "K_F9" action Function(dev_revision_volver)
        frame:
            xpos 1000 ypos 665 xsize 270
            background Solid("#15202bee") padding (8,4)
            textbutton "Volver a pruebas · F9" text_size 17 action Function(dev_revision_volver)

screen dev_revision_selector():
    modal True
    add Solid("#101923ee")
    frame:
        xalign .5 yalign .5 xsize 1040 ysize 650
        padding (24,18) background Solid("#15202b")
        vbox:
            spacing 9
            text "RECORRIDO DE PRUEBA · PARTIDA TEMPORAL" size 28 color "#f4dfad"
            text "F9 vuelve aquí. Salir restaura tu partida. Niveles/días orientativos; no certifican el balance. Guardados manuales: página F10." size 17 xmaximum 970
            hbox:
                spacing 8
                for don in (None,'fuego','agua','tierra','aire','luz','sombra'):
                    textbutton (don.capitalize() if don else 'Sin Don') text_size 17 action SetVariable('dev_revision_don',don) selected dev_revision_don==don
            viewport:
                ysize 430 mousewheel True scrollbars "vertical"
                vbox:
                    spacing 7
                    textbutton "Mochila · todas las pestañas, grupo y armas" action Return(('ui','mochila'))
                    textbutton "Theron · Analizar enemigo normal, primera pelea" action Return(('combate','normal'))
                    textbutton "Theron · Analizar enemigo normal conocido" action Return(('combate','conocido'))
                    textbutton "Theron · Analizar Gorrak (jefe, nunca ficha)" action Return(('combate','jefe'))
                    textbutton "Coliseo · tres enemigos y estados a los pies" action Return(('combate','estados'))
                    for clave,titulo,lv,d,nodo,grupo in DEV_RECORRIDO:
                        textbutton (titulo+' · nivel '+str(lv)+' / día '+str(d)) action Return(('recorrido',clave))
            textbutton "Salir y restaurar partida" action Return(False)

screen dev_catalogo_control():
    zorder 250
    key "K_F9" action Jump('dev_catalogo_inicio')
    frame:
        xpos 1000 ypos 665 xsize 270 background Solid('#15202bee') padding (8,4)
        textbutton "Volver al catálogo · F9" text_size 17 action Jump('dev_catalogo_inicio')

screen dev_dialogos_selector():
    modal True
    default personaje='mira'
    default filtro=''
    add Solid('#101923ee')
    frame:
        xalign .5 yalign .5 xsize 1080 ysize 650 padding (24,18) background Solid('#15202b')
        vbox:
            spacing 10
            text "DIÁLOGOS · LECTURA SIN ACTIVAR MISIONES" size 27 color '#f4dfad'
            text "Incluye variantes condicionales en orden de guion; pueden contradecirse. No ejecuta premios, batallas ni decisiones. Contiene spoilers." size 17 xmaximum 1010
            viewport:
                xsize 990 ysize 90 mousewheel True scrollbars 'vertical'
                vpgrid:
                    cols 6 spacing 4
                    for pid in dev_catalogo_personajes():
                        textbutton pid.replace('_',' ').capitalize() xsize 155 text_size 14 action SetScreenVariable('personaje',pid)

            hbox:
                text (personaje.capitalize()+" · buscar escena: ") size 18
                input value ScreenVariableInputValue('filtro') length 60 size 18
            viewport:
                ysize 340 mousewheel True scrollbars 'vertical'
                vbox:
                    spacing 6
                    for nombre,archivo,cantidad in dev_dialogos_catalogo(personaje,filtro):
                        textbutton (nombre.replace('_',' ')+' · '+str(cantidad)+' líneas') text_size 17 action Return((personaje,nombre))
            textbutton "Salir y restaurar partida" action Return(False)

label dev_revision_inicio:
    if not config.developer:
        return
    $ dev_revision_activa=True
    hide screen dev_revision_control
    call screen dev_revision_selector
    if _return is False:
        $ dev_revision_activa=False
        return
    $ dev_revision_caso=_return
    $ dev_revision_preparar(dev_revision_caso[1] if dev_revision_caso[0]=='recorrido' else 'cueva')
    show screen dev_revision_control
    if dev_revision_caso[0]=='recorrido':
        call nodo_loop
    elif dev_revision_caso[0]=='ui':
        scene bg_ciudadela_plaza
        call screen pantalla_mochila
    else:
        python:
            party_activa[:]=['theron','mira']
            restaurar_grupo()
            bestiario_encuentros.clear()
            ids=['gorrak'] if dev_revision_caso[1]=='jefe' else (['gorrak','goblin_ratero','goblin_ratero'] if dev_revision_caso[1]=='estados' else ['goblin_ratero'])
            dev_revision_enemigos=[crear_enemigo_db(eid) for eid in ids]
            if dev_revision_caso[1]=='conocido':bestiario_encuentros['goblin_ratero']=1
            if dev_revision_caso[1]=='estados':
                for e in dev_revision_enemigos:e.estados.update(veneno=3,confusion=3)
                estados_party['prota']={'prisa':3,'proteger':3}
        "Prueba de combate real. Con Theron: Magia → Analizar (2 PM). Consulta después sus notas en Mochila → Bestiario. Primera pelea normal y jefes mantienen la ficha oculta. F9 termina la prueba."
        call iniciar_batalla(dev_revision_enemigos,'bg_combate_coliseo')
        call screen pantalla_mochila('bestiario')
    $ dev_revision_volver()
    return

label dev_catalogo_inicio:
    if not config.developer:
        return
    hide screen dev_catalogo_control
    $ limpiar_reparto()
    call screen dev_dialogos_selector
    if _return is False:
        return
    $ dev_catalogo_personaje,dev_catalogo_label=_return
    $ dev_catalogo_lineas=dev_dialogo_lineas(dev_catalogo_label)
    $ dev_revision_preparar("cueva")
    $ current_node="ciudadela_plaza"
    $ iniciar_conversacion_nodo(dev_catalogo_personaje)
    show screen dev_catalogo_control
    python:
        for dev_quien,dev_texto in dev_catalogo_lineas:
            try:
                dev_voz=renpy.python.py_eval(dev_quien) if dev_quien else None
            except Exception:
                dev_voz=None
            renpy.say(dev_voz,dev_dialogo_texto(dev_texto),interact=True)
    jump dev_catalogo_inicio
