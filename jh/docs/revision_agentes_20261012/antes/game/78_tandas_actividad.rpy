# Prueba del autor: diez peleas por tanda; una tanda por evento de arco.
default tiempo_prueba_activa = True
default tiempo_peleas_acumuladas = 0
default tiempo_tandas_batalla_pendientes = 0
default tiempo_arcos_vistos = []
default tiempo_arcos_snapshot = None
default tiempo_reloj_snapshot = None
default tiempo_dias_snapshot = None

init 998 python:
    from tiempo_tandas import eventos_nuevos as _tandas_eventos, eventos_previos as _tandas_previos, FLAGS_ARCO as TANDAS_FLAGS_ARCO
    TANDAS_PELEAS = 10

    def tiempo_snapshot_arcos():
        historias = store.historias_postdemo_estado
        return {
            'etapas':dict(store.arc_stage),
            'historias':{mid:int(datos.get('paso',0)) for mid,datos in historias.get('arcos',{}).items()},
            'escenas':list(store.campana_escenas),
            'trio':dict(historias.get('trio',{})),
            'flags':{flag:bool(store.flags.get(flag)) for flag in TANDAS_FLAGS_ARCO},
            'romance':dict(store.romance_state),
            'ladrones':store.ladrones_historia.get('fase'),
        }

    def tiempo_reloj():
        return store.dia*3 + ('mañana','tarde','noche').index(store.bloque)

    def tiempo_en_ciudadela():
        # Ciudadela y sus rutas antes del asalto, no los viajes posteriores.
        return bool(store.flags.get('llegada_ciudadela') and not campana_activa())

    def tiempo_iniciar():
        if store.tiempo_arcos_snapshot is None:
            actual = tiempo_snapshot_arcos()
            store.tiempo_arcos_snapshot = actual
            store.tiempo_arcos_vistos = _tandas_previos(actual)
        if store.tiempo_reloj_snapshot is None:
            store.tiempo_reloj_snapshot = tiempo_reloj()
        if store.tiempo_dias_snapshot is None:
            store.tiempo_dias_snapshot = (store.dia,store.dia_ciudadela,tiempo_en_ciudadela())
    # Una guardada anterior toma lo ya realizado como base, sin cargos retroactivos.
    config.after_default_callbacks.append(tiempo_iniciar)
    config.after_load_callbacks.append(tiempo_iniciar)

    def tiempo_reconciliar_dias():
        anterior = store.tiempo_dias_snapshot
        actual = tiempo_en_ciudadela()
        if anterior and actual and anterior[2]:
            transcurridos = max(0,store.dia-anterior[0])
            # Dormir/esperar ya incrementan este contador en scripts heredados.
            # Sólo completar los días que faltan; nunca sumarlos dos veces.
            store.dia_ciudadela = max(store.dia_ciudadela,anterior[1]+transcurridos)
        store.tiempo_dias_snapshot = (store.dia,store.dia_ciudadela,actual)

    def tiempo_contar_pelea(b):
        if not store.tiempo_prueba_activa or b is None or getattr(b,'tiempo_contada',False): return
        if getattr(b,'teatro_audicion',False): return
        b.tiempo_contada = True
        total = store.tiempo_peleas_acumuladas+1
        store.tiempo_tandas_batalla_pendientes += total//TANDAS_PELEAS
        store.tiempo_peleas_acumuladas = total%TANDAS_PELEAS

    def tiempo_actualizar():
        tiempo_iniciar()
        # No mover horarios ni interrumpir rescates mientras corre el asalto.
        if store.combate_actual is not None or asalto_en_curso(): return
        tiempo_reconciliar_dias()
        actual = tiempo_snapshot_arcos()
        nuevos = [e for e in _tandas_eventos(store.tiempo_arcos_snapshot,actual) if e not in store.tiempo_arcos_vistos]
        transcurrido = max(0,tiempo_reloj()-store.tiempo_reloj_snapshot)
        store.tiempo_arcos_vistos = list(dict.fromkeys(store.tiempo_arcos_vistos+nuevos))
        store.tiempo_arcos_snapshot = actual
        # Si la propia escena ya ocupaba tiempo (práctica, campamento, etc.),
        # ese avance satisface su coste; no añadir otra tanda por el mismo evento.
        coste_arcos = max(0,len(nuevos)-transcurrido)
        coste_peleas = store.tiempo_tandas_batalla_pendientes
        if store.tiempo_prueba_activa:
            for _ in range(coste_arcos+coste_peleas):
                avanzar_bloque()
                tiempo_reconciliar_dias()
            if coste_arcos or coste_peleas:
                razones=[]
                if coste_peleas: razones.append('%d tanda(s) por peleas'%coste_peleas)
                if coste_arcos: razones.append('%d tanda(s) por eventos de arco'%coste_arcos)
                renpy.notify(' · '.join(razones)+' · '+nombre_tanda())
        store.tiempo_tandas_batalla_pendientes = 0
        store.tiempo_reloj_snapshot = tiempo_reloj()
        tiempo_reconciliar_dias()

    MANUAL_SECCIONES.append(('Tiempo por actividades · prueba',
        'Cada diez peleas terminadas avanza una tanda, contando victoria, derrota o retirada; un grupo de enemigos cuenta como una pelea. El contador conserva el resto al dormir y cargar. La audición teatral se excluye. Cada paso nuevo de arco ocupa una tanda; cancelar o repetir temas no cobra. Si la escena ya avanzaba el reloj se conserva ese coste. El tiempo se aplica al volver a explorar, después de diálogos y combates. Durante el asalto se pospone hasta terminar los rescates. Caminar, compras, mochila, juegos rápidos y escuchar el catálogo musical siguen libres.'))
