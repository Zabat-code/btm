# Seis dobles de Kael y cinco triples de estrategia. Balance provisional.
default combo_actores_activos = []

init 986 python:
    import math as combo_math
    COMBO_DORIAN = {'id':'kael_dorian_acero','nombre':'Acero Fraternal','miembros':['prota','dorian'],'tipo':'inicial','tier':1,'costos':{'prota':2,'dorian':2}}
    COMBOS_INICIALES.append(COMBO_DORIAN)
    COMBOS_TRIPLES_LEGADO = list(TRIPLE_TECHS)
    TRIPLE_TECHS = [
        {'id':'triple_luz','nombre':'Juicio de Vida','miembros':['prota','mira','wren'],'costos':{'prota':6,'mira':8,'wren':8}},
        {'id':'triple_acero','nombre':'Tríada de Acero','miembros':['prota','dorian','sable'],'costos':{'prota':6,'dorian':4,'sable':6}},
        {'id':'triple_arcana','nombre':'Tríada Arcana','miembros':['prota','mira','theron'],'costos':{'prota':8,'mira':8,'theron':8}},
        {'id':'triple_caza','nombre':'Cacería Perfecta','miembros':['prota','elyra','sable'],'costos':{'prota':4,'elyra':8,'sable':6}},
        {'id':'triple_amparo','nombre':'Pacto de Amparo','miembros':['prota','elyra','wren'],'costos':{'prota':6,'elyra':8,'wren':10}},
    ]
    COMBO_ESTRATEGICOS = {c['id']:c for c in TRIPLE_TECHS+[COMBO_DORIAN]}

    def combo_participantes(c,actor):
        b=store.combate_actual
        if not b or actor not in b.heroes or actor.pid not in c['miembros']:return None
        mapa={h.pid:h for h in b.heroes if h.vivo and h.hp>0}
        triple=len(c['miembros'])==3
        aprendido=c['id'] in store.tecnicas_desbloqueadas
        if not aprendido and not all(store.afinidad.get(pid,100 if pid=='prota' else 0)>=(75 if triple else 15) for pid in c['miembros']):return None
        if c['id']=='kael_dorian_acero' and not store.flags.get('dorian_recuperado'):return None
        for pid in c['miembros']:
            h=mapa.get(pid)
            bloqueos=('congelado','sueno','aturdido','paralisis','confusion')
            if c['id'] in ('triple_arcana','triple_luz','triple_amparo'):bloqueos+=('silencio',)
            if h is None or h.mp<c['costos'][pid] or getattr(h,'turnos_combo_pendientes',0) or any(e in h.estados for e in bloqueos):return None
        if c['id']=='triple_arcana' and not store.player_don:return None
        return mapa

    _combo_disponibles_anterior=combos_disponibles
    def combos_disponibles(actor):
        # Conserva técnicas anteriores; sustituye solo los triples estratégicos.
        ids=set(COMBO_ESTRATEGICOS)
        anteriores=[c for c in _combo_disponibles_anterior(actor) if c['id'] not in ids]
        return anteriores+[dict(c,tipo='estrategico',tier=1) for c in COMBO_ESTRATEGICOS.values() if combo_participantes(c,actor)]

    def combo_fusion(elementos):
        e=set(elementos)
        if 'tierra' in e and 'agua' in e:return 0
        if 'tierra' in e and 'fuego' in e:return 1
        if 'agua' in e and 'fuego' in e:return 2
        if 'aire' in e and 'fuego' in e:return 3
        if 'sombra' in e:return 4
        return 7

    def combo_elementos(c,participantes):
        return [store.player_don or 'luz' if pid=='prota' else participantes[pid].elemento for pid in c['miembros']]

    class ComboVisual(renpy.Displayable):
        def __init__(self,combo,participantes,objetivos,duracion,**kwargs):
            super(ComboVisual,self).__init__(**kwargs)
            self.combo=combo;self.participantes=participantes;self.objetivos=objetivos;self.duracion=duracion
        def render(self,width,height,st,at):
            r=renpy.Render(1280,720);b=store.combate_actual
            if not b:return r
            p=min(.999,st/self.duracion);cid=self.combo['id'];c=r.canvas()
            miembros=[self.participantes[pid] for pid in self.combo['miembros']]
            apoyo=cid in ('kael_mira_auxilios','mira_wren','dorian_mira','dorian_wren','dorian_theron','kael_wren_prisa','triple_luz','triple_amparo')
            fisico=cid in ('kael_sable_escuela','kael_dorian_acero','triple_acero','triple_caza','sable_elyra')
            xs=[posicion_heroe_combate(b.heroes.index(h),b) for h in miembros]
            objetivos=self.objetivos or miembros
            txs=[posicion_enemigo_combate(b.enemies.index(o),b) if o in b.enemies else posicion_heroe_combate(b.heroes.index(o),b) for o in objetivos]
            tx=sum(txs)/len(txs);sx=sum(xs)/len(xs);union=(sx+tx)/2
            ataque_obj=self.combo.get('objetivo_visual')
            ataque_x=posicion_enemigo_combate(b.enemies.index(ataque_obj),b) if ataque_obj in b.enemies else tx
            def pegar(d,x,y):
                rr=renpy.render(d,1280,720,st,at);w,h=rr.get_size();r.blit(rr,(int(x-w/2),int(y-h/2)))
            elementos=combo_elementos(self.combo,self.participantes)
            for i,h in enumerate(miembros):
                x=xs[i];color=RITUAL_COLORES.get(elementos[i],'#eed7a0')
                paso=min(5,int(p*6))
                h_fisico=fisico or (cid=='triple_luz' and h.pid=='prota')
                if h_fisico and p>.35:
                    fase=max(0,min(1,(p-.35-i*.10)/.25));x+=(ataque_x-xs[i])*combo_math.sin(fase*combo_math.pi)
                    paso=4 if fase>.15 and fase<.85 else 0
                    if fase>.1 and fase<.9:
                        c.line(color,(int(x+25),380),(int(x-65),435),5+i)
                if ritual_pose_disponible(h):pegar(ritual_pose(h,paso),x,360)
                else:pegar(imagen_combate(_combo_sprite_anterior(h),205,395),x,342)
                if p<.52 and not h_fisico:
                    c.circle(color,(int(xs[i]-28),315),int(5+14*combo_math.sin(p*combo_math.pi/.52)),2)
                if not fisico and .32<p<.68:
                    q=min(1,(p-.32)/.32);mx=xs[i]+(union-xs[i])*q
                    for j in range(3):
                        idx={'fuego':8,'agua':5,'tierra':1,'aire':6,'luz':11,'sombra':3}.get(elementos[i],11)
                        pegar(ritual_recorte('materiales-v2.webp',idx,32+j*8),mx+combo_math.sin(p*20+j)*15,375+combo_math.cos(j*2+p*18)*25)
            if not fisico and not apoyo and .48<p<.70 and renpy.loadable('images/combos_20261012/fusiones-v1.webp'):
                pareja=['tierra','fuego'] if 'tierra' in elementos and 'fuego' in elementos else elementos[:2]
                indice=combo_fusion(pareja);fw,fh=COMBO_ATLAS_CELDA
                rec=im.Crop('images/combos_20261012/fusiones-v1.webp',((indice%4)*fw,(indice//4)*fh,fw,fh))
                tam=int(90+90*(p-.48)/.22)
                pegar(Transform(rec,xysize=(tam,tam)),union,385)
            if p>.58:
                q=min(1,(p-.58)/.28);atlas='images/combos_20261012/fusiones-v1.webp'
                fusion=5 if cid in ('kael_mira_auxilios','mira_wren','triple_luz') else 6 if apoyo else 7 if len(set(elementos))>=3 else combo_fusion(elementos)
                for k,o in enumerate(objetivos):
                    x=txs[k]
                    if apoyo:
                        colores=[RITUAL_COLORES.get(e,'#ffe9b5') for e in elementos[-2:]]
                        for z,color in enumerate(colores):
                            c.circle(color,(int(x),425),int(22+q*50+z*8),2)
                            for j in range(5):
                                a=p*8+j*1.256+z*.4;dx=combo_math.cos(a)*(30+q*32);dy=combo_math.sin(a)*22
                                pegar(ritual_recorte('materiales-v2.webp',11,16+int(q*12)),x+dx,410+dy-q*35)
                    if cid=='triple_caza':
                        pegar(ritual_recorte('estados-v2.webp',12+min(5,int(q*5)),140),x,405)
                    if not fisico and renpy.loadable(atlas):
                        # Atlas cuadrícula 4x2; dimensiones leídas del recurso integrado.
                        fw,fh=COMBO_ATLAS_CELDA
                        rec=im.Crop(atlas,((fusion%4)*fw,(fusion//4)*fh,fw,fh))
                        alto=(170 if apoyo else 220)*( .55+.45*q)
                        pegar(Transform(rec,xysize=(int(alto),int(alto))),x if apoyo else union+(x-union)*q,390)
                    elif not fisico:c.circle('#ffefbd',(int(x),415),int(20+q*45),3)
            renpy.redraw(self,0)
            return r

    COMBO_ATLAS_CELDA=(313,627) # Se ajusta al integrar el atlas generado.
    _combo_sprite_anterior=sprite_pose_combate
    def sprite_pose_combate(actor):
        if actor in store.combo_actores_activos:return Null(1,1)
        return _combo_sprite_anterior(actor)

    _combo_iconos_anterior=iconos_estados_ocultos
    def iconos_estados_ocultos(b):
        return bool(store.combo_actores_activos) or _combo_iconos_anterior(b)

    def combo_animar(c,participantes,objetivos):
        duracion={'completa':2.8,'rapida':1.,'instantanea':0}.get(persistent.ritmo_rituales,2.8)
        if not duracion or not renpy.get_screen('battle_hud'):return
        anteriores=list(store.combo_actores_activos)
        try:
            store.combo_actores_activos=[participantes[pid] for pid in c['miembros']]
            renpy.show_screen('combo_secuencia',visual=ComboVisual(c,participantes,objetivos,duracion))
            renpy.pause(duracion,hard=True)
        finally:
            renpy.hide_screen('combo_secuencia');store.combo_actores_activos=anteriores

    def combo_limpiar_animacion():
        store.combo_actores_activos=[];renpy.hide_screen('combo_secuencia')
    config.after_load_callbacks.append(combo_limpiar_animacion)

    def combo_golpe(h,obj,multiplicador=1.):
        if not obj.vivo:return 0
        valor=calcular_dano(h,obj);obj.impacto_critico=multiplicador>=1.5
        h._golpe_directo=True
        try:return obj.recibir_dano(int(valor*multiplicador),h)
        finally:h._golpe_directo=False

    def combo_magia_componente(h,obj,elemento,poder=12):
        if not obj.vivo:return 0
        valor,absorbe=dano_magico(h,obj,poder,elemento)
        if absorbe and valor<0:obj.curar(int(-valor*.25))
        return obj.recibir_dano(int(valor*1.25),h) if valor>0 else 0

    _combo_ejecutar_anterior=ejecutar_combo
    def ejecutar_combo(combo,actor):
        cid=combo.get('id')
        if cid not in COMBO_ESTRATEGICOS:
            # Los dobles y Unión usan ganchos después del pago y selección válidos.
            if cid in {c['id'] for c in DUAL_TECHS}:
                resultado=_combo_ejecutar_anterior(combo,actor)
                participantes={h.pid:h for h in heroes_vivos()}
                if all(pid in participantes for pid in combo['miembros']):
                    combo_animar(combo,participantes,heroes_vivos() if cid in ('dorian_mira','mira_wren','dorian_theron','dorian_wren') else enemigos_vivos())
                return resultado
            return _combo_ejecutar_anterior(combo,actor)
        b=store.combate_actual;c=COMBO_ESTRATEGICOS[cid];participantes=combo_participantes(c,actor)
        if not b:return 'No hay combate activo.'
        if not participantes:return cancelar_combo_freemium('Combo no disponible: participantes, afinidad, estados o PM.')
        apoyo=cid=='triple_amparo'
        objetivos=asalto_objetivos_directos() if not apoyo else heroes_vivos()
        if not objetivos:return cancelar_combo_freemium('No hay objetivo válido para el combo.')
        obj=None if apoyo else elegir_objetivo_combate(actor,objetivos,'battle_target')
        if not apoyo and obj not in asalto_objetivos_directos():return cancelar_combo_freemium()
        if not pagar_combo_freemium(c,participantes,actor):return cancelar_combo_freemium()
        if cid not in store.tecnicas_desbloqueadas:store.tecnicas_desbloqueadas.append(cid)
        combo_animar(dict(c,objetivo_visual=obj),participantes,heroes_vivos() if cid in ('triple_luz','triple_amparo') else [obj])
        k=participantes['prota'];total=0
        if cid=='kael_dorian_acero':
            for pid in c['miembros']:total+=combo_golpe(participantes[pid],obj,1.5)
        elif cid=='triple_acero':
            for pid,mult in (('dorian',1.),('sable',1.25),('prota',1.5)):
                total+=combo_golpe(participantes[pid],obj,mult)
        elif cid=='triple_luz':
            cura=next(m for m in magias_actor(participantes['mira']) if m['id']=='cura')
            sanado=0
            for h in heroes_vivos():
                if not getattr(h, 'vivo', False) or getattr(h, 'hp', 0) <= 0:
                    continue
                cant=int(cantidad_curacion(cura,participantes['mira'].sab,h.hp_max)*(1.+arco_bonus('mira','cura'))*.75)
                cant+=int(cantidad_curacion({'tipo':'cura_grupo','poder':10},participantes['wren'].sab,h.hp_max)*.5)
                sanado+=h.curar(cant)
            total=combo_golpe(k,obj,1.25)
            return 'Juicio de Vida: %d PV de curación grupal y %d de daño físico. No reanima ni limpia.'%(sanado,total)
        elif cid=='triple_arcana':
            antes=obj.hp
            for pid in c['miembros']:
                h=participantes[pid];el=store.player_don if pid=='prota' else h.elemento
                total+=combo_magia_componente(h,obj,el,16)
            neto=antes-obj.hp
            return ('Tríada Arcana: %d de daño neto.'%neto if neto>=0 else 'Tríada Arcana: el rival recupera %d PV por absorción.'%(-neto))+' Afinidades de cada componente conservadas.'
        elif cid=='triple_caza':
            for pid in ('elyra','sable','prota'):total+=combo_golpe(participantes[pid],obj,.7)
            if obj.vivo:
                for est in ('vulnerable','debilidad'):aplicar_estado_obj(obj,est,3)
            return 'Cacería Perfecta: %d de daño; Debilidad y Vulnerable tres acciones si el objetivo admite los estados.'%total
        elif cid=='triple_amparo':
            for h in heroes_vivos():
                for est in ('escudo','fuerza','precision'):aplicar_estado_obj(h,est,3)
            return 'Pacto de Amparo: Proteger, Fuerza y Precisión al equipo vivo, tres acciones. No consume objetos ni reanima.'
        return c['nombre']+': %d de daño físico. Un turno de cada participante.'%total

    MANUAL_SECCIONES += [('Combos estratégicos','[player_name!q]: seis dobles; Acero Fraternal con Dorian tras rescate y afinidad 15. Cinco triples: Juicio de Vida cura y ataca; Tríada de Acero daño físico; Tríada Arcana fusión mágica; Cacería Perfecta debilita; Pacto de Amparo protege y potencia. Afinidad 75 por compañero o técnica ya aprendida; costes individuales y un turno por participante. Valores provisionales. Unión de Aldenbrock y dobles anteriores se conservan.')]

screen combo_secuencia(visual):
    zorder 11
    add visual
