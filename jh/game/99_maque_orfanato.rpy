# Maque: secundaria autoral, aditiva y compatible con guardadas anteriores.
# El arte reutilizado del caballero zombi es provisional; no aplica propuestas PNG.
default maque_estado = {}
define maque_lio = Character("Lio", color="#b6d1df")
define maque_personaje = Character("Maque", color="#a9bba1")

init 999 python:
    from copy import deepcopy as _maque_copy
    from maque_estado import normalizar as _maque_normalizar, transicion as _maque_transicion, requisitos_inicio as _maque_requisitos, testimonios_pendientes as _maque_testimonios_pendientes, accion_maque as _maque_accion

    def maque_t(es,en):
        return en if _preferences.language == 'english' else es

    def maque_say(who,es,en):
        renpy.say(who,maque_t(es,en))

    def maque_menu(opciones):
        return renpy.display_menu([(maque_t(es,en),valor) for es,en,valor in opciones])

    def maque_guardada():
        # Loading only migrates fields; it never kidnaps children retroactively.
        store.maque_estado = renpy.python.RevertableDict(_maque_normalizar(store.maque_estado))
        # The portable exporter is initialized later (1200). Extend its runtime
        # whitelist only after init, without rewriting its shared JSON schemas.
        if 'BTM_PROGRESO_CAMPOS' in globals() and 'maque_estado' not in BTM_PROGRESO_CAMPOS:
            store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('maque_estado',)
            BTM_PROGRESO_TIPOS['maque_estado']='dict'
    config.after_default_callbacks.append(maque_guardada)
    config.after_load_callbacks.append(maque_guardada)

    def maque_evento(evento,preparado=False):
        anterior=_maque_normalizar(store.maque_estado)
        nuevo=_maque_transicion(anterior,evento,store.dia,store.bloque,preparado)
        store.maque_estado=renpy.python.RevertableDict(nuevo)
        return nuevo!=anterior

    def maque_preparado():
        # The active orphanage quest completes through Nerea's remedy hand-in.
        # Never create/force the obsolete milo_historia field to pass this gate.
        return _maque_requisitos(getattr(store,'milo_tratamiento',None),
            store.pan_orfanato,store.flags)

    def maque_pausado():
        return asalto_en_curso() or store.combate_actual is not None

    def maque_sincronizar():
        if maque_pausado():return
        maque_evento('activar',maque_preparado())
        maque_evento('noche')

    _maque_bloque_base=avanzar_bloque
    def avanzar_bloque():
        maque_sincronizar()
        resultado=_maque_bloque_base()
        maque_sincronizar()
        return resultado

    _maque_manana_base=avanzar_hasta_manana
    def avanzar_hasta_manana():
        maque_sincronizar()
        if not maque_pausado():
            # Sleeping jumps directly to morning in the legacy clock. Process
            # the skipped night with its own date, without moving that clock.
            store.maque_estado=renpy.python.RevertableDict(_maque_transicion(
                store.maque_estado,'noche',store.dia,'noche'))
        resultado=_maque_manana_base()
        maque_sincronizar()
        return resultado

    _maque_tiempo_base=tiempo_actualizar
    def tiempo_actualizar():
        _maque_tiempo_base()
        maque_sincronizar()

    _maque_visible_base=npc_visible
    def npc_visible(pid):
        if pid in store.maque_estado.get('perdidos',()):return False
        return _maque_visible_base(pid)

    # Children held outside the city cannot die as if they were in the orphanage.
    # Other people/groups and all assault rules remain untouched.
    _maque_asalto_preparar=asalto_preparar
    def asalto_preparar():
        resultado=_maque_asalto_preparar()
        for pid in store.maque_estado.get('perdidos',()):
            store.asalto.get('civiles',{}).pop(pid,None)
        return resultado

    def maque_testimonios_disponibles():
        interrumpido=bool(maque_pausado() or store.flags.get('asalto_ciudadela_iniciado') or store.flags.get('demo_destigio_resuelto'))
        return bool(store.current_node=='orfanato_ciudadela' and _maque_testimonios_pendientes(store.maque_estado,store.dia,store.bloque,interrumpido)
            and all(npc_visible(pid) for pid in ('milo_orfanato','nico_orfanato','lio')))

    def maque_diario(mid,titulo_es,titulo_en,objetivo_es,objetivo_en):
        objetivo=maque_t(objetivo_es,objetivo_en)
        if mid not in store.diario_misiones_secundarias:
            iniciar_mision(mid,maque_t(titulo_es,titulo_en),objetivo,objetivo)
        elif store.diario_misiones_secundarias[mid].get('estado')!='completada':
            actualizar_mision(mid,objetivo=objetivo)

    def maque_fondo(nodo):
        renpy.scene()
        renpy.show(NODOS[nodo]['bg'])

    def maque_acciones(nodo):
        if maque_pausado():return []
        s=_maque_normalizar(store.maque_estado)
        fase=s['fase'];acciones=[]
        if store.flags.get('llegada_ciudadela') and not store.flags.get('demo_destigio_resuelto'):
            if nodo=='barrio_refugiados' and s['lio']=='no_visto':
                acciones.append((maque_t('Un niño espera junto a los fardos','A child waits beside the bundles'),'maque_hallar_lio'))
            if nodo=='orfanato_ciudadela' and s['lio'] in ('encontrado','recuerdo') and store.flags.get('orfanato_abierto'):
                acciones.append((maque_t('Lio · Un lugar al que volver','Lio · Somewhere to return to'),'maque_acoger_lio'))
            if nodo=='barrio_refugiados' and s['lio']=='entregado':
                acciones.append((maque_t('Averiguar qué fue de la familia de Lio','Ask what happened to Lio’s family'),'maque_recuerdo_lio'))
        if nodo=='orfanato_ciudadela':
            if maque_testimonios_disponibles():
                acciones.append((maque_t('Escuchar lo que recuerdan los niños','Listen to what the children remember'),'maque_testimonios'))
            if s['lio']=='integrado' and 'lio' not in s['perdidos']:
                acciones.append((maque_t('Lio · ¿Cómo estás?','Lio · How are you doing?'),'maque_dialogo_lio'))
            if fase in ('falta_1','falta_2','preparar_guardia'):
                acciones.append((maque_t('Nerea · Las camas vacías','Nerea · The empty beds'),'maque_nerea'))
            if fase=='guardia' and store.bloque=='noche' and store.dia>=s['proxima_noche']:
                acciones.append((maque_t('Montar la guardia nocturna','Keep watch through the night'),'maque_guardia'))
            if fase=='rescate':
                acciones.append((maque_t('Regresar con los tres niños','Bring the three children home'),'maque_rescate'))
        if nodo=='avenida_principal' and fase=='indicios':
            acciones.append((maque_t('Buscar indicios de la desaparición','Look for clues to the disappearance'),'maque_indicios'))
        if nodo=='cruce_cueva_huida' and fase in ('rastro','cueva') and store.bloque=='noche':
            acciones.append((maque_t('Seguir la marca hacia la pared de raíces','Follow the mark towards the wall of roots'),'maque_cueva'))
        if store.asalto.get('fase')=='terminado':
            if nodo=='barrio_refugiados' and s['refugiados']=='pendiente':
                acciones.append((maque_t('Dos hermanos sin un adulto que los acompañe','Two siblings with no adult to care for them'),'maque_refugiados'))
            if nodo=='orfanato_ciudadela' and s['refugiados']=='encargo':
                acciones.append((maque_t('Buscar alojamiento para los dos hermanos','Find a home for the two siblings'),'maque_refugiados_entrega'))
        return acciones

    _maque_acciones_base=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        return list(_maque_acciones_base(nodo))+maque_acciones(nodo)

    # A side cave, not Ysolda's book cave nor the route used by the main story.
    for _mqid,_mqnombre in (('maque_vestibulo','Cueva de Maque · Vestíbulo'),
        ('maque_galeria','Cueva de Maque · Galería de las telas'),('maque_camara','Cueva de Maque · Cámara del farol')):
        NODOS[_mqid]={'bg':'bg_combate_cueva','npcs':[],'conexiones':{},'salvaje':False,'zona':'ciudadela'}
        MAPA_NOMBRE[_mqid]=_mqnombre

    for _mqid,_mqnombre,_mqlv in (('zombi_maque_centinela','Zombi de la cueva',14),('maque','Maque',16)):
        _mqd=_maque_copy(ENEMIGOS_DB['caballero_zombi'])
        for _k in ('hp','mp','atk','df','agi','mag','mdef'):_mqd.pop(_k,None)
        _mqd.update(nombre=_mqnombre,nivel=_mqlv,zona='ciudadela',jefe=_mqid=='maque',encuentro_aleatorio=False)
        if _mqid=='maque':
            _mqd.update(drops=[],oro_min=0,oro_max=0,exp=120)
        ENEMIGOS_DB[_mqid]=_mqd
        if 'caballero_zombi' in ARTE_ENEMIGOS_POSTDEMO:
            ARTE_ENEMIGOS_POSTDEMO[_mqid]=_maque_copy(ARTE_ENEMIGOS_POSTDEMO['caballero_zombi'])

    _maque_crear_base=crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        e=_maque_crear_base(eid,nivel_objetivo)
        if eid=='maque':
            e.trio_zombi=False
            e.hp_max=max(1,int(e.hp_max*2.5));e.hp=e.hp_max
            e.agi=max(1,int(e.agi*.8));e.sin_recompensa=False
            e.maque_turno=0
        return e

    def maque_magia(accion):
        # Reuse current engine entries, never mutate the shared repertoire.
        if accion in ('sombra','confusion'):
            mid='p_sombra' if accion=='sombra' else 'p_ilusion'
            m=_maque_copy(next(m for m in MAGIA_PROTA['sombra'] if m['id']==mid))
            if accion=='sombra':
                m.pop('estado',None) # No extra Vulnerable status on this boss.
                m['nombre']=maque_t('Sombra','Shadow')
            else:m['nombre']=maque_t('Ilusión','Illusion')
        elif accion=='paralisis':
            m=_maque_copy(next(m for m in MAGIAS['sable'] if m['id']=='golpe_nervio'))
            m['id']='maque_paralisis';m['nombre']=maque_t('Golpe al nervio','Nerve strike')
        else:raise ValueError('Acción mágica Maque desconocida: '+str(accion))
        return m

    _maque_ia_base=ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor,'db_id','')!='maque':return _maque_ia_base(actor)
        vivos=heroes_vivos()
        if not actor.vivo or not vivos:return maque_t('Maque pierde su objetivo.','Maque loses his target.')
        turno=getattr(actor,'maque_turno',0);actor.maque_turno=turno+1
        accion=_maque_accion(turno);actor.maque_ultima_accion=accion
        if accion=='aviso':
            return maque_t('Maque aspira el aire. El próximo golpe intentará robar vida: conviene defenderse.','Maque draws a breath. His next strike will steal life: brace for it.')
        objetivo=repertorio_rival(actor,vivos)
        if accion in ('vida','mana','veneno'):return zombi_tecnica(actor,objetivo,accion)
        m=maque_magia(accion)
        if not repertorio_usable(actor,m):
            actor.maque_ultima_accion='vida'
            return zombi_tecnica(actor,objetivo,'vida')
        return actor.nombre+': '+ejecutar_magia(actor,m,objetivo)

    _maque_pista_base=repertorio_pista
    def repertorio_pista(actor):
        if getattr(actor,'db_id','')=='maque':
            return maque_t('Anuncia el robo de vida; alterna drenajes, Sombra, parálisis, veneno y confusión. La magia consume PM; silenciarlo no impide sus golpes físicos.','He signals life theft, then cycles drains, Shadow, paralysis, poison and confusion. Magic costs MP; silence does not stop his physical strikes.')
        return _maque_pista_base(actor)

label maque_hallar_lio:
    if maque_estado.get('lio','no_visto')!='no_visto' or current_node!='barrio_refugiados':
        return
    $ maque_fondo('barrio_refugiados')
    $ maque_say(None,'El niño ha colocado dos piedras junto a un fardo. Cuando alguien se acerca, las endereza.','The child has placed two stones beside a bundle. Whenever someone comes near, he straightens them.')
    $ maque_say(p,'¿Estás esperando a alguien?','Are you waiting for someone?')
    $ maque_say(maque_lio,'A mis padres. Dijeron que no me moviera de donde estaban los carros. Después todos se movieron.','My parents. They told me to stay by the carts. Then everyone moved.')
    $ maque_say(p,'Podemos preguntar por ellos. No tienes que quedarte aquí solo.','We can ask after them. You don’t have to stay here alone.')
    $ _mq_op=maque_menu([('Ofrecerle ir con Nerea','Offer to take him to Nerea','ir'),('Volver después','Come back later','volver')])
    if _mq_op!='ir':
        return
    $ maque_evento('hallar_lio')
    $ maque_diario('maque_lio','Un lugar al que volver','Somewhere to return to','Acompaña a Lio al orfanato junto al templo.','Take Lio to the orphanage beside the temple.')
    $ maque_say(maque_lio,'Pero si vuelven…','But if they come back…')
    $ maque_say(p,'Dejaremos aviso aquí. Primero vamos a un lugar donde sepan tu nombre.','We’ll leave word here. First, let’s get you somewhere people know your name.')
    return

label maque_acoger_lio:
    if current_node!='orfanato_ciudadela' or not flags.get('orfanato_abierto'):
        return
    $ maque_fondo('orfanato_ciudadela')
    show aprendiz_sacerdote1 at sprite_dialogo
    if maque_estado.get('lio')=='encontrado':
        $ maque_say(aprendiz_sacerdote,'Hay sitio. No voy a prometer que todo estará bien esta noche, Lio. Sí que sabremos dónde estás.','There’s room. I won’t promise everything will be all right tonight, Lio. I can promise we’ll know where you are.')
        $ maque_say(maque_lio,'No quiero que cambien mi nombre en la lista. Si lo cambian, no van a encontrarme.','Don’t change my name on the list. They won’t find me if you change it.')
        $ maque_say(aprendiz_sacerdote,'Se queda como tú lo dices. Ahora averiguaremos qué pasó con los otros carros.','We’ll write it exactly as you say it. Now let’s find out what happened to the other carts.')
        $ maque_evento('acompanar_lio')
        $ maque_diario('maque_lio','Un lugar al que volver','Somewhere to return to','Pregunta por la familia de Lio en el barrio de refugiados.','Ask about Lio’s family in the refugee quarter.')
    elif maque_estado.get('lio')=='recuerdo':
        $ maque_say(None,'Nerea se sienta junto a Lio. No le entrega la cinta como si pudiera reemplazar a nadie.','Nerea sits beside Lio. She does not offer him the ribbon as though it could replace anyone.')
        $ maque_say(aprendiz_sacerdote,'Los vieron en el camino de Aldenbrock. No lograron salir del ataque. Lo siento, Lio.','They were seen on the road from Aldenbrock. They didn’t make it out of the attack. I’m sorry, Lio.')
        $ maque_say(maque_lio,'Entonces las piedras no sirven.','Then the stones won’t help.')
        $ maque_say(aprendiz_sacerdote,'No para traerlos. Puedes quedártelas si las necesitas. No hay que guardar todo hoy.','They won’t bring them back. You can keep them if you need them. You don’t have to put everything away today.')
        $ maque_say(maque_lio,'¿Puedo dejar una junto a la cama?','Can I leave one by the bed?')
        $ maque_say(aprendiz_sacerdote,'Las dos, si quieres. Esa cama es tuya.','Both, if you like. That bed is yours.')
        $ maque_evento('integrar_lio')
        $ completar_mision('maque_lio',maque_t('Lio tiene alojamiento y supo qué ocurrió con su familia. Su duelo no termina con esta misión.','Lio has a home and knows what happened to his family. Finishing this quest does not end his grief.'))
        $ maque_sincronizar()
    hide aprendiz_sacerdote1
    return

label maque_recuerdo_lio:
    if maque_estado.get('lio')!='entregado' or current_node!='barrio_refugiados':
        return
    $ maque_say(None,'Una mujer reconoce la descripción de los padres de Lio entre los refugiados de Aldenbrock. Vio caer su carro durante la huida.','A woman recognises the description of Lio’s parents among the refugees from Aldenbrock. She saw their cart fall during the escape.')
    $ maque_say(None,'Conservó una cinta que ataba su equipaje. Ha estado buscando a quien preguntara por ellos.','She kept a ribbon from their luggage. She has been looking for someone asking after them.')
    $ maque_say(p,'Lo hablaremos con Nerea. No voy a dejarle la noticia y marcharme.','We’ll speak to Nerea. I’m not going to give him the news and walk away.')
    $ maque_evento('recuerdo_lio')
    $ maque_diario('maque_lio','Un lugar al que volver','Somewhere to return to','Habla con Nerea y Lio en el orfanato.','Speak to Nerea and Lio at the orphanage.')
    return

label maque_nerea:
    if current_node!='orfanato_ciudadela':
        return
    $ maque_fondo('orfanato_ciudadela')
    show aprendiz_sacerdote1 at sprite_dialogo
    if maque_estado.get('fase')=='falta_1':
        $ maque_say(aprendiz_sacerdote,'Milo no está. Su cama estaba vacía al pasar la ronda. No dejó nada preparado para salir.','Milo is missing. His bed was empty when the watch came through. He hadn’t packed anything.')
        $ maque_say(aprendiz_sacerdote,'Ya revisamos el templo y el barrio. Nico no lo ha visto. Necesito que miréis la salida hacia la avenida.','We’ve checked the temple and the quarter. Nico hasn’t seen him. Please check the way out towards the avenue.')
        $ maque_evento('informar_1')
        $ maque_diario('maque_camas','Las camas vacías','The empty beds','Busca indicios en la avenida principal.','Look for clues on the main avenue.')
    elif maque_estado.get('fase')=='falta_2':
        $ maque_say(aprendiz_sacerdote,'Ahora también falta Nico. La puerta seguía cerrada. Hay dos camas vacías y nadie oyó un grito.','Now Nico is gone too. The door was still locked. Two empty beds, and nobody heard a cry.')
        $ maque_say(p,'No se han marchado juntos. Alguien está entrando de noche.','They haven’t run away together. Someone is getting in at night.')
        $ maque_evento('informar_2')
        $ maque_diario('maque_camas','Las camas vacías','The empty beds','Organiza la guardia con Nerea; prepara una marca de rastro.','Arrange the watch with Nerea and prepare a tracking mark.')
    if maque_estado.get('fase')=='preparar_guardia':
        $ _mq_op=maque_menu([('Preparar una guardia y una marca de rastro','Prepare a watch and a tracking mark','preparar'),('Necesito preparar al grupo primero','I need to prepare the party first','volver')])
        if _mq_op=='preparar':
            $ maque_say(aprendiz_sacerdote,'Lio se queda en la habitación interior conmigo. No voy a dejarlo en una ventana para atraer a nadie.','Lio stays in the inner room with me. I’m not leaving him by a window to lure anyone in.')
            $ maque_say(p,'Guardias en los accesos. Si intenta escapar, esta marca se pegará a lo que lleve. No necesita un niño de cebo.','Guards at the entrances. If it tries to escape, this mark will stick to whatever it is carrying. We don’t need a child as bait.')
            $ maque_evento('preparar_guardia')
            $ maque_diario('maque_camas','Las camas vacías','The empty beds','Regresa al orfanato una noche posterior a la segunda desaparición.','Return to the orphanage on a night after the second disappearance.')
    hide aprendiz_sacerdote1
    return

label maque_indicios:
    if current_node!='avenida_principal' or maque_estado.get('fase')!='indicios':
        return
    $ maque_say(None,'Una hebra de la manta de Milo quedó en el pestillo exterior. Más allá, la calle está limpia.','A thread from Milo’s blanket is caught on the outer latch. Beyond it, the street is clear.')
    $ maque_say(p,'No abrió la puerta desde dentro. Alguien lo sacó por aquí.','He didn’t open the door from inside. Someone took him out this way.')
    $ maque_say(None,'Los vecinos recuerdan una figura encorvada al otro lado del arco. Cada uno señala una calle distinta. Nadie sabe dónde acababa realmente el callejón.','Neighbours remember a hunched figure beyond the arch. Each points to a different street. Nobody can agree where the alley actually ended.')
    $ maque_evento('investigar')
    $ maque_diario('maque_camas','Las camas vacías','The empty beds','Consulta a Nerea después de la próxima noche. La búsqueda inicial no localizó a Milo.','Check with Nerea after the next night. The first search did not find Milo.')
    return

label maque_guardia:
    if current_node!='orfanato_ciudadela' or maque_estado.get('fase')!='guardia' or bloque!='noche' or dia<maque_estado.get('proxima_noche',0):
        return
    $ maque_fondo('orfanato_ciudadela')
    $ maque_say(None,'La guardia ve una pared donde debería haber una puerta. Nerea grita desde el otro lado. La falsa pared se deshace cuando el grupo la atraviesa.','The watch sees a wall where a doorway should be. Nerea shouts from the other side. The false wall breaks apart as the party pushes through it.')
    $ maque_say(None,'Una figura lleva a Lio hacia el patio. El niño se mueve, adormecido. Un guardia alcanza el borde del saco con la marca antes de que la figura cruce el muro.','A figure carries Lio towards the yard. The drowsy child stirs. A guard catches the edge of the sack with the mark before the figure clears the wall.')
    $ maque_say(p,'¡Seguid la marca! ¡Nerea, asegura al resto!','Follow the mark! Nerea, keep everyone else safe!')
    $ maque_evento('vigilar')
    $ current_node='cruce_cueva_huida'
    $ registrar_nodo_actual()
    $ maque_fondo(current_node)
    $ maque_say(None,'El rastro cruza el Bosque del sur. Al llegar al cruce, parece hundirse en una pared de raíces. No conduce a la cueva conocida.','The trail crosses the southern woods. At the crossroads, it seems to sink into a wall of roots. It does not lead to the familiar cave.')
    $ maque_diario('maque_camas','Las camas vacías','The empty beds','Sigue la marca en el cruce del Bosque del sur. Lio sigue vivo; la entrada está oculta.','Follow the mark at the southern forest crossroads. Lio is alive; the entrance is concealed.')
    return

label maque_cueva:
    if current_node!='cruce_cueva_huida' or bloque!='noche' or maque_estado.get('fase') not in ('rastro','cueva'):
        return
    $ maque_evento('entrar')
    $ maque_say(None,'La marca no atraviesa roca. La luz del farol proyecta una pared falsa. Al cubrirla, aparece un paso entre las raíces.','The mark does not pass through stone. The lantern’s light casts a false wall. Covering it reveals a passage between the roots.')
    $ _mq_seguir=True
    while _mq_seguir:
        $ current_node='maque_vestibulo'
        $ maque_fondo(current_node)
        $ registrar_nodo_actual()
        if 'zombis' not in maque_estado.get('salas',()):
            $ _mq_op=maque_menu([('Abrir paso entre los zombis','Fight through the zombies','zombis'),('Retirarse para preparar al grupo','Withdraw and prepare the party','salir')])
            if _mq_op=='salir':
                $ _mq_seguir=False
            else:
                call iniciar_batalla([crear_enemigo_db('zombi_maque_centinela') for _ in range(3)],'bg_combate_cueva')
                if _return:
                    $ maque_evento('zombis')
                else:
                    $ _mq_seguir=False
        elif 'aranas' not in maque_estado.get('salas',()):
            $ current_node='maque_galeria'
            $ maque_fondo(current_node)
            $ _mq_op=maque_menu([('Atravesar la galería de las arañas venenosas','Cross the venomous spiders’ gallery','aranas'),('Salir sin perder lo avanzado','Leave without losing progress','salir')])
            if _mq_op=='salir':
                $ _mq_seguir=False
            else:
                call iniciar_batalla([crear_variante_cueva('arana_pedernal','Ponzoñosa') for _ in range(2)],'bg_combate_cueva')
                if _return:
                    $ maque_evento('aranas')
                else:
                    $ _mq_seguir=False
        elif not maque_estado.get('foco'):
            $ current_node='maque_camara'
            $ maque_fondo(current_node)
            $ maque_say(None,'Tierra húmeda bajo las mantas. Huele a tela guardada demasiado tiempo y a algo que no tapa el farol. Tres mantas ocupadas. Pan, agua y cuencos cuidadosamente lavados. Los niños respiran, pero ninguno consigue incorporarse.','Damp earth beneath the blankets. The air smells of long-stored cloth and something the lantern cannot hide. Three occupied blankets. Bread, water and carefully washed bowls. The children are breathing, but none can sit up.')
            $ maque_say(None,'Más arriba cuelgan otras tiras de tela, secas y endurecidas. Nadie las ha colocado junto a los cuencos limpios.','More strips of cloth hang higher up, dry and stiff. Nobody has put them beside the clean bowls.')
            $ maque_say(p,'Todavía respiran. Primero quitamos eso. Luego los sacamos.','They’re still breathing. First we get that off them. Then we get them out.')
            $ maque_say(None,'Una línea tenue une cada cama con el soporte del farol. El grupo la cubre con las mantas y retira los cuencos marcados. La presión sobre los niños cede.','A faint line joins each bed to the lantern’s stand. The party covers it with the blankets and removes the marked bowls. The pressure on the children eases.')
            $ maque_evento('foco')
            $ maque_diario('maque_camas','Las camas vacías','The empty beds','El drenaje de los niños está cortado. Maque bloquea la salida.','The children’s drain has been cut off. Maque blocks the exit.')
        else:
            $ current_node='maque_camara'
            $ maque_fondo(current_node)
            $ _mq_op=maque_menu([('Exigirle a Maque que los deje salir','Demand that Maque let them leave','hablar'),('Enfrentarse a Maque','Confront Maque','luchar'),('Volver a la entrada','Return to the entrance','salir')])
            if _mq_op=='salir':
                $ _mq_seguir=False
            else:
                if _mq_op=='hablar':
                    $ maque_say(p,'Los niños salen con nosotros. Apártate.','The children are coming with us. Step aside.')
                    $ maque_say(maque_personaje,'No los despertéis. Todavía no.','Don’t wake them. Not yet.')
                    $ maque_say(None,'La figura cierra el paso. Bajo la ropa se mueve algo rígido; el olor empeora al acercarse.','The figure blocks the passage. Something stiff shifts beneath the clothes; the smell grows worse as it comes closer.')
                call iniciar_batalla([crear_enemigo_db('maque')],'bg_combate_cueva')
                if _return:
                    $ maque_evento('vencer_maque')
                    $ _mq_seguir=False
                else:
                    $ _mq_seguir=False
    $ current_node='cruce_cueva_huida'
    if maque_estado.get('fase')=='rescate':
        call maque_rescate
    else:
        $ maque_say(None,'La marca conserva el camino. Las salas despejadas siguen despejadas; podéis volver otra noche.','The mark preserves the route. Cleared rooms stay cleared; you can return another night.')
        $ maque_fondo(current_node)
    return

label maque_rescate:
    if maque_estado.get('fase')!='rescate':
        return
    $ maque_say(None,'El grupo lleva a los tres niños al orfanato. Están débiles; haber cortado el drenaje no devuelve de golpe lo perdido.','The party brings all three children back to the orphanage. They are weak; stopping the drain does not instantly restore what was taken.')
    $ current_node='orfanato_ciudadela'
    $ registrar_nodo_actual()
    $ maque_fondo(current_node)
    show aprendiz_sacerdote1 at sprite_dialogo
    $ maque_say(aprendiz_sacerdote,'Milo. Nico. Lio. Primero os contamos, luego os dejamos descansar. No tenéis que explicar nada esta noche.','Milo. Nico. Lio. First we count you, then we let you rest. You don’t have to explain anything tonight.')
    $ maque_say(maque_lio,'¿Mis piedras siguen ahí?','Are my stones still there?')
    $ maque_say(aprendiz_sacerdote,'Junto a tu cama. Nadie la ha ocupado.','By your bed. Nobody has taken it.')
    $ maque_evento('cerrar_rescate')
    $ completar_mision('maque_camas',maque_t('Milo, Nico y Lio regresaron. Maque no volverá a llevárselos; su recuperación necesita tiempo.','Milo, Nico and Lio are home. Maque will not take them again; recovery will take time.'))
    if not maque_estado.get('recompensa'):
        $ maque_evento('cobrar')
        $ registrar_recompensa(maque_t('Las camas vacías','The empty beds'),experiencia=180)
    hide aprendiz_sacerdote1
    return

label maque_testimonios:
    if not maque_testimonios_disponibles():
        return
    $ maque_fondo('orfanato_ciudadela')
    show aprendiz_sacerdote1 at sprite_dialogo
    $ maque_say(None,'El desayuno ya está recogido. Nerea dobla una manta; los niños no están sentados como si tuvieran que declarar.','Breakfast has been cleared away. Nerea folds a blanket; the children are not lined up to give a statement.')
    $ maque_say(milo_orfanato,'En el sueño estaba papá. Tenía su sombrero de paja. Ahora sé que era un sueño. Allí no quería despertarme.','Dad was in the dream. He had his straw hat on. I know now it was a dream. Back there, I didn’t want to wake up.')
    $ maque_say(nico_orfanato,'Yo veía a mi familia. Cuando iba a despertarme aparecía el amigo. Decía que podía quedarme un poquito más.','I saw my family. When I was about to wake up, our friend would come. He said I could stay a little longer.')
    $ maque_say(maque_lio,'No era nuestro amigo aquí. Aquí nos llevó sin preguntar.','He wasn’t our friend out here. Out here he took us without asking.')
    $ maque_say(None,'Nico tira del borde de una manga. Nadie le exige que escoja un recuerdo distinto.','Nico tugs at the edge of his sleeve. Nobody asks him to choose a different memory.')
    $ maque_say(nico_orfanato,'En el sueño sí lo parecía.','He seemed like one in the dream.')
    $ maque_say(maque_lio,'Una vez dijo: «Antes, cuando se me pasaba el hambre, me quedaba solo».','Once he said, “Before, when I wasn’t hungry anymore, I’d be all alone.”')
    $ maque_say(milo_orfanato,'Yo le dije que podíamos guardarle pan.','I told him we could save him some bread.')
    $ maque_say(None,'Nerea deja de doblar la manta. Mantiene las manos sobre ella un instante y después alisa una esquina.','Nerea stops folding the blanket. For a moment she keeps her hands on it; then she smooths one corner.')
    $ maque_say(aprendiz_sacerdote,'No tenías que darle nada, Milo. ¿Quieres sentarte junto a la ventana?','You didn’t owe him anything, Milo. Would you like to sit by the window?')
    $ maque_say(milo_orfanato,'Pero con la puerta abierta.','With the door open, though.')
    $ maque_say(aprendiz_sacerdote,'Con la puerta abierta. Yo me quedo aquí.','With the door open. I’ll be right here.')
    if maque_evento('escuchar_testimonios'):
        $ agregar_diario(maque_t('Los niños hablaron de sus sueños cuando estuvieron listos. Nerea se quedó con ellos.','The children spoke about their dreams when they were ready. Nerea stayed with them.'))
    hide aprendiz_sacerdote1
    return

label maque_dialogo_lio:
    if current_node!='orfanato_ciudadela' or maque_estado.get('lio')!='integrado' or 'lio' in maque_estado.get('perdidos',()):
        return
    if maque_estado.get('fase')=='cerrada':
        $ maque_say(maque_lio,'Nico dice que si ronco me tira una almohada. Antes nadie podía despertarme allí. Aquí prefiero que me la tire.','Nico says he’ll throw a pillow at me if I snore. Nobody could wake me up back there. Here, I’d rather he threw it.')
    elif maque_estado.get('perdidos'):
        $ maque_say(maque_lio,'Nerea dice que están buscándolos. Me lo repite aunque no se lo pregunte. Creo que sabe que iba a preguntar.','Nerea says they’re looking for them. She keeps telling me, even when I don’t ask. I think she knows I was going to.')
    else:
        $ maque_say(maque_lio,'Milo quiere ponerles nombre a mis piedras. Le dije que ya tienen dueño, que no es lo mismo.','Milo wants to name my stones. I told him they already have an owner. That’s not the same thing.')
    return

label maque_refugiados:
    if current_node!='barrio_refugiados' or asalto.get('fase')!='terminado' or maque_estado.get('refugiados','pendiente')!='pendiente':
        return
    $ maque_say(None,'Dos hermanos esperan a que se reparta alojamiento. Llegaron como refugiados de otra aldea antes del asalto; sus padres murieron en la violencia que alcanzó el barrio. No conocen a nadie que pueda hacerse cargo.','Two siblings wait to be assigned lodging. They arrived as refugees from another village before the assault; their parents died in the violence that reached the quarter. They have nobody here who can care for them.')
    $ maque_say(None,'La mayor responde por los dos hasta que el pequeño tira de su manga: quiere decir él mismo cómo se llama. Ella le alisa el cuello y se queda escuchando.','The older child answers for both of them until her brother tugs her sleeve: he wants to give his own name. She straightens his collar and listens.')
    $ _mq_op=maque_menu([('Acompañarlos y preguntar a Nerea','Accompany them and speak to Nerea','ayudar'),('Volver cuando podamos acompañarlos','Return when we can go with them','volver')])
    if _mq_op!='ayudar':
        return
    $ maque_evento('ofrecer_refugiados',True)
    $ flags['orfanato_abierto']=True
    $ maque_diario('maque_refugiados','Un techo después del asalto','A home after the assault','Lleva a los dos hermanos al orfanato y organiza su alojamiento con Nerea.','Take the siblings to the orphanage and arrange their care with Nerea.')
    return

label maque_refugiados_entrega:
    if current_node!='orfanato_ciudadela' or maque_estado.get('refugiados')!='encargo' or asalto.get('fase')!='terminado':
        return
    $ maque_fondo('orfanato_ciudadela')
    show aprendiz_sacerdote1 at sprite_dialogo
    $ maque_say(aprendiz_sacerdote,'No prometo camas perfectas. Prometo que nadie tendrá que contar la misma pérdida a cinco desconocidos para conseguir una manta.','I can’t promise perfect beds. I can promise you won’t have to tell five strangers about the same loss just to get a blanket.')
    $ maque_say(p,'Están en la lista del refugio. Dejaremos allí la nueva dirección.','They’re on the shelter’s list. We’ll leave their new address there.')
    $ maque_evento('entregar_refugiados')
    $ completar_mision('maque_refugiados',maque_t('Los hermanos tienen alojamiento y quedan registrados para que sus conocidos puedan encontrarlos.','The siblings have a home, and their new address is recorded so people who know them can find them.'))
    hide aprendiz_sacerdote1
    return
