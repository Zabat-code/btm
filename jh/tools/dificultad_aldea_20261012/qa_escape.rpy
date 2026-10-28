init 1000 python:
    config.label_overrides['start']='dq_escape_inicio'
    def dq_advance():
        if renpy.get_screen('say'):renpy.end_interaction(True)
screen battle_menu(actor):
    timer .05 action Return('huir')
screen dq_escape_dialogos():
    timer .05 repeat True action Function(dq_advance)
label dq_escape_inicio:
    show screen dq_escape_dialogos
    python:
        dq_escape_datos=dq_json.loads(dq_Path('/home/gerardo/Desktop/btm/jh/docs/dificultad_aldea_20261012/resultados.json').read_text())
        dq_escape_resultados=[]
        dq_escape_n=0
    while dq_escape_n<3:
        python:
            n=(0,5,10)[dq_escape_n]
            run=next(x for x in dq_escape_datos if x['don']=='fuego' and x['objetos']==n and not x['mezcla'] and x['semilla']==0)
            dq_reset('fuego',n,'corte');store.party_activa=['mira']
            store.recursos_party={pid:{'hp':v[0],'mp':v[1]} for pid,v in run['batallas'][-1]['entrada'].items()}
            dq_escape_enemigos=dq_karmilla(True)
        call iniciar_batalla(dq_escape_enemigos,'bg_combate_cueva')
        python:
            assert _return is False and ultima_batalla_huida
            dq_escape_resultados.append({'objetos':n,'retorno':_return,'huida':ultima_batalla_huida,'escena_permite_continuar':not (not _return and not ultima_batalla_huida)})
            dq_escape_n+=1
    python:
        dq_Path('/home/gerardo/Desktop/btm/jh/docs/dificultad_aldea_20261012/huida_nativa.json').write_text(dq_json.dumps(dq_escape_resultados,indent=2))
        print('HUIDA NATIVA PASS',flush=True)
    $ renpy.quit()
