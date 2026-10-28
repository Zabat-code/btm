# One source of recorded Gorrak wins, including the existing Bastian route.
init 1220 python:
    def victorias_gorrak():
        try:
            registradas=max(0,int(store.flags.get('gorrak_victorias',0) or 0))
        except (TypeError,ValueError):
            registradas=0
        prueba=bool(store.flags.get('gorrak_derrotado') or 'gorrak' in store.coliseo_pruebas_ganadas)
        # A completed exhibition proves one win, never a guessed second win.
        return max(registradas,1 if prueba else 0)

    def registrar_victoria_gorrak():
        store.flags['gorrak_victorias']=victorias_gorrak()+1
        store.flags['gorrak_derrotado']=True
        nueva=store.flags['gorrak_victorias']>=2 and not store.flags.get('gorrak_hacha_entregada',False)
        if nueva:
            store.flags['gorrak_hacha_entregada']=True
            if 'impacto' not in store.armas_poseidas:
                store.armas_poseidas.append('impacto')
            agregar_item_limitado('hacha_gorrak',1)
            registrar_recompensa('Hacha de Gorrak',diario='Después de la revancha Gorrak me regaló su hacha de entrenamiento. Habilita el estilo Impacto.')
        return nueva

    def etiqueta_exhibicion_gorrak():
        nombre=ayuda_idioma('gorrak rebancha','Gorrak rematch') if victorias_gorrak() else 'Gorrak'
        return ayuda_idioma('Exhibición con %s · 50 monedas','Exhibition with %s · 50 coins') % nombre
