"""Revisable bilingual culinary scenes; no new universal culinary/culture canon."""
INTRO={'greta_puchero': [('greta',
                    'No estoy reuniendo a nadie para enterarme de cosas. Sólo quiero que un puchero alcance '
                    'para varias casas.',
                    'I’m not gathering people to find things out. I just want one pot of stew to stretch to '
                    'several houses.'),
                   ('p', '¿Y qué quieres que traiga?', 'What would you like me to bring?'),
                   ('greta',
                    'Dos cortes del Jabalí Acorazado, del Bosque Gris. El resto lo pongo yo. No te pido una '
                    'pieza de cualquier criatura.',
                    'Two cuts from an Armored Boar in the Grey Forest. I’ll provide the rest. I’m not asking '
                    'for a piece of just any creature.'),
                   ('greta',
                    'Si aceptas el encargo, aparta esos cortes por separado. El cuero y las placas no entran '
                    'en la olla.',
                    'If you take the order, set those cuts aside separately. The hide and plates aren’t '
                    'going into the pot.'),
                   ('p', '¿Cocinamos para los vecinos?', 'We’re cooking for the neighbours?'),
                   ('greta',
                    'Y apartamos una tanda para prepararlo y compartirlo. Si después alguien quiere contar '
                    'algo, yo no le voy a tapar la boca.',
                    'We set aside one time slot to prepare and share it. If someone wants to tell us '
                    'something afterwards, I’m not going to stop them.')],
 'coral_cazuela': [('coral',
                    'Miro describe las pinzas con los brazos abiertos. Eso no me dice cuántas raciones '
                    'salen.',
                    'Miro describes the claws with his arms spread wide. That doesn’t tell me how many '
                    'portions they make.'),
                   ('p', '¿Estás cambiando el menú?', 'Are you changing the menu?'),
                   ('coral',
                    'Estoy probando una cazuela. Para ésta quiero dos porciones del Cangrejo Colosal de la '
                    'zona de Rovena. Dos, no un cargamento.',
                    'I’m trying a crab pot. For this one I want two portions from the Colossal Crab around '
                    'Rovena. Two, not a whole cargo.'),
                   ('coral',
                    'Las pinzas y el caparazón que vendes como materiales no cuentan. Si aceptas el encargo, '
                    'aparta la carne por separado.',
                    'The claws and shell you sell as materials don’t count. If you take the order, set the '
                    'meat aside separately.'),
                   ('p',
                    '¿Lo pruebas tú antes de ofrecérselo a todo el puerto?',
                    'Will you try it before serving it to the whole port?'),
                   ('coral',
                    'Y tú me ayudas con la prueba. Reservamos una tanda para cocinar, no una ceremonia ni '
                    'una cura milagrosa.',
                    'And you’re helping with the taste test. We set aside a time slot to cook, not for a '
                    'ceremony or a miracle cure.')]}
MEAL={'greta_puchero': [('_',
                    'Entre la cocina prestada y la mesa de la plaza, Greta encuentra un encargo para cada '
                    'mano libre.',
                    'Between the borrowed kitchen and the table in the square, Greta finds a job for every '
                    'free pair of hands.'),
                   ('greta',
                    'Tú apunta las cantidades. No porque no me acuerde: para que mañana nadie diga que '
                    'improvisé.',
                    'You write down the amounts. Not because I won’t remember, but so nobody can say I made '
                    'it up as I went along.'),
                   ('p',
                    'Entonces también apunto lo que fuimos corrigiendo.',
                    'Then I’ll write down what we adjusted, too.'),
                   ('greta',
                    'Eso al margen. No hace falta que todo el pueblo lea el borrador.',
                    'In the margin. The whole village doesn’t need to read the first draft.'),
                   ('_',
                    'La receta queda anotada. Greta reparte los cuencos y, por una vez, espera a que prueben '
                    'antes de hacer la siguiente pregunta.',
                    'They write down the recipe. Greta hands out the bowls and, for once, waits for them to '
                    'taste it before asking her next question.')],
 'coral_cazuela': [('_',
                    'Coral comprueba las porciones reservadas y despeja un rincón de la mesa para las '
                    'anotaciones.',
                    'Coral checks the reserved portions and clears a corner of the table for their notes.'),
                   ('coral',
                    'Esta cantidad sí me sirve. Lo de «una pinza enorme» no era una medida.',
                    'This amount I can use. “One enormous claw” was not a measurement.'),
                   ('p', '¿Le vas a decir a Miro que exageró?', 'Will you tell Miro he exaggerated?'),
                   ('coral',
                    'Le diré que ésta se puede repetir sin abrir los brazos. Para él eso ya será una crítica '
                    'bastante dura.',
                    'I’ll tell him we can make this again without spreading our arms. He’ll take that as '
                    'harsh enough criticism.'),
                   ('_',
                    'La cazuela alcanza para compartir. Antes de retirar los platos, Coral pide que anoten '
                    'qué cambiarían la próxima vez.',
                    'There is enough to share. Before clearing the dishes, Coral asks them to note what they '
                    'would change next time.')]}
AFTER={'greta_puchero': ('La receta sigue en tu cuaderno. Puedes acercarte a la mesa sin traer otra entrega. Y sin '
                   'ningún rumor, si no tienes.',
                   'The recipe is still in your notebook. You can come to the table without another '
                   'delivery. Or any news, if you don’t have any.'),
 'coral_cazuela': ('Aquella prueba ya está servida. Si sólo has venido a conversar, no hace falta que '
                   'traigas más cangrejo.',
                   'That taste test has been served. If you just came to talk, you don’t need to bring more '
                   'crab.')}
COMPANIONS={
 'mira':('Esta vez sólo voy a probar. Si me ves contando cucharas, distráeme.','This time I’m just tasting it. If you see me counting spoons, distract me.'),
 'dorian':('Ponme un poco primero. Prefiero repetir a fingir que ya sé cuánto me cabe.','Start me off with a little. I’d rather ask for seconds than pretend I already know how much I can eat.'),
 'sable':('Lo iba a pedir para llevar. Pero puedo quedarme un rato.','I was going to take it with me. But I can stay for a while.'),
 'theron':('Anoté lo que cambiamos. Me interesa que otra persona pueda prepararlo, no sólo recordar que estuvo bueno.','I wrote down what we changed. I want someone else to be able to make it, not just remember that it tasted good.')}
def lineas(qid,part,english=False,companion=None):
    from encargos_cocina import ORDERS
    if qid not in ORDERS:return []
    owner=ORDERS[qid]['host']
    if part=='intro':rows=list(INTRO[qid])
    elif part=='meal':
        rows=list(MEAL[qid])
        if companion in COMPANIONS:
            es,en=COMPANIONS[companion];rows.insert(-1,(companion,es,en))
    elif part=='after':rows=[(owner,*AFTER[qid])]
    else:return []
    return [(voice,en if english else es) for voice,es,en in rows]
