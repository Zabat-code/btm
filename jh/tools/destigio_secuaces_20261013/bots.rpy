# Benchmark aislado: simulación de reglas nativas, sin modificar enemigos ni daño.
init 1000 python:
    import json as cq_json
    import copy as cq_copy
    import random as cq_random
    import re as cq_re
    import itertools as cq_it
    from pathlib import Path as cq_Path
    config.label_overrides['start']='cq_inicio'
    config.label_overrides['_main_menu']='cq_menu'
    CQ_OUT=cq_Path('/home/gerardo/Desktop/btm/jh/docs/destigio_secuaces_20261013')
    CQ_ROSTER=('mira','dorian','theron','wren','elyra','sable')
    CQ_PACKS={0:{},10:{'pocion':5,'eter':3,'antidoto':1,'estimulante':1},30:{'pocion':10,'eter':10,'antidoto':5,'estimulante':5}}
    CQ_FIELDS=set()
    for cq_file in cq_Path(config.gamedir).glob('*.rpy'):
        if cq_file.name.startswith('99_qa'):continue
        CQ_FIELDS.update(cq_re.findall(r'^default\s+(\w+)\s*=',cq_file.read_text(),cq_re.M))
    # Cosmetic narration is instantaneous in the simulation; damage/turns unchanged.
    def mostrar_paso_combo(actor,mensaje):
        store.combate_actual.mensaje=mensaje
        actor.pose_arte='base'
    cq_maximos_original=maximos_personaje
    cq_maximos_cache=None
    def maximos_personaje(pid):
        if cq_maximos_cache is None:return cq_maximos_original(pid)
        if pid not in cq_maximos_cache:cq_maximos_cache[pid]=cq_maximos_original(pid)
        return cq_maximos_cache[pid]
    def cq_snapshot():
        return cq_copy.deepcopy({k:getattr(store,k) for k in CQ_FIELDS if hasattr(store,k)})
    def cq_restore(s):
        for k,v in cq_copy.deepcopy(s).items():setattr(store,k,v)
    def cq_team(ids):
        store.party_activa=list(ids)[:2]
        store.party_reserva=list(dict.fromkeys(store.party_reserva+list(ids)))
    def cq_reset(base,don,seed):
        cq_restore(base);cq_random.seed(seed);renpy.random.seed(seed)
        store.nivel=4;store.exp_actual=0;store.dia=1;store.dia_ciudadela=1;store.bloque='mañana'
        store.player_don=don;store.arma_elegida='corte';store.fuerza=2;store.defensa=2;store.vitalidad=2;store.puntos_stat=0
        store.flags={'llegada_ciudadela':True,'ataque_aldea':True,'dorian_perdido':True,'combo_triple_puente':True,'arma_inicial':True,'tutorial_don_obtenido':True,'karmilla_primer_encuentro':True}
        store.party_activa=['mira'];store.party_reserva=['mira'];store.recursos_party={};store.caidos={};store.estados_party={}
        store.oro=150;store.inventario={};store.armas_poseidas=['corte','impacto','mazas','punzante','proyectil','manolimpia']
        store.armas_equipo={};store.armas_objetos_equipo={};store.asalto={};store.asalto_gorrak_temporal=False
        store.gameshark_god_mode=False;store.gameshark_one_hit=False;store.gameshark_no_encounters=False
        store.ajuste_dificultad=0;store.tecnicas_desbloqueadas=['kael_mira_dorian'];store.afinidad={pid:0 for pid in CQ_ROSTER}
        store.tonico_nessa_estado='sin_aceptar';store.tonico_nessa_ents=0;store.current_node='puertas_ciudadela'
        store.tiempo_arcos_snapshot=None;store.tiempo_reloj_snapshot=None;store.tiempo_dias_snapshot=None
        store.tiempo_arcos_vistos=[];store.tiempo_peleas_acumuladas=0;store.tiempo_tandas_batalla_pendientes=0
        # Latest locally sold piece for each original family. Physical copies.
        mapping={'prota':'espada_bandido','mira':'arco_curvo','dorian':'hacha_hierro','theron':'maza_hierro','wren':'tridente_triton','elyra':'arco_curvo','sable':'espada_bandido'}
        for pid,item in mapping.items():
            store.inventario[item]=store.inventario.get(item,0)+1
            store.armas_objetos_equipo[pid]=item
            if pid!='prota':store.armas_equipo[pid]=EQUIPO_ARMAS[item][0]
        # Sable retains his original cut family; no later gloves are granted.
        tiempo_iniciar()
        aceptar_libros_ysolda()
    def cq_dmg_est(actor,target,m=None):
        if m is None:
            valor=max(1,(actor.atk*1.3-target.df*.5))*(1-target.evasion_bonus)
        elif m['tipo']=='tecnica':
            valor=max(1,actor.atk*1.3-target.df*.5)*m.get('multiplicador',1)*m.get('golpes',1)
            if not m.get('certero'):valor*=1-target.evasion_bonus
        else:
            valor=max(1,(m.get('poder',0)+actor.mag*1.35-target.mdef*.55)*(1+actor.nivel*.07))
            af=afinidad_elemental_obj(target,m.get('elemento'))
            if af in ('nulo','absorbe'):return 0
            if getattr(target,'asalto_jefe',False) and m.get('elemento')=='sombra':valor*=.35
        if target.defendiendo or getattr(target,'guardia_permanente',False) or 'escudo' in target.estados:valor*=.5
        return valor
    def cq_magic(actor,m,target):
        ejecutar_magia(actor,m,target)
        return bool(getattr(store.combate_actual,'magia_ejecutada',False))
    def cq_action(actor):
        b=store.combate_actual;alive=heroes_vivos();enemies=asalto_objetivos_directos()
        if not enemies:return 'defender'
        target=min(enemies,key=lambda e:e.hp)
        spells=[m for m in magias_actor(actor) if repertorio_usable(actor,m)]
        hurt=min(alive,key=lambda h:h.hp/h.hp_max)
        dead=[h for h in b.heroes if not h.vivo]
        revive=[m for m in spells if m['tipo']=='revivir']
        if dead:
            h=next((h for h in dead if h.pid in ('wren','mira')),dead[0])
            if revive and cq_magic(actor,revive[0],h):return 'skill'
            if store.inventario.get('estimulante',0) and usar_item_batalla('estimulante',h)[0]:return 'objeto'
        # Heal early enough to survive telegraphed enemy damage.
        danger=max((max(1,int(e.mag*1.25-hurt.mdef*.3)) if getattr(e,'cargando_ataque',False) else cq_dmg_est(e,hurt)) for e in enemigos_vivos())
        if hurt.hp<max(hurt.hp_max*.58,danger*1.5):
            cures=[m for m in spells if m['tipo'] in ('cura','cura_fija','cura_grupo')]
            if cures:
                m=max(cures,key=lambda m:min(hurt.hp_max-hurt.hp,cantidad_curacion(m,actor.sab,hurt.hp_max))/max(1,m.get('mp',0)))
                if cq_magic(actor,m,hurt):return 'skill'
            if store.inventario.get('pocion',0) and usar_item_batalla('pocion',hurt)[0]:return 'objeto'
        negative=[h for h in alive if any(s in h.estados for s in ('veneno','ceguera','quemadura','sangrado','fangoso','silencio','congelado','paralisis'))]
        if negative:
            h=next((h for h in negative if h.pid in ('wren','mira')),negative[0])
            cleaners=[m for m in spells if m['tipo']=='limpia']
            if cleaners and cq_magic(actor,cleaners[0],h):return 'skill'
            if store.inventario.get('antidoto',0) and any(s in h.estados for s in ('veneno','ceguera','quemadura','sangrado','fangoso')):
                if usar_item_batalla('antidoto',h)[0]:return 'objeto'
        if store.inventario.get('eter',0):
            needy=[h for h in alive if h.mp<h.mp_max*.25 and h.mp_max-h.mp>=recuperacion_objeto('eter',h.mp_max)*.7]
            if needy:
                h=min(needy,key=lambda h:(0 if h.pid in ('wren','mira') else 1,h.mp))
                if usar_item_batalla('eter',h)[0]:return 'objeto'
        # A charged group blow is visible information, not future RNG.
        charging=[e for e in enemigos_vivos() if getattr(e,'cargando_ataque',False) and e.ctb<=actor.ctb+ctb_delay(actor,'skill')]
        if charging and not actor.defendiendo and not 'escudo' in actor.estados:
            actor.defendiendo=True;return 'defender'
        # Real available buffs and debuffs, limited to one application while active.
        if any(e.es_jefe for e in enemigos_vivos()):
            buffs=[m for m in spells if m['tipo'] in ('apoyo','apoyo_grupo') and m.get('efecto') in ('prisa','escudo','coraza','fuerza','bendicion')]
            if buffs:
                m=buffs[0];obj=actor if m.get('solo_self') else hurt
                group=alive if m.get('area') or m['tipo']=='apoyo_grupo' else [obj]
                if all(m.get('efecto') not in h.estados for h in group) and cq_magic(actor,m,obj):return 'skill'
        # Only earned combos; selection handler is replaced below, not effects.
        combos=combos_disponibles(actor)
        for cid in ('kael_sable_escuela','kael_dorian_acero','kael_theron_comparacion'):
            c=next((c for c in combos if c['id']==cid),None)
            if c and target.hp>100:
                b.combo_ejecutado=True;ejecutar_combo(c,actor)
                if b.combo_ejecutado:b.cq_combos+=1;return 'skill'
        if any(c['id']=='kael_mira_dorian' for c in combos) and target.hp>100:
            c=next(c for c in combos if c['id']=='kael_mira_dorian')
            b.combo_ejecutado=True;ejecutar_combo(c,actor)
            if b.combo_ejecutado:b.cq_combos=b.cq_combos+1;return 'skill'
        offense=[m for m in spells if m['tipo'] in ('ofensiva','tecnica')]
        normal=cq_dmg_est(actor,target)
        if offense:
            m=max(offense,key=lambda m:sum(cq_dmg_est(actor,e,m) for e in enemigos_vivos()) if m.get('area') else cq_dmg_est(actor,target,m))
            score=sum(cq_dmg_est(actor,e,m) for e in enemigos_vivos()) if m.get('area') else cq_dmg_est(actor,target,m)
            reserve=any(x['tipo'] in ('cura','cura_grupo') for x in spells) and actor.mp<actor.mp_max*.3
            if score>normal*1.2 and (not reserve or target.es_jefe) and cq_magic(actor,m,target):return 'skill'
        actor._golpe_directo=True
        d=target.recibir_dano(calcular_dano(actor,target),actor)
        actor._golpe_directo=False
        if d>0:target.estados.pop('sueno',None)
        return 'atacar'
    # Avoid UI selection during an otherwise native technique.
    cq_target_original=elegir_objetivo_combate
    def elegir_objetivo_combate(actor,objetivos,pantalla):
        if getattr(store.combate_actual,'cq_sim',False):
            if not objetivos:return None
            return min(objetivos,key=lambda h:h.hp/h.hp_max) if objetivos[0] in store.combate_actual.heroes else min(objetivos,key=lambda e:e.hp)
        return cq_target_original(actor,objetivos,pantalla)
    def cq_between():
        magic_allowed=store.asalto.get('fase') not in ('rescate','jefe')
        if not magic_allowed:
            for pid in ['prota']+list(store.party_activa):
                rd,hm,mm=asegurar_recursos(pid)
                if rd['hp']>0 and rd['mp']<mm*.3 and store.inventario.get('eter',0):usar_item_fuera('eter',pid)
        for _ in range(50):
            ids=['prota']+list(store.party_activa)
            hurt=[p for p in ids if asegurar_recursos(p)[0]['hp']>0 and asegurar_recursos(p)[0]['hp']<asegurar_recursos(p)[1]*.9]
            if not hurt:break
            dest=min(hurt,key=lambda p:asegurar_recursos(p)[0]['hp']/asegurar_recursos(p)[1]);used=False
            for pid in (ids if magic_allowed else []):
                rd,_,_=asegurar_recursos(pid)
                cures=[m for m in magia_curativa_fuera(pid) if m['tipo'] in ('cura','cura_fija','cura_grupo') and rd['hp']>0 and rd['mp']>=m.get('mp',0)]
                if cures:
                    before=asegurar_recursos(dest)[0]['hp'];usar_magia_fuera(pid,cures[0],dest)
                    if asegurar_recursos(dest)[0]['hp']>before:used=True;break
            if not used and store.inventario.get('pocion',0):usar_item_fuera('pocion',dest);used=True
            if not used:break
    def cq_battle(enemies,name,nonlethal=False,award=True,between=True):
        items_before={k:store.inventario.get(k,0) for k in ('pocion','eter','antidoto','estimulante')}
        if between:cq_between()
        global cq_maximos_cache
        cq_maximos_cache={}
        b=preparar_batalla(enemies);b.cq_sim=True;b.cq_combos=0;b.nonlethal=nonlethal
        enemy_order=[e.nombre for e in enemies[:2]] + [e.nombre for e in asalto_jefe(b).asalto_reserva] if asalto_jefe(b) else [e.nombre for e in enemies]
        initial=[(h.pid,h.hp,h.mp,h.hp_max,h.mp_max) for h in b.heroes]
        initial_items={k:store.inventario.get(k,0) for k in ('pocion','eter','antidoto','estimulante')}
        actions=0
        while not fin_batalla_check() and actions<2000:
            actor=elegir_actor();b.turno=actor;blocked=estado_impide_turno(actor);confused='confusion' in actor.estados;tick_estados(actor)
            if not actor.vivo:consumir_turno(actor,'atacar')
            elif consumir_turno_combo_pendiente(actor):pass
            elif blocked:consumir_turno(actor,'atacar')
            elif confused and resolver_confusion_turno(actor):consumir_turno(actor,'atacar')
            else:
                action='atacar'
                if actor.es_enemigo:ejecutar_ia_enemigo(actor)
                else:action=cq_action(actor)
                consumir_turno(actor,action)
            actions+=1
        fallen=[h.pid for h in b.heroes if not h.vivo]
        result={'enemigos':enemy_order,'batalla':name,'nivel':store.nivel,'victoria':bool(b.ganada),'acciones':actions,'caidos':fallen,'entrada':initial,'salida':[(h.pid,h.hp,h.mp,h.hp_max,h.mp_max) for h in b.heroes],'consumidos':{k:items_before[k]-store.inventario.get(k,0) for k in initial_items},'consumidos_en_combate':{k:initial_items[k]-store.inventario.get(k,0) for k in initial_items},'consumidos_entre_batallas':{k:items_before[k]-initial_items[k] for k in initial_items},'combos':b.cq_combos,'exp':int(getattr(b,'exp_ganada',0)),'por_secuaces':False}
        d=asalto_jefe(b)
        if d:result['por_secuaces']=bool(b.ganada and not getattr(d,'asalto_derrotado',False));result['hp_destigio']=d.hp
        for h in b.heroes:guardar_recursos_combate(h);h.estados={};store.estados_party[h.pid]={}
        tiempo_contar_pelea(b)
        cq_maximos_cache=None
        if award:
            contar_goblins_encargo(b);registrar_ents_tonico_nessa(b)
            if b.ganada:
                for e in b.enemies:
                    if getattr(e,'sin_recompensa',False):continue
                    items,gold=recompensa_enemigo(e);store.oro+=gold
                    for item,count,value in items:recibir_botin_combate(item,count)
                ganar_exp(b.exp_ganada)
                while store.puntos_stat:
                    attr=('fue','vit','def','sab')[store.nivel%4]
                    if not repartir_punto(attr):break
                registrar_victoria()
        if b.perdida and nonlethal:
            for h in b.heroes:
                h.vivo=True;h.hp=max(1,int(h.hp_max*.25));store.caidos.pop(h.pid,None);guardar_recursos_combate(h)
        wren_event=cerrar_combate_wren(b) if award else None
        if wren_event=='reclutar':
            store.flags['wren_reclutada']=True;store.flags['wren_union_dia']=store.dia;agregar_companero('wren')
        store.combate_actual=None;tiempo_actualizar()
        return result
    def cq_sell():
        total=0
        for item,price in FORJA_COMPRA.items():
            if item in EQUIPO_ARMAS:continue
            count=store.inventario.get(item,0)
            if count:total+=count*price;store.inventario[item]=0
        store.oro+=total
        return total
    def cq_city_rest(log):
        cq_between()
        for cq_return_attempt in range(8):
            if cq_steps(('templo_refugio',),log,'Regreso al refugio'):break
            if store.dia_ciudadela>=30:return False
            cq_between()
        if store.current_node!='templo_refugio' or store.dia_ciudadela>=30:return False
        # Native temple resurrection fee; free shelter sleep advances to morning.
        cq_sell()
        if store.flags.get('ysolda_libros_en_mochila') and not store.flags.get('ysolda_libros_recuperados'):
            store.flags['ysolda_libros_recuperados']=True;completar_mision('ysolda_libros','Libros devueltos');registrar_recompensa('Los libros de Ysolda',objetos={'pocion':2},experiencia=60);tiempo_actualizar()
        if store.caidos:
            if store.oro<60:return False
            store.oro-=60;store.caidos.clear();restaurar_grupo()
        restaurar_grupo()
        reserve=max(0,3-store.flags.get('wren_contrataciones',0))*50
        for item,price,goal in [('pocion',20,5),('estimulante',70,1),('eter',45,3)]:
            if item=='eter' and store.tonico_nessa_estado!='completada':continue
            needed=max(0,goal-store.inventario.get(item,0))
            qty=min(needed,max(0,(store.oro-reserve-60)//price))
            if qty:assert comprar_cantidad(item,price,qty)
        avanzar_hasta_manana();store.dia_ciudadela+=1;tiempo_actualizar()
        log.append({'evento':'descanso_refugio','dia':store.dia_ciudadela,'nivel':store.nivel,'oro':store.oro})
        return store.dia_ciudadela<30
    def cq_path(start,end,assault=False):
        from collections import deque
        allowed=set(ASALTO_NODOS) if assault else set(ASALTO_NODOS)|set(MAPAS_CIUDADELA['sur'])|set(MAPAS_CIUDADELA['norte'])
        queue=deque([(start,[])]);seen={start}
        while queue:
            node,path=queue.popleft()
            if node==end:return path
            for dest in NODOS.get(node,{}).get('conexiones',{}).values():
                if dest in seen or dest not in allowed:continue
                if not assault and not nodo_destino_disponible(node,dest):continue
                seen.add(dest);queue.append((dest,path+[dest]))
        (CQ_OUT/'ruta_bloqueada.json').write_text(cq_json.dumps({'origen':start,'destino':end,'visitados':list(seen),'permitidos':list(allowed),'adyacencias':{n:NODOS.get(n,{}).get('conexiones',{}) for n in allowed},'flags':dict(store.flags),'bloqueos':{n:{d:bool(nodo_destino_disponible(n,d)) for d in NODOS.get(n,{}).get('conexiones',{}).values()} for n in allowed}},ensure_ascii=False,indent=2))
        raise ValueError('Ruta inaccesible %s -> %s'%(start,end))
    def cq_steps(nodes,log,label='desplazamiento'):
        for destination in nodes:
            path=cq_path(store.current_node,destination)
            for node in path:
                store.current_node=node
                if node=='cueva_refugio' and store.flags.get('ysolda_libros_aceptados') and not store.flags.get('ysolda_libros_recuperados'):
                    store.flags['ysolda_libros_en_mochila']=True
                log.append({'evento':'movimiento','nodo':node,'dia':store.dia_ciudadela})
                if NODOS.get(node,{}).get('salvaje') and renpy.random.random()<probabilidad_encuentro_nodo(node):
                    enemies=generar_encuentro_zona(zona_encuentro_actual())
                    if enemies:
                        wren_before=store.flags.get('wren_combates_restantes',0);before=cq_snapshot()
                        row=cq_battle(enemies,label+' '+node);row['dia']=store.dia_ciudadela;log.append(row)
                        if not row['victoria']:
                            cq_restore(before);log.append({'evento':'cargar_guardado_antes_derrota','dia':store.dia_ciudadela,'combate':row['batalla']});return False
                        if wren_before and not store.flags.get('wren_combates_restantes',0):return True
                if store.dia_ciudadela>=30:return False
        return True
    CQ_TRAIL=('sendero_karmilla','llegada_puente_ciudadela','sendero_karmilla','puertas_ciudadela')
    def cq_train(log,rounds=1):
        for _ in range(rounds):
            if store.dia_ciudadela>=30:return False
            cq_steps(CQ_TRAIL*2,log,'entrenamiento')
            if not cq_city_rest(log):return False
        return True
    def cq_attempt(factory,name,log,nonlethal=False,minlevel=0):
        for attempt in range(8):
            while store.nivel<minlevel:
                if not cq_train(log):return False
            if name=='Duelo recluta Sable':
                while store.bloque!='mañana' and store.dia_ciudadela<30:
                    avanzar_bloque();tiempo_actualizar()
            if store.dia_ciudadela>=30:return False
            location={'Guardián del códice':'sendero_karmilla','Troll rescate Dorian':'cueva_dorian_ciudadela','Gorrak 1':'coliseo','Gorrak 2':'coliseo','Duelo recluta Sable':'coliseo','Registro robado':'llegada_puente_ciudadela','Cacería de goblins / contrato Wren':'sendero_karmilla'}.get(name)
            if location and not cq_steps((location,),log,'Viaje '+name):
                if not cq_city_rest(log):return False
                continue
            if name=='Duelo recluta Sable' and store.bloque!='mañana':continue
            before=cq_snapshot()
            result=cq_battle(factory(),name,nonlethal);result['dia']=store.dia_ciudadela;result['intento']=attempt+1;log.append(result)
            if result['victoria']:return True
            if not nonlethal:
                cq_restore(before);log.append({'evento':'cargar_guardado_antes_derrota','dia':store.dia_ciudadela,'combate':name})
            # Nonlethal penalty remains; lethal failure reloads before training.
            if not cq_city_rest(log) or not cq_train(log):return False
        return False
    def cq_route(base,don,seed,mode):
        cq_reset(base,don,seed);log=[];aceptar_encargo_gremio('goblins')
        # Four dedicated hunts cover ≥10 goblins and count toward Wren's service.
        for contract in range(3):
            cq_team(['mira']);cq_sell()
            if store.oro<50:
                if not cq_train(log):return None,log,'fondos_wren'
            if not contratar_wren():return None,log,'contrato_wren'
            if contract==0:
                while store.flags.get('wren_combates_restantes',0)>0:
                    if store.gremio_goblins_derrotados<10:
                        factory=lambda:[crear_enemigo_db('goblin_ratero'),crear_enemigo_db('goblin_merodeador'),crear_enemigo_db('goblin_ratero')]
                        if not cq_attempt(factory,'Cacería de goblins / contrato Wren',log):return None,log,'goblins'
                    elif not cq_steps(CQ_TRAIL,log,'contrato Wren'):
                        if not cq_city_rest(log):return None,log,'viaje_wren'
            else:
                attempts=0
                while store.flags.get('wren_combates_restantes',0)>0:
                    attempts+=1
                    if attempts>50:return None,log,'viaje_wren_limite'
                    if not cq_steps(CQ_TRAIL,log,'contrato Wren'):
                        if not cq_city_rest(log):return None,log,'viaje_wren'
            if contract==0:
                assert store.gremio_goblins_derrotados==10
                assert cobrar_encargo_gremio('goblins')
            if not cq_city_rest(log):return None,log,'plazo_wren'
        assert store.flags.get('wren_reclutada') and store.flags.get('wren_contrataciones')==3
        cq_team(['mira','wren'])
        # Logical funding chain, not an invented recruitment prerequisite.
        assert aceptar_encargo_gremio('escolta')
        if not cq_attempt(lambda:lobos_escolta_silvan(),'Silvan manada 1',log):return None,log,'silvan1'
        if not cq_attempt(lambda:lobos_escolta_silvan(),'Silvan manada 2',log):return None,log,'silvan2'
        if not cq_attempt(lambda:lobos_escolta_silvan(True),'Silvan alfa',log):return None,log,'silvan_alfa'
        store.silvan_etapa=5;resolver_encargo_gremio('escolta');cobrar_encargo_gremio('escolta')
        aceptar_encargo_gremio('objeto')
        if not cq_attempt(lambda:[crear_enemigo_db('goblin_merodeador')],'Registro robado',log):return None,log,'registro'
        resolver_encargo_gremio('objeto');cobrar_encargo_gremio('objeto')
        cq_city_rest(log)
        # Theron joins this mission temporarily; dialogue state replayed, rewards only on real win.
        iniciar_mision_theron();store.flags['acceso_monasterio']=True;store.flags['mision_occam_documentos']=True
        store.inventario['diario_occam']=1;store.arc_stage['theron']=1;tiempo_actualizar()
        cq_team(['wren','theron'])
        if not cq_steps(CQ_TRAIL,log,'Viaje códice'):return None,log,'viaje_codice'
        if not cq_attempt(lambda:[crear_enemigo_db('guardian_codice')],'Guardián del códice',log):return None,log,'codice'
        store.flags['theron_codice_obtenido']=True;store.inventario['codice_theron']=1;store.arc_stage['theron']=2;tiempo_actualizar()
        store.flags['theron_desbloqueado']=True;store.arc_stage['theron']=3;tiempo_actualizar();agregar_companero('theron');modificar_afinidad('theron',5)
        cq_team(['mira','wren'])
        aceptar_tonicos_nessa()
        for trip in range(10):
            if store.tonico_nessa_ents>=20:break
            if not cq_steps(CQ_TRAIL*3,log,'Misión veinte ents previa a jefes'):
                if not cq_city_rest(log):return None,log,'ents_previos_plazo'
            if not cq_city_rest(log):return None,log,'ents_previos_plazo'
        if not completar_tonicos_nessa():return None,log,'ents_previos_incompletos'
        aceptar_busqueda_dorian_cueva()
        cq_city_rest(log)
        if not cq_steps(('camino_exterior_ciudadela','bosque_sendero_oeste','cueva_dorian_ciudadela'),log,'Viaje rescate Dorian'):return None,log,'viaje_dorian'
        if not cq_attempt(lambda:[crear_troll_rescate_dorian()],'Troll rescate Dorian',log,minlevel=7):return None,log,'troll_dorian'
        store.flags.update(dorian_recuperado=True,dorian_perdido=False,buscar_dorian=False,troll_dorian_derrotado=True)
        agregar_companero('dorian');modificar_afinidad('dorian',5)
        assert len(companeros_reclutados())>=3
        store.flags['elyra_reclutada']=True;agregar_companero('elyra');modificar_afinidad('elyra',5)
        cq_team(['mira','wren']);cq_city_rest(log)
        for version in (1,2):
            if not cq_attempt(lambda v=version:[enemigo_gorrak_revancha(v)],'Gorrak '+str(version),log,True,minlevel=8):return None,log,'gorrak'
            store.flags['gorrak_victorias']=version;store.flags['gorrak_derrotado']=True
        store.flags['mision_coliseo']=True;cq_city_rest(log);store.current_node='coliseo'
        if not cq_attempt(lambda:[enemigo_sable_coliseo()],'Duelo recluta Sable',log,True,minlevel=9):return None,log,'sable'
        store.flags['sable_reclutada']=True;agregar_companero('sable');modificar_afinidad('sable',15);store.arc_stage['sable']=1;tiempo_actualizar()
        for pid in ('sable','theron','elyra','wren'):
            if puede_aprender_combo_freemium(pid):
                c=next(c for c in COMBOS_FREEMIUM if pid in c['miembros']);store.tecnicas_desbloqueadas.append(c['id'])
                log.append({'evento':'aprender_combo','tecnica':c['id'],'dia':store.dia_ciudadela})
        assert all(p in companeros_reclutados() for p in CQ_ROSTER)
        # Tonic access requires actual twenty dead ents, never a free unlock.
        cq_team(['mira','wren'])
        for trip in range(12):
            if store.tonico_nessa_ents>=20:break
            if not cq_steps(CQ_TRAIL*3,log,'Misión veinte ents'):
                if not cq_city_rest(log):return None,log,'ents_plazo'
            if not cq_city_rest(log):return None,log,'ents_plazo'
        if store.tonico_nessa_estado!='completada' and not completar_tonicos_nessa():return None,log,'ents_incompletos'
        # A route frequency is a scenario assumption; encounters themselves use real probabilities.
        frequency={'centrado_misiones':0,'exploracion_moderada':1,'exploracion_frecuente':3}[mode]
        while store.dia_ciudadela<30:
            if frequency:cq_steps(CQ_TRAIL*frequency,log,'Exploración opcional')
            if store.dia_ciudadela<30:cq_city_rest(log)
        cq_sell();store.current_node='ciudadela_plaza';cq_team(['sable','theron'])
        # Full health before attack is earned at shelter, not between rescues.
        # No free heal or reanimation when time reaches day30 during a trip.
        return cq_snapshot(),log,None
    def cq_assault(checkpoint,pair,pack,seed):
        cq_restore(checkpoint);cq_random.seed(seed+10000);renpy.random.seed(seed+10000)
        prices={'pocion':20,'eter':45,'antidoto':30,'estimulante':70}
        pack_cost=sum(max(0,qty-store.inventario.get(k,0))*prices[k] for k,qty in CQ_PACKS[pack].items())
        money=store.oro;affordable=money>=pack_cost
        if affordable:
            for k,qty in CQ_PACKS[pack].items():
                needed=max(0,qty-store.inventario.get(k,0))
                if needed:assert comprar_cantidad(k,prices[k],needed)
        for item in ('pocion','eter','antidoto','estimulante','bateria'):store.inventario[item]=0
        store.inventario.update(CQ_PACKS[pack])
        # Missing funds are marked; the granted pack remains a conditional combat scenario.
        asalto_preparar();store.asalto['fase']='rescate';rows=[]
        cq_encounter_rng=cq_random.Random(seed+20000)
        plan={};origin='ciudadela_plaza'
        for place in ('taberna_marta','barrio_refugiados','muralla','muelle_ciudadela','coliseo'):
            plan[place]=[(node,asalto_incursion() if node not in ASALTO_SEGUROS and cq_encounter_rng.random()<.16 else None) for node in cq_path(origin,place,True)]
            origin=place
        cq_random.seed(seed+10000);renpy.random.seed(seed+10000)
        # Prioritize healer, then both childhood companions, then last recruit.
        for place in ('taberna_marta','barrio_refugiados','muralla','muelle_ciudadela','coliseo'):
            avail=asalto_aliados()
            chosen=[p for p in pair if p in avail]
            for pid in ('wren','mira','dorian','theron','sable','elyra'):
                if pid in avail and pid not in chosen:chosen.append(pid)
            asalto_elegir_equipo(chosen[:2]);store.asalto_gorrak_temporal=False
            for node,enemies in plan[place]:
                store.current_node=node
                if enemies:
                    row=cq_battle(cq_copy.deepcopy(enemies),'Incursión '+node,award=False);rows.append(row)
                    if not row['victoria']:return {'victoria':False,'bloqueo':row['batalla'],'batallas':rows,'pack_coste':pack_cost,'asequible':money>=pack_cost}
            if place=='coliseo':asalto_elegir_equipo(chosen[:1])
            store.asalto_gorrak_temporal=place=='coliseo'
            row=cq_battle([asalto_guardian(place)],'Rescate '+place,award=False);rows.append(row)
            store.asalto_gorrak_temporal=False
            if not row['victoria']:return {'victoria':False,'bloqueo':row['batalla'],'batallas':rows,'pack_coste':pack_cost,'asequible':money>=pack_cost}
            assert asalto_resolver_rescate(place)
        asalto_elegir_equipo(pair)
        cq_between() # Suministros before the rescue cutoff.
        asalto_cerrar_rescates()
        real_team=list(store.party_activa)
        row=cq_battle(asalto_formacion_destigio(),'Destigio',award=False,between=False);rows.append(row)
        return {'victoria':row['victoria'],'bloqueo':None if row['victoria'] else 'Destigio','batallas':rows,'pack_coste':pack_cost,'asequible':money>=pack_cost,'por_secuaces':row.get('por_secuaces',False),'equipo_real_destigio':real_team,'pareja_incompleta':set(real_team)!=set(pair),'consumidos_total':{k:CQ_PACKS[pack].get(k,0)-store.inventario.get(k,0) for k in prices}}
    def cq_isolated(checkpoint,pair,pack,seed):
        cq_restore(checkpoint);cq_random.seed(seed+30000);renpy.random.seed(seed+30000)
        store.caidos.clear();cq_team(pair);restaurar_grupo()
        for item in ('pocion','eter','antidoto','estimulante','bateria'):store.inventario[item]=0
        store.inventario.update(CQ_PACKS[pack])
        store.asalto={'fase':'jefe','companeros':{pid:'recuperado' for pid in CQ_ROSTER}}
        store.asalto_gorrak_temporal=False
        return cq_battle(asalto_formacion_destigio(),'Destigio aislado recuperado',award=False,between=False)
    def cq_main():
        import os
        renpy.notify=lambda *args,**kwargs:None
        renpy.hide_screen('notify')
        base=cq_snapshot();pilot=os.environ.get('CQ_PILOT')=='1'
        routes=[];total=0
        route_file=(CQ_OUT/('recorridos_piloto.jsonl' if pilot else 'recorridos.jsonl')).open('w')
        fight_file=(CQ_OUT/('combates_piloto.jsonl' if pilot else 'combates.jsonl')).open('w')
        isolated_file=(CQ_OUT/('aislados_piloto.jsonl' if pilot else 'aislados.jsonl')).open('w')
        dons=('fuego',) if pilot else ('fuego','agua','tierra','aire','luz','sombra')
        modes=('centrado_misiones',) if pilot else ('centrado_misiones','exploracion_moderada','exploracion_frecuente')
        for mode in modes:
            for don in dons:
                for seed in range(1 if pilot else 5):
                    checkpoint,log,error=cq_route(base,don,seed,mode)
                    route={'ruta':mode,'don':don,'semilla':seed,'error':error,'nivel':store.nivel,'exp':store.exp_actual,'dia':store.dia_ciudadela,'oro':store.oro,'ents':store.tonico_nessa_ents,'log':log}
                    route_file.write(cq_json.dumps(route,ensure_ascii=False)+'\n');route_file.flush()
                    print('RUTA',mode,don,seed,'n',store.nivel,'dia',store.dia_ciudadela,'error',error,flush=True)
                    if checkpoint is None:continue
                    for pair in cq_it.combinations(CQ_ROSTER,2):
                        for pack in (0,10,30):
                            if total==0:
                                import cProfile,pstats,io
                                profiler=cProfile.Profile();profiler.enable()
                                result=cq_assault(checkpoint,pair,pack,seed)
                                profiler.disable();buf=io.StringIO();pstats.Stats(profiler,stream=buf).sort_stats('cumtime').print_stats(25)
                                (CQ_OUT/'perfil_rendimiento.txt').write_text(buf.getvalue())
                            else:result=cq_assault(checkpoint,pair,pack,seed)
                            result.update(ruta=mode,don=don,semilla=seed,pareja=pair,objetos=pack,nivel=checkpoint['nivel'])
                            fight_file.write(cq_json.dumps(result,ensure_ascii=False)+'\n');total+=1
                            iso=cq_isolated(checkpoint,pair,pack,seed)
                            iso.update(ruta=mode,don=don,semilla=seed,pareja=pair,objetos=pack,nivel=checkpoint['nivel'])
                            isolated_file.write(cq_json.dumps(iso,ensure_ascii=False)+'\n')
                    fight_file.flush();isolated_file.flush()
        route_file.close();fight_file.close();isolated_file.close()
        (CQ_OUT/('estado_piloto.json' if pilot else 'estado.json')).write_text(cq_json.dumps({'completo':True,'asaltos':total,'piloto':pilot}))
        print('BENCHMARK COMPLETO',total,flush=True)
label cq_menu:
    return
label cq_inicio:
    $ renpy.pause(.1,hard=True)
    $ cq_main()
    $ renpy.quit()
