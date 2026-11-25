# Rituales originales aprobados por Gerardo · 11 octubre 2026.
default bendiciones_elementales = {}
default persistent.ritmo_rituales = "completa"
default ritual_actor_activo = None
default ritual_bg_activo = None
default ritual_punos_activo = False

init 970 python:
    import json as ritual_json
    import math as ritual_math
    RITUAL_DIR = 'images/rituales_20261011/'
    RITUAL_CROPS = ritual_json.loads(renpy.file(RITUAL_DIR+'recortes.json').read())
    # Los atlas están repartidos por tipo; las claves de recortes.json siguen
    # siendo solo el nombre de archivo, igual que en la entrega original.
    RITUAL_SUBDIRS = {
        'enemigos': ('espiritu-agua-v2.webp','espiritu-aire-v2.webp','espiritu-aire-v3.webp','espiritu-fuego-v2.webp','espiritu-luz-v2.webp','espiritu-tierra-v2.webp','sombra-kael-v1.webp'),
        'bg': ('primordial-agua-v1.webp','primordial-aire-v1.webp','primordial-fuego-v1.webp','primordial-luz-v1.webp','primordial-tierra-v1.webp','sombra-bosque-v1.webp','sombra-cuevas-v1.webp','sombra-continente-v1.webp'),
        'efectos': ('holy-esfera-fx-20261105.webp','ysolda-conjuro-recorte-20261105.webp','ysolda-conjuro-recorte-v2-20261105.webp'),
        'ui/rituales': ('estados-v2.webp','materiales-v2.webp'),
        'sprites/combate/rituales': ('kael-poses-v2.webp','kael-concentracion-v7.webp','kael-liberacion-v7.webp','mira-poses-v2.webp','dorian-poses-v3.webp','theron-poses-v2.webp','wren-poses-v2.webp','wren-liberacion-v3.webp','elyra-poses-v2.webp','ysolda-poses-v2.webp','ysolda-poses-v3.webp','sable-poses-v2.webp','sable-recovery-v3.webp'),
    }
    RITUAL_RUTAS = {_nombre:'images/'+_carpeta+'/'+_nombre for _carpeta,_nombres in RITUAL_SUBDIRS.items() for _nombre in _nombres}
    def ritual_ruta(archivo):
        return RITUAL_RUTAS.get(archivo, RITUAL_DIR+archivo)
    RITUAL_TEMPLOS = {'templo':'fuego','templo_ballenar':'agua','rov_templo_tierra':'tierra','lum_templo':'aire','ext_templo':'luz'}
    RITUAL_SPIRITS = {e:'espiritu-'+e+'-v'+('3' if e=='aire' else '2')+'.webp' for e in ('fuego','agua','tierra','aire','luz')}
    RITUAL_SPIRITS['sombra']='sombra-kael-v1.webp'
    RITUAL_COLORES = {'fuego':'#ff9044','agua':'#70dfff','tierra':'#c99e60','aire':'#bde6bd','luz':'#fff5ce','sombra':'#55506e'}
    RITUAL_POSES = {'prota':('kael-poses-v2.webp',[0,1,3,3,4,5]),'mira':('mira-poses-v2.webp',[0,0,2,2,3,5]),'dorian':('dorian-poses-v3.webp',[0,0,1,2,3,5]),'theron':('theron-poses-v2.webp',[0,1,2,2,3,5]),'wren':('wren-poses-v2.webp',[0,1,2,2,3,5]),'elyra':('elyra-poses-v2.webp',[5,0,0,0,3,5]),'ysolda':('ysolda-poses-v2.webp',[0,1,2,2,3,5]),'sable':('sable-poses-v2.webp',[0,2,2,3,4,5])}
    RITUAL_ARMAS = {'prota':'corte','mira':'proyectil','dorian':'impacto','theron':'mazas','wren':'punzante','elyra':'proyectil','ysolda':'baculo','sable':'corte'}
    for _el,_archivo in RITUAL_SPIRITS.items():
        renpy.image('ritual_espiritu_'+_el,ritual_ruta(_archivo))
    for _el in ('fuego','agua','tierra','aire','luz'):
        renpy.image('ritual_bg_'+_el,Transform(ritual_ruta('primordial-'+_el+'-v1.webp'),xysize=(1280,720)))
    for _fase in ('bosque','cuevas','continente'):
        renpy.image('ritual_bg_sombra_'+_fase,Transform(ritual_ruta('sombra-'+_fase+'-v1.webp'),xysize=(1280,720)))

    def ritual_recorte(archivo,indice=0,alto=300):
        x,y,w,h=RITUAL_CROPS[archivo][indice]
        return Transform(im.Crop(ritual_ruta(archivo),(x,y,w,h)),zoom=float(alto)/max(1,h))

    def ritual_pose(actor,paso):
        archivo,orden=RITUAL_POSES[actor.pid];indice=orden[paso]
        if actor.pid=='prota' and paso in (1,2,3,4): archivo='kael-'+('liberacion' if paso==4 else 'concentracion')+'-v7.webp';indice=0
        if actor.pid=='wren' and paso==4: archivo='wren-liberacion-v3.webp';indice=0
        if actor.pid=='sable' and paso==5: archivo='sable-recovery-v3.webp';indice=0
        if actor.pid=='ysolda' and paso in (2,3,4): archivo='ysolda-poses-v3.webp'
        if actor.pid=='mira':
            # Un mismo factor para todos los fotogramas: no agrandar cada recorte.
            base=imagen_combate(actor.img,205,395)
            alto_base=renpy.render(base,1280,720,0,0).get_size()[1]
            _,_,_,alto_atlas=RITUAL_CROPS[RITUAL_POSES['mira'][0]][0]
            x,y,w,h=RITUAL_CROPS[archivo][indice]
            return Transform(im.Crop(ritual_ruta(archivo),(x,y,w,h)),zoom=.84*float(alto_base)/max(1,alto_atlas))
        # Mantener altura proporcional al arrodillarse, sin estirar a Ysolda.
        alto=290 if actor.pid=='ysolda' and paso in (2,3,4) else 360
        return ritual_recorte(archivo,indice,alto)

    def ritual_pose_disponible(actor):
        return not actor.es_enemigo and actor.pid in RITUAL_POSES and ARMAS_MAPEADAS.get(actor.arma,actor.arma)==RITUAL_ARMAS[actor.pid]

    _ritual_sprite_original=sprite_pose_combate
    def sprite_pose_combate(actor):
        if store.ritual_actor_activo is actor and (ritual_pose_disponible(actor) or store.ritual_punos_activo): return Null(1,1)
        return _ritual_sprite_original(actor)

    def ritual_fondo(b):
        if store.ritual_bg_activo:return store.ritual_bg_activo
        sombra=next((e for e in b.enemies if e.pid=='sombra_prota'),None)
        if sombra:
            ratio=float(sombra.hp)/max(1,sombra.hp_max)
            return 'ritual_bg_sombra_'+('bosque' if ratio>2./3 else 'cuevas' if ratio>1./3 else 'continente')
        return b.bg_combate

    def ritual_bendicion(pid,elemento):
        clave=pid+':'+elemento
        if clave in store.bendiciones_elementales:return False
        stat={'dorian':'fue','elyra':'agi','wren':'sab'}.get(pid,'int')
        nuevas=dict(store.bendiciones_elementales);nuevas[clave]=stat;store.bendiciones_elementales=nuevas
        agregar_diario('%s recibió la bendición de %s: +2 %s y Don elemental.'%(nombre_personaje(pid),elemento,stat))
        return True

    _ritual_stat_original=stat_prota
    def stat_prota(codigo,incluir_arma=True):
        return min(STAT_MAX,_ritual_stat_original(codigo,incluir_arma)+2*sum(1 for k,v in store.bendiciones_elementales.items() if k.startswith('prota:') and v==codigo))
    _ritual_stats_original=stats_companero
    def stats_companero(pid,incluir_arma=True):
        vals=dict(_ritual_stats_original(pid,incluir_arma))
        for k,v in store.bendiciones_elementales.items():
            if k.startswith(pid+':'): vals[v]=min(STAT_MAX,vals.get(v,1)+2)
        return vals

    _ritual_recompensa_original=recompensa_espiritu
    def recompensa_espiritu(elemento):
        if not store.flags.get('espiritu_%s_recompensa'%elemento): _ritual_recompensa_original(elemento)
        ritual_bendicion(ESPIRITU_RECOMPENSA[elemento][0],elemento)

    def ritual_migrar_bendiciones():
        for el,(pid,nombre) in ESPIRITU_RECOMPENSA.items():
            if store.flags.get('espiritu_%s_recompensa'%el) or store.espiritus_derrotados.get(el):ritual_bendicion(pid,el)
        if store.flags.get('prueba_don_completada') and store.player_don in RITUAL_SPIRITS:ritual_bendicion('prota',store.player_don)
    _ritual_preparar_original=preparar_batalla
    def preparar_batalla(lista_enemigos,bg='bg_combate_bosque'):
        ritual_migrar_bendiciones()
        return _ritual_preparar_original(lista_enemigos,bg)
    config.after_load_callbacks.append(ritual_migrar_bendiciones)

    def ritual_invocacion_wren():
        # Balance provisional: apoyo mixto, Holy conserva su ofensiva individual.
        return {'id':'don_elemental_luz','nombre':'Don elemental · Luz','nivel':1,
                'mp':24,'tipo':'ofensiva','elemento':'luz','poder':12,
                'multiplicador':.25,'area':True,'repertorio':True,
                'invocacion':'luz','invocacion_wren':True,
                'descripcion':'24 PM: daño leve a hasta dos primeros enemigos vivos de la formación; cura al grupo vivo (10% PV máximos + 0.85 Sabiduría, con bonificaciones). No reanima ni limpia estados. Balance provisional.'}

    def ritual_es_invocacion_wren(actor,magia):
        return actor.pid=='wren' and isinstance(magia,Mapping) and magia.get('id')=='don_elemental_luz'

    def ritual_normalizar_wren(actor,magia):
        # Un comando recordado en un guardado antiguo conserva el ID, no los números anteriores.
        return ritual_invocacion_wren() if ritual_es_invocacion_wren(actor,magia) else magia

    _ritual_objetivos_original=repertorio_objetivos
    def repertorio_objetivos(actor,magia):
        objetivos=_ritual_objetivos_original(actor,ritual_normalizar_wren(actor,magia))
        return objetivos[:2] if ritual_es_invocacion_wren(actor,magia) else objetivos

    _ritual_usable_original=repertorio_usable
    def repertorio_usable(actor,magia):
        return _ritual_usable_original(actor,ritual_normalizar_wren(actor,magia))

    def ritual_curacion_wren(actor):
        aliados,_=repertorio_bandos(actor)
        mensajes=[]
        for aliado in aliados:
            if not aliado.vivo:continue
            magia_cura={'tipo':'cura_grupo','poder':10}
            cantidad=cantidad_curacion(magia_cura,actor.sab,aliado.hp_max)
            cantidad=int(cantidad*(1.+arco_bonus(actor.pid,'cura'))*(1.2 if 'bendicion' in actor.estados else 1.))
            mensajes.append('%s recupera %d PV.'%(aliado.nombre,aliado.curar(cantidad)))
        return ' / '.join(mensajes)

    _ritual_magias_original=magias_actor
    def magias_actor(actor):
        lista=list(_ritual_magias_original(actor))
        if actor.pid=='prota': el=store.player_don;ganado=store.flags.get('prueba_don_completada',False)
        else:
            el=next((e for e,(pid,n) in ESPIRITU_RECOMPENSA.items() if pid==actor.pid),None)
            ganado=el and store.flags.get('espiritu_%s_recompensa'%el,False)
        if ganado and el in RITUAL_SPIRITS:
            lista.append(ritual_invocacion_wren() if actor.pid=='wren' else {'id':'don_elemental_'+el,'nombre':'Don elemental · '+el.capitalize(),'nivel':1,'mp':35,'tipo':'ofensiva','elemento':el,'poder':65,'multiplicador':2.4,'area':True,'repertorio':True,'invocacion':el})
        return lista

    _ritual_acciones_original=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        lista=list(_ritual_acciones_original(nodo))
        if nodo in RITUAL_TEMPLOS and store.flags.get('regreso_aldenbrock',False): lista.append(('Tocar el diario elemental','ritual_diario_elemental'))
        return lista

    def ritual_cambiar_ritmo():
        opciones=['completa','rapida','instantanea'];persistent.ritmo_rituales=opciones[(opciones.index(persistent.ritmo_rituales)+1)%3] if persistent.ritmo_rituales in opciones else 'completa'
        renpy.restart_interaction()

    class RitualVisual(renpy.Displayable):
        def __init__(self,actor,objetivos,magia,duracion,**kwargs):
            super(RitualVisual,self).__init__(**kwargs)
            self.actor=actor;self.objetivos=objetivos;self.magia=magia;self.duracion=duracion
            self.paso_pose=None
        def render(self,width,height,st,at):
            r=renpy.Render(1280,720);p=min(.999,st/self.duracion);b=store.combate_actual
            if not b:return r
            a=self.actor;equipo=b.enemies if a.es_enemigo else b.heroes
            ax=posicion_enemigo_combate(equipo.index(a),b) if a.es_enemigo else posicion_heroe_combate(equipo.index(a),b)
            if self.magia.get('punos'):
                objetivo=self.objetivos[0]
                tx=posicion_enemigo_combate(b.enemies.index(objetivo),b)
                ancho,_=tamano_enemigo_combate(objetivo,b)
                destino=min(ax,tx+ancho/2+70)
                q=max(0,ritual_math.sin(ritual_math.pi*min(1,max(0,(p-.1)/.8))))
                rr=renpy.render(imagen_combate(sprite_golpe_cuerpo_a_cuerpo(a,.25<p<.8),205,395),1280,720,st,at)
                w,h=rr.get_size();r.blit(rr,(int(ax+(destino-ax)*q-w/2),int(540-h)))
                if .4<p<.65:
                    c=r.canvas();fuerza=1-abs(p-.525)/.125
                    for angulo in range(0,360,45):
                        rad=angulo*ritual_math.pi/180
                        c.line('#ffe5b6',(int(tx+12*ritual_math.cos(rad)),int(400+12*ritual_math.sin(rad))),(int(tx+(12+35*fuerza)*ritual_math.cos(rad)),int(400+(12+35*fuerza)*ritual_math.sin(rad))),3)
                renpy.redraw(self,0)
                return r
            el=self.magia.get('invocacion') or self.magia.get('elemento') or a.elemento
            color=RITUAL_COLORES.get(el,'#fff0c0');c=r.canvas()
            def pegar(d,x,y,anchor=True,limitar=False):
                rr=renpy.render(d,1280,720,st,at);w,h=rr.get_size()
                if limitar:x=max(w/2,min(1280-w/2,x))
                r.blit(rr,(int(x-w/2) if anchor else int(x),int(y-h) if anchor else int(y)))
            if a.pid=='sable' and self.magia.get('fisica'):
                ax-=260*max(0,ritual_math.sin((p-.25)*ritual_math.pi/.65)) if .25<p<.9 else 0
            paso_pose=self.paso_pose if self.paso_pose is not None else min(5,int(p*6))
            if ritual_pose_disponible(a) and not (self.magia.get('invocacion') and p>.34):pegar(ritual_pose(a,paso_pose),ax,540,limitar=True)
            fisica=a.pid=='sable' or self.magia.get('fisica')
            if not fisica:
                if p<.5 and magia_aura_permitida(a):
                    radio=int(4+18*ritual_math.sin(p*6.28));c.circle(color,(int(ax-28),315),max(2,radio),2)
                if self.magia.get('invocacion') and p>.34:
                    bg='ritual_bg_'+el if el!='sombra' else 'ritual_bg_sombra_continente'
                    # El fondo pertenece a esta capa temporal; el combate nunca pierde el suyo.
                    # El fondo se sustituye debajo de todos los combatientes desde ritual_fondo.
                    if ritual_pose_disponible(a):pegar(ritual_pose(a,4),ax,540,limitar=True)
                    q=min(1,max(0,(p-.4)/.3));sx=ax+(310-ax)*q
                    if el=='sombra':
                        c.polygon('#08090fee',[(int(ax),535),(int(sx-40),525),(int(sx-100),550),(int(ax),548)])
                        sx=170 if p>.65 else sx
                    spirit=ritual_recorte(RITUAL_SPIRITS[el],alto=80+280*q)
                    pegar(Transform(spirit,xoffset=(120 if el=='sombra' else -70)*max(0,ritual_math.sin((p-.65)*18)) if p>.65 else 0),sx,535)
                    if el=='sombra' and p>.78:
                        for obj in self.objetivos:
                            if not obj.vivo:
                                team=b.enemies if obj.es_enemigo else b.heroes;tx=posicion_enemigo_combate(team.index(obj),b) if obj.es_enemigo else posicion_heroe_combate(team.index(obj),b)
                                altura=30+130*(p-.78)/.22
                                c.polygon('#050609',[(int(tx+80*ritual_math.cos(j*ritual_math.pi/16)),int(535-altura/2+altura/2*ritual_math.sin(j*ritual_math.pi/16))) for j in range(32)],0)
                    if self.magia.get('invocacion_wren') and p>.78:
                        aliados,_=repertorio_bandos(a)
                        for aliado in aliados:
                            if not aliado.vivo:continue
                            i=b.heroes.index(aliado) if not aliado.es_enemigo else b.enemies.index(aliado)
                            x=posicion_heroe_combate(i,b) if not aliado.es_enemigo else posicion_enemigo_combate(i,b)
                            for j in range(3):
                                pegar(ritual_recorte('materiales-v2.webp',11,35),x+ritual_math.sin(j*2+p*15)*25,450-j*35-(p-.78)*120)
                    if el=='luz' and not self.magia.get('invocacion_wren'):c.circle('#ffffff',(int(ax-28),315),int(900*max(0,(p-.4)/.35)),0)
                elif p>.65:
                    q=min(1,(p-.65)/.13)
                    for obj in self.objetivos:
                        team=b.enemies if obj.es_enemigo else b.heroes;i=team.index(obj)
                        tx=posicion_enemigo_combate(i,b) if obj.es_enemigo else posicion_heroe_combate(i,b)
                        tipo=self.magia.get('tipo','ofensiva')
                        if tipo in ('debuff','debuff_fisico'):row=2
                        elif tipo in ('apoyo','apoyo_grupo'):row=3
                        elif self.magia.get('estado')=='congelado':row=1
                        elif el=='fuego' and q>=1:row=0
                        else:row=None
                        if row is not None:pegar(ritual_recorte('estados-v2.webp',row*6+min(5,int((p-.65)*20)),180),tx,495)
                        elif el=='sombra' and not tipo.startswith('cura'):
                            # Sombra viaja como una estela oscura, nunca como tierra.
                            for j in range(5):
                                avance=max(0.,q-j*.045)
                                x=ax+(tx-ax)*avance
                                y=400+ritual_math.sin(j*1.7+p*16)*18
                                radio=10+j*3
                                c.circle('#171324cc',(int(x),int(y)),radio)
                                c.circle('#8876afaa',(int(x),int(y)),radio,2)
                            c.circle('#8876af',(int(tx),415),int(20+45*q),2)
                        else:
                            idx={'fuego':8,'agua':5,'tierra':1,'aire':6,'luz':11,'sombra':3}.get(el,11)
                            if tipo.startswith('cura'):idx=11
                            for j in range(5):
                                x=ax+(tx-ax)*q+ritual_math.sin(j*2+p*15)*22;y=390+ritual_math.cos(j*2+p*12)*45
                                pegar(ritual_recorte('materiales-v2.webp',(7 if el=='aire' and j%2 else 0 if el=='tierra' and j%2 else 4 if el=='agua' and j%2 else idx),40+j*12),x,y)
                            c.circle(color,(int(tx),415),int(20+45*q),2)
            renpy.redraw(self,0)
            return r

    class RitualEstados(renpy.Displayable):
        def render(self,width,height,st,at):
            r=renpy.Render(1280,720);b=store.combate_actual
            if not b or store.ritual_actor_activo:return r
            for enemigos,equipo in ((True,b.enemies),(False,b.heroes)):
                for i,obj in enumerate(equipo):
                    if not obj.vivo or not obj.estados:continue
                    estados=obj.estados
                    if 'congelado' in estados:row=1
                    elif 'quemadura' in estados:row=0
                    elif any(es_estado_positivo(e) for e in estados):row=3
                    else:row=2
                    frame=int(st*7)%6
                    d=ritual_recorte('estados-v2.webp',row*6+frame,150)
                    rr=renpy.render(d,1280,720,st,at);w,h=rr.get_size()
                    x=posicion_enemigo_combate(i,b) if enemigos else posicion_heroe_combate(i,b)
                    r.blit(rr,(int(x-w/2),int(535-h)))
            renpy.redraw(self,.1)
            return r

    def sprite_golpe_cuerpo_a_cuerpo(actor, golpe):
        if actor.pid=='prota':
            return kael_pose_arma(actor,'ataque' if golpe else 'base') or _ritual_sprite_original(actor)
        alias='combate_'+str(actor.pid)+'_ataque'
        familia=ARMAS_MAPEADAS.get(actor.arma,actor.arma)
        if golpe and familia==RITUAL_ARMAS.get(actor.pid) and renpy.has_image(alias):
            return alias
        return _ritual_sprite_original(actor)

    def avance_cuerpo_a_cuerpo(actor):
        return not actor.es_enemigo and actor.pid not in ('mira','elyra') and ARMAS_MAPEADAS.get(actor.arma,actor.arma)!='proyectil'

    def ritual_accion_fisica(actor,objetivo):
        punos=avance_cuerpo_a_cuerpo(actor)
        if not punos or not objetivo or not renpy.get_screen('battle_hud'):return
        duracion={'completa':2.8,'rapida':1.,'instantanea':0}.get(persistent.ritmo_rituales,2.8)
        if punos:duracion={'completa':.8,'rapida':.3,'instantanea':0}.get(persistent.ritmo_rituales,.8)
        if not duracion:return
        try:
            store.ritual_punos_activo=punos
            store.ritual_actor_activo=actor
            renpy.show_screen('ritual_secuencia',visual=RitualVisual(actor,[objetivo],{'fisica':True,'punos':punos},duracion))
            renpy.pause(duracion,hard=True)
        finally:
            renpy.hide_screen('ritual_secuencia');store.ritual_actor_activo=None;store.ritual_bg_activo=None;store.ritual_punos_activo=False

    _ritual_ejecutar_original=ejecutar_magia
    def ejecutar_magia(actor,magia,objetivo=None):
        magia=ritual_normalizar_wren(actor,magia)
        if isinstance(magia,Mapping) and magia.get("tipo")=="analizar" and analisis_ya_conocido(objetivo):
            return _ritual_ejecutar_original(actor,magia,objetivo)
        candidatos=repertorio_objetivos(actor,magia) if isinstance(magia,Mapping) else []
        valido=repertorio_usable(actor,magia) and candidatos and (objetivo is None or objetivo in candidatos)
        if not valido or store.ritual_actor_activo is not None:return _ritual_ejecutar_original(actor,magia,objetivo)
        objetivos=candidatos if magia.get('area') or magia.get('tipo') in ('cura_grupo','apoyo_grupo') else [objetivo or candidatos[0]]
        ritmo=persistent.ritmo_rituales;duracion={'completa':2.8,'rapida':1.,'instantanea':0}.get(ritmo,2.8)
        visible=duracion and renpy.get_screen('battle_hud')
        try:
            store.ritual_actor_activo=actor
            if visible:
                visual=RitualVisual(actor,objetivos,magia,duracion)
                # A slow frame must not skip Dorian's preparation/release poses.
                # Keep the existing timing, spell rules and other rituals intact.
                if actor.pid=='dorian' and not actor.es_enemigo and not magia.get('invocacion'):
                    visual.paso_pose=2
                renpy.show_screen('ritual_secuencia',visual=visual)
                renpy.pause(duracion*.34,hard=True)
                if visual.paso_pose is not None:
                    visual.paso_pose=3
                    renpy.redraw(visual,0)
                if magia.get('invocacion'):
                    el=magia['invocacion'];store.ritual_bg_activo='ritual_bg_'+el if el!='sombra' else 'ritual_bg_sombra_continente'
                renpy.pause(duracion*.44,hard=True)
                if visual.paso_pose is not None:
                    visual.paso_pose=4
                    renpy.redraw(visual,0)
            mensaje=_ritual_ejecutar_original(actor,magia,objetivo)
            renpy.hide_screen('repertorio_efecto_magia')
            if ritual_es_invocacion_wren(actor,magia) and store.combate_actual.magia_ejecutada:
                mensaje+=' / '+ritual_curacion_wren(actor)
            if magia.get('invocacion')=='sombra' and store.combate_actual.magia_ejecutada:
                for obj in objetivos:
                    if obj.vivo and not obj.es_jefe and afinidad_elemental_obj(obj,'sombra') not in ('nulo','absorbe','resiste') and renpy.random.random()<.7:
                        obj.recibir_dano(max(1,obj.hp*2),actor)
                        mensaje+=' La sombra corta a %s.'%obj.nombre
            if visible:renpy.pause(duracion*.22,hard=True)
            return mensaje
        finally:
            renpy.hide_screen('ritual_secuencia');store.ritual_actor_activo=None;store.ritual_bg_activo=None

    def ritual_limpiar_carga():
        store.ritual_punos_activo=False
        store.ritual_actor_activo=None
        store.ritual_bg_activo=None
        renpy.hide_screen('ritual_secuencia')
    config.after_load_callbacks.append(ritual_limpiar_carga)

screen ritual_secuencia(visual):
    zorder 11
    add visual

screen ritual_ritmo():
    zorder 12
    add RitualEstados()
    # Controls live above battle modals in herramientas_turno_combate.

label ritual_diario_elemental:
    if not flags.get("regreso_aldenbrock", False):
        return
    $ _elemento_diario = RITUAL_TEMPLOS.get(current_node)
    if not _elemento_diario:
        return
    "Al tocar el diario, sus páginas responden al latido de tu corazón."
    if flags.get("destigio_muerto"):
        call pelea_deidad_postgame(_elemento_diario)
    elif _elemento_diario == player_don:
        if nivel < 50:
            "La prueba de tu propio Don requiere nivel 50."
            return
        call prueba_don_protagonista
    elif not espiritus_derrotados.get(_elemento_diario,False):
        call pelea_espiritu_elemental(_elemento_diario)
    else:
        "La bendición de este espíritu ya te acompaña."
    return

label ritual_lab_espiritus:
    $ _ritual_lab_elemento = renpy.display_menu([(e.capitalize(),e) for e in RITUAL_SPIRITS]+[("Volver",None)])
    if _ritual_lab_elemento is None:
        return
    $ _ritual_lab_e = crear_enemigo("Espíritu de "+_ritual_lab_elemento,1200,180,32,25,25,_ritual_lab_elemento,"impacto",True,"ritual_espiritu_"+_ritual_lab_elemento)
    if _ritual_lab_elemento == "sombra":
        $ _ritual_lab_e.pid = "sombra_prota"
    $ _ritual_lab_bg = "ritual_bg_"+_ritual_lab_elemento if _ritual_lab_elemento != "sombra" else "ritual_bg_sombra_bosque"
    call iniciar_batalla([_ritual_lab_e],_ritual_lab_bg)
    return

label ritual_lab_animaciones:
    $ _rl_pid = renpy.display_menu([(nombre_personaje(pid),pid) for pid in RITUAL_POSES]+[("Volver",None)])
    if _rl_pid is None:
        return
    $ _rl_el = renpy.display_menu([(e.capitalize(),e) for e in RITUAL_SPIRITS]+[("Volver",None)])
    if _rl_el is None:
        return
    $ _rl_modo = renpy.display_menu([("Hechizo","hechizo"),("Invocación","invocacion"),("Volver",None)]) if _rl_pid != "sable" else "fisica"
    if _rl_modo is None:
        return
    $ _rl_anterior = combate_actual
    $ _rl_b = BattleState()
    $ _rl_b.bg_combate = "bg_combate_bosque"
    $ _rl_a = Combatiente(nombre_personaje(_rl_pid),500,500,30,25,25,_rl_el,RITUAL_ARMAS[_rl_pid],False,False,"combate_prota",_rl_pid,40,25,40)
    $ _rl_e = crear_enemigo("Objetivo de prueba",5000,100,20,20,20,"tierra","impacto",False,"ritual_espiritu_tierra")
    $ _rl_b.heroes = [_rl_a]
    $ _rl_b.enemies = [_rl_e]
    $ combate_actual = _rl_b
    $ _rl_m = {"id":"ritual_lab","nombre":"Muestra","tipo":"ofensiva","elemento":_rl_el,"poder":30,"mp":0,"repertorio":True}
    if _rl_modo == "invocacion":
        $ _rl_m['invocacion'] = _rl_el
        $ _rl_m['area'] = True
    if _rl_pid == 'wren' and _rl_el == 'luz' and _rl_modo == 'invocacion':
        $ _rl_m = ritual_invocacion_wren()
    show screen battle_hud
    show screen ritual_ritmo
    if _rl_pid == "sable":
        $ ritual_accion_fisica(_rl_a,_rl_e)
    else:
        $ ejecutar_magia(_rl_a,_rl_m,_rl_e)
    $ renpy.pause(.5,hard=True)
    hide screen battle_hud
    hide screen ritual_ritmo
    $ combate_actual = _rl_anterior
    jump ritual_lab_animaciones
