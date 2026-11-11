# Acuerdos de magia/progresión, 12 octubre UTC. Balance provisional documentado.
default magia_reglas_version = 0

init 980 python:
    MAGIA_HOLY_NIVEL_WREN = 56  # Provisional, recupera la curva tardía existente.
    MAGIA_DEBUFF_ATRIBUTOS = {'debilidad','vulnerable','maldicion','calor'}
    MAGIA_ELEMENTOS_TEMPLO = ('fuego','agua','tierra','aire','luz')

    def magia_inicio_partida():
        store.magia_reglas_version=1
    config.start_callbacks.append(magia_inicio_partida)

    def magia_migrar_partida():
        if store.magia_reglas_version < 1:
            if store.flags.get('espiritu_luz_recompensa'):
                store.flags['wren_holy_legado']=True
            store.magia_reglas_version=1
        # Pruebas ya ganadas no requieren repetir la batalla para obtener la especial.
        if store.flags.get('prueba_don_completada') and store.player_don in RITUAL_SPIRITS:
            store.flags['magia_especial_kael_'+store.player_don]=True
    config.after_load_callbacks.append(magia_migrar_partida)

    def magia_probabilidad_proteger(obj,prob):
        # Solo el caso explícito confirmado; no inventar una función universal.
        return .30 if 'escudo' in getattr(obj,'estados',{}) and abs(prob-.50)<.000001 else prob

    _acuerdo_chance_original=chance_estado_elemental
    def chance_estado_elemental(obj,elemento,bono=0.):
        return magia_probabilidad_proteger(obj,_acuerdo_chance_original(obj,elemento,bono))

    _acuerdo_estado_original=aplicar_estado_obj
    def aplicar_estado_obj(obj,estado,turnos=None):
        return _acuerdo_estado_original(obj,estado,3 if estado in MAGIA_DEBUFF_ATRIBUTOS else turnos)

    def repertorio_estado(obj,m):
        est=m.get('estado')
        if not est or not obj.vivo:return False
        prob=m.get('prob')
        if prob is None:
            prob=chance_estado_elemental(obj,m.get('elemento'),m.get('chance_bonus',0))
        else:
            if obj.es_jefe:prob*=.4
            prob=magia_probabilidad_proteger(obj,prob)
        if m.get('elemento') and afinidad_elemental_obj(obj,m['elemento']) in ('nulo','absorbe'):return False
        return renpy.random.random()<prob and aplicar_estado_obj(obj,est,m.get('turnos'))

    def magia_holy_wren():
        return {'id':'holy','nombre':'Holy','nivel':MAGIA_HOLY_NIVEL_WREN,'mp':30,
                'tipo':'ofensiva','elemento':'luz','poder':58,'multiplicador':2.8,
                'repertorio':True,'descripcion':'Ofensiva decisiva individual de Luz. Wren la aprende al nivel 56 (balance provisional); no es regalo por visita.'}
    MAGIAS_ESPIRITU['wren']['magia'].update(nivel=MAGIA_HOLY_NIVEL_WREN,mp=30)

    def magia_especial_kael(elemento):
        if elemento not in RITUAL_SPIRITS:return None
        m={'id':'especial_kael_'+elemento,'nombre':'Holy' if elemento=='luz' else 'Magia especial · '+elemento.capitalize(),
           'nivel':1,'mp':30,'tipo':'ofensiva','elemento':elemento,'poder':58,
           'multiplicador':2.8,'repertorio':True,
           'descripcion':'Recompensa de la prueba del Don propio. Coste y potencia provisionales; nombres de las especiales distintas de Holy pendientes.'}
        estado={'fuego':'incendio','agua':'congelado','tierra':'pesado','aire':'desorientado','sombra':'eclipse'}.get(elemento)
        if estado:m.update(estado=estado,chance_bonus=.3)
        return m

    def magia_recompensa_kael(elemento):
        if elemento != store.player_don or elemento not in RITUAL_SPIRITS:return False
        clave='magia_especial_kael_'+elemento;nuevo=not store.flags.get(clave)
        store.flags[clave]=True;store.flags['prueba_don_completada']=True
        if elemento=='sombra':store.flags['sombra_interior_derrotada']=True
        actualizar_definitivas();ritual_bendicion('prota',elemento)
        if nuevo:agregar_diario('%s obtuvo %s al superar la prueba de su Don.'%(store.player_name or 'Protagonista',magia_especial_kael(elemento)['nombre']))
        return nuevo

    _acuerdo_magias_original=magias_actor
    def magias_actor(actor):
        lista=list(_acuerdo_magias_original(actor))
        if actor.pid=='wren':
            lista=[m for m in lista if m['id']!='holy']
            if store.nivel>=MAGIA_HOLY_NIVEL_WREN or store.flags.get('wren_holy_legado'):lista.append(magia_holy_wren())
        elif actor.pid=='prota' and store.player_don in RITUAL_SPIRITS and (store.flags.get('magia_especial_kael_'+store.player_don) or store.flags.get('prueba_don_completada')):
            lista.append(magia_especial_kael(store.player_don))
        return lista

    _acuerdo_usable_original=repertorio_usable
    def repertorio_usable(actor,m):
        if isinstance(m,Mapping):
            if actor.pid=='wren' and m.get('id')=='holy' and store.nivel<MAGIA_HOLY_NIVEL_WREN and not store.flags.get('wren_holy_legado'):return False
            if m.get('id','').startswith('especial_kael_') and (actor.pid!='prota' or m.get('elemento')!=store.player_don or not (store.flags.get('magia_especial_kael_'+store.player_don) or store.flags.get('prueba_don_completada'))):return False
        return _acuerdo_usable_original(actor,m)

    _acuerdo_ejecutar_original=ejecutar_magia
    def ejecutar_magia(actor,m,objetivo=None):
        if isinstance(m,Mapping) and actor.pid=='wren' and m.get('id')=='holy':m=magia_holy_wren()
        return _acuerdo_ejecutar_original(actor,m,objetivo)

    def magia_modo_templo(elemento,nodo=None):
        if elemento not in MAGIA_ELEMENTOS_TEMPLO:return None
        if nodo is not None and RITUAL_TEMPLOS.get(nodo)!=elemento:return None
        if store.flags.get('destigio_muerto'):return 'verdadero'
        return 'prueba' if store.player_don==elemento else 'espiritu'

    def magia_crear_guardian(elemento,modo):
        if elemento not in MAGIA_ELEMENTOS_TEMPLO or modo not in ('espiritu','prueba','verdadero'):raise ValueError('Encuentro elemental inválido')
        lv=store.nivel
        if modo=='espiritu':datos=(850+lv*10,80,35+lv//2,30+lv//3,28+lv//4,34+lv//2,28+lv//3);nombre='Espíritu de '+elemento.capitalize()
        elif modo=='prueba':datos=(2600,180,66,54,58,76,62);nombre='Dios antiguo de '+elemento.capitalize()+' · prueba contenida'
        else:datos=(5200,260,92,78,72,105,88);nombre='Dios antiguo de '+elemento.capitalize()+' · verdadero'
        hp,mp,atk,df,agi,mag,mdef=datos
        e=crear_enemigo(nombre,hp,mp,atk,df,agi,elemento,'impacto',True,'ritual_espiritu_'+elemento)
        e.mag=mag;e.mdef=mdef;e.magia_guardian_modo=modo;e.magia_guardian_turno=0
        e.afinidades_elementales[elemento]='absorbe' if modo=='verdadero' else 'resiste'
        # Repertorios distintos: la prueba nunca ejecuta las grandes magias del dios verdadero.
        estado={'fuego':'calor','agua':'mojado','tierra':'pesado','aire':'mareo'}.get(elemento)
        pulso={'id':modo+'_'+elemento+'_pulso','nombre':'Pulso elemental'+(' contenido' if modo=='prueba' else ''),'mp':4,'tipo':'ofensiva','elemento':elemento,'poder':10,'multiplicador':.7 if modo=='prueba' else 1.,'repertorio':True}
        if estado:pulso.update(estado=estado,prob=.5)
        if modo=='verdadero':
            linea=MAGIA_PROTA[elemento];mayor=next(m for m in linea if m.get('area') and m.get('multiplicador')==2.3)
            unico=next(m for m in linea if m.get('tipo')=='ofensiva' and not m.get('area') and m.get('multiplicador')==1.65)
            e.magia_guardian_repertorio=[dict(mayor,id='verdadero_'+elemento+'_area'),dict(unico,id='verdadero_'+elemento+'_golpe')]
            if elemento=='luz':e.magia_guardian_repertorio[1]=dict(magia_holy_wren(),id='verdadero_luz_holy')
            for m in linea:
                copia=dict(m,id='verdadero_'+elemento+'_'+m['id'])
                if not any(x['id']==copia['id'] for x in e.magia_guardian_repertorio):e.magia_guardian_repertorio.append(copia)
        else:e.magia_guardian_repertorio=[pulso]
        efecto={'fuego':'fuerza','agua':'regeneracion','tierra':'escudo','aire':'prisa','luz':'santuario'}[elemento]
        e.magia_guardian_apoyo={'id':modo+'_'+elemento+'_apoyo','nombre':'Resonancia de '+elemento,'tipo':'apoyo','efecto':efecto,'solo_self':True,'mp':8,'repertorio':True}
        return e

    _acuerdo_ia_original=ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        modo=getattr(actor,'magia_guardian_modo',None)
        if modo is None:return _acuerdo_ia_original(actor)
        aliados,rivales=repertorio_bandos(actor);vivos=[h for h in rivales if h.vivo]
        if not vivos:return actor.nombre+' no encuentra objetivo.'
        actor.magia_guardian_turno+=1;t=actor.magia_guardian_turno
        objetivo=min(vivos,key=lambda h:float(h.hp)/max(1,h.hp_max))
        if 'silencio' in actor.estados:
            actor.rep_carga=False
            return actor.nombre+': '+ejecutar_magia(actor,{'id':'guardian_fisico','nombre':'Golpe','tipo':'tecnica','fisica':True,'mp':0,'multiplicador':.6 if modo=='prueba' else 1.,'repertorio':True},objetivo)
        if modo=='verdadero' and t%4==1:
            actor.rep_carga=True
            return actor.nombre+' concentra su poder completo. Disipar o Silencio cancelan la descarga.'
        if modo=='verdadero' and t%4==2 and getattr(actor,'rep_carga',False):
            actor.rep_carga=False;m=actor.magia_guardian_repertorio[0]
        elif modo=='verdadero' and t%4==3:
            m=actor.magia_guardian_apoyo
        elif modo=='verdadero':
            disponibles=[x for x in actor.magia_guardian_repertorio[1:] if repertorio_usable(actor,x) and repertorio_objetivos(actor,x)]
            m=disponibles[(t//4-1)%len(disponibles)] if disponibles else {'id':'guardian_fisico','nombre':'Golpe','tipo':'tecnica','fisica':True,'mp':0,'repertorio':True}
        elif t%3==1:m=actor.magia_guardian_repertorio[0]
        elif t%3==2:m=actor.magia_guardian_apoyo
        else:m={'id':'guardian_fisico','nombre':'Golpe','tipo':'tecnica','fisica':True,'mp':0,'multiplicador':.6 if modo=='prueba' else 1.,'repertorio':True}
        if 'silencio' in actor.estados or not repertorio_usable(actor,m):
            actor.rep_carga=False
            m={'id':'guardian_fisico','nombre':'Golpe','tipo':'tecnica','fisica':True,'mp':0,'multiplicador':.6 if modo=='prueba' else 1.,'repertorio':True}
        return actor.nombre+': '+ejecutar_magia(actor,m,actor if not repertorio_hostil(m) else None if m.get('area') else objetivo)

    def magia_sombra_disponible(nodo=None):
        nodo=store.current_node if nodo is None else nodo;datos=NODOS.get(nodo,{})
        continente=datos.get('region_campana')=='FINAL' or datos.get('zona')=='continente_olvidado'
        return bool(continente and store.player_don=='sombra' and store.nivel>=50 and not store.flags.get('sombra_interior_derrotada') and not store.flags.get('prueba_don_completada'))

    _acuerdo_acciones_original=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        lista=list(_acuerdo_acciones_original(nodo))
        if magia_sombra_disponible(nodo):lista.append(('Don de Sombra · Enfrentar el reflejo de [player_name!q]','magia_prueba_sombra'))
        return lista

    MANUAL_SECCIONES += [('Acuerdos de magia','Proteger reduce a la mitad el daño recibido. Caso confirmado de estados: 50% pasa a 30%; las demás tasas no tienen regla general nueva. Debilitamientos de ataque/defensa: atributo a dos tercios durante tres acciones del afectado. Disipar elimina buenos y malos. Holy de Wren se aprende al nivel 56 provisional; [player_name!q]/Luz la obtiene de su prueba. Espíritus, dioses contenidos y dioses verdaderos tienen repertorios distintos. Los valores requieren balance de campaña.')]

label magia_prueba_sombra:
    if not magia_sombra_disponible():
        return
    call prueba_don_protagonista
    return
