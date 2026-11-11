# One escort, three nodes. All prototype actions belong to Danques.
label danques_conversacion:
    if not campana_activa() or current_node != 'ext_boticaria' or not nodo_abierto_por_horario(current_node):
        return
    $ limpiar_reparto()
    if danques_estado['fase']=='informe':
        call danques_informe
        return
    if danques_estado['fase']=='completada':
        $ danques_hablar('danques','La fórmula ya está en manos de Enriqueta. Y los otros dos inventos, bien lejos de sus estanterías.')
        return
    if danques_estado['fase'] not in ('nueva','lista'):
        $ danques_hablar('danques','El ensayo sigue pendiente. Nos reunimos en el camino; esta vez conservaré las manos lejos del temporizador.')
        return
    $ danques_hablar(None,'Un joven intenta cerrar una libreta con el codo. De una manga asoma un compás; de la otra, un cable que acaba en ninguna parte.')
    $ danques_hablar('danques','¡Bien! ¿Venís por la demostración o por la reclamación? La reclamación todavía no tiene formulario.')
    $ danques_hablar('prota','Venimos de pasar por delante.')
    $ danques_hablar('danques','Excelente. Una muestra de voluntarios elegida sin sesgo.')
    $ danques_hablar('prota','Eso no es lo que he dicho.')
    $ danques_hablar(None,'Danques se presenta acomodándose la boina. Su chaleco mezcla cierres modernos de Extenia con bolsillos repletos de herramientas y dibujos.')
    $ danques_hablar('danques','Quiero presentar al monasterio una fórmula que sirva de verdad. Un repelente de bestias, una runa mecánica y una medicina mejor. Una sola salida; tres ensayos.')
    $ danques_hablar('prota','¿Y quién lleva esas cosas?')
    $ danques_hablar('danques','Yo. También las utilizaré yo. Tú trae un acompañante: los demás pueden esperarnos en Extenia.')
    menu:
        'Aceptar la escolta y elegir un acompañante':
            pass
        'Prepararme antes':
            return
    if not danques_candidatos():
        $ danques_hablar('danques','Primero necesitas un acompañante disponible y en condiciones. La investigación puede esperar.')
        return
    call screen danques_elegir_companero
    if not danques_elegir(_return):
        return
    $ danques_hablar('danques','Nos reunimos en el camino de Extenia. He puesto las botellas y la granada en bolsillos distintos.')
    $ danques_hablar('prota','Me tranquiliza que eso haya necesitado una decisión.')
    return

label danques_escolta_uno:
    if danques_estado['fase'] not in ('lista','senuelo','granada','pocion'):
        return
    if not danques_iniciar_grupo():
        $ danques_hablar('danques','Tu acompañante necesita recuperarse o no está disponible. Volved cuando podáis continuar juntos.')
        return
    if danques_estado['fase']=='lista':
        $ danques_fase('senuelo','Acompaña a Danques en los tres ensayos de su salida.')
    if danques_estado['fase']=='senuelo':
        $ campana_ir('ext_exterior')
        scene bg_combate_bosque
        $ limpiar_reparto()
        $ _dq_bichos=danques_encuentro()
        show screen danques_escena(_dq_bichos)
        $ danques_hablar('danques','Un solo ejemplar. Perfecto para comprobar que el repelente le quita las ganas de acercarse.')
        $ danques_hablar('prota','Compruébalo antes de que le entren ganas de mordernos.')
        $ danques_hablar(None,'Danques destapa su frasco y arroja el contenido. La bestia levanta la cabeza. Entre los arbustos responden dos rugidos más.')
        $ _dq_bichos=_dq_repulsivo(_dq_bichos)
        show screen danques_escena(_dq_bichos)
        $ danques_hablar('prota','Ahora son tres. Y no parece que quieran alejarse.')
        $ danques_hablar('danques','La señal ha tenido una recepción excelente. La dirección de la respuesta requiere... ¡Cuidado!')
        call danques_salir_corriendo(_dq_bichos)
        $ danques_en_prueba=1
        call iniciar_batalla(_dq_bichos,'bg_combate_bosque')
        $ danques_en_prueba=0
        if not _return:
            call danques_interrumpir
            return
        $ danques_fase('granada','Sigue a Danques hacia el segundo punto de ensayo.')
        scene bg_combate_bosque
        show screen danques_escena
        $ danques_hablar('danques','Una reacción peculiarmente energética. Extraordinaria.')
        $ danques_hablar('prota','Nos caería mejor que no enfurecieras a los enemigos y llamaras refuerzos de la nada. Al final, ¿para qué se suponía que servía eso?')
        $ danques_hablar('danques','Para todo lo contrario: ahuyentarlos y quitarles las ganas de acercarse a nosotros.')
        $ danques_hablar('prota','Pues les han entrado unas ganas tremendas.')
        $ danques_hablar('danques','Sí… Para uso humano lo descarto. Demasiados efectos secundarios y un coste de fabricación absurdo.')
        $ danques_hablar('prota','Qué alivio. Por un momento pensé que, si nos despistábamos, iban a salir otros tres.')
        $ danques_hablar(None,'Danques mira hacia los arbustos.')
        $ danques_hablar('prota','No mires para allá.')
        $ danques_reaccion('senuelo')
    if danques_estado['fase']=='granada':
        $ campana_ir('ext_camino')
        scene bg_combate_bosque
        $ _dq_bichos=danques_encuentro()
        show screen danques_escena(_dq_bichos,granada=True,danques_izquierda=True,marcha=True)
        $ danques_hablar(None,'En otro tramo del camino, Danques lanza la granada. La bestia pasa junto a ella sin detenerse. El alquimista se aparta hasta el extremo izquierdo.')
        $ danques_hablar('danques','¡No os acerquéis! ¡Va a explotar!')
        pause 1.0
        $ danques_hablar('prota','La que se está acercando es la bestia.')
        $ danques_hablar('danques','El temporizador necesita un instante.')
        $ danques_hablar('prota','¡Pues que se lo pida a ella!')
        call danques_salir_corriendo(_dq_bichos,granada=True,izquierda=True)
        $ danques_en_prueba=2
        call iniciar_batalla(_dq_bichos,'bg_combate_bosque')
        $ danques_en_prueba=0
        if not _return:
            call danques_interrumpir
            return
        scene bg_combate_bosque
        show screen danques_escena(granada=True,danques_izquierda=True)
        $ danques_hablar('danques','Es muy raro. Ya debería haber explotado. Sería bueno recuperarla y analizar el mecanismo.')
        $ danques_hablar('prota','Adelante.')
        $ danques_hablar('danques','Yo no la recogería. Podría explotar.')
        $ danques_hablar('prota','Acabas de decir que deberíamos recuperarla.')
        $ danques_hablar('danques','Recuperarla, sí. Recogerla es la parte que me preocupa.')
        $ danques_reaccion('granada')
        $ danques_hablar('prota','Bien. Yo la cojo. Pero si me pasa algo, en tu informe escribes mi nombre bien grande.')
        $ danques_hablar('danques','Tengo una pluma excelente para los encabezados.')
        $ danques_hablar(None,'[player_name!q] se acerca, se agacha y levanta la granada. Clic.')
        hide screen danques_escena
        $ _dq_explosion=danques_explosion()
        with hpunch
        show screen danques_escena(quemado=True,danques_izquierda=True)
        pause .6
        $ danques_hablar(None,'Una nube de humo deja a [player_name!q] tiznado, inmóvil y con el pelo apuntando en direcciones incompatibles. Una arandela cae a sus pies. Después cae otra.')
        $ danques_hablar('danques','¡Ha funcionado!')
        $ danques_hablar('prota','El encabezado. Grande.')
        $ danques_hablar('danques','Sí. Y debajo: mecanismo inestable, peligroso y demasiado caro. Descartado. Esto ha sido un fallo mío.')
        $ danques_fase('pocion','Llega al último punto de ensayo, cerca del servicio de atención.')
    if danques_estado['fase']=='pocion':
        $ campana_ir('ext_templo')
        scene expression NODOS['ext_templo']['bg']
        show screen danques_escena
        $ danques_hablar(None,'El último ensayo se hace junto al servicio de atención tecnomágica. No hay enemigos a la vista. Danques saca una botella de un bolsillo distinto.')
        $ danques_hablar('danques','Poción de recuperación. Ingredientes conocidos, dosis medida. He comprobado la fórmula; solo falta observar sus efectos completos.')
        $ danques_hablar('prota','Esta vez te toca a ti. Yo ya probé la granada con la cara.')
        $ danques_reaccion('pocion')
        $ danques_hablar('danques','Aquí están la fórmula y las medidas. Podéis revisarlas. Y si no aceptas, no se hace la prueba.')
        $ danques_hablar(None,'Revisan la etiqueta, los ingredientes y la pequeña dosis. El acompañante acepta y bebe por decisión propia.')
        $ _dq_pocion_ok=danques_pocion()
        if not _dq_pocion_ok:
            call danques_interrumpir
            return
        $ danques_reaccion('efecto')
        $ danques_hablar('prota','¿Ni humo, ni rugidos, ni piezas volando?')
        $ danques_hablar('danques','Lo sé. Visualmente es menos ambicioso.')
        $ danques_hablar('prota','No lo mejores.')
        $ danques_fase('informe','Regresa a la boticaria de Extenia con Danques.')
    hide screen danques_escena
    $ campana_ir('ext_boticaria')
    call danques_informe
    $ danques_restaurar_grupo()
    return

label danques_interrumpir:
    hide screen danques_escena
    $ danques_en_prueba=0
    $ danques_restaurar_grupo()
    $ danques_hablar('danques','Suspendemos la prueba. No voy a inventarme un resultado: nos reuniremos en el camino cuando estemos preparados.')
    return

label danques_informe:
    if danques_estado['fase']!='informe':
        return
    $ limpiar_reparto()
    scene expression NODOS['ext_boticaria']['bg']
    show screen danques_escena(cierre=True)
    $ danques_hablar(None,'Danques extiende sus notas ante Enriqueta, la boticaria de Extenia. A un lado deja una botella. Los otros bolsillos permanecen cerrados.')
    $ danques_hablar('danques','El repelente atrae y enfurece. La granada es inestable. No se venden. Esta es la fórmula útil: recupera toda la magia. La he llamado tritónico.')
    $ danques_hablar('boticaria','Una fórmula clara, dosis reproducibles y los fallos incluidos en el informe. Eso sí puedo revisarlo y producirlo.')
    $ danques_hablar('danques','Gracias por acompañarme. Por las observaciones, por no abandonar... y por recoger algo que yo no debí pedir que recogierais.')
    $ danques_hablar('prota','Mi nombre. Grande.')
    $ danques_hablar('danques','Ya ocupa la portada.')
    $ danques_hablar('boticaria','Empezaremos a venderlo aquí y enviaremos la fórmula a los proveedores de Slevferia y Quazelia. No hace falta cambiar los suministros de las aldeas para sacar adelante un producto.')
    $ danques_hablar('danques','Os guardé tres frascos. Sin temporizador.')
    $ danques_cerrar_informe()
    $ danques_restaurar_grupo()
    hide screen danques_escena
    return
