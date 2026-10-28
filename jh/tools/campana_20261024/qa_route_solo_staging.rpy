# Instrumentación de QA: este archivo se instala SOLO en la copia aislada.
default qa_route_index = 0
default qa_route_executing = ""
default qa_route_events = []
default qa_route_moves = []
default qa_route_frames = 0
default qa_route_shots = []
default qa_route_failed_guard = False
default qa_route_shot_times = {}
default qa_route_load_count = 0
default qa_route_saved_phases = []

init 999 python:
    if renpy.os.environ.get("BRV_QA_ROUTE"):
        import json as qa_route_json
        import os as qa_route_os
        from pathlib import Path as QaRoutePath
        from collections import deque as QaRouteQueue
        QA_ROUTE_CASE = qa_route_os.environ.get("BRV_QA_ROUTE", "escape")
        QA_ROUTE_OUT = QaRoutePath(qa_route_os.environ["BRV_QA_OUTPUT"])
        QA_ROUTE_OUT.mkdir(parents=True, exist_ok=True)
        import faulthandler as qa_route_faulthandler
        qa_route_trace = (QA_ROUTE_OUT / (QA_ROUTE_CASE + '-stacks.log')).open('w')
        qa_route_faulthandler.dump_traceback_later(20, repeat=True, file=qa_route_trace)
        config.savedir = config.basedir + "/qa-saves-" + qa_route_os.environ.get("BRV_QA_SAVE_SET",QA_ROUTE_CASE)
        import time as qa_route_time
        def qa_route_loaded():
            store.qa_route_load_count += 1
        config.after_load_callbacks.append(qa_route_loaded)
        config.label_overrides["start"] = "qa_postdemo_route"
        config.developer = True
        config.predict_statements = 0
        config.image_cache_size_mb = 128
        # El juego limpia 'screens' al abrir menús; la automatización debe
        # vivir en su propia capa para no desaparecer en la primera elección.
        config.layers.append('qa_automation')
        QA_ROUTE_STEPS = [
            ("templo_refugio", "campana_recuperarse"),
            ("llegada_puente_ciudadela", "campana_regreso_aldea"),
            ("plaza_aldenbrock", "campana_karmilla_final"),
            ("entrada_aldenbrock", "campana_volver_ciudadela"),
            ("muelle_ciudadela", "campana_obtener_barco"),
            ("barco_proa", "campana_viaje_barco", "BAL"),
            ("bal_consejo", "campana_consejo_ballenar"),
            ("muelle_ballenar", "campana_embarcar"),
            ("barco_proa", "campana_viaje_barco", "ROV"),
            ("rov_registro", "campana_investigar_rovena"),
            ("rov_pasarela", "campana_emboscada_secta"),
            ("rov_tejidos", "campana_pistas_secta"),
            ("rov_reunion", "campana_infiltracion"),
            ("rov_reunion", "campana_mapa_base"),
            (CAMPANA_PUERTOS["ROV"], "campana_embarcar"),
            ("barco_proa", "campana_viaje_barco", "WYN"),
            ("wyn_base_entrada", "campana_base_entrada"),
            ("wyn_base_depositos", "campana_base_depositos"),
            ("wyn_base_celdas", "campana_rescatar_cautivos"),
            ("wyn_base_laboratorio", "campana_morwena"),
            (CAMPANA_PUERTOS["WYN"], "campana_embarcar"),
            ("barco_proa", "campana_viaje_barco", "EXT"),
            ("ext_palacio_patio", "campana_acceso_palacio"),
            ("ext_guardia", "campana_guardia_palacio"),
            ("ext_corredor", "campana_cedric_armas"),
            ("ext_laboratorio", "campana_laboratorio"),
            ("ext_salon_rey", "campana_rey"),
            ("ext_salida_cloacas", "campana_salida_cloacas"),
            ("ext_muelle", "campana_temporal"),
            ("qaz_costa", "campana_reunir_companeros"),
            ("qaz_puesto", "campana_reunir_companeros"),
            ("qaz_boticaria", "campana_reunir_companeros"),
            ("qaz_oficina", "campana_contacto_quazelia"),
            ("qaz_oficina", "campana_pruebas_quazelia"),
            ("qaz_hangar", "campana_prueba_hangar"),
        ] + [("qaz_hangar", "campana_leccion_vuelo") for _ in range(7)] + [
            ("qaz_plaza", "campana_viaje_avion", "FINAL"),
            ("fin_llegada", "campana_marcar_salida"),
            ("fin_laboratorio", "campana_preparacion_final"),
            ("fin_contenedor", "campana_combate_final"),
        ]
        if QA_ROUTE_CASE == "palacio_derrota":
            idx = next(i for i,s in enumerate(QA_ROUTE_STEPS) if s[1] == "campana_cedric_armas")
            QA_ROUTE_STEPS.insert(idx, ("ext_calabozo", "campana_cedric_libera"))

        def qa_route_write(name, value):
            (QA_ROUTE_OUT / name).write_text(qa_route_json.dumps(value, ensure_ascii=False, indent=2))

        def qa_route_fail(message):
            qa_route_write(QA_ROUTE_CASE + "-error.json", {"error":str(message), "index":store.qa_route_index,
                "executing":store.qa_route_executing, "stage":store.campana_etapa,
                "node":store.current_node, "events":list(store.qa_route_events), "moves":list(store.qa_route_moves)})
            qa_route_os._exit(1)

        def qa_route_exception(*args):
            error = "".join(args[0].format()) if args and hasattr(args[0], "format") else str(args)
            qa_route_fail(error)
        config.exception_handler = qa_route_exception

        def qa_route_path(origin, target, check=True):
            pending=QaRouteQueue([(origin, [])]); seen={origin}
            while pending:
                node,path=pending.popleft()
                if node==target:return path
                for nxt in NODOS.get(node,{}).get("conexiones",{}).values():
                    if nxt not in seen and (not check or nodo_destino_disponible(node,nxt)):
                        seen.add(nxt);pending.append((nxt,path+[nxt]))
            return None

        def qa_route_finish():
            assert final_estado.get("terminado") and final_estado.get("fase")==3
            assert flags.get("destigio_muerto") and flags.get("ysolda_muerta") and flags.get("gorrak_muerto")
            assert not campana_vivo("ysolda") and not campana_vivo("gorrak")
            assert len(quazelia_curso["dias"])==7 and len(set(quazelia_curso["dias"]))==7
            assert avion_estado.get("habilitado") and avion_estado.get("kael_piloto")
            assert inventario.get("diarios_destigio")==1 and inventario.get("brujula_quazelia")==1
            assert not flags.get("ysolda_diario_laboratorio_visto"), "La ruta sin lectura no debe marcar diarios leídos"
            assert not flags.get("companeros_capturados")
            assert renpy.can_load("campana-completada") and renpy.can_load("antes-final")
            assert len(campana_escenas)==len(set(campana_escenas))
            if QA_ROUTE_CASE in ("sin_theron", "solitario"):assert not campana_vivo("theron")
            qa_route_write(QA_ROUTE_CASE+"-resultado.json", {"ok":True,"case":QA_ROUTE_CASE,
                "stage":campana_etapa,"level":nivel,"don":player_don,"steps":len(QA_ROUTE_STEPS),
                "moves":len(qa_route_moves),"lessons":list(quazelia_curso["dias"]),
                "infiltration":dict(secta_infiltracion),"final":dict(final_estado),
                "scenes":list(campana_escenas),"events":list(qa_route_events),
                "npc_art":CAMPANA_ARTE_NPC,"missing_art":campana_npc_sin_arte(),
                "load_count":qa_route_load_count,"checkpoint":qa_route_os.environ.get("RENPY_AUTO_LOAD"),
                "qa_combat":"Real battle UI with enemy HP=1; narrative/control-flow test, NOT balance certification"})
            renpy.quit(status=0)

        def qa_route_tick():
            try:
                store.qa_route_frames += 1
                if store.qa_route_frames % 80 == 0:
                    qa_route_write(QA_ROUTE_CASE+'-heartbeat.json', {'frames':store.qa_route_frames,
                        'node':store.current_node,'action':store.qa_route_executing,
                        'statement':str(renpy.get_statement_name()),
                        'screens':{s:bool(renpy.get_screen(s)) for s in ('say','choice','nodo_screen','battle_menu','battle_target','campana_lista_opciones')},
                        'lesson_days':list(store.quazelia_curso['dias'])})
                    if store.qa_route_frames % 800 == 0:
                        renpy.screenshot(str(QA_ROUTE_OUT/(QA_ROUTE_CASE+'-heartbeat.png')))
                if store.qa_route_frames>20000:qa_route_fail("Interaction budget exceeded")
                node_screen=renpy.get_screen("nodo_screen")
                if node_screen:
                    if store.qa_route_index>=len(QA_ROUTE_STEPS):
                        qa_route_finish();return
                    step=QA_ROUTE_STEPS[store.qa_route_index]
                    target,action=step[:2]
                    if action=="campana_leccion_vuelo" and store.dia in store.quazelia_curso["dias"]:
                        renpy.end_interaction(("esperar",None));return
                    if store.current_node!=target:
                        path=qa_route_path(store.current_node,target)
                        if not path:
                            raw=qa_route_path(store.current_node,target,False)
                            blocked=[];previous=store.current_node
                            for dest in raw or []:
                                if not nodo_destino_disponible(previous,dest):blocked.append([previous,dest])
                                previous=dest
                            qa_route_fail("No reachable path to %s for %s; raw=%r blocked=%r actions=%r"%(target,action,raw,blocked,acciones_arcos_nodo(store.current_node)))
                        nxt=path[0];store.qa_route_moves.append([store.current_node,nxt])
                        renpy.end_interaction(("move",nxt));return
                    available=acciones_arcos_nodo(store.current_node)
                    if action not in [a[1] for a in available]:qa_route_fail("Unavailable action %s: %r"%(action,available))
                    store.qa_route_executing=action
                    store.qa_route_events.append({"index":store.qa_route_index,"action":action,"node":store.current_node,
                        "stage":store.campana_etapa,"level":store.nivel,"day":store.dia,
                        "captured":list(store.flags.get("companeros_capturados",[]))})
                    qa_route_write(QA_ROUTE_CASE+"-progreso.json",store.qa_route_events)
                    store.qa_route_index+=1
                    renpy.end_interaction(("historia",action));return
                listing=renpy.get_screen("campana_lista_opciones")
                if listing:
                    step=QA_ROUTE_STEPS[store.qa_route_index-1]
                    target=step[2] if len(step)>2 else None
                    choices=listing.scope.get("opciones",[])
                    if target not in [key for key,text in choices]:qa_route_fail("Unavailable destination %r: %r"%(target,choices))
                    renpy.end_interaction(target);return
                if renpy.get_screen("battle_menu"):
                    phase=store.final_estado.get("fase",0)
                    if store.qa_route_executing=="campana_combate_final" and phase==1 and phase not in store.qa_route_saved_phases:
                        store.qa_route_saved_phases.append(phase)
                        renpy.save("qa-fase-1")
                    if QA_ROUTE_CASE=="palacio_derrota" and store.qa_route_executing=="campana_guardia_palacio":
                        for h in heroes_vivos():h.hp=0;h.vivo=False
                        store.qa_route_failed_guard=True
                        renpy.end_interaction("defender");return
                    for e in enemigos_vivos():e.hp=1
                    renpy.end_interaction("atacar");return
                if renpy.get_screen("battle_target"):
                    enemies=enemigos_vivos()
                    if enemies:renpy.end_interaction(enemies[0])
                    return
                choice=renpy.get_screen("choice")
                if choice:
                    items=choice.scope.get("items",[])
                    if not items:qa_route_fail("Empty choice")
                    preferred=None;action=store.qa_route_executing
                    if action=="campana_infiltracion":
                        candidates=("Morwena nos envió","Sentarse cerca","puerta principal") if QA_ROUTE_CASE=="captura" else ("El cuerpo no es el límite","Ayudar a llevar","Salir al oeste")
                        preferred=next((i for i in items if any(t in i.caption for t in candidates)),None)
                    elif action=="campana_laboratorio":preferred=next((i for i in items if "Guardar los diarios" in i.caption),None)
                    elif action=="campana_combate_final":preferred=next((i for i in items if "Continuar los asuntos" in i.caption),None)
                    elif action=="campana_acceso_palacio":preferred=next((i for i in items if "uniformes" in i.caption),None)
                    chosen=preferred or items[0]
                    result = renpy.run(chosen.action)
                    if result is not None:
                        renpy.end_interaction(result)
                    return
                if renpy.get_screen("say"):
                    action=store.qa_route_executing
                    if action in ("campana_consejo_ballenar","campana_contacto_quazelia","campana_despedida") and action not in store.qa_route_shots:
                        first=store.qa_route_shot_times.setdefault(action,qa_route_time.monotonic())
                        if qa_route_time.monotonic()-first<.75:return
                        store.qa_route_shots.append(action)
                        renpy.screenshot(str(QA_ROUTE_OUT/(QA_ROUTE_CASE+"-"+action+".png")))
                    renpy.end_interaction(True)
            except (AssertionError, KeyError, ValueError, TypeError, AttributeError):
                import traceback
                qa_route_fail(traceback.format_exc())

screen qa_postdemo_auto():
    zorder 999
    timer .025 repeat True action Function(qa_route_tick)
    timer 900 action Function(qa_route_fail, "Watchdog timeout")

label qa_postdemo_route:
    python:
        player_name="Kael"
        player_don=qa_route_os.environ.get("BRV_QA_DON","fuego")
        nivel=14
        exp_actual=0
        dia=31
        dia_ciudadela=31
        bloque="mañana"
        oro=150
        inventario.update(pocion=10,eter=10,bateria=5)
        flags.update(tutorial_don_obtenido=True,arma_inicial=True,demo_destigio_resuelto=True,
            ysolda_secuestrada=True,ciudadela_llegada=True,ciudadela_en_curso=False)
        asalto={"fase":"terminado","resultado":{}}
        party_activa[:]=["mira","dorian"] if QA_ROUTE_CASE!="solitario" else []
        party_reserva[:]=["mira","dorian","wren","theron","elyra","sable"] if QA_ROUTE_CASE!="solitario" else []
        for pid in party_reserva:flags[pid+"_reclutado"]=True
        if QA_ROUTE_CASE in ("sin_theron","solitario"):
            campana_estado_personaje("theron","muerto","Fixture QA: no sobrevivió a la demo")
        flags["wren_union_dia"]=1
        current_node="barrio_refugiados"
        campana_migrar()
        for pid in ["prota"]+campana_roster():campana_recuperar(pid)
        _preferences.text_cps=0
        _preferences.afm_enable=False
    $ renpy.show_screen("qa_postdemo_auto", _layer="qa_automation")
    jump campana_loop
