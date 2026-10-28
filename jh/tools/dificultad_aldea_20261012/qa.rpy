init 999 python:
    import json as dq_json
    import random as dq_random
    from pathlib import Path as dq_Path
    config.label_overrides['start']='dq_inicio'
    config.label_overrides['_main_menu']='dq_menu'
    def dq_reset(don,cantidad,arma):
        store.nivel=3; store.exp_actual=0; store.player_don=don; store.arma_elegida=arma
        store.fuerza=2; store.defensa=2
        store.flags={}; store.caidos={}; store.recursos_party={}; store.estados_party={}
        store.party_activa=['mira','dorian']; store.party_reserva=[]
        store.inventario={'pocion':cantidad}; store.armas_equipo={}; store.armas_objetos_equipo={}; store.armas_poseidas=[]
        store.tecnicas_desbloqueadas=[]; store.ajuste_dificultad=0
        store.gameshark_god_mode=False; store.gameshark_one_hit=False
        store.arc_stage={k:0 for k in store.arc_stage}
    def dq_karmilla(cueva=False):
        e=crear_enemigo('Karmilla',440 if cueva else 340,30 if cueva else 20,12 if cueva else 10,8 if cueva else 5,20 if cueva else 14,'sombra','corte',True,'karmilla_alterada')
        e.evasion_bonus=.60; e.victoria_hp_ratio=.35 if cueva else .60; e.sin_recompensa=True
        if cueva: e.ai_profile='karmilla'
        return [e]+(enemigos_cuervos_karmilla() if cueva else [])
    def dq_score(actor,m,target):
        if m['tipo']=='ofensiva':
            base=max(1,(m.get('poder',0)+actor.mag*1.35-target.mdef*.55)*(1+actor.nivel*.07))
            return base*(len(enemigos_vivos()) if m.get('area') else 1)
        if m['tipo']=='tecnica':
            return max(1,actor.atk*1.3-target.df*.5)*m.get('multiplicador',1)*m.get('golpes',1)*(1-target.evasion_bonus)
        return -1
    def dq_action(actor):
        b=store.combate_actual
        vivos=heroes_vivos(); target=min(enemigos_vivos(),key=lambda e:e.hp)
        available=[m for m in magias_actor(actor) if repertorio_usable(actor,m)]
        hurt=min(vivos,key=lambda h:h.hp/h.hp_max)
        if store.inventario.get('estimulante',0) and any(not h.vivo for h in b.heroes):
            dead=next(h for h in b.heroes if not h.vivo)
            if usar_item_batalla('estimulante',dead)[0]: return 'objeto'
        if hurt.hp < hurt.hp_max*.55:
            cures=[m for m in available if m['tipo'] in ('cura','cura_fija','cura_grupo')]
            if cures:
                m=max(cures,key=lambda m:cantidad_curacion(m,actor.sab,hurt.hp_max)/max(1,m.get('mp',0)))
                ejecutar_magia(actor,m,hurt)
                if b.magia_ejecutada:return 'skill'
            if store.inventario.get('pocion',0) and usar_item_batalla('pocion',hurt)[0]: return 'objeto'
        if store.inventario.get('antidoto',0) and ('veneno' in hurt.estados or 'ceguera' in actor.estados):
            if usar_item_batalla('antidoto',actor if 'ceguera' in actor.estados else hurt)[0]:return 'objeto'
        spells=[m for m in available if m['tipo'] in ('ofensiva','tecnica')]
        normal=max(1,actor.atk*1.3-target.df*.5)*(1-target.evasion_bonus)
        if spells:
            m=max(spells,key=lambda m:dq_score(actor,m,target))
            # Reserve PM in common fights; magic bypasses Karmilla's evasion.
            if dq_score(actor,m,target)>normal*1.25 and (target.es_jefe or actor.mp>actor.mp_max*.45):
                ejecutar_magia(actor,m,target)
                if b.magia_ejecutada:return 'skill'
        actor._golpe_directo=True
        d=target.recibir_dano(calcular_dano(actor,target),actor)
        actor._golpe_directo=False
        if d>0:target.estados.pop('sueno',None)
        return 'atacar'
    def dq_between():
        # Actual outside-combat healing: no turn cost, uses real MP and items.
        for _ in range(30):
            pids=['prota']+list(store.party_activa)
            injured=[p for p in pids if asegurar_recursos(p)[0]['hp']>0 and asegurar_recursos(p)[0]['hp']<asegurar_recursos(p)[1]*.8]
            if not injured:break
            target=min(injured,key=lambda p:asegurar_recursos(p)[0]['hp']/asegurar_recursos(p)[1])
            used=False
            for pid in pids:
                rd,_,_=asegurar_recursos(pid)
                cures=[m for m in magia_curativa_fuera(pid) if m['tipo'] in ('cura','cura_fija','cura_grupo') and rd['hp']>0 and rd['mp']>=m.get('mp',0)]
                if cures:
                    before=asegurar_recursos(target)[0]['hp']
                    usar_magia_fuera(pid,cures[0],target)
                    if asegurar_recursos(target)[0]['hp']>before:used=True;break
            if not used and store.inventario.get('pocion',0):
                usar_item_fuera('pocion',target);used=True
            if not used:break
    def dq_battle(enemies,name):
        dq_between()
        b=preparar_batalla(enemies); actions=0; turns={}; start={h.pid:[h.hp,h.mp,h.hp_max,h.mp_max] for h in b.heroes}
        while not fin_batalla_check() and actions<1500:
            actor=elegir_actor(); blocked=estado_impide_turno(actor); confused='confusion' in actor.estados
            tick_estados(actor); action='atacar'
            if actor.vivo and not consumir_turno_combo_pendiente(actor) and not blocked:
                if confused and resolver_confusion_turno(actor):pass
                elif actor.es_enemigo:ejecutar_ia_enemigo(actor)
                else:action=dq_action(actor)
            consumir_turno(actor,action);actions+=1;turns[actor.pid]=turns.get(actor.pid,0)+1
        end={h.pid:[h.hp,h.mp,h.hp_max,h.mp_max] for h in b.heroes}
        for h in b.heroes:guardar_recursos_combate(h);store.estados_party[h.pid]={}
        return {'tramo':name,'gano':bool(b.ganada),'acciones':actions,'entrada':start,'salida':end,'objetos_restantes':dict(store.inventario),'turnos':turns},b
    def dq_run(seed,don,n,arma,mix=False):
        dq_random.seed(seed);renpy.random.seed(seed);dq_reset(don,n,arma)
        if mix and n:
            store.inventario={'pocion':n-1 if n==5 else 8,'estimulante':1,'antidoto':0 if n==5 else 1}
        rows=[]
        for step in range(8):
            if step==0:enemies=[crear_enemigo_db('goblin_ratero') for _ in range(3)];name='Goblins de la aldea'
            elif step==1:enemies=[crear_troll_puente()];name='Troll del puente'
            elif step==2:
                store.party_activa=['mira'];enemies=enemigos_oleada_cuervos();name='Cuervos antes del refugio'
            elif step==3:
                pid=caido_llegada_karmilla()
                if pid:bateria_regalada_karmilla(pid)
                restaurar_grupo();enemies=dq_karmilla();name='Karmilla del patio'
            elif step<7:enemies=enemigos_oleada_cuervos();name='Oleada de cuervos %d'%(step-3)
            else:enemies=dq_karmilla(True);name='Karmilla y cuervos de la cueva'
            row,b=dq_battle(enemies,name);rows.append(row)
            if not row['gano']:break
            if step==1:
                preparar_triple_puente(b)
                for h in b.heroes:
                    m=next(m for pid,m in magias_triple_aldenbrock() if pid==h.pid)
                    h.mp=max(0,h.mp-m['mp']);guardar_recursos_combate(h)
                store.flags['combo_triple_puente']=True;store.flags['dorian_perdido']=True
            # Keep level 3 throughout as requested. No farm, no new purchases or random loot.
        return {'semilla':seed,'don':don,'objetos':n,'arma':arma,'mezcla':mix,'llego':len(rows)==8 and rows[-1]['gano'],'batallas':rows}
label dq_menu:
    return
label dq_inicio:
    python:
        results=[]
        for mix in (False,True):
            for don in ('fuego','agua','tierra','aire','luz','sombra'):
                for n in (0,5,10):
                    for seed in range(30):
                        results.append(dq_run(seed,don,n,'corte',mix))
                print('DONE',mix,don,flush=True)
        dest=dq_Path('/home/gerardo/Desktop/btm/jh/docs/dificultad_aldea_20261012')
        (dest/'resultados.json').write_text(dq_json.dumps(results,ensure_ascii=False,indent=1))
        print('DIFICULTAD COMPLETA',len(results),flush=True)
    $ renpy.quit()
