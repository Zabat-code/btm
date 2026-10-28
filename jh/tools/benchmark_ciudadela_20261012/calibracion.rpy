# Aislados con nivel controlado: no afirman que todos esos reclutas se obtengan a ese nivel.
init 1001 python:
    import os as cq_cal_os
    if cq_cal_os.environ.get('CQ_CALIBRATION')=='1':config.label_overrides['start']='cq_cal_inicio'
    def cq_cal_base(base,level,don,seed):
        cq_reset(base,don,seed);store.nivel=level
        for lv in range(5,level+1):
            attr=STAT_ATTRS[('fue','vit','def','sab')[lv%4]]
            setattr(store,attr,getattr(store,attr)+1)
        for pid in CQ_ROSTER:agregar_companero(pid)
        store.flags.update(dorian_recuperado=True,dorian_perdido=False,theron_desbloqueado=True,wren_reclutada=True,sable_reclutada=True,elyra_reclutada=True,gorrak_victorias=2)
        store.afinidad.update(mira=5,dorian=5,theron=5,wren=0,elyra=5,sable=15)
        store.arc_stage['theron']=3;store.arc_stage['sable']=1
        if puede_aprender_combo_freemium('sable'):store.tecnicas_desbloqueadas.append('kael_sable_escuela')
        store.tonico_nessa_estado='completada';store.tonico_nessa_ents=20
        cq_team(CQ_ROSTER);store.caidos.clear();restaurar_grupo()
        return cq_snapshot()
    def cq_cal_main():
        renpy.notify=lambda *args,**kwargs:None
        renpy.hide_screen('notify');base=cq_snapshot();count=0
        pair_file=(CQ_OUT/'calibracion_parejas.jsonl').open('w')
        boss_file=(CQ_OUT/'calibracion_jefes.jsonl').open('w')
        factories=[('Troll rescate Dorian',lambda:[crear_troll_rescate_dorian()],False),('Gorrak 1',lambda:[enemigo_gorrak_revancha(1)],True),('Gorrak 2',lambda:[enemigo_gorrak_revancha(2)],True),('Duelo recluta Sable',lambda:[enemigo_sable_coliseo()],True)]
        factories += [('Rescate '+place,lambda place=place:[asalto_guardian(place)],False) for place in ('taberna_marta','barrio_refugiados','muralla','muelle_ciudadela','coliseo')]
        for level in (8,12,16):
            for don in ('fuego','agua','tierra','aire','luz','sombra'):
                for seed in range(5):
                    checkpoint=cq_cal_base(base,level,don,seed)
                    for pack in (0,10,30):
                        for pair in cq_it.combinations(CQ_ROSTER,2):
                            row=cq_isolated(checkpoint,pair,pack,seed)
                            row.update(nivel_controlado=level,don=don,semilla=seed,pareja=pair,objetos=pack)
                            pair_file.write(cq_json.dumps(row,ensure_ascii=False)+'\n');count+=1
                        for name,factory,nonlethal in factories:
                            cq_restore(checkpoint);cq_random.seed(seed+40000);renpy.random.seed(seed+40000)
                            cq_team(['mira','wren']);store.caidos.clear();restaurar_grupo()
                            for item in ('pocion','eter','antidoto','estimulante','bateria'):store.inventario[item]=0
                            store.inventario.update(CQ_PACKS[pack])
                            store.asalto={'fase':'jefe','companeros':{p:'recuperado' for p in CQ_ROSTER}}
                            if name=='Rescate coliseo':cq_team(['mira']);store.asalto_gorrak_temporal=True
                            row=cq_battle(factory(),name,nonlethal,award=False,between=False)
                            row.update(nivel_controlado=level,don=don,semilla=seed,pareja=['mira','gorrak_temporal'] if name=='Rescate coliseo' else ['mira','wren'],objetos=pack)
                            boss_file.write(cq_json.dumps(row,ensure_ascii=False)+'\n');count+=1
                    pair_file.flush();boss_file.flush()
                print('CALIBRACION',level,don,flush=True)
        pair_file.close();boss_file.close()
        (CQ_OUT/'estado_calibracion.json').write_text(cq_json.dumps({'completo':True,'batallas':count,'niveles':[8,12,16],'semillas':5}))
        print('CALIBRACION COMPLETA',count,flush=True)
label cq_cal_inicio:
    $ renpy.pause(.1,hard=True)
    $ cq_cal_main()
    $ renpy.quit()
