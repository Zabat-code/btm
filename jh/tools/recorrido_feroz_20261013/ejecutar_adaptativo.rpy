init 1002 python:
    config.label_overrides['start']='cq_adaptativo_inicio'
    def cq_dragon():
        e=crear_enemigo_db('dragon_falla');e.ai_profile='dragon_falla'
        return [e]
    def cq_king():return ld_formacion_rey()
    def cq_adaptativo_main():
        renpy.notify=lambda *args,**kwargs:None
        base=cq_snapshot();count=0;complete=0
        original_escoltas=escoltas_destigio_originales()
        modificados=[asalto_guardian(n) for n in ('taberna_marta','barrio_refugiados','coliseo','muralla')]+[crear_enemigo_db(eid) for eid in ('lince_cristal','cuervo_montanes')]
        record={'escoltas_originales':[dict(e.__dict__) for e in original_escoltas],'encuentros_modificados':[dict(e.__dict__) for e in modificados],'gorrak2':dict(enemigo_gorrak_revancha(2).__dict__),'dragon':dict(cq_dragon()[0].__dict__),'rey':[dict(e.__dict__) for e in cq_king()]}
        (CQ_OUT.parent/'ESTADISTICAS_GUARDADAS.json').write_text(cq_json.dumps(record,ensure_ascii=False,indent=2,default=str))
        with (CQ_OUT/'recorridos.jsonl').open('w') as routes,(CQ_OUT/'asaltos.jsonl').open('w') as f:
            for don in ('fuego','agua','tierra','aire','luz','sombra'):
                for seed in range(5):
                    checkpoint,log,error=cq_route(base,don,seed,'exploracion_moderada')
                    row={'ruta':'exploracion_moderada','don':don,'semilla':seed,'error':error,'nivel':store.nivel,'dia':store.dia_ciudadela,'log':log}
                    routes.write(cq_json.dumps(row,ensure_ascii=False)+'\n');routes.flush()
                    if checkpoint is not None:
                        complete+=1
                        for pair in cq_it.combinations(CQ_ROSTER,2):
                            for pack in (0,10,30):
                                a=cq_assault(checkpoint,pair,pack,seed)
                                a.update(ruta='exploracion_moderada',don=don,semilla=seed,pareja=pair,objetos=pack,nivel=checkpoint['nivel'])
                                f.write(cq_json.dumps(a,ensure_ascii=False)+'\n');count+=1
                        f.flush()
                    print('ADAPTATIVO',don,seed,'completas',complete,'asaltos',count,'bloqueo',error,flush=True)
        (CQ_OUT/'estado.json').write_text(cq_json.dumps({'completo':True,'rutas':30,'rutas_completas':complete,'asaltos':count}))
label cq_adaptativo_inicio:
    $ renpy.pause(.1,hard=True)
    $ cq_adaptativo_main()
    $ renpy.quit()
