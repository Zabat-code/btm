init 1002 python:
    config.label_overrides['start']='cq_feroz_inicio'
    def cq_dragon():
        e=crear_enemigo_db('dragon_falla');e.ai_profile='dragon_falla'
        return [e]
    def cq_king():
        return ld_formacion_rey()
    def cq_values(e):
        return {k:getattr(e,k,None) for k in ('nombre','hp_max','atk','df','agi','mag','mdef','evasion_bonus','es_jefe','ai_profile','prob_critico_jefes')}
    def cq_feroz_validate(base):
        cq_reset(base,'fuego',0)
        assert mult_dificultad_enemigo()=={'atk':1.,'agi':1.,'hp':1.,'estado':1.}
        store.ajuste_dificultad=-2
        assert mult_dificultad_enemigo()=={'atk':1.,'agi':1.,'hp':1.,'estado':1.} and bonus_defensa_adaptativa()==1.
        store.ajuste_dificultad=0
        before=_feroz_crear_base('Prueba',100,0,20,10,20,'tierra','impacto',False)
        normal=crear_enemigo('Prueba',100,0,20,10,20,'tierra','impacto',False)
        assert normal.agi==28 and normal.hp_max==100 and normal.prob_critico_jefes==.25
        escorts=escoltas_destigio_originales()
        for place,index in (('taberna_marta',0),('barrio_refugiados',1),('coliseo',2)):
            original=_feroz_guardian_base(place);live=asalto_guardian(place)
            assert escorts[index].hp_max==original.hp_max and live.hp_max==original.hp_max*2
            assert live.prob_critico_jefes==.5 and escorts[index].prob_critico_jefes==0.
        for eid,index in (('lince_cristal',4),('cuervo_montanes',5)):
            live=crear_enemigo_db(eid)
            assert live.hp_max==escorts[index].hp_max*2 and live.prob_critico_jefes==.5
            assert live.agi==int(escorts[index].agi*1.4)
        troll=crear_troll_rescate_dorian()
        assert cq_values(troll)['hp_max']==escorts[3].hp_max and troll.guardia_permanente
        assert all(e.prob_critico_jefes==0. for e in escorts)
        assert 'estado' not in next(m for m in MAGIAS['theron'] if m['id']=='chispa')
        g=enemigo_gorrak_revancha(2)
        caster=crear_heroe('Prueba',100,100,20,10,20,'fuego','impacto',pid='prota',mag=20)
        renpy.random.seed(17);value=dano_magico(caster,g,20,'fuego')[0]
        g.reduccion_magica_jefes=0.
        renpy.random.seed(17);original=dano_magico(caster,g,20,'fuego')[0]
        assert value==max(1,int(original*.5))
        king=ld_formacion_rey();raw=campana_enemigo('Rey de los ladrones',12,'ld_rey_combate',1.,'sombra','ld_rey')
        assert king[0].hp_max==raw.hp_max*3 and all(e.evasion_bonus==.30 for e in king)
        defender=crear_heroe('Prueba',100000,0,10,1,10,'agua','impacto',pid='prota')
        for probability in (.25,.5):
            normal.prob_critico_jefes=probability;hits=[];renpy.random.seed(18)
            for i in range(1000):
                defender.hp=defender.hp_max;defender.vivo=True
                hits.append(defender.recibir_dano(100,normal))
            assert set(hits)=={100,150}
            assert abs(hits.count(150)/1000.-probability)<.05
        record={'pass':True,'escoltas_originales':[cq_values(e) for e in escorts],'encuentros_modificados':[cq_values(asalto_guardian(p)) for p in ('taberna_marta','barrio_refugiados','coliseo')]+[cq_values(crear_enemigo_db(eid)) for eid in ('lince_cristal','cuervo_montanes')],'dragon':cq_values(cq_dragon()[0]),'rey':[cq_values(e) for e in king],'gorrak2':cq_values(enemigo_gorrak_revancha(2))}
        (CQ_OUT/'validacion.json').write_text(cq_json.dumps(record,ensure_ascii=False,indent=2))
        cq_restore(base)
    def cq_feroz_main():
        renpy.notify=lambda *args,**kwargs:None
        base=cq_snapshot();cq_feroz_validate(base)
        counts={'rutas':0,'rutas_completas':0,'asaltos':0,'laboratorio':0}
        with (CQ_OUT/'recorridos.jsonl').open('w') as routes, (CQ_OUT/'asaltos.jsonl').open('w') as assaults:
            for mode in ('centrado_misiones','exploracion_moderada','exploracion_frecuente'):
                for don in ('fuego','agua','tierra','aire','luz','sombra'):
                    for seed in range(5):
                        checkpoint,log,error=cq_route(base,don,seed,mode)
                        row={'ruta':mode,'don':don,'semilla':seed,'error':error,'nivel':store.nivel,'dia':store.dia_ciudadela,'log':log}
                        routes.write(cq_json.dumps(row,ensure_ascii=False)+'\n');routes.flush();counts['rutas']+=1
                        if checkpoint is not None:
                            counts['rutas_completas']+=1
                            for pair in cq_it.combinations(CQ_ROSTER,2):
                                for pack in (0,10,30):
                                    result=cq_assault(checkpoint,pair,pack,seed)
                                    result.update(ruta=mode,don=don,semilla=seed,pareja=pair,objetos=pack,nivel=checkpoint['nivel'])
                                    assaults.write(cq_json.dumps(result,ensure_ascii=False)+'\n');counts['asaltos']+=1
                            assaults.flush()
                        print('RUTA NUEVA',mode,don,seed,counts,'bloqueo',error,flush=True)
        previous=cq_Path('/home/gerardo/Desktop/btm/jh/docs/benchmark_ciudadela_20261012/recorridos.jsonl')
        profiles=[cq_json.loads(l) for l in previous.read_text().splitlines()]
        with (CQ_OUT/'laboratorio.jsonl').open('w') as f:
            for p in profiles:
                if p['error']:continue
                checkpoint=cq_cal_base(base,p['nivel'],p['don'],p['semilla'])
                for pair in cq_it.combinations(CQ_ROSTER,2):
                    for pack in (0,10,30):
                        for name,factory in [('Dragón de la Falla',cq_dragon),('Rey de los ladrones',cq_king),('Destigio',asalto_formacion_destigio)]:
                            cq_restore(checkpoint);cq_team(pair);store.caidos.clear();restaurar_grupo()
                            for item in ('pocion','eter','antidoto','estimulante','bateria'):store.inventario[item]=0
                            store.inventario.update(CQ_PACKS[pack]);store.asalto={'fase':'jefe','companeros':{pid:'recuperado' for pid in CQ_ROSTER}}
                            store.ladrones_historia.update(fase='jefe',nivel=p['nivel'])
                            renpy.random.seed(p['semilla']+30000);cq_random.seed(p['semilla']+30000)
                            row=cq_battle(factory(),name,nonlethal=(name=='Rey de los ladrones'),award=False,between=False)
                            row.update(ruta=p['ruta'],don=p['don'],semilla=p['semilla'],pareja=pair,objetos=pack)
                            f.write(cq_json.dumps(row,ensure_ascii=False)+'\n');counts['laboratorio']+=1
                f.flush();print('LAB',p['ruta'],p['don'],p['semilla'],counts['laboratorio'],flush=True)
        (CQ_OUT/'estado.json').write_text(cq_json.dumps(dict(counts,completo=True)))
        print('FINAL FEROZ',counts,flush=True)
label cq_feroz_inicio:
    $ renpy.pause(.1,hard=True)
    $ cq_feroz_main()
    $ renpy.quit()
