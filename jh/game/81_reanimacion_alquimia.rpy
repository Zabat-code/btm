# Estimulante alquímico, baterías y desfibrilador. IDs anteriores conservados.
init 997 python:
    OBJETOS_REANIMACION = ('estimulante', 'bateria')
    NOMBRES_ITEMS.update(estimulante='Estimulante alquímico', bateria='Batería', desfibrilador='Desfibrilador')
    DESCRIPCIONES_ITEMS_NARRATIVOS.update(
        estimulante='Jeringa de alquimia refinada: reanima con 1 PV. No necesita máquina.',
        bateria='Alimenta un desfibrilador. Reanima con la recuperación de una poción; requiere máquina propia o a Wren en el equipo.',
        desfibrilador='Máquina reutilizable para las baterías. No se consume al reanimar.')

    def reanimacion_migrar():
        if not hasattr(store,"inventario") or not hasattr(store,"flags"):return
        inv=store.inventario
        inv.setdefault('estimulante',0)
        # El antiguo objeto postdemo era otra clave del mismo reanimador.
        antiguos=inv.pop('reanimador',0)
        if antiguos:
            reales=agregar_item_limitado('bateria',antiguos)
            store.flags['baterias_reserva_migracion']=store.flags.get('baterias_reserva_migracion',0)+antiguos-reales
        conocio=store.flags.get('wren_reclutada') or store.flags.get('wren_reclutado') or store.flags.get('wren_contrataciones',0) or store.flags.get('wren_combates_restantes',0)
        if conocio and asalto_muerto('wren'):
            inv['desfibrilador']=1

    def tiene_desfibrilador():
        reanimacion_migrar()
        if store.inventario.get('desfibrilador',0):return True
        # Una caída de combate permite utilizar su equipo para reanimar a Wren;
        # no concede propiedad permanente ni exige que pueda actuar ella misma.
        return ('wren' in store.party_activa and not asalto_muerto('wren')
                and bool(store.flags.get('wren_reclutada') or store.flags.get('wren_reclutado') or store.flags.get('wren_combates_restantes',0)))

    def comprar_desfibrilador():
        if store.inventario.get('desfibrilador',0) or store.oro<1000:return False
        store.oro-=1000;store.inventario['desfibrilador']=1
        audio_sfx('shop_buy',.50)
        return True

    def retirar_baterias_anteriores():
        n=store.flags.get('baterias_reserva_migracion',0)
        real=agregar_item_limitado('bateria',n) if n else 0
        store.flags['baterias_reserva_migracion']=n-real
        return real

    _reanimacion_item_fuera=usar_item_fuera
    def usar_item_fuera(item,pid):
        if item not in OBJETOS_REANIMACION:
            return _reanimacion_item_fuera(item,pid)
        if store.inventario.get(item,0)<=0:return 'No queda ese objeto.'
        datos,hm,mm=asegurar_recursos(pid)
        if datos['hp']>0 and not store.caidos.get(pid,0):return 'Este objeto se usa en un compañero caído.'
        if pid!='prota' and asalto_muerto(pid):return 'Una muerte definitiva no puede revertirse con este objeto.'
        if item=='bateria' and not tiene_desfibrilador():return 'Necesitas un desfibrilador propio o a Wren en el equipo para usar la batería.'
        store.inventario[item]-=1;store.caidos.pop(pid,None);store.estados_party[pid]={}
        if hasattr(store,'caidos_tiempo'): store.caidos_tiempo.pop(pid,None)
        if pid == 'prota' and 'kael_ko_limpiar' in globals():
            kael_ko_limpiar('revivido')
        datos['hp']=1 if item=='estimulante' else min(hm,recuperacion_objeto('pocion',hm))
        return '%s vuelve en sí con %d/%d PV.'%(nombre_personaje(pid),datos['hp'],hm)

    _reanimacion_item_batalla=usar_item_batalla
    def usar_item_batalla(item,objetivo):
        if item not in OBJETOS_REANIMACION:return _reanimacion_item_batalla(item,objetivo)
        if store.inventario.get(item,0)<=0:return False,'No queda ese objeto.'
        if not objetivo or objetivo.es_enemigo or objetivo.vivo or objetivo.hp>0:return False,'Selecciona un aliado caído.'
        if asalto_muerto(objetivo.pid):return False,'Una muerte definitiva no puede revertirse con este objeto.'
        if item=='bateria' and not tiene_desfibrilador():return False,'Necesitas un desfibrilador propio o a Wren en el equipo.'
        objetivo.hp=1 if item=='estimulante' else min(objetivo.hp_max,recuperacion_objeto('pocion',objetivo.hp_max))
        objetivo.vivo=True;store.caidos.pop(objetivo.pid,None);reprogramar_reanimado(objetivo)
        if hasattr(store,'caidos_tiempo'): store.caidos_tiempo.pop(objetivo.pid,None)
        if objetivo.pid == 'prota' and 'kael_ko_limpiar' in globals():
            kael_ko_limpiar('revivido')
        store.inventario[item]-=1;audio_sfx('potion',.55)
        return True,'%s reanimado: PV %d/%d.'%(objetivo.nombre,objetivo.hp,objetivo.hp_max)

    _reanimacion_valido=item_combate_valido
    def item_combate_valido(item):return item=='estimulante' or _reanimacion_valido(item)

    # Un objeto registrado en Auto no puede perpetuar intentos sin máquina.
    _reanimacion_auto=comando_auto
    def comando_auto(actor):
        c=getattr(actor,'ultimo_comando',{})
        if c.get('accion')=='objeto' and c.get('detalle')=='bateria' and not tiene_desfibrilador():
            recordar_comando(actor,'atacar')
        return _reanimacion_auto(actor)

    config.after_default_callbacks.append(reanimacion_migrar)
    config.after_load_callbacks.append(reanimacion_migrar)
    config.interact_callbacks.append(reanimacion_migrar)
