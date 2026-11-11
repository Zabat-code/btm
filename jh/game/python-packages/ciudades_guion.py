"""Bilingual urban conversations; no rewards, partner assignment or plot flags.
New authored proposals for this build, not quotations from previous canon.
Line format: speaker, idiomatic Spanish, idiomatic English.
"""
from ciudades_convivencia import PEOPLE
TITLES={
 'medical_notes':('Mira y Wren · Comparar notas','Mira and Wren · Compare notes'),
 'shared_reading':('Theron y Wren · Una página entre dos','Theron and Wren · Sharing a page'),
 'evening_company':('Elyra y Sable · Elegir compañía','Elyra and Sable · Choosing company'),
 'childhood_friends':('Dorian y Mira · Un rato sin demostrar nada','Dorian and Mira · Nothing to prove'),
 'arena_advice':('Sable · Leer una pelea','Sable · Reading a fight'),
 'guild_advice':('Sable · Elegir un encargo','Sable · Choosing a contract'),
 'bar_conversation':('Sable · Fuera de servicio','Sable · Off duty'),
 'own_reading':('Revisar las notas de viaje','Go over the travel notes'),
 'care_break':('Mira · Repartir el trabajo','Mira · Sharing the workload'),
 'theatre_evening':('Elyra · Antes de que empiece','Elyra · Before the show'),
 'local_pause':('Hacer una pausa','Take a breather')}
LOCAL_TOPIC={
 'CIU':('Podríamos mirar la ciudad sin elegir la siguiente salida por lo que paguen en el gremio. ¿Biblioteca o Coliseo?','We could look around the city without choosing our next stop by the guild noticeboard. Library or Coliseum?'),
 'BAL':('Quiero ver la playa sin contar cuánto nos queda para volver al muelle. ¿Te quedarías un rato conmigo?','I want to see the beach without counting how long we have to get back to the docks. Would you spend a little time there with me?'),
 'ROV':('Me gustaría conocer Rovena más allá de registros y almacenes. Podemos empezar por mirar el embarcadero sin pedir ninguna pista.','I would like to know Rovena beyond its records offices and warehouses. We could start by looking around the landing without asking for a lead.'),
 'WYN':('¿Miramos el rompeolas un rato sin convertirlo en un punto de paso? A veces apenas me entero de dónde estamos.','Shall we spend some time at the breakwater instead of treating it as another stop along the way? Sometimes I barely notice where we are.'),
 'LUM':('En Lumensia me tienta seguir hasta el archivo. Pero hoy también me gustaría detenerme en el jardín, sin buscar nada.','In Lumensia I keep wanting to head for the archives. But today I would also like to stop in the garden without looking for anything.'),
 'SLV':('La mesa común me interesa más si nos sentamos a escuchar que si llegamos haciendo preguntas sobre todo.','The common dining table sounds more interesting if we sit and listen than if we turn up asking questions about everything.'),
 'EXT':('Quiero mirar qué anuncian en el teatro. No porque sea una pista: por saber qué le apetece ver a alguien de aquí.','I want to see what is advertised at the theater. Not because it is a lead. I want to know what someone who lives here might choose to watch.'),
 'QAZ':('Con estos aparatos es fácil asentir como si entendiera. Prefiero preguntar cómo funcionan antes de tocarlos.','It is easy to nod as if I understand these devices. I would rather ask how they work before touching them.'),
 'ALD':('No quiero que volver a Aldenbrock signifique solo comprobar lo que falta. También quiero saber cómo estamos nosotros al estar aquí.','I do not want coming back to Aldenbrock to mean only checking what is missing. I also want to know how we are coping with being here.')}
LOCAL_REPLY={
 'dorian':('Sí. Pero hagamos lo que estamos diciendo, sin añadir cinco recados por el camino. Lo digo también por mí.','Yes. But let us do what we actually mean to do, without adding five errands along the way. I mean that for myself too.'),
 'mira':('Me gusta que lo plantees como algo que podemos elegir. Pregúntame también mañana; no tiene por qué apetecerme siempre lo mismo.','I like that you are making it a choice. Ask me again tomorrow too. I do not always have to want the same thing.'),
 'theron':('De acuerdo. Aunque si encuentro algo que no entienda, no prometo dejar de hacer preguntas. Puedes decirme que las guarde para después.','All right. Though if I find something I do not understand, I cannot promise to stop asking questions. You can tell me to save them for later.'),
 'wren':('Me gustaría. Y si necesito parar o cambiar de idea, te lo diré en vez de intentar seguirte el paso.','I would like that. And if I need to stop or change my mind, I will tell you instead of trying to keep up.'),
 'elyra':('Bien. Pero que sepas que yo también voy a elegir. La próxima vez puede tocarte acompañarme a ti.','Good. But I get a choice too. Next time, you may be the one keeping me company.'),
 'sable':('Me sirve si no lo conviertes en un itinerario obligatorio. Podemos empezar y decidir después si nos quedamos.','That works for me as long as you do not turn it into a compulsory itinerary. We can start and decide afterward whether to stay.')}
CITY={
 'CIU':('Entre los recados y los pasos de la ciudad queda un hueco para hablar sin encargarle nada a nadie.','Between errands and the bustle of the city, there is room to talk without asking anyone for anything.'),
 'BAL':('El aire del puerto acompaña la conversación. Por una vez, no están calculando cuánto falta para embarcar.','The sea air follows the conversation. For once, nobody is counting the minutes until departure.'),
 'ROV':('Aquí también pasan cosas pequeñas, ajenas a la investigación. El grupo les presta un momento de atención.','There are small things here that have nothing to do with the investigation. The group gives them a moment.'),
 'WYN':('La conversación encuentra un ritmo más tranquilo que el ir y venir del puerto.','The conversation settles into a quieter rhythm than the comings and goings of the port.'),
 'LUM':('Por un rato, explorar Lumensia no significa buscar la siguiente salida.','For a while, exploring Lumensia does not mean looking for the next way out.'),
 'SLV':('Las notas que llevan consigo bastan para compartir una lectura: no necesitan abrir ningún archivo privado.','Their own notes are enough to share a reading session. They do not need access to any private records.'),
 'EXT':('Fuera de los asuntos de palacio, todavía pueden elegir con quién pasar un rato.','Away from palace business, they can still choose whom to spend a little time with.'),
 'QAZ':('Quazelia les obliga a preguntar antes de dar por entendido un aparato o una costumbre.','Quazelia makes them ask questions before assuming they understand a device or a custom.'),
 'ALD':('El refugio sigue siendo provisional. Quedarse juntos un momento no vuelve intacta la aldea.','The shelter is still temporary. Sitting together for a while does not make the village whole again.')}
# Only real contract IDs from 32_irene_gremio.rpy; unknown future contracts
# are not advertised by this optional conversation.
JOBS={
 'goblins':('Limpiar el sendero de goblins','Clear goblins from the trail'),
 'escolta':('Escoltar al comerciante','Escort the merchant'),
 'objeto':('Recuperar el registro robado','Recover the stolen ledger'),
 'manticora':('Mantícora Alfa','Alpha Manticore'),
 'ciclope':('Cíclope Acorazado','Armored Cyclops'),
 'sirena':('Sirena Matriarca','Siren Matriarch')}

PAIR={
 'medical_notes':[
  [('wren','He dejado esta parte en blanco. No distinguí bien la explicación y prefiero preguntarlo.','I left this part blank. I could not quite follow the explanation, and I would rather ask.'),('mira','Bien. Una duda escrita molesta menos que una certeza equivocada. ¿Qué sí alcanzaste a ver?','Good. A question on paper does less harm than a wrong answer you are sure of. What did you manage to follow?'),('wren','El orden. Si me ayudas con los nombres, puedo comprobar si apunté bien los pasos.','The order. If you help me with the names, I can check whether I got the steps right.'),('mira','Trato. Tú me dices si me salto alguno al explicarlo.','Deal. Tell me if I skip one while explaining it.')],
  [('mira','¿Me lees lo que apuntaste? Si falta algo, es mejor encontrarlo entre las dos.','Would you read your notes to me? If something is missing, we have a better chance of spotting it together.'),('wren','Solo si puedo interrumpirte cuando algo no me cuadre.','Only if I can stop you when something does not add up.'),('mira','No iba a contratar una audiencia obediente.','I was not looking for an obedient audience.'),('wren','Entonces sí. Por esta página empezamos con ventaja.','Then yes. We already have a head start on this page.')],
  [('wren','Esta vez dejé sitio para tus correcciones.','This time I left room for your corrections.'),('mira','Y para las tuyas en mis notas, espero.','And for yours in my notes, I hope.'),('wren','Dos márgenes. He aprendido a ser ambiciosa.','Two margins. I have learned to be ambitious.'),('mira','Perfecto. Cuando acabemos, descansamos las dos. No una vigilando que la otra descanse.','Perfect. When we finish, we both take a break. Not one of us watching to make sure the other rests.')]],
 'shared_reading':[
  [('theron','He leído esta frase tres veces. Eso no la ha vuelto más clara.','I have read this sentence three times. It has not become any clearer.'),('wren','¿Puedo verla? No prometo entenderla, pero sí hacer otra pregunta.','May I see it? I cannot promise to understand it, but I can ask a different question.'),('theron','Eso ya sería una mejora sobre mi método.','That would already be an improvement on my method.'),('wren','Empecemos por separar lo que dice de lo que estamos suponiendo.','Let us start by separating what it says from what we are assuming.')],
  [('wren','¿Seguimos desde tu marca o desde el punto en que dejamos de entenderlo?','Do we start at your bookmark or where we stopped understanding it?'),('theron','Preferiría que no supieras que son lugares distintos.','I would rather you did not know those were different places.'),('wren','Podemos guardar el secreto si me explicas la primera parte.','We can keep that a secret if you explain the first part to me.'),('theron','Y tú me contradices si intento saltarme la segunda.','And you contradict me if I try to skip the second.')],
  [('theron','Te guardé esta pregunta. Me pareció más interesante discutirla que resolverla deprisa.','I saved this question for you. Discussing it seemed more interesting than rushing to an answer.'),('wren','Qué manera tan elegante de admitir que te atascaste.','What an elegant way to admit you got stuck.'),('theron','También. Pero no era toda la explicación.','That too. But that was not the whole explanation.'),('wren','Lo sé. Acerca el cuaderno; desde aquí no veo tus anotaciones pequeñas.','I know. Bring the notebook closer. I cannot read your tiny notes from here.')]],
 'evening_company':[
  [('elyra','Si vas a sentarte ahí, no hagas esa cara de estar vigilando una puerta.','If you are going to sit there, stop looking as if you are guarding a door.'),('sable','Es mi cara de estar eligiendo dónde sentarme. La de vigilar cobra aparte.','This is my choosing-a-seat face. The guard-duty face costs extra.'),('elyra','Entonces elige uno donde se pueda conversar.','Then choose somewhere we can have a conversation.'),('sable','Mira qué casualidad. Pensaba hacer eso antes de que me dieras instrucciones.','What a coincidence. That was my plan before you started giving instructions.')],
  [('sable','¿Buscabas compañía o a alguien que te diera la razón?','Were you looking for company or someone to agree with you?'),('elyra','¿No puedo elegir las dos cosas?','Can I not choose both?'),('sable','Compañía sí. Lo otro vas a tener que ganártelo.','Company, yes. The other part you will have to earn.'),('elyra','Bien. Al menos no va a ser una noche aburrida.','Fine. At least it will not be a dull evening.')],
  [('elyra','Hoy eliges tú. No pongas esa cara: no he dicho que no vaya a opinar.','You choose tonight. Do not look like that. I never said I would keep my opinions to myself.'),('sable','Eso sí que me habría preocupado.','Now that would have worried me.'),('elyra','¿Tan acostumbrada te tengo?','Have I really got you that used to me?'),('sable','A algunas cosas se les acaba encontrando el gusto. No te acostumbres a oírlo.','Some things grow on you. Do not get used to hearing me say it.')]],
 'childhood_friends':[
  [('dorian','No venía a pedirte nada. Solo quería sentarme un rato.','I was not going to ask you for anything. I just wanted to sit down for a while.'),('mira','Puedes sentarte sin presentar una justificación.','You can sit down without making a case for it.'),('dorian','Lo sé. Me salió solo.','I know. It just came out.'),('mira','Entonces déjalo ahí. ¿Quieres agua?','Then leave it there. Would you like some water?')],
  [('mira','Estás muy callado. No tienes que llenar el rato si no te apetece.','You are quiet. You do not have to fill the silence if you do not feel like it.'),('dorian','Eso intento. Me cuesta no parecer ocupado.','I am trying. It is hard not to look busy.'),('mira','Sentarse también cuenta. No hace falta ganarse cada descanso.','Sitting down counts too. You do not have to earn every break.'),('dorian','Lo dices como si fuera sencillo. Pero me voy a quedar.','You make it sound easy. But I am going to stay.')],
  [('dorian','Iba a ofrecerme a hacer algo, pero quizá basta con preguntarte cómo estás.','I was about to offer to do something, but perhaps I can just ask how you are.'),('mira','Puedes hacer las dos cosas. Solo no respondas tú por mí.','You can do both. Just do not answer for me.'),('dorian','Trato. Y después te cuento yo, sin la versión en la que todo va de maravilla.','Deal. Then I will tell you how I am, without the version where everything is wonderful.'),('mira','Esa me interesa más.','That is the version I am more interested in.')]]}

SOLO={
 'dorian':[
  ('dorian','¿Podemos quedarnos un momento? No estoy buscando otra cosa que hacer. Estoy intentando no hacerlo.','Can we stay for a moment? I am not looking for something else to do. I am trying not to.'),
  ('p','Puedo acompañarte en eso.','I can keep you company for that.'),
  ('dorian','Bien. Si empiezo a proponer recados, me recuerdas qué habíamos decidido.','Good. If I start suggesting errands, remind me what we agreed.')],
 'mira':[
  ('mira','Estoy decidiendo qué puede esperar hasta mañana. Esa parte también necesita práctica.','I am deciding what can wait until tomorrow. That takes practice too.'),
  ('p','¿Puedo ayudarte a elegir?','Can I help you choose?'),
  ('mira','Puedes escuchar primero. Las soluciones vienen después de enterarse del problema.','You can listen first. Solutions come after finding out what the problem is.')],
 'theron':[
  ('theron','Quería entender por qué aquí hacen las cosas de otro modo. Ahora tengo más preguntas que antes.','I wanted to understand why people do things differently here. Now I have more questions than before.'),
  ('p','¿Eso cuenta como avanzar?','Does that count as progress?'),
  ('theron','Si son preguntas mejores, sí. Si solo las hago más largas, te agradecería que me detuvieras.','If they are better questions, yes. If I am only making them longer, please stop me.')],
 'wren':[
  ('wren','Me gusta mirar cómo se organiza la gente cuando no necesita explicárselo a un visitante.','I like watching how people organize things when they are not explaining them to a visitor.'),
  ('p','¿Y qué has visto?','What have you noticed?'),
  ('wren','Todavía no lo sé bien. Estoy intentando no confundir lo primero que noto con una explicación de todo.','I am not sure yet. I am trying not to mistake the first thing I notice for an explanation of everything.')],
 'elyra':[
  ('elyra','Antes de preguntar: sí, quiero mirar un poco más. No todo tiene que servirnos para otra cosa.','Before you ask: yes, I want to look around a little longer. Not everything has to be useful for something else.'),
  ('p','No iba a preguntarte cuándo nos íbamos.','I was not going to ask when we were leaving.'),
  ('elyra','Bien. Entonces quizá podamos elegir algo que no sea la ruta más corta.','Good. Then perhaps we can choose something other than the shortest route.')],
 'sable':[
  ('sable','Estoy mirando por dónde pasaría si tuviera prisa. Es una costumbre, no una orden de marcharnos.','I am looking for the way I would take if I were in a hurry. It is a habit, not an order to leave.'),
  ('p','Podemos sentarnos sin perder de vista la salida.','We can sit down without losing sight of the exit.'),
  ('sable','Eso suena bastante mejor que decirme que deje de mirarla.','That sounds a lot better than telling me to stop looking at it.')]}

SPECIAL={
 'arena_advice':[
  ('sable','No mires solo el arma. Mira dónde va a apoyar el pie cuando termine el golpe.','Do not just watch the weapon. Watch where the foot will land when the strike is over.'),
  ('p','¿Para entrar en ese momento?','To move in then?'),
  ('sable','Para decidir si entras. Una abertura que no puedes alcanzar no es una invitación.','To decide whether to move in. An opening you cannot reach is not an invitation.'),
  ('sable','Y no confundas ganar una ronda con salir en condiciones de pelear la siguiente.','And do not confuse winning a round with being fit to fight the next one.')],
 'bar_conversation':[
  ('sable','Aquí puedes sentarte sin pedir un informe. Si quisiera seguir trabajando, habría elegido otra mesa.','You can sit down here without asking for a report. If I wanted to keep working, I would have picked another table.'),
  ('p','¿Y si solo quería hablar?','What if I just wanted to talk?'),
  ('sable','Entonces has mejorado muchísimo al presentar la solicitud.','Then you have got much better at making the request.'),
  ('_','Sable aparta un poco su vaso para hacer sitio. El gesto responde antes que la siguiente broma.','Sable moves her glass aside to make room. The gesture answers before her next joke does.')],
 'own_reading':[
  ('_','El cuaderno está abierto por una página con más correcciones que espacio libre.','The notebook is open to a page with more corrections than empty space.'),
  ('p','¿Puedo mirar, o estoy interrumpiendo?','May I look, or am I interrupting?')],
 'care_break':[
  ('mira','Ayudar no empieza por coger lo primero que encuentres en la mesa.','Helping does not start with picking up the first thing you see on the table.'),
  ('p','Primero pregunto. Esa parte la voy aprendiendo.','Ask first. I am getting that part.'),
  ('mira','Bien. Y si te digo que necesito un minuto, también es una respuesta. No un reto.','Good. And if I say I need a minute, that is an answer too. Not a challenge.')],
 'theatre_evening':[
  ('elyra','Me gusta esta parte: todavía no han empezado y cada uno cree saber qué va a ver.','I like this part. The show has not started, and everyone thinks they know what they are about to see.'),
  ('p','¿Tú también?','You too?'),
  ('elyra','Claro. Pero me reservo el derecho a fingir después que esperaba otra cosa.','Of course. But I reserve the right to pretend afterward that I expected something else.')],
 'guild_advice':[
  ('sable','Primero las condiciones, luego la paga. Un nombre vistoso no te dice cuánto tardaremos en volver.','Terms first, pay second. An impressive name will not tell us how long it will take to get back.'),
  ('p','¿Qué mirarías antes de aceptar?','What would you check before accepting?'),
  ('sable','Qué prometemos hacer, por dónde regresamos y con qué vamos a atender a un herido. El orgullo no sirve para vendar una herida.','What we are promising to do, how we get back, and what we have to treat an injury. You cannot patch a wound with pride.')]}
PROGRESS={
 'dorian':[('dorian','Gracias por quedarte. No tenía preparada una conversación brillante.','Thank you for staying. I did not have a brilliant conversation prepared.'),('dorian','Esto también está bien. No tengo que convertirlo en otra prueba.','This is all right too. I do not have to turn it into another test.')],
 'mira':[('mira','No me molesta que preguntes. Me importa poder contestarte de verdad.','I do not mind you asking. I want to be able to give you an honest answer.'),('mira','Hoy voy a aceptar ese rato de compañía sin llenarlo de tareas.','Today I am going to accept a little company without filling the time with tasks.')],
 'theron':[('theron','Si me ves fruncir el ceño, no significa que quiera estar solo. Puedes preguntar.','If you see me frowning, it does not mean I want to be alone. You can ask.'),('theron','Ya sabes distinguir cuándo estoy concentrado y cuándo necesito que me saquen de una frase.','You can tell now when I am concentrating and when I need rescuing from a sentence.')],
 'wren':[('wren','Se me hace más fácil preguntar cuando no tengo que fingir primero que lo entendí.','It is easier to ask when I do not have to pretend I understood first.'),('wren','Gracias por no responder siempre antes de que termine la pregunta. Me deja pensar contigo.','Thank you for not always answering before I finish the question. It lets me think with you.')],
 'elyra':[('elyra','Puedes decir que prefieres otra cosa. No he pedido un admirador por contrato.','You can say you would prefer something else. I did not hire an admirer.'),('elyra','Me gusta poder elegir compañía sin tener que hacer de anfitriona todo el rato.','I like choosing company without having to play host the whole time.')],
 'sable':[('sable','Puedes quedarte un poco más. Eso no significa que vaya a contártelo todo.','You can stay a little longer. That does not mean I am going to tell you everything.'),('sable','Hoy no hace falta que traigas un motivo. Ya me dirás si un día lo necesitas.','You do not need a reason today. You can tell me if you ever do.')]} 


def option_title(scene):
    es,en=TITLES[scene['context']]
    if len(scene['actors'])==1:
        name=scene['actors'][0].title()
        if not es.startswith(name+' ·'):es=name+' · '+es;en=name+' · '+en
    return es,en


def conversation(scene,tier,repeat=False,jobs=()):
    context=scene['context'];actors=scene['actors'];city=scene['city']
    if context not in TITLES or city not in CITY or not actors or set(actors)-set(PEOPLE):raise ValueError('Unknown urban scene')
    if repeat:
        person=actors[0]
        return [(person,'Podemos seguir aquí un rato. No hace falta volver a empezar la conversación.','We can stay here a little longer. We do not have to start the conversation over.')]
    lines=[('_',*CITY[city])]
    if context in PAIR:
        expected={'medical_notes':{'mira','wren'},'shared_reading':{'theron','wren'},'evening_company':{'elyra','sable'},'childhood_friends':{'dorian','mira'}}[context]
        if set(actors)!=expected:raise ValueError('Wrong pair for urban scene')
        lines+=PAIR[context][0 if tier==0 else 1 if tier<3 else 2]
    else:
        if len(actors)!=1:raise ValueError('Solo scene requires one actor')
        person=actors[0]
        if context=='own_reading':
            if person not in ('theron','wren'):raise ValueError('Reading voice mismatch')
            lines+=SPECIAL[context]
            lines.append((person,'Puedes mirar. Solo ten presente que una corrección no es una confesión de derrota.','You may look. Just remember that a correction is not an admission of defeat.') if person=='theron' else (person,'Puedes mirar. Me ayuda que alguien pregunte por qué anoté algo de cierta forma.','You may look. It helps when someone asks why I wrote something down a certain way.'))
        elif context in SPECIAL:
            required='sable' if context in ('arena_advice','bar_conversation','guild_advice') else 'mira' if context=='care_break' else 'elyra'
            if person!=required:raise ValueError('Contextual voice mismatch')
            lines+=SPECIAL[context]
        else:lines+=[('p',*LOCAL_TOPIC[city]),(person,*LOCAL_REPLY[person])]+SOLO[person]
        if context=='guild_advice':
            known=[mid for mid in jobs if mid in JOBS]
            if known:
                names_es='; '.join(JOBS[mid][0] for mid in known);names_en='; '.join(JOBS[mid][1] for mid in known)
                lines.append(('sable','De los avisos que Irene puede ofrecer ahora: '+names_es+'.','Of the contracts Irene can offer right now: '+names_en+'.'))
                if 'goblins' in known:lines.append(('sable','Empezaría por hablar del sendero. Piden diez goblins: mejor salir sabiendo que no será una sola pelea. Que sea el primer aviso no lo vuelve inofensivo.','I would start by asking about the trail. They want ten goblins, so we should leave knowing it will take more than one fight. Being the first notice does not make it harmless.'))
                else:lines.append(('sable','No voy a escoger por el tamaño de la recompensa. Leemos las condiciones con Irene y decidimos qué podemos cumplir.','I am not choosing by the size of the reward. We read the terms with Irene and decide what we can deliver.'))
            else:lines.append(('sable','No veo un encargo nuevo que pueda recomendarte ahora. Preguntemos a Irene por lo que ya aceptamos o lo que falta por cerrar; no voy a inventarte trabajo.','I do not see a new contract I can recommend right now. Let us ask Irene about anything we have already accepted or still need to close. I am not going to invent work for you.'))
        if tier>0:lines.append(PROGRESS[person][0 if tier<3 else 1])
    if any(speaker not in set(actors)|{'p','_'} for speaker,es,en in lines):raise ValueError('Offscreen companion speaks')
    return list(lines)
