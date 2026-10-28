init 999 python:
    config.label_overrides['start']='tc_inicio'
    config.label_overrides['_main_menu']='tc_menu'
label tc_menu:
    return
label tc_inicio:
    $ dev_revision_preparar('cueva')
    python:
        party_activa[:]=['theron','mira'];restaurar_grupo()
        bestiario_theron.clear();bestiario_analizados.clear()
        b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_coliseo')
        t=next(h for h in b.heroes if h.pid=='theron')
        m=next(x for x in magias_actor(t) if x.get('id')=='analizar')
        anterior=t.mp
        ejecutar_magia(t,m,b.enemies[0])
        assert t.mp==anterior-2 and not b.analisis_consulta_gratis
        t.mp=0;t.estados['silencio']=3
        assert repertorio_usable(t,m)
        ejecutar_magia(t,m,b.enemies[0])
        assert t.mp==0 and b.analisis_consulta_gratis
        combate_actual=None
        b=preparar_batalla([crear_enemigo_db('goblin_ratero'),crear_enemigo_db('gorrak')],'bg_combate_coliseo')
        t=next(h for h in b.heroes if h.pid=='theron');t.mp=0
        ejecutar_magia(t,m,b.enemies[0])
        assert b.analisis_consulta_gratis and t.mp==0
        ejecutar_magia(t,m,b.enemies[1])
        assert not b.analisis_consulta_gratis and not b.magia_ejecutada
        t.mp=10;t.estados.clear()
        ejecutar_magia(t,m,b.enemies[1])
        assert t.mp==8 and not b.analisis_consulta_gratis
        ejecutar_magia(t,m,b.enemies[1])
        assert t.mp==8 and b.analisis_consulta_gratis and not mostrar_recursos_enemigo(b.enemies[1])
        import json
        from pathlib import Path
        Path('/home/gerardo/Desktop/btm/jh/docs/theron_consulta_20261012/RESULTADO.json').write_text(json.dumps({'resultado':'PASS','primera_vez_pm':2,'consulta_repetida_pm':0,'misma_batalla':True,'batalla_posterior':True,'sin_pm':True,'silencio_consulta':True,'objetivo_desconocido_no_gratis':True,'jefe_sin_ficha':True},indent=2))
        renpy.quit()
