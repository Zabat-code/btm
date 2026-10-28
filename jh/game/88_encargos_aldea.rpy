# Encargos de Aldenbrock: aprendizaje de armas y la carta de Elric.
# Estado guardable; los textos permanecen en español como fuente de traducción.
default bram_armas_probadas = []

init 999 python:
    BRAM_ARMAS_PRUEBA = ('manolimpia', 'corte', 'punzante', 'impacto')
    BRAM_ARMAS_TEXTO = {'manolimpia': 'Puños', 'corte': 'Espada', 'punzante': 'Lanza', 'impacto': 'Hacha'}
    NOMBRES_ITEMS['carta_elric'] = 'Carta de Elric'

    def prueba_bram_lista():
        m = store.diario_misiones_secundarias.get('don_fuego', {})
        # Las pruebas ya cobradas de guardados anteriores nunca se revocan.
        return m.get('estado') == 'completada' or all(f in store.bram_armas_probadas for f in BRAM_ARMAS_PRUEBA)

    def progreso_prueba_bram():
        hechos = set(store.bram_armas_probadas)
        detalle = ', '.join(_(BRAM_ARMAS_TEXTO[f]) + (' ✓' if f in hechos else ' —') for f in BRAM_ARMAS_PRUEBA)
        return '%d/4 · %s' % (sum(f in hechos for f in BRAM_ARMAS_PRUEBA), detalle)

    def sincronizar_prueba_bram():
        m = store.diario_misiones_secundarias.get('don_fuego')
        if m and m.get('estado') == 'activa':
            m.update(titulo='El peso de cada arma',
                prosa='Bram quiere que aprenda las diferencias entre pelear con mis puños, una espada, una lanza y un hacha antes de ofrecerme su Don de Fuego.',
                objetivo='Derrota personalmente a un enemigo con cada opción: puños, espada, lanza y hacha. Usa ataques físicos y gana el combate. Después vuelve con Bram.',
                progreso=progreso_prueba_bram())

    def iniciar_prueba_bram():
        if store.diario_misiones_secundarias.get('don_fuego', {}).get('estado') not in ('activa', 'completada'):
            iniciar_mision('don_fuego', 'El peso de cada arma',
                'Bram quiere que conozca las armas por experiencia, no solo por su aspecto.',
                'Derrota personalmente a un enemigo con puños, espada, lanza y hacha. Después vuelve con Bram.', '0/4')
        sincronizar_prueba_bram()

    def registrar_baja_prueba_bram(actor, enemigo):
        b = store.combate_actual
        if not b or store.diario_misiones_secundarias.get('don_fuego', {}).get('estado') != 'activa':
            return
        if not actor or getattr(actor, 'pid', None) != 'prota' or getattr(actor, 'es_enemigo', False) or not getattr(actor, '_golpe_directo', False):
            return
        if not getattr(enemigo, 'es_enemigo', False) or getattr(enemigo, 'vivo', True) or getattr(enemigo, 'hp', 1) > 0 or getattr(enemigo, '_bram_baja_registrada', False):
            return
        if getattr(b, 'nonlethal', False) or getattr(b, 'teatro_audicion', False) or getattr(enemigo, 'victoria_hp_ratio', None) is not None or getattr(enemigo, 'sin_recompensa', False):
            return
        familia = getattr(actor, 'arma', None)
        if familia not in BRAM_ARMAS_PRUEBA:
            return
        enemigo._bram_baja_registrada = True
        if not hasattr(b, 'bram_armas_pendientes'):
            b.bram_armas_pendientes = []
        if familia not in b.bram_armas_pendientes:
            b.bram_armas_pendientes.append(familia)

    def confirmar_prueba_bram(b):
        if not b or not b.ganada or getattr(b, 'nonlethal', False):
            return
        if store.diario_misiones_secundarias.get('don_fuego', {}).get('estado') != 'activa':
            return
        for familia in getattr(b, 'bram_armas_pendientes', []):
            if familia in BRAM_ARMAS_PRUEBA and familia not in store.bram_armas_probadas:
                store.bram_armas_probadas.append(familia)
        sincronizar_prueba_bram()

    def estado_carta_elric():
        if store.flags.get('elric_carta_recompensa'):
            return 'completada'
        if store.flags.get('elric_carta_entregada'):
            return 'entregada'
        if store.flags.get('elric_carta_corregida'):
            return 'corregida'
        if store.flags.get('elric_carta_aceptada'):
            return 'recibida'
        return 'pendiente'

    def aceptar_carta_elric():
        if estado_carta_elric() != 'pendiente':
            return False
        store.flags['elric_carta_aceptada'] = True
        store.flags['elric_cartas'] = True
        store.inventario['carta_elric'] = max(1, store.inventario.get('carta_elric', 0))
        iniciar_mision('carta_elric', 'Una carta demasiado solemne',
            'Elric conoció a Ysolda durante uno de sus peregrinajes. Ella le transmitió el Don de Luz. Dejó la comodidad de su familia para ser su aprendiz en Aldenbrock, y sigue enamorado de ella.',
            'Pídele a Mira que revise la carta de Elric antes de llevársela a Ysolda.', 'Revisión de Mira pendiente')
        return True

    def corregir_carta_elric():
        if estado_carta_elric() != 'recibida' or store.inventario.get('carta_elric', 0) < 1:
            return False
        store.flags['elric_carta_corregida'] = True
        actualizar_mision('carta_elric', objetivo='Entrega a Ysolda la carta que Mira corrigió.', progreso='Carta revisada por Mira')
        return True

    def entregar_carta_elric():
        if estado_carta_elric() != 'corregida' or store.inventario.get('carta_elric', 0) < 1:
            return False
        store.inventario['carta_elric'] -= 1
        store.flags['elric_carta_entregada'] = True
        actualizar_mision('carta_elric', objetivo='Vuelve con Elric y cuéntale que Ysolda recibió su carta.', progreso='Ysolda recibió la carta')
        return True

    def cobrar_carta_elric():
        if estado_carta_elric() != 'entregada':
            return False
        store.flags['elric_carta_recompensa'] = True
        # Gratificación fija de Elric, no botín sujeto al multiplicador de dificultad.
        store.oro += 45
        completar_mision('carta_elric', 'Mira corrigió la carta y Ysolda la guardó con las anteriores. Elric sabe que ella conoce sus sentimientos y quiere madurar por sí mismo. Recibí 45 monedas de oro por ayudarlo.')
        agregar_diario('Elric me dio 45 monedas de oro por entregar su carta. Ysolda lo aprecia, pero no le prometió corresponderle.')
        renpy.notify(_('Recibiste 45 monedas de oro.'))
        return True

label bram_presentar_prueba_armas:
    bram "Un herrero no debería enseñarte a elegir solo por el brillo de la hoja."
    bram "Una espada te permite corregir el movimiento. La lanza exige que sepas mantener la distancia. Un hacha te obliga a comprometerte con cada golpe."
    bram "Y con los puños descubres enseguida lo que cuesta acercarte demasiado."
    p "¿No podrías explicármelo con dibujos?"
    bram "Podría. Pero los dibujos no te devuelven el golpe."
    bram "Derrota tú mismo a un enemigo con cada opción: puños, espada, lanza y hacha. No cuenta que tus compañeros lo hagan por ti, ni rematarlo con magia."
    bram "Puedes comprar las armas aquí y cambiarlas en Armas, dentro de la mochila. Para los puños, equipa Mano limpia. Empieza con enemigos que puedas enfrentar; esto no es una invitación a hacerte matar."
    $ iniciar_prueba_bram()
    return

label elric_encargo_carta:
    elric "¿Podrías hacerme un favor? Uno discreto. Y, si es posible, sin público."
    "La tela de sus mangas parece costar más que todo el mobiliario del templo. Elric intenta ocultar una mancha de tinta con el pulgar."
    p "¿Otra carta para Ysolda?"
    elric "Dicho así parece que hubiera escrito muchas."
    p "¿Has escrito muchas?"
    elric "Preferiría explicarte primero por qué."
    elric "La conocí durante uno de sus peregrinajes. Mi familia la recibió en casa. Todos querían hablar de donaciones; ella preguntó quién cuidaba a los enfermos cuando no había visitas importantes."
    elric "Yo estaba junto a la mesa, con una copa que ni siquiera había llenado yo. No supe qué responder."
    p "Y te enamoraste."
    elric "Sí. Aunque tardé un poco más en admitirlo que tú en decirlo."
    elric "Fue ella quien me compartió el Don de Luz. Después supe que vivía aquí. Mi familia tenía dinero para enviarme a cualquier lugar... así que elegí este. Quería ser su aprendiz."
    p "¿Y tu familia aceptó?"
    elric "Mi madre envió tres baúles de ropa. Creo que todavía confía en que esto sea una estancia corta."
    elric "Al principio vine por Ysolda. Pero cuando alguien llega herido y puedo ayudar... eso también importa. No quiero que todo lo que soy dependa de que ella me mire."
    "Elric alisa el papel sobre el banco, con un cuidado que no logra disimular sus nervios."
    elric "Aun así, quiero que sepa lo que siento. ¿Se la llevarías? Antes... ¿podrías pedirle a Mira que la revise? No sé a quién más pedírselo."
    p "¿Quieres una corrección de ortografía o una intervención?"
    elric "Con que no parezca un discurso funerario me conformo."
    $ aceptar_carta_elric()
    return

label mira_revisar_carta_elric:
    p "Mira, necesito que leas esto antes de que lo entregue."
    "Mira toma la carta. Al principio lee deprisa; después se queda inmóvil."
    mira "«Desde que tu luz entró en mi vida, ningún amanecer ha vuelto a ser el mismo...»"
    "Mira levanta los ojos del papel."
    mira "[player_name]... ¿esto me lo estás dando tú?"
    p "Sí. Para que lo revises."
    mira "Ah. Para que lo revise. Claro. Muy práctico. Declararte y encargarme también la corrección."
    p "Es de Elric. Para Ysolda."
    "Mira baja la vista. Encuentra la firma, casi escondida debajo de un párrafo entero de despedida."
    mira "...Eso explica lo de «venerada guía de mis pasos». Me estaba preocupando bastante nuestra amistad."
    p "¿Qué parte?"
    mira "La parte en la que esperabas que te guiara hasta la panadería sin tropezarte."
    "Se aclara la garganta y vuelve al principio, esta vez con un lápiz."
    mira "Aquí dice que daría su último aliento por ella. Voy a cambiarlo por que puede contar con él. Mucho más útil para alguien que cura enfermos."
    p "Le pedí que no pareciera un discurso funerario."
    mira "Llegaste justo a tiempo. Ya iba por el segundo epitafio."
    "Mira tacha dos frases, respeta otras y deja la firma a la vista."
    mira "Listo. Sigue siendo su carta, no la mía. Solo se puede respirar entre una promesa y la siguiente."
    mira "Y la próxima vez empieza por «es de Elric». Es información importante."
    $ corregir_carta_elric()
    return

label ysolda_recibir_carta_elric:
    p "Elric me pidió que te entregara esto. Mira lo ayudó a revisarlo."
    "Ysolda reconoce la letra antes de llegar a la firma. Lee la carta sin prisa y la dobla con cuidado."
    ysolda "La guardaré con las demás."
    p "¿Las demás?"
    ysolda "Tiene una constancia admirable. A veces, varias páginas de constancia."
    "Su sonrisa se vuelve más suave."
    ysolda "Adoro cómo es Elric. Tiene buen corazón y se preocupa de verdad por los demás. Pero es un poco intenso."
    ysolda "Todavía le falta crecer para ser un buen hombre. No porque yo tenga que elegirlo, sino para que pueda elegirse a sí mismo aunque mi respuesta no sea la que espera."
    p "¿Qué quieres que le diga?"
    ysolda "Que la recibí. Y que agradezco su sinceridad. Nada que suene a una promesa que no le he hecho."
    $ entregar_carta_elric()
    return

label elric_agradecer_carta:
    p "Ysolda recibió tu carta. La leyó y dijo que la guardaría."
    "Elric deja escapar el aire que llevaba conteniendo."
    elric "Entonces sabe lo que siento. De verdad."
    p "Lo sabe. Pero no te prometió nada."
    elric "Lo sé. No voy a pedirte que inventes una respuesta mejor."
    "Saca una pequeña bolsa de monedas y cuenta cuarenta y cinco, una por una."
    elric "Por el favor. Y dile a Mira que también le estoy agradecido."
    elric "Algún día seré correspondido. Quiero creerlo. Al menos ahora sé que Ysolda es consciente de mis sentimientos."
    elric "Espero llegar a ser ese hombre que ella sueña que sea."
    p "Empieza por ser alguien de quien tú también puedas estar orgulloso. Lo demás no se compra, Elric."
    "Elric mira las monedas, luego sus mangas impecables. Asiente sin intentar discutir."
    elric "Eso... también tengo que aprenderlo."
    $ cobrar_carta_elric()
    return
