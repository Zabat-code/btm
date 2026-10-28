init 1003 python:
    config.label_overrides['start']='rq_inicio'
    rq_city_carry=None
    rq_reset_base=cq_reset
    def cq_reset(base,don,seed):
        rq_reset_base(base,don,seed)
        if rq_city_carry is not None:
            for k in ('nivel','exp_actual','fuerza','defensa','vitalidad','sabiduria','agilidad','intelecto','percepcion','suerte','voluntad','carisma','oro','recursos_party','caidos','estados_party'):
                if k in rq_city_carry:setattr(store,k,cq_copy.deepcopy(rq_city_carry[k]))
            for item,n in rq_city_carry['inventario'].items():
                if item not in EQUIPO_ARMAS:store.inventario[item]=n
    def cq_dragon():
        e=crear_enemigo_db('dragon_falla');e.ai_profile='dragon_falla'
        return [e]
    def cq_king():return ld_formacion_rey()
    def rq_karmilla(cueva=False):
        e=crear_enemigo('Karmilla',440 if cueva else 340,30 if cueva else 20,12 if cueva else 10,8 if cueva else 5,20 if cueva else 14,'sombra','corte',True,'karmilla_alterada')
        e.evasion_bonus=.60;e.victoria_hp_ratio=.35 if cueva else .60;e.sin_recompensa=True
        if cueva:e.ai_profile='karmilla'
        return [e]+(enemigos_cuervos_karmilla() if cueva else [])
    def rq_prefix(base,don,seed,pack):
        global rq_city_carry
        rq_city_carry=None;cq_reset(base,don,seed)
        store.nivel=3;store.exp_actual=0;store.fuerza=2;store.defensa=2;store.vitalidad=1;store.sabiduria=1
        store.party_activa=['mira','dorian'];store.party_reserva=['mira','dorian']
        store.flags={'tutorial_don_obtenido':True,'arma_inicial':True};store.inventario={'pocion':pack}
        store.armas_objetos_equipo={};store.armas_equipo={};store.armas_poseidas=['corte']
        store.recursos_party={};store.caidos={};store.estados_party={};store.tecnicas_desbloqueadas=[]
        store.current_node='bosque_gris';store.bloque='mañana';log=[]
        for step in range(8):
            if step==0:enemies=[crear_enemigo_db('goblin_ratero') for _ in range(3)];name='Goblins de la aldea'
            elif step==1:enemies=[crear_troll_puente()];name='Troll del puente'
            elif step==2:store.party_activa=['mira'];enemies=enemigos_oleada_cuervos();name='Cuervos antes del refugio'
            elif step==3:
                pid=caido_llegada_karmilla()
                if pid:bateria_regalada_karmilla(pid)
                restaurar_grupo();enemies=rq_karmilla();name='Karmilla del patio'
            elif step<7:enemies=enemigos_oleada_cuervos();name='Oleada de cuervos %d'%(step-3)
            else:enemies=rq_karmilla(True);name='Karmilla y cuervos de la cueva'
            row=cq_battle(enemies,name,award=True);row['nivel_salida']=store.nivel;log.append(row)
            if not row['victoria'] and not row['huida']:return None,log,name
            if step==1:
                if not store.flags.get('combo_triple_puente'):
                    ejecutar_triple_puente(rq_last_battle,rq_last_battle.enemies[0])
                store.flags['dorian_perdido']=True;store.party_reserva=['mira']
            if step==7 and row['victoria']:
                store.flags['karmilla_recompensa_cueva']=True
                registrar_recompensa('Sobrevivir a Karmilla',objetos={'eter':1},experiencia=40)
        carry=cq_snapshot();return carry,log,None
    def rq_validate():
        global _apoyo_mira_magia
        tests={};w=crear_heroe('Wren',1000,1000,40,1,20,'luz','punzante',pid='wren')
        e=crear_enemigo('Prueba',1000000,0,1,1,1,'tierra','impacto',False)
        for weapon in ('corte','impacto','mazas','punzante','proyectil','manolimpia'):
            hits=0;w.arma=weapon;renpy.random.seed(11)
            for i in range(1000):
                e.hp=e.hp_max;e.vivo=True;e.estados={}
                e.recibir_dano(calcular_dano(w,e),w)
                hits+=int('sangrado' in e.estados)
            assert 65<hits<140;tests[weapon]=hits
        _apoyo_mira_magia=False;base=chance_estado_elemental(e,'agua')
        _apoyo_mira_magia=True;boost=chance_estado_elemental(e,'agua')
        assert abs(boost-min(1.,base+.1))<.00001
        _apoyo_mira_magia=False
        assert chance_estado_elemental(e,'agua')==base
        s=enemigo_sable_coliseo();assert (s.hp_max,s.atk,s.agi,s.prob_critico_jefes)==(850,31,27,.40)
        troll0=_ultima_crear_troll_dorian();troll=crear_troll_rescate_dorian();assert troll.df==troll0.df-5
        dragon0=_ultima_crear_enemigo_db('dragon_falla');dragon=crear_enemigo_db('dragon_falla');assert dragon.atk==dragon0.atk-5
        crow0=_ultima_crear_enemigo_db('cuervo_del_bosque');crow=crear_enemigo_db('cuervo_del_bosque');assert crow.atk==crow0.atk-2 and abs(crow.prob_critico_jefes-.05)<.00001
        d0=_ultima_crear_enemigo('Destigio',760,90,20,14,24,'sombra','impacto',True,'destigio1');dest=crear_enemigo('Destigio',760,90,20,14,24,'sombra','impacto',True,'destigio1');assert (dest.df,dest.mdef)==(max(0,d0.df-6),max(0,d0.mdef-4))
        destfinal=next(e for e in asalto_formacion_destigio() if getattr(e,'asalto_jefe',False));assert (destfinal.df,destfinal.mdef)==(12,16)
        k0=_ultima_crear_enemigo('Karmilla',1100,120,30,24,66,'sombra','corte',True,'karmilla1');k=crear_enemigo('Karmilla',1100,120,30,24,66,'sombra','corte',True,'karmilla1');assert k.atk==k0.atk-2
        escorts=escoltas_destigio_originales();assert len(escorts)==6 and sum(e.nombre=='Buitre del Risco' for e in escorts)==1 and not any(e.nombre=='Troll de las Rocas' for e in escorts)
        g=enemigo_gorrak_revancha(1);assert (g.df,g.mdef)==(24,15);g.recibir_dano(g.hp_max//2)
        assert (g.atk,g.agi,g.df,g.mdef)==(60,42,20,20)
        assert not elyra_grupo_completo()
        record={'pass':True,'wren_sangrado_por1000':tests,'mira_prob_base':base,'mira_prob_nueva':boost,'sable_duelo':{'hp':s.hp_max,'atk':s.atk,'agi':s.agi,'critico':s.prob_critico_jefes},'troll_dorian_df_antes_despues':[troll0.df,troll.df],'dragon_atk_antes_despues':[dragon0.atk,dragon.atk],'cuervo_atk_crit_antes_despues':{'antes':[crow0.atk,getattr(crow0,'prob_critico_jefes',0)],'despues':[crow.atk,crow.prob_critico_jefes]},'destigio_df_mdef_antes_despues':[[d0.df,d0.mdef],[dest.df,dest.mdef]],'destigio_final_df_mdef':[destfinal.df,destfinal.mdef],'karmilla_atk_antes_despues':[k0.atk,k.atk],'escoltas':[(e.nombre,e.hp_max,e.atk,e.df,e.agi,e.prob_critico_jefes) for e in escorts]}
        (CQ_OUT/'VALIDACION.json').write_text(cq_json.dumps(record,ensure_ascii=False,indent=2))
    def rq_main():
        global rq_city_carry
        renpy.notify=lambda *args,**kwargs:None
        combo_animar_original=combo_animar
        store.combo_animar=lambda *args,**kwargs:None
        base=cq_snapshot();rq_validate();cq_restore(base)
        pilot=False
        import os
        pilot=os.environ.get('RQ_PILOT')=='1'
        route_count=0;success=0;assault_count=0
        mode='exploracion_moderada'
        with (CQ_OUT/('recorridos_piloto.jsonl' if pilot else 'recorridos.jsonl')).open('w') as f,(CQ_OUT/('asaltos_piloto.jsonl' if pilot else 'asaltos.jsonl')).open('w') as a:
            for don in (('fuego',) if pilot else ('fuego','agua','tierra','aire','luz','sombra')):
                for pack in ((5,) if pilot else (0,5,10)):
                    for seed in range(1 if pilot else 5):
                        rq_city_carry=None
                        carry,aldea,error=rq_prefix(base,don,seed,pack)
                        ciudad=[];checkpoint=None;arrival=store.nivel
                        if carry is not None:
                            rq_city_carry=carry
                            checkpoint,ciudad,error=cq_route(base,don,seed,mode)
                        row={'don':don,'semilla':seed,'objetos_aldea':pack,'nivel_llegada':arrival,'nivel_final':store.nivel,'dia':store.dia_ciudadela,'error':error,'aldea':aldea,'ciudadela':ciudad}
                        f.write(cq_json.dumps(row,ensure_ascii=False)+'\n');f.flush();route_count+=1
                        if checkpoint is not None:
                            success+=1
                            for pair in cq_it.combinations(CQ_ROSTER,2):
                                for supplies in (0,10,30):
                                    result=cq_assault(checkpoint,pair,supplies,seed)
                                    result.update(don=don,semilla=seed,objetos_aldea=pack,pareja=pair,objetos=supplies,nivel=checkpoint['nivel'])
                                    a.write(cq_json.dumps(result,ensure_ascii=False)+'\n');assault_count+=1
                            a.flush()
                        print('INTEGRAL',don,pack,seed,'rutas',route_count,'preparadas',success,'asaltos',assault_count,'error',error,flush=True)
        (CQ_OUT/('estado_piloto.json' if pilot else 'estado.json')).write_text(cq_json.dumps({'completo':True,'rutas':route_count,'preparadas':success,'asaltos':assault_count,'piloto':pilot}))
        print('FINAL INTEGRAL',route_count,success,assault_count,flush=True)
label rq_inicio:
    $ renpy.pause(.1,hard=True)
    $ rq_main()
    $ renpy.quit()
