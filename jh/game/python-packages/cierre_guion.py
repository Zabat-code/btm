"""New ES/EN ending narration, staged prose rather than pre-existing canon.
Each row is (speaker ID or None, Spanish, idiomatic English).
No new image is claimed by this catalogue. Family/romance facets are composed
only after life and availability have been resolved by cierre_epilogo.
"""
BASE = {
 'dorian': {
  'inicial': (
   (None,'Dorian deja de hablar de lo que hará al volver. Durante unos días todavía responde con una broma; después, ni siquiera eso.','Dorian stops talking about what he will do when he gets back. For a few days he still answers with a joke. Then even those run out.'),
   ('dorian','No hace falta que vengas detrás de mí esta vez. Necesito pensar sin preparar la respuesta para nadie.','You do not have to follow me this time. I need to think without rehearsing an answer for someone else.'),
   (None,'Parte sin decir adónde. No hay noticias que permitan escribirle una vida distinta ni una muerte. Queda la posibilidad de volver a encontrarlo, no la certeza.','He leaves without saying where he is headed. There is no news that would let anyone invent a different life for him, or a death. Finding him again remains possible. It is not a promise.'),
  ),
  'parcial': (
   (None,'Dorian llega a un ejercicio antes que los demás y vuelve a comprobar el terreno. Todavía le cuesta esperar cuando alguien tarda en levantarse.','Dorian arrives before the others for an exercise and checks the ground again. Waiting is still hard when someone is slow to get up.'),
   ('dorian','Antes habría dicho que podía cubrirlos a todos. Quedaba bastante bien hasta que había que hacerlo.','I would have said I could cover everyone. It sounded impressive until I actually had to do it.'),
   (None,'Sigue queriendo ser caballero. Ha empezado a distinguir una promesa de una carga que nadie le pidió, aunque no siempre llegue a tiempo para evitarla.','He still wants to be a knight. He has begun to tell a promise from a burden nobody asked him to carry, though he does not always catch himself in time.'),
  ),
  'completo': (
   (None,'Dorian deja espacio entre dos puestos del entrenamiento y pide que repitan el relevo. No es el ejercicio más vistoso de la mañana. Esta vez no necesita que lo sea.','Dorian leaves room between two training positions and asks them to repeat the changeover. It is not the morning’s most impressive drill. This time, it does not have to be.'),
   ('dorian','Si tengo que salvar la misma posición tres veces, quizá el plan no era tan bueno. No se lo cuentes a nadie. Voy a perder reputación.','If I have to save the same position three times, perhaps the plan was not that good. Keep that to yourself. I have a reputation to lose.'),
   (None,'Su deseo de ser caballero ya no depende de recibir cada golpe en lugar de otro. Sigue discutiendo con sus amigos como siempre; ahora también sabe quedarse cuando la discusión termina.','Wanting to be a knight no longer means taking every blow meant for somebody else. He still argues with his friends as he always did. Now he also knows how to stay once the argument is over.'),
  ),
 },
 'mira': {
  'inicial': (
   (None,'Mira vuelve a ordenar vendas, frascos y horarios. El trabajo le ofrece preguntas pequeñas que puede contestar cuando las otras siguen siendo demasiado grandes.','Mira returns to sorting bandages, bottles and schedules. Work offers small questions she can answer when the others are still too large.'),
   ('mira','Primero termino esto. Después vemos.','Let me finish this first. We will see after that.'),
   (None,'El después tarda en llegar. Sigue ayudando, pero todavía confunde algunas veces ser necesaria con tener un lugar donde descansar.','After that takes a long time to arrive. She keeps helping, but sometimes still mistakes being needed for having somewhere to rest.'),
  ),
  'parcial': (
   (None,'Mira comienza una lista de tareas y deja dos líneas sin nombre. No las ha olvidado: está esperando que alguien más se ofrezca.','Mira starts a task list and leaves two names blank. She has not forgotten them. She is waiting for somebody else to volunteer.'),
   ('mira','Sé hacerlo. Eso no significa que tenga que hacerlo yo siempre. Voy a intentar recordarlo antes de cansarme.','I know how to do it. That does not mean I always have to be the one doing it. I will try to remember before I wear myself out.'),
   (None,'No ha resuelto todo lo que el viaje le dejó. Ha aprendido a decir que una tarde es suya, aunque a veces vuelva para preguntar si necesitan algo.','She has not settled everything the journey left her with. She has learned to claim an afternoon for herself, even if she sometimes comes back to ask whether anyone needs anything.'),
  ),
  'completo': (
   (None,'Mira cierra el último cuaderno antes de que termine la tarde. Cuando alguien pregunta si puede hacer una cosa más, mira primero la puerta y después responde.','Mira closes the last notebook before the afternoon is over. When someone asks whether she can do one more thing, she looks at the door before answering.'),
   ('mira','Mañana puedo ayudarte. Hoy hice planes. Sí, son planes importantes. Pensaba no trabajar.','I can help tomorrow. I have plans today. Yes, important plans. I was planning not to work.'),
   (None,'Sigue siendo cuidadosa y sigue queriendo ayudar. La diferencia aparece en esos ratos que ya no pide prestados: una conversación, un paseo, algo que elige sin tener que justificar su utilidad.','She is still careful and still wants to help. The difference lies in the hours she no longer has to borrow: a conversation, a walk, something she chooses without having to justify its usefulness.'),
  ),
 },
 'theron': {
  'inicial': (
   (None,'Los cuadernos de Theron vuelven una y otra vez al mismo nombre: Occam. Hay notas de campo entre las páginas, pero todavía las ordena alrededor de la disputa.','Theron’s notebooks keep returning to the same name: Occam. Field notes fill the pages between, but the dispute still determines their order.'),
   ('theron','No necesito que me den la razón. Necesito que dejen de atribuírsela a otra persona. Son asuntos distintos.','I do not need them to tell me I am right. I need them to stop giving someone else the credit. Those are different matters.'),
   (None,'La diferencia le importa de verdad. Lo que aún no sabe es cuánto de su vida está dispuesto a dejar esperando mientras logra demostrarla.','The distinction genuinely matters to him. What he has not worked out is how much of his life he is prepared to keep on hold while he proves it.'),
  ),
  'parcial': (
   (None,'Theron guarda una observación que contradice su explicación anterior. Pasa una línea por el título; no arranca la página.','Theron keeps an observation that contradicts his earlier explanation. He crosses out the heading. He does not tear out the page.'),
   ('theron','Una corrección no invalida el trabajo. Aunque habría preferido hacerla antes de explicarlo con tanta seguridad.','A correction does not invalidate the work. Though I would have preferred to make it before explaining everything quite so confidently.'),
   (None,'Viaja y estudia con menos certezas preparadas. La vieja disputa sigue pesando, pero ya no es la única pregunta que consigue mantenerlo despierto.','He travels and studies with fewer answers prepared in advance. The old dispute still weighs on him, but it is no longer the only question that can keep him awake.'),
  ),
  'completo': (
   (None,'En una página nueva, Theron escribe quién realizó cada observación. Su nombre no ocupa todas las líneas. Al margen quedan preguntas para quienes conocen mejor el lugar.','On a fresh page, Theron records who made each observation. His name does not occupy every line. The margin holds questions for people who know the place better.'),
   ('theron','Si el resultado dependiera de que yo nunca me equivocara, sería un método bastante deficiente. Procura no citarme con demasiada satisfacción.','If the result depended on my never being wrong, it would be a rather poor method. Try not to quote me with quite that much satisfaction.'),
   (None,'La investigación de campo, Quazelia y la academia dejan de ser un único juicio sobre su valor. Puede volver a un cuaderno por curiosidad, no sólo para ganar una discusión que empezó años antes.','Fieldwork, Quazelia and the academy no longer form a single verdict on his worth. He can return to a notebook out of curiosity, rather than only to win an argument that began years ago.'),
  ),
 },
 'wren': {
  'inicial': (
   (None,'Wren acepta un turno más antes de terminar el anterior. Lleva las cuentas al día; las horas de sueño no figuran en la misma hoja.','Wren accepts another shift before finishing the last one. Her records are up to date. Sleep is not listed on the same sheet.'),
   ('wren','Estoy bien. Si me lo preguntas otra vez, voy a cobrarte la consulta.','I am fine. Ask me again and I will charge you for the consultation.'),
   (None,'Su trabajo sigue aliviando a otros. A ella todavía le cuesta reconocer una ayuda que no tenga que devolver inmediatamente.','Her work still brings other people relief. She still struggles to recognize help that she does not have to repay at once.'),
  ),
  'parcial': (
   (None,'Wren deja instrucciones para un relevo y se queda mirándolo más de lo necesario. Después se obliga a apartar la mano del cuaderno.','Wren leaves instructions for the next shift and watches longer than she needs to. Then she makes herself take her hand off the notebook.'),
   ('wren','Si algo no se entiende, me preguntas mañana. Si está claro, también puedes dejarme irme.','If something is unclear, ask me tomorrow. If it is clear, you can let me leave.'),
   (None,'Empieza a repartir el peso sin fingir que le resulta fácil. Algunos días vuelve sobre sus pasos; otros consigue llegar a casa sin aceptar un segundo turno por el camino.','She begins sharing the weight without pretending it comes easily. Some days she turns back. On others she reaches home without accepting a second shift on the way.'),
  ),
  'completo': (
   (None,'Wren prepara una página de su libro y la deja abierta cuando termina la hora que se había prometido. La frase incompleta puede esperar.','Wren works on a page of her book and leaves it open when the hour she promised herself is over. The unfinished sentence can wait.'),
   ('wren','Mañana seguirá estando mal redactado. No necesita que lo vigile toda la noche.','It will still be badly worded tomorrow. It does not need me watching over it all night.'),
   (None,'Sigue trabajando y aprendiendo. También empieza a reservar tardes que no tienen que demostrar nada: ni que es buena curandera, ni que quiso lo suficiente a quienes no pudo salvar.','She keeps working and learning. She also begins saving afternoons that do not have to prove anything: neither that she is a good healer nor that she loved the people she could not save enough.'),
  ),
 },
 'elyra': {
  'inicial': (
   (None,'Elyra hace la mochila antes de que nadie pregunte cuánto tiempo piensa quedarse. El siguiente camino ya tiene algo interesante que ofrecer.','Elyra packs before anyone asks how long she means to stay. The next road already has something interesting to offer.'),
   ('elyra','No pongas esa cara. Todavía quedan lugares que no han tenido el disgusto de conocerme.','Do not look like that. There are still places that have not had the misfortune of meeting me.'),
   (None,'Se marcha sin volver la vista. La aventura sigue siendo una forma de vivir y, también, una manera de aplazar lo que le dolería mirar de frente.','She leaves without looking back. Adventure remains a way to live, and also a way to postpone what would hurt to face.'),
  ),
  'parcial': (
   (None,'Elyra conserva una dirección a la que antes habría preferido no volver. No fija una fecha. Esta vez tampoco arroja el papel al fuego.','Elyra keeps an address she once would rather never have returned to. She sets no date. This time she does not throw the paper into the fire either.'),
   ('elyra','Estoy considerando una visita. No hace falta que lo conviertas en una hazaña. Eso suele implicar monstruos y una caminata espantosa.','I am considering a visit. You do not need to turn it into a heroic undertaking. Those tend to involve monsters and an appalling amount of walking.'),
   (None,'Todavía busca una salida cuando una conversación pesa demasiado. Ha empezado a distinguir entre salir a vivir y salir para no sentir, aunque la respuesta no sea cómoda.','She still looks for an exit when a conversation grows too heavy. She has begun to distinguish leaving to live from leaving to avoid feeling, even when the answer is uncomfortable.'),
  ),
  'completo': (
   (None,'Elyra guarda la carta de Hernes sin confundirla con una vida que nunca compartieron. El recuerdo de Belios ya no exige que evite todos los lugares donde estuvo.','Elyra keeps Hernes’s letter without turning it into a life they never shared. Remembering Belios no longer requires avoiding every place he once was.'),
   ('elyra','Sigue habiendo días horribles. Pero también hay días que sería una lástima perderme por estar huyendo de los otros.','There are still dreadful days. But there are also days it would be a shame to miss because I was running from the others.'),
   (None,'Continúa buscando aventuras. Ahora puede regresar, sentarse junto a su madre o quedarse un rato más con una persona sin pedirle que prometa durar para siempre.','She keeps seeking adventures. Now she can return, sit beside her mother or stay a little longer with someone without asking them to promise to last forever.'),
  ),
 },
 'sable': {
  'inicial': (
   (None,'Sable sigue encontrando una pelea cuando la noche se alarga. Conoce el precio de las copas y evita hablar de lo que viene después.','Sable can still find a fight when the night grows long. She knows what the drinks cost and avoids talking about what comes after.'),
   ('sable','Si vienes a darme una lección, por lo menos pide algo. No pienso escucharla gratis.','If you came to lecture me, at least order something. I am not listening for free.'),
   (None,'No es incapaz de querer a alguien. Todavía convierte demasiadas despedidas en una prueba de que hizo bien al mantener distancia.','She is not incapable of caring about someone. She still turns too many goodbyes into proof that keeping her distance was the right choice.'),
  ),
  'parcial': (
   (None,'Sable llega al encuentro que había aceptado y se burla de quien parece sorprendido. El gesto sería más convincente si no hubiese llegado antes de la hora.','Sable turns up for the meeting she agreed to and mocks anyone who looks surprised. The act would be more convincing if she had not arrived early.'),
   ('sable','Dije que vendría. No te acostumbres a hacer una ceremonia cada vez que cumplo una frase.','I said I would come. Do not make a ceremony of it every time I manage to keep my word.'),
   (None,'Empieza a volver por elección. Aún puede retirarse antes de decir algo importante, pero ya no siempre confunde que la esperen con que intenten encerrarla.','She begins coming back by choice. She can still leave before saying something important, but being expected no longer always feels like being trapped.'),
  ),
  'completo': (
   (None,'Sable termina una exhibición, escucha una objeción al movimiento y vuelve a intentarlo. La respuesta no necesita convertirse en otra pelea.','Sable finishes a demonstration, listens to a criticism of the movement and tries again. The answer does not need to become another fight.'),
   ('sable','Estuvo bien. No te emociones: también sé decir cosas agradables cuando no tengo otra opción.','That was good. Do not get carried away. I can say something nice when I have no other choice.'),
   (None,'Sigue siendo difícil de impresionar y fácil de encontrar cuando hay una buena pelea. Ya no necesita fingir que todos sus vínculos son accidentes de camino a la siguiente.','She is still hard to impress and easy to find when there is a good fight. She no longer has to pretend every bond is an accident on the way to the next one.'),
  ),
 },
}

FAMILY = {
 'mira_completo_madre_recuperada': ((None,'Miranda forma parte de los días que Mira puede compartir, no de una lista de tareas siempre incompleta. Recuperarla no borra lo que ocurrió, pero les deja tiempo para aprender a vivir con ello.','Miranda is part of the days Mira can share, not a task list that is never finished. Her recovery does not erase what happened, but it gives them time to learn how to live with it.'),),
 'mira_completo_madre_ausente': ((None,'La ausencia de Miranda no se cambia por una estampa de familia reunida. Mira conserva lo que sabe de ella y sigue eligiendo una vida que no tenga que pagar cada día por la pérdida.','Miranda’s absence is not replaced with a picture of a reunited family. Mira keeps what she knows of her and continues choosing a life that does not have to pay for the loss every day.'),),
 'mira_completo_busqueda': ((None,'La búsqueda relacionada con Miranda conserva las preguntas que de verdad siguen abiertas. Mira puede retomarlas sin prometer una cura que nadie ha conseguido todavía.','The search concerning Miranda keeps the questions that are genuinely still open. Mira can return to them without promising a cure nobody has yet found.'),),
 'wren_completo_con_ralf': ((None,'Ralf también tiene cosas que quiere hacer. Wren aprende a escuchar esos planes sin convertir cada uno en una prueba de que el tratamiento funcionó. No todos los ratos que comparten necesitan un cuaderno de cuidados.','Ralf has things he wants to do as well. Wren learns to hear those plans without turning each one into a test of whether treatment worked. Not every hour they share needs a care notebook.'),),
 'wren_completo_duelo': ((None,'El cuaderno de Ralf sigue en casa. A veces Wren empieza a contarle algo antes de recordar; otras puede abrirlo, escribir y dejarlo donde estaba. Ninguna de esas tardes devuelve a su hermano ni borra lo que eligieron compartir.','Ralf’s notebook is still at home. Sometimes Wren starts telling him something before she remembers. On other afternoons she can open it, write and put it back. None of those afternoons brings her brother back or erases what they chose to share.'),),
 'wren_completo_ralf_no_confirmado': ((None,'Wren guarda el cuaderno sin encontrar todas las respuestas que buscaba. Aun así, el día no tiene que quedarse detenido entre sus páginas: hay una puerta que puede abrir y personas a las que puede pedir compañía.','Wren puts the notebook away without finding every answer she sought. Even so, the day does not have to stay suspended between its pages. There is a door she can open and people she can ask for company.'),),
 'sable_completo_marek_vivo': ((None,'Sable vuelve a Bahía Wyndmere sin fingir que sólo pasaba por allí. La relación con Marek puede tener días incómodos y seguir siendo una relación que ambos eligieron conservar.','Sable returns to Wyndmere Bay without pretending she merely happened to be passing. Her relationship with Marek can have awkward days and still be one they both chose to keep.'),),
 'sable_completo_duelo': ((None,'Sable vuelve a ver a Orin. No reduce la vida de Marek al golpe que recibió por ella, y tampoco necesita negar cuánto le duele su ausencia para seguir peleando, viajando o disfrutando una noche.','Sable goes back to see Orin. She does not reduce Marek’s life to the blow he took for her, and she does not have to deny how much his absence hurts in order to keep fighting, travelling or enjoying an evening.'),),
 'sable_completo_marek_no_confirmado': ((None,'Sable no contesta todas las preguntas sobre Wyndmere. Esta vez, al menos, la pausa no termina con ella levantándose de la mesa. Hay conversaciones para las que todavía no tiene una respuesta que quiera dar.','Sable does not answer every question about Wyndmere. This time, at least, the pause does not end with her walking away from the table. There are conversations for which she still has no answer she wants to give.'),),
 'elyra_completo_amistad': ((None,'Entre sus regresos está Slevferia y la conversación con Alindras que ya no considera terminada para siempre. La amistad del grupo no le exige escoger una pareja para demostrar que aprendió a quedarse.','Slevferia is among the places she returns to, along with a conversation with Alindras she no longer considers closed forever. The group’s friendship does not require her to choose a partner to prove she learned how to stay.'),),
 'elyra_completo_pareja': (('elyra','No pienso prometerte una vida sin despedidas. Pero la parte que nos toca vivir no quiero pasármela preparándome para perderla.','I am not promising you a life without goodbyes. But I do not want to spend the part we do have preparing to lose it.'),),
}

DEATH = {
 'dorian': ('Dorian no recibe una vida prestada en esta despedida. Quedan sus bromas, lo que alcanzó a hacer y quienes recuerdan las veces que también necesitó ayuda.','Dorian is not given a borrowed life in this farewell. His jokes remain, along with what he managed to do and the people who remember the times he needed help too.'),
 'mira': ('El trabajo de Mira dejó huellas concretas en otras personas. Recordarla no significa ponerla a cuidar otra vez una escena a la que no puede llegar.','Mira’s work left a real mark on other people. Remembering her does not mean putting her back to work in a scene she cannot attend.'),
 'theron': ('Las notas de Theron conservan preguntas y correcciones con su nombre. Nadie convierte su muerte en una última demostración de que siempre tuvo razón.','Theron’s notes preserve questions and corrections under his name. Nobody turns his death into one last proof that he was always right.'),
 'wren': ('El lugar de Wren no lo ocupa una imagen que la devuelva al trabajo. Se conserva lo que escribió y lo que el grupo compartió; su recuerdo no decide por sí solo si Ralf sobrevivió.','Wren’s place is not filled by an image that puts her back to work. What she wrote and what the group shared remain. Remembering her does not decide whether Ralf survived.'),
 'elyra': ('La larga vida de Elyra no vuelve menor su ausencia. Quienes la conocieron guardan experiencias compartidas, no una explicación nueva sobre lo que habría sentido si hubiese llegado.','Elyra’s long life does not make her absence smaller. Those who knew her keep their shared experiences, not a new explanation of what she would have felt if she had arrived.'),
 'sable': ('De Sable quedan más cosas que la última pelea. El grupo puede recordar su risa, una objeción o una noche compartida sin inventarle otra entrada por la puerta.','More of Sable remains than her last fight. The group can remember her laugh, a sharp objection or an evening together without inventing another entrance through the door.'),
}

ABSENT = {
 'dorian': ('Dorian no está con el grupo en esta despedida. Su historia conserva las noticias recibidas durante el viaje; no se le adjudica una muerte o una vida de caballero que nadie haya visto.','Dorian is not with the group for this farewell. His story keeps the news received along the way. He is not assigned a death or a knight’s life nobody witnessed.'),
 'mira': ('Mira no llega con el grupo. Lo que se supo de ella permanece en el diario; su ausencia no se convierte en una cura, un romance o una pérdida nueva.','Mira does not arrive with the group. What was learned about her remains in the journal. Her absence does not become a cure, a romance or a new loss.'),
 'theron': ('Theron no forma parte de esta despedida. Las últimas noticias no dicen si volvió a la academia o encontró otro lugar para sus preguntas.','Theron is not part of this farewell. The last news does not say whether he returned to the academy or found somewhere else for his questions.'),
 'wren': ('Wren no está aquí para hablar por sí misma. Las últimas noticias conocidas siguen siendo las últimas noticias; ni su trabajo ni el destino de Ralf se resuelven por una silla vacía.','Wren is not here to speak for herself. The last known news remains the last known news. Neither her work nor Ralf’s fate is settled by an empty chair.'),
 'elyra': ('Elyra no está con quienes llegan al final de este tramo. No se la hace volver para cerrar una fotografía ni se convierte la distancia en prueba de que nunca quiso al grupo.','Elyra is not among those who reach the end of this part of the journey. She is not brought back to complete a photograph, and distance is not treated as proof that she never cared.'),
 'sable': ('Sable no está en esta despedida. No basta una copa sobre una mesa para contar qué ocurrió con ella, con Marek o con Orin después de las últimas noticias.','Sable is not at this farewell. A glass on a table is not enough to tell what happened to her, Marek or Orin after the last news received.'),
}

FACETS = {
 'formacion_regreso': ((None,'Conserva los ejercicios que trajo de su formación en Ciudadela. Los usa como punto de partida, no como una orden que le impida volver a mirar.','He keeps the exercises he brought back from his training in the Citadel. They are a starting point, not an order that prevents him from looking again.'),),
 'amistad_y_entrenamiento_sable': ((None,'Con Sable comparte entrenamiento y discusiones que ya no terminan siempre en una competición. Su amistad no necesita convertirse en pareja para tener un lugar en el futuro.','With Sable he shares training and arguments that no longer always end in a contest. Their friendship does not have to become a romance to have a place in the future.'),),
}

ROMANCE = {
 'dorian': ('No sé preparar un discurso para esto. Puedo quedarme mientras nos sale la conversación.','I do not have a speech ready for this. I can stay while we work out the conversation.'),
 'mira': ('Me gusta que estemos aquí porque queremos. No porque hoy le toque a uno cuidar del otro.','I like being here because we want to be. Not because it is somebody’s turn to take care of the other.'),
 'theron': ('Pensé varias maneras de decirlo. No eran necesariamente mejores que quedarme contigo.','I considered several ways to say it. They were not necessarily better than staying with you.'),
 'wren': ('Hoy no tengo otro turno. Podemos dejar de mirar la hora.','I do not have another shift today. We can stop watching the clock.'),
 'elyra': ('No hace falta que este rato dure para siempre para que quiera vivirlo contigo.','This moment does not have to last forever for me to want to share it with you.'),
 'sable': ('Ven. Si vamos a seguir dando vueltas para decir lo mismo, por lo menos caminemos.','Come on. If we are going to keep going in circles saying the same thing, we might as well walk.'),
}


def render_card(card, language='es'):
    if language not in ('es','en'):raise ValueError('Unsupported catalogue language')
    person=card['character'];presence=card['presence'];level=card['development']
    expected = person+'_'+presence if presence in ('muerto','ausente') else person+'_'+level
    special = presence=='presente' and level=='completo' and card['variant'] in FAMILY and card['variant'].startswith(person+'_')
    if card['variant']!=expected and not special:raise ValueError('Missing or inconsistent narrative variant: '+card['variant'])
    if presence=='muerto':rows=((None,)+DEATH[person],)
    elif presence=='ausente':rows=((None,)+ABSENT[person],)
    elif presence=='presente':
        rows=BASE[person][level]
        rows+=FAMILY.get(card['variant'],())
        for facet in card['facets']:rows+=FACETS.get(facet,())
        if card['living_romance_scene']:rows+=((person,)+ROMANCE[person],)
    else:raise ValueError('Unrecognized presence')
    index=1 if language=='es' else 2
    return [{'speaker':row[0],'text':row[index]} for row in rows]
