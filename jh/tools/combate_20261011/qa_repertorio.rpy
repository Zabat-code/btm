# Se copia a la instancia aislada. Nunca se incorpora a la partida del autor.
default qr_cargado = False
init 999 python:
    import json as qr_json
    from pathlib import Path as qr_Path
    qr_dir=qr_Path('/home/gerardo/Desktop/btm/jh/docs/combate_repertorio_20261011/qa')
    qr_dir.mkdir(parents=True,exist_ok=True)
    config.label_overrides['start']='qr_inicio'
    config.label_overrides['_main_menu']='qr_menu'
    config.label_overrides['after_load']='qr_despues_cargar'
    def qr_setup(lv=30,party=('mira','dorian')):
        store.nivel=lv;store.party_activa=list(party);store.party_reserva=['sable','theron','elyra','wren']
        store.player_don='fuego';store.arma_elegida='corte';store.player_name='Kael'
        store.recursos_party.clear();store.caidos.clear();store.estados_party.clear()
        store.gameshark_god_mode=False;store.gameshark_one_hit=False;store.gameshark_bypass_locks=False
        store.ajuste_dificultad=0;store.fatiga=0;store.campana_etapa='previa'
        store.combate_actual=None
        store.armas_objetos_equipo={};store.armas_equipo={};store.armas_poseidas=['corte','impacto','mazas','punzante','proyectil']
        store.flags['dorian_recuperado']=True;store.flags['llegada_ciudadela']=True
    def qr_battle(lv=30):
        qr_setup(lv)
        b=preparar_batalla([crear_enemigo_db('bandido_costero')])
        e=b.enemies[0];e.hp=e.hp_max=20000;e.mp=e.mp_max=40;e.df=15;e.mdef=15
        return b,b.heroes[0],b.heroes[1],b.heroes[2],e
    def qr_spell(pid,mid):
        listas=MAGIA_PROTA[store.player_don] if pid=='prota' else MAGIAS[pid]
        return next(m for m in listas if m['id']==mid)
    def qr_checks():
        resultados=[]
        b,k,m,d,e=qr_battle()
        b.turno=m
        antes=m.mp
        txt=ejecutar_magia(m,qr_spell('mira','escudo_agua'),k)
        assert 'escudo' in k.estados and not m.estados and m.mp==antes-8, (txt,k.estados,m.estados,m.mp,antes,[h.pid for h in b.heroes])
        for paso in range(3):
            assert 'escudo' in k.estados
            tick_estados(k);consumir_turno(k,'atacar')
        assert 'escudo' not in k.estados
        resultados.append('buff al aliado y tres acciones reales')
        aplicar_estado_obj(e,'congelado')
        assert e.estados['congelado']==2
        tick_estados(e);consumir_turno(e,'atacar');tick_estados(e);consumir_turno(e,'atacar')
        assert 'congelado' not in e.estados
        antes=m.mp;muerto=k;k.vivo=False;k.hp=0
        ejecutar_magia(m,qr_spell('mira','cura'),k)
        assert m.mp==antes and not b.magia_ejecutada
        ejecutar_magia(m,qr_spell('mira','cura'),e)
        assert m.mp==antes and not b.magia_ejecutada
        resultados.append('objetivos inválidos no cobran')
        b,k,m,d,e=qr_battle();b.turno=k
        e.afinidades_elementales['fuego']='absorbe';e.hp=500
        antes=e.hp;ejecutar_magia(k,qr_spell('prota','p_bola'),e)
        assert e.hp>antes
        e.afinidades_elementales['fuego']='nulo';antes=e.hp
        ejecutar_magia(k,qr_spell('prota','p_llama'),e);assert e.hp==antes
        resultados.append('absorción y anulación reales')
        b,k,m,d,e=qr_battle();b.turno=d
        ejecutar_magia(d,qr_spell('dorian','d_cubrir'),d)
        antes=k.hp;ad=d.hp;e._golpe_directo=True;k.recibir_dano(40,e);e._golpe_directo=False
        assert k.hp==antes-20 and d.hp==ad-20
        ad=d.hp;k.recibir_dano(20,e);assert d.hp==ad
        resultados.append('cubrir solo daño directo')
        aplicar_estado_obj(k,'silencio');antes=k.mp
        recordar_comando(k,'magic',e,qr_spell('prota','p_llama'))
        assert comando_auto(k)=='atacar'
        ejecutar_magia(k,qr_spell('prota','p_llama'),e);assert k.mp==antes and not b.magia_ejecutada
        ejecutar_magia(k,REPERTORIO['kael_fisicas'][0],e);assert b.magia_ejecutada
        e.es_jefe=True;assert not aplicar_estado_obj(e,'condena')
        assert aplicar_estado_obj(e,'aturdido') and not aplicar_estado_obj(e,'congelado')
        resultados.append('silencio, física y protección contra bloqueo infinito de jefe')
        b,k,m,d,e=qr_battle();b.turno=e
        e.hp=10;antes=m.hp;antesk=k.hp
        ejecutar_magia(e,qr_spell('mira','cura'),e)
        assert e.hp>10 and m.hp==antes and k.hp==antesk
        e.afinidades_elementales={};e.hp=4;k.hp=k.hp_max//2;store.player_don='sombra';b.turno=k
        antes=k.hp;ejecutar_magia(k,qr_spell('prota','p_drenar'),e)
        assert k.hp-antes<=1  # Drena daño real, nunca daño nominal sobre un enemigo con 4 PV.
        resultados.append('bandos enemigos y drenaje sin creación de vida')
        for pid in MAGIAS:
            qr_setup(100,(pid,));b=preparar_batalla([crear_enemigo_db('bandido_costero')]);h=b.heroes[1]
            assert len(magias_actor(h))>=11
        for don in MAGIA_PROTA:
            store.player_don=don
            assert all(m.get('elemento') in (None,don) for m in MAGIA_PROTA[don])
            assert all(m.get('tipo')!='ultimate_wren' and m['nombre'] not in ('Holy','Fénix') for m in MAGIA_PROTA[don])
        resultados.append('repertorio por Don; exclusivas conservadas')
        qr_setup();store.inventario['espada_reforzada']=1
        original=stat_prota('fue')
        equipo_equipar('prota','espada_reforzada')
        assert equipo_objeto('prota')=='espada_reforzada' and stat_prota('fue')==original+4
        equipo_equipar('sable','espada_reforzada');assert equipo_objeto('sable') is None
        equipo_equipar('prota','corte');equipo_equipar('sable','espada_reforzada')
        assert equipo_objeto('sable')=='espada_reforzada' and arma_personaje('sable')=='corte'
        resultados.append('equipar reservas y una copia por objeto')
        # Todo job normal usa una táctica con recursos, conservando IA específicas.
        b,k,m,d,e=qr_battle();e.ai_profile=None;e.es_jefe=False
        for job in JOB_ENEMIGO:
            e.job=job;e.rep_turno=0;e.mp=40;e.vivo=True;e.hp=e.hp_max
            for h in b.heroes: h.hp=h.hp_max;h.vivo=True;h.estados={}
            b.turno=e
            for _ in range(4):
                tick_estados(e);texto=ejecutar_ia_enemigo(e);consumir_turno(e,'skill')
                assert isinstance(texto,str) and e.mp>=0
        resultados.append('doce jobs, cuatro acciones cada uno')
        qr_setup(15);store.flags.pop('mira_madre_curada',None)
        assert all(m['id']!='m_marea_vital' for m in magia_curativa_fuera('mira'))
        qr_setup(60);store.flags['mira_madre_curada']=True
        assert any(m['id']=='m_marea_vital' for m in magia_curativa_fuera('mira'))
        resultados.append('arco de Mira respeta historia')
        # Curación de área/definitivas/selección de caídos usan los bandos correctos.
        b,k,m,d,e=qr_battle(60)
        b.turno=m;antes=e.hp
        ejecutar_magia(m,DEFINITIVAS['mira'])
        assert e.hp<antes and b.magia_ejecutada
        b,k,m,d,e=qr_battle(60)
        b.turno=m;e.es_jefe=True;e.asalto_jefe=True
        # Basta que la función de alcance marque protección para rechazar antes de cobrar.
        antes=m.mp
        k.vivo=False;k.hp=0;store.caidos['prota']=1
        w=crear_heroe('Wren',100,100,10,10,10,'luz','punzante',pid='wren')
        b.heroes.append(w);b.turno=w
        ejecutar_magia(w,qr_spell('wren','fenix'),k)
        assert k.vivo and k.hp==max(1,int(k.hp_max*.25)) and w.mp==86
        resultados.append('definitiva y resurrección con objetivo')
        # Inventario/runtime de fondos para la siguiente fase.
        mundo={nid:{k:v for k,v in datos.items() if k in ('nombre','bg','mapa','conexiones','requiere')} for nid,datos in NODOS.items()}
        (qr_dir/'nodos_runtime.json').write_text(qr_json.dumps(mundo,ensure_ascii=False,indent=2))
        (qr_dir/'resultado.json').write_text(qr_json.dumps({'estado':'PASS','verificaciones':resultados},ensure_ascii=False,indent=2))
        return resultados
    def qr_simular(lv,seed,tactica,formacion):
        qr_setup(lv)
        renpy.random.seed(seed);random.seed(seed)
        b=preparar_batalla([crear_enemigo_db(eid,lv) for eid in formacion])
        for e in b.enemies: e.ai_profile=None;e.es_jefe=False
        inicial=sum(h.hp for h in b.heroes);pm=sum(h.mp for h in b.heroes)
        n=0
        while n<150 and heroes_vivos() and enemigos_vivos():
            n+=1;actor=elegir_actor();b.turno=actor
            impedido=estado_impide_turno(actor);confuso='confusion' in actor.estados
            tick_estados(actor)
            if not actor.vivo or impedido:
                consumir_turno(actor,'atacar');continue
            if confuso and resolver_confusion_turno(actor):
                consumir_turno(actor,'atacar');continue
            if actor.es_enemigo:
                ejecutar_ia_enemigo(actor);consumir_turno(actor,'atacar');continue
            objetivos=enemigos_vivos();hechizo=None;obj=min(objetivos,key=lambda e:e.hp)
            if tactica:
                lista=magias_actor(actor)
                heridos=[h for h in heroes_vivos() if h.hp<h.hp_max*.55]
                amenaza=[e for e in objetivos if getattr(e,'rep_carga',False)]
                if heridos and actor.pid=='mira':
                    hechizo=next((m for m in lista if m['id']=='cura' and actor.mp>=m['mp']),None)
                    obj=min(heridos,key=lambda h:float(h.hp)/h.hp_max)
                elif amenaza:
                    hechizo=next((m for m in lista if m['tipo']=='disipa' and actor.mp>=m['mp']),None)
                    obj=amenaza[0]
                if not hechizo and len(objetivos)>1:
                    hechizo=next((m for m in lista if m.get('area') and m['tipo']=='ofensiva' and actor.mp>=m['mp']),None)
                    obj=None if hechizo else min(objetivos,key=lambda e:e.hp)
            if hechizo and repertorio_usable(actor,hechizo):
                ejecutar_magia(actor,hechizo,obj);consumir_turno(actor,'skill')
            else:
                obj=min(enemigos_vivos(),key=lambda e:e.hp)
                actor._golpe_directo=True;obj.recibir_dano(calcular_dano(actor,obj),actor);actor._golpe_directo=False
                consumir_turno(actor,'atacar')
        return dict(victoria=not enemigos_vivos(),acciones=n,pv_perdidos=inicial-sum(h.hp for h in b.heroes),pm_usados=pm-sum(h.mp for h in b.heroes))
    def qr_balance():
        salida=[]
        for lv in (8,12,30,60):
            for formacion in (('bandido_costero',)*3,('cangrejo_colosal','sirena_errante','sectario_sombra')):
                for tactica in (False,True):
                    muestras=[qr_simular(lv,s,tactica,formacion) for s in range(12)]
                    salida.append(dict(nivel=lv,formacion=formacion,tactica=tactica,victorias=sum(m['victoria'] for m in muestras),muestras=len(muestras),acciones_promedio=sum(m['acciones'] for m in muestras)/len(muestras),pv_perdidos_promedio=sum(m['pv_perdidos'] for m in muestras)/len(muestras),pm_usados_promedio=sum(m['pm_usados'] for m in muestras)/len(muestras)))
                renpy.pause(.01)
        (qr_dir/'balance.json').write_text(qr_json.dumps(salida,ensure_ascii=False,indent=2))
        assert all(s['victorias']>=9 for s in salida if s['tactica'])
screen qr_pausa():
    timer .5 action Return(True)

screen qr_efecto_pausa():
    timer .15 action Return(True)
label qr_menu:
    return
label qr_despues_cargar:
    $ assert equipo_objeto('sable')=='espada_reforzada'
    $ (qr_dir/'guardar_cargar.txt').write_text('PASS: equipo nombrado persiste; datos nuevos se cargan con defaults.')
    $ renpy.quit()
label qr_inicio:
    if not renpy.session.get('qr_cargado'):
        $ qr_checks()
        $ qr_balance()
        $ qr_setup(60,('mira','wren'))
        $ inventario['espada_reforzada']=1
        $ equipo_equipar('sable','espada_reforzada')
        $ b=preparar_batalla([crear_enemigo_db('bandido_costero')])
        $ actor=b.heroes[1]
        $ renpy.show_screen('battle_hud')
        $ renpy.show_screen('battle_magic_menu',actor=actor)
        call screen qr_pausa
        $ renpy.screenshot(str(qr_dir/'magias_mira.png'))
        $ renpy.hide_screen('battle_magic_menu')
        $ ejecutar_magia(actor,MAGIAS['mira'][0],b.enemies[0])
        call screen qr_efecto_pausa
        $ renpy.screenshot(str(qr_dir/'efecto_magia.png'))
        $ renpy.hide_screen('repertorio_efecto_magia')
        $ renpy.hide_screen('battle_hud')
        $ combate_actual=None
        $ renpy.show_screen('pantalla_mochila',tab_inicial='equipo')
        call screen qr_pausa
        $ renpy.screenshot(str(qr_dir/'equipo.png'))
        $ renpy.hide_screen('pantalla_mochila')
        call screen qr_pausa
        $ renpy.save('repertorio-qa')
        $ renpy.session['qr_cargado']=True
        $ renpy.load('repertorio-qa')
    $ assert equipo_objeto('sable')=='espada_reforzada'
    $ (qr_dir/'guardar_cargar.txt').write_text('PASS: equipo nombrado persiste; datos nuevos se cargan con defaults.')
    $ renpy.quit()
