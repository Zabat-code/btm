"""Luciana, Enzo, Marcelo: finite, revisable dialogue from active metadata.
Not new ratified canon. No paid service, quest reward, healing or music asset.
"""
TITLES={
 'luc_plantas':('Identificar antes de preparar','Identify it before preparing it'),
 'luc_jardin':('Plantas que no son remedios','Plants that aren’t remedies'),
 'luc_lorenzo':('Lo que trae Lorenzo','What Lorenzo brings'),
 'enz_mesas':('Atender esta sala','Looking after the room'),
 'enz_silencio':('Cuando baja el ruido','When the noise dies down'),
 'enz_cosme':('Escuchar a Cosme','Listening to Cosme'),
 'mar_archivo':('Copias y planos de uso','Copies and working plans'),
 'mar_lectura':('Leer sin hacer inventario','Reading without making an inventory'),
 'mar_luciana':('Lo que no se identifica','What we can’t identify'),
}
BANK={
 'luc_plantas':[
  [('p','¿Usas todo lo que te traen del jardín?','Do you use everything they bring from the garden?'),
   ('npc','No. Antes hay que saber qué es. Que una planta haya crecido a nuestro lado no significa que conozcamos sus efectos.','No. First we need to know what it is. Growing beside us doesn’t mean a plant’s effects are familiar.'),
   ('p','¿Y lo que no puedes identificar?','What about the plants you can’t identify?'),
   ('npc','Se queda fuera de los preparados. La incertidumbre no se arregla mezclándola con otra cosa.','They stay out of our preparations. You don’t fix uncertainty by mixing it with something else.')],
  [('npc','Si buscas un preparado, tenemos que hablar de lo que necesitas y de lo que realmente hay. Esta conversación no te entrega un frasco.','If you need a preparation, we have to discuss what you need and what we actually have. This conversation doesn’t hand you a bottle.'),
   ('p','¿No basta con señalar una hoja?','Pointing at a leaf isn’t enough?'),
   ('npc','Para admirarla, sí. Para decidir qué hacer con ella, no.','To admire it, yes. To decide what to do with it, no.')]],
 'luc_jardin':[
  [('p','¿Puedes mirar un jardín sin pensar en remedios?','Can you look at a garden without thinking about remedies?'),
   ('npc','Claro. Me gusta que haya plantas que no tengan que servirme para nada. No todo lo que crece necesita acabar en un frasco.','Of course. I like having plants that don’t have to be useful to me. Not everything that grows needs to end up in a bottle.'),
   ('p','No esperaba oírlo en una botica.','I didn’t expect to hear that in an apothecary.'),
   ('npc','Precisamente aquí conviene recordarlo.','This is exactly where it’s worth remembering.')],
  [('npc','Compartir el jardín no nos obliga a darle el mismo uso a cada rincón.','Sharing a garden doesn’t mean every corner has to serve the same purpose.'),
   ('p','¿También dejas algo sin clasificar?','Do you leave anything unclassified?'),
   ('npc','Puedo no saber todavía su nombre y disfrutar de verlo. Lo que no puedo es vender esa ignorancia como una certeza.','I can enjoy looking at something before I know its name. What I can’t do is sell that ignorance as certainty.')]],
 'luc_lorenzo':[
  [('p','¿Qué le pides a Lorenzo cuando trae plantas?','What do you ask Lorenzo when he brings plants?'),
   ('npc','Que no se pierda la identificación por el camino. Si llega algo que no reconocemos, no le inventamos una utilidad para aprovechar el viaje.','Not to let the identification get lost along the way. If something arrives that we don’t recognise, we don’t invent a use for it just to make the trip worthwhile.'),
   ('p','¿Aunque parezca una oportunidad perdida?','Even if it looks like a missed opportunity?'),
   ('npc','Prefiero perder una ocasión que fingir que sé lo que he recibido.','I’d rather miss an opportunity than pretend I know what I’ve been given.')],
  [('npc','Lorenzo trabaja con plantas vivas; yo necesito saber cuáles puedo utilizar. Son trabajos que se ayudan, no el mismo trabajo.','Lorenzo works with living plants. I need to know which ones I can use. The jobs help each other, but they aren’t the same job.'),
   ('p','¿Quién tiene la última palabra?','Who gets the last word?'),
   ('npc','Si la pregunta es sobre algo que no sé, primero tengo que hacer otra pregunta.','If the question is about something I don’t know, I need to ask another question first.')]],
 'enz_mesas':[
  [('p','¿Cómo sabes qué mesa necesita que te acerques?','How do you know which table needs you?'),
   ('npc','Miro antes de interrumpir. No todo el que deja de hablar está esperando que yo llene el silencio.','I look before interrupting. Not everyone who stops talking is waiting for me to fill the silence.'),
   ('p','¿Y si necesitan algo?','What if they need something?'),
   ('npc','Pueden pedírmelo. Procuro estar disponible sin sentarme a dirigirles la conversación.','They can ask. I try to be available without sitting down to conduct their conversation.')],
  [('npc','Una mesa pequeña tiene una ventaja: se puede hablar sin hacer una declaración a todo el salón.','A small table has an advantage: you can talk without making a declaration to the whole room.'),
   ('p','¿La reservas para alguien?','Do you reserve it for someone?'),
   ('npc','No por esta charla. Primero habría que comprobar quién la está usando y qué se ha acordado.','Not through this chat. We’d first need to check who’s using it and what’s been agreed.')]],
 'enz_silencio':[
  [('p','¿Te gusta la taberna cuando se queda callada?','Do you like the tavern when it goes quiet?'),
   ('npc','Después de tanto ruido, sí. No necesito pedir otra canción para demostrar que la noche salió bien.','After that much noise, yes. I don’t need to ask for another song to prove the evening went well.'),
   ('p','Debe de parecer otro sitio.','It must feel like a different place.'),
   ('npc','El mismo, pero puedo oír una silla sin buscar enseguida quién necesita algo.','The same place, but I can hear a chair move without immediately wondering who needs something.')],
  [('npc','A veces me quedo un momento sin ordenar la última mesa. Sólo para no convertir el final del turno en otra carrera.','Sometimes I leave the last table for a moment. Just so the end of my shift doesn’t become another race.'),
   ('p','¿Y no te cuesta verla así?','Doesn’t it bother you, leaving it like that?'),
   ('npc','Un momento puedo soportarlo. Luego la mesa sigue siendo una mesa, no un reproche.','I can stand it for a moment. Afterwards it’s still a table, not a reproach.')]],
 'enz_cosme':[
  [('p','¿Qué te gustaría pedirle a Cosme?','What would you like to request from Cosme?'),
   ('npc','Me gustaría oír una de las que interrumpe. Pero decirlo no me da derecho a anunciarla por él.','I’d like to hear one of the pieces he keeps interrupting. Saying so doesn’t give me the right to announce it for him.'),
   ('p','¿No vas a insistir?','You won’t push him?'),
   ('npc','Puedo ofrecer una mesa que escuche. No voy a llenarla de expectativas antes de que él diga que sí.','I can offer a table that will listen. I won’t fill it with expectations before he says yes.')],
  [('npc','Cosme empieza por lo que le piden. A veces intento preguntarle qué quería tocar él antes de recibir la primera petición.','Cosme starts with the requests. Sometimes I try asking what he wanted to play before the first one came in.'),
   ('p','¿Te responde?','Does he answer?'),
   ('npc','La respuesta es suya. No te la voy a fabricar para que esta charla tenga un final más redondo.','That’s his answer to give. I won’t invent one to give this conversation a neater ending.')]],
 'mar_archivo':[
  [('p','¿Por qué separas esas copias?','Why do you keep those copies separate?'),
   ('npc','Una copia histórica puede conservar un error. Un plano que alguien va a utilizar necesita que sepamos qué está confirmado.','A historical copy may preserve a mistake. A plan someone is about to use needs to show what’s been confirmed.'),
   ('p','¿No corriges las dos?','Don’t you correct both?'),
   ('npc','No borro lo que decía una fuente para fingir que siempre dijo lo correcto. Anoto la diferencia.','I don’t erase what a source said to pretend it was right all along. I note the difference.')],
  [('npc','Si falta un nombre, pregunto antes de completarlo. Un hueco visible resulta menos engañoso que una respuesta inventada.','If a name is missing, I ask before filling it in. A visible gap is less misleading than an invented answer.'),
   ('p','¿Aunque el documento quede incompleto?','Even if the document stays incomplete?'),
   ('npc','Así quien venga después sabe dónde tiene que seguir trabajando.','Then whoever comes next knows where there’s still work to do.')]],
 'mar_lectura':[
  [('p','¿Te quedan ganas de leer al terminar?','Do you still feel like reading when you finish work?'),
   ('npc','Sí, cuando puedo seguir una curiosidad sin convertirla enseguida en un inventario. Leer no tiene por qué ser otra tarea que entregar.','Yes, when I can follow my curiosity without immediately turning it into an inventory. Reading needn’t be another assignment to hand in.'),
   ('p','¿También puedes dejar algo a medias?','Can you leave something unfinished too?'),
   ('npc','En mi rato libre, sí. El marcador conserva el sitio sin que yo tenga que vigilarlo.','In my own time, yes. The bookmark keeps my place without me having to watch it.')],
  [('npc','Hay páginas que me gusta releer sin corregir una sola palabra. Descansa bastante la mano.','There are pages I enjoy rereading without correcting a single word. It gives my hand a rest.'),
   ('p','¿Y la cabeza?','What about your head?'),
   ('npc','Todavía encuentra preguntas. Procuro no exigirles respuesta a todas antes de cerrar el libro.','It still finds questions. I try not to demand answers to all of them before closing the book.')]],
 'mar_luciana':[
  [('p','Luciana no prepara plantas que no identifica.','Luciana won’t use plants she can’t identify.'),
   ('npc','Entiendo el criterio, aunque yo no sea boticario. Aquí una palabra parecida tampoco demuestra que se trate de la misma persona.','I understand the principle, though I’m no apothecary. A similar word doesn’t prove we’re dealing with the same person here either.'),
   ('p','¿Se parecen tanto tus papeles a sus frascos?','Are your papers that much like her bottles?'),
   ('npc','Sólo en esa precaución. No voy a mezclar los oficios para que la comparación me quede bonita.','Only in that precaution. I won’t muddle our trades just to make a prettier comparison.')],
  [('npc','Si Luciana deja algo sin usar porque no lo conoce, no lo llamaría trabajo perdido.','If Luciana leaves something unused because she can’t identify it, I wouldn’t call that wasted work.'),
   ('p','¿Y un dato que tú no puedes confirmar?','What about a fact you can’t confirm?'),
   ('npc','Lo marco como pendiente. No lo convierto en cierto para poder cerrar una carpeta.','I mark it as pending. I don’t make it true just so I can close a folder.')]],
}
FINISHED=[
 [('p','¿Volviste a pedirle a Cosme aquella canción?','Did you ask Cosme for that song again?'),
  ('npc','Ahora podemos hablar de cuándo quiere repetirla, no de cómo obligarlo a terminar. Prefiero esa conversación.','Now we can discuss when he wants to play it again, not how to force him to finish. I prefer that conversation.'),
  ('p','¿La anotas sin más?','Do you just put it on the list?'),
  ('npc','Le pregunto. Haberla terminado no le quitó el derecho a elegir la siguiente noche.','I ask him. Finishing it didn’t take away his right to choose the next evening.')],
 [('npc','Cosme llegó al final sin cambiar de canción. No necesito convertir cada noche en una prueba para asegurarme de que sigue pudiendo hacerlo.','Cosme reached the end without changing songs. I don’t need to turn every evening into a test to make sure he can still do it.'),
  ('p','¿Y si vuelve a atascarse?','What if he gets stuck again?'),
  ('npc','Le dejamos practicar sin tratarlo como si hubiera borrado lo que ya consiguió.','We let him practise without treating it as if it erased what he’s already achieved.')],
]
SHORTS={
 'luc_plantas':('Lo que no identificamos sigue fuera de los preparados.','What we can’t identify stays out of our preparations.'),
 'luc_jardin':('El jardín también puede quedarse en jardín.','The garden can stay a garden too.'),
 'luc_lorenzo':('Si falta una identificación, se pregunta; hoy no tengo otra novedad de Lorenzo.','If an identification is missing, we ask. No further news about Lorenzo today.'),
 'enz_mesas':('Puedo atenderte sin convertir esta charla en una reserva.','I can help you without turning this chat into a reservation.'),
 'enz_silencio':('Hoy me basta con dejar un poco de silencio.','Today I’m happy to leave a little silence.'),
 'enz_cosme':('Lo que Cosme quiera tocar después tendrá que decirlo él.','Cosme will have to say what he wants to play next.'),
 'mar_archivo':('Un dato pendiente sigue señalado como pendiente.','A pending fact stays marked as pending.'),
 'mar_lectura':('Tengo una página esperando; no otra historia nueva que contarte hoy.','I have a page waiting, but no further story to tell you today.'),
 'mar_luciana':('En eso coincidimos: preguntar antes de dar algo por cierto.','We agree on that: ask before treating something as certain.'),
}
def lineas(receipt,context,english=False):
    topic=receipt['topic'];variant=receipt['variant']
    if variant is None:return [('npc',SHORTS[topic][1 if english else 0])]
    branch=receipt.get('variant_context')
    if branch is None:branch='finished' if 'LUM-02' in context.get('completed_stories',()) else 'draft'
    rows=FINISHED[variant] if topic=='enz_cosme' and branch=='finished' else BANK[topic][variant]
    return [(voice,en if english else es) for voice,es,en in rows]
