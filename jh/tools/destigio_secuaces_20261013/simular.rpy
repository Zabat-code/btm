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
        base=cq_snapshot();count=0
        profiles=[cq_json.loads(line) for line in cq_Path('/home/gerardo/Desktop/btm/jh/docs/benchmark_ciudadela_20261012/recorridos.jsonl').read_text().splitlines()]
        with (CQ_OUT/'batallas.jsonl').open('w') as f:
            for profile in profiles:
                if profile['error']:continue
                checkpoint=cq_cal_base(base,profile['nivel'],profile['don'],profile['semilla'])
                for pair in cq_it.combinations(CQ_ROSTER,2):
                    for pack in (0,10,30):
                        row=cq_isolated(checkpoint,pair,pack,profile['semilla'])
                        row.update(ruta=profile['ruta'],don=profile['don'],semilla=profile['semilla'],pareja=pair,objetos=pack)
                        f.write(cq_json.dumps(row,ensure_ascii=False)+'\n');count+=1
                f.flush()
                print('PERFIL',profile['ruta'],profile['don'],profile['semilla'],'n',profile['nivel'],count,flush=True)
        (CQ_OUT/'estado.json').write_text(cq_json.dumps({'completo':True,'batallas':count}))
        print('FINAL',count,flush=True)
label cq_cal_inicio:
    $ renpy.pause(.1,hard=True)
    $ cq_cal_main()
    $ renpy.quit()
