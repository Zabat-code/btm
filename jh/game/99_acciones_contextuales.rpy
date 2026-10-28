# Context actions share one bounded area above the quick menu.
init 1260 python:
    def accion_historia_visible(nodo):
        entry=NODOS.get(nodo,{}).get('accion_historia')
        if not entry:return False
        label=entry[1]
        f=store.flags
        if label=='buscar_libros_ysolda':
            return bool(f.get('ysolda_libros_aceptados') and not f.get('ysolda_libros_en_mochila') and not f.get('ysolda_libros_recuperados') and 'ysolda_libros' not in store.misiones_completadas)
        if label=='recoger_flores_viuda':
            return bool(f.get('viuda_flores_aceptadas') and not f.get('viuda_flores_recogidas') and not f.get('viuda_despedida') and 'flores_rebeca' not in store.misiones_completadas)
        return True

    def acciones_contextuales_nodo(nodo):
        f=store.flags;info=NODOS.get(nodo,{})
        result=[];seen=set()
        def add(text,command,ident=None,important=False):
            if command in seen:
                previous=next(a for a in result if a['command']==command)
                if ident:previous['id']=ident
                previous['important']=previous['important'] or important
                return
            seen.add(command)
            result.append({'text':text,'command':command,'id':ident or ('context-'+command[0]+'-'+str(command[1])),'important':important})
        if f.get('llegada_ciudadela'):
            for mid,data in ENCARGOS_GREMIO.items():
                if data['nodo']==nodo and estado_encargo_gremio(mid)=='aceptado':
                    add('Realizar encargo: '+data['titulo'],('encargo_gremio',mid))
        for text,label in acciones_arcos_nodo(nodo):
            add(text,('historia',label))
        if nodo in ('habitacion_kael','casa_wren','casa_elyra','taberna_marta'):
            add(texto_dormir_actual(),('dormir',None),important=True)
        if accion_historia_visible(nodo):
            text,label=info['accion_historia']
            add(text,('historia',label),'accion-historia-nodo')
        if nodo=='orfanato_ciudadela':
            add('Salir del orfanato · Volver al templo',('move','templo_refugio'))
        if nodo=='plaza' and store.nivel>=3 and store.player_don is not None and not f.get('ataque_aldea'):
            add('Continuar historia',('historia','cierre_tutorial'),important=True)
        if ciudadela_defensa_disponible(nodo):
            add('Continuar historia · Defender Ciudadela',('historia','destigio_ciudadela'),important=True)
        if nodo=='puertas_ciudadela' and f.get('ciudadela_salida_lista') and not store.demo_limite_ciudadela:
            add('Partir hacia Puerto Ballenar',('historia','fin_capitulo_ciudadela'),important=True)
        if nodo=='gremio' and f.get('dorian_recuperado') and not f.get('dragon_subsuelo_derrotado') and not f.get('dragon_ceniza_encargo'):
            add('Irene · Noticias de las galerías',('historia','mision_dragon_ceniza'))
        return sorted(result,key=lambda a:not a['important'])
