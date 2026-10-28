# Una prueba premia el aprendizaje; recibir un Don sigue siendo una elección única.
init 1005 python:
    PRUEBAS_DON = ('fuego','agua','tierra','aire','luz','sombra')
    _visible_antes_venta_soldado = npc_visible
    def npc_visible(npc):
        if npc == 'soldado' and store.flags.get('soldado_espada_vendida') and nodo_de_npc(npc) == 'claro_entrenamiento':
            return False
        return _visible_antes_venta_soldado(npc)

    def prueba_don_completada(elemento):
        return store.diario_misiones_secundarias.get('don_'+elemento,{}).get('estado') == 'completada'

    def materiales_aldric_listos():
        return all(store.inventario.get(it,0)>=1 for it in ('estimulante','antidoto','pocion'))

    def requisitos_prueba_don(elemento):
        if prueba_don_completada(elemento): return True
        if elemento=='fuego': return prueba_bram_lista()
        if elemento=='agua': return materiales_aldric_listos()
        if elemento=='tierra': return bool(store.flags.get('prueba_tierra_superada'))
        if elemento=='aire': return store.oro>=100
        if elemento=='luz': return store.tinte_luz>=4
        if elemento=='sombra': return bool(store.flags.get('sombra_prueba_superada'))
        return False

    def completar_prueba_don(elemento):
        if elemento not in PRUEBAS_DON or not requisitos_prueba_don(elemento): return False
        if store.diario_misiones_secundarias.get('don_'+elemento,{}).get('estado') not in ('activa','completada'): return False
        if not prueba_don_completada(elemento):
            if elemento=='agua':
                for it in ('estimulante','antidoto','pocion'): store.inventario[it]-=1
            if elemento=='aire': store.oro-=100
            completar_mision('don_'+elemento,'Superé la prueba de '+elemento.capitalize()+'. La elección de Don es independiente.')
            if elemento=='agua': registrar_recompensa('Recompensa de Aldric',objetos={'eter':1})
            if elemento=='tierra': registrar_recompensa('Recompensa de Nadia',objetos={'pocion':2})
        clave='prueba_don_punto_'+elemento
        if not store.flags.get(clave):
            store.flags[clave]=True
            store.puntos_stat+=1
            agregar_diario('La prueba de '+elemento.capitalize()+' me concedió un punto de atributo para asignar.')
            renpy.notify('Prueba superada: +1 punto de atributo.')
        return True

    # Sistema de forja eliminado: las armas se compran directamente

    _devolver_antes_pago=devolver_objeto_tutorial
    def devolver_objeto_tutorial(item_id):
        nueva=item_id not in store.tutorial_objetos_devueltos and store.inventario.get(item_id,0)>0
        resultado=_devolver_antes_pago(item_id)
        if nueva:
            registrar_recompensa('Agradecimiento por la devolución',oro=renpy.random.randint(5,10))
        return resultado

    _completar_antes_estimulo=completar_mision
    def completar_mision(mid,*args,**kwargs):
        nueva=mid=='dorian_goblins' and store.diario_misiones_secundarias.get(mid,{}).get('estado')!='completada'
        resultado=_completar_antes_estimulo(mid,*args,**kwargs)
        if nueva and not store.flags.get('dorian_estimulo_encargo'):
            store.flags['dorian_estimulo_encargo']=True
            registrar_recompensa('Encargo de Dorian',objetos={'estimulante':1})
        return resultado

    def cancelar_otras_pruebas_don(excepto=None):
        # Compatibilidad con llamadas antiguas: las pruebas ya no se cancelan.
        return

    _sincronizar_antes_pruebas_libres=sincronizar_rutas_don
    def sincronizar_rutas_don():
        for elemento in PRUEBAS_DON:
            m=store.diario_misiones_secundarias.get('don_'+elemento)
            if m and m.get('estado')=='cerrada' and m.get('objetivo','').startswith('Ruta cerrada: ya elegiste otro Don'):
                m['estado']='activa'
            if m and m.get('estado')=='activa':
                if elemento=='fuego': sincronizar_prueba_bram()
                if elemento=='agua': m.update(objetivo='Entrega un estimulante alquímico, un antídoto y una poción a Aldric.',progreso='%d/3 objetos'%sum(store.inventario.get(it,0)>0 for it in ('estimulante','antidoto','pocion')))
        return _sincronizar_antes_pruebas_libres()

label concluir_prueba_y_ofrecer_don(elemento, portador):
    if not completar_prueba_don(elemento):
        $ renpy.say(portador, 'Todavía falta completar el encargo. Revisa los requisitos en el diario.')
        return False
    $ renpy.say(portador, 'Has superado mi prueba. El punto de atributo es tuyo, elijas o no mi Don.')
    if player_don is not None:
        $ renpy.say(portador, 'Ya posees un Don. No puedes recibir otro, pero puedes seguir ayudando a los demás.')
        return False
    $ renpy.say(portador, 'Puedo transmitirte el Don de '+elemento.capitalize()+'. Solo puedes tener un Don y esta elección es definitiva. ¿Estás seguro?')
    menu:
        "Sí, quiero el Don de [elemento.capitalize()]":
            $ player_don=elemento
            $ flags['tutorial_don_obtenido']=True
            $ fijar_objetivo_principal('Prepararme para partir','Ya elegí mi Don. Aún puedo completar las otras pruebas y asuntos de Aldenbrock.','Completa tus asuntos pendientes en Aldenbrock.',True)
            $ agregar_diario('Recibí el Don de '+elemento.capitalize()+'.')
            call presentar_don_recibido
            return True
        "Todavía no; quiero pensarlo":
            $ renpy.say(portador, 'Conservas tu recompensa. Puedes volver cuando lo hayas decidido.')
            return False

label soldado_vender_espada:
    if flags.get('soldado_espada_vendida'):
        return
    soldado "Esta espada militar es mejor que una hoja básica. Si ya tienes un Don, puedo vendértela. Mi prueba de Aire es otro asunto."
    # Precio del trato del soldado, fijado por el autor (AGENTS.md, 13-10-2026).
    # No depende del precio de forja generado por nivel.
    $ _precio_militar=precio_con_carisma(180)
    menu:
        "Comprar espada militar · [_precio_militar] monedas":
            if player_don is not None:
                $ _compra_militar=comprar_cantidad('espada_militar',_precio_militar,1)
                if _compra_militar:
                    $ flags['soldado_espada_vendida']=True
                    soldado "Ya es tuya. Puedes equiparla desde la mochila."
                    soldado "Y yo, con estas monedas, me voy a tomar algo. Por hoy ya he vigilado bastante este claro."
                    $ despedir_conversacion()
                else:
                    soldado "Revisa tus monedas y el espacio para esa arma."
        "Ahora no":
            pass
    return
