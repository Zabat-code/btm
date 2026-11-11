"""Finite Lumensia daily dialogue. Based on active proposal-v2 metadata/arcs.
Added wording is revisable implementation, NOT newly ratified author canon.
No quest advancement, free goods, booking, remedy instruction or ghost speakers.
"""
TITLES={
 'fed_etiquetas':('El trabajo entre frascos','Working among the bottles'),
 'fed_letra':('Una letra que se entienda','Handwriting people can read'),
 'fed_luciana':('Aprender con Luciana','Learning from Luciana'),
 'cos_oficio':('Tocar en una taberna','Playing in a tavern'),
 'cos_ensayo':('El ensayo de hoy','Today’s practice'),
 'cos_enzo':('La mesa pequeña de Enzo','Enzo’s small table'),
 'pru_casa':('Lo que ofrece la casa','What the house can offer'),
 'pru_descanso':('Cuando termina tu turno','When your shift ends'),
 'pru_agata':('Escuchar a los huéspedes','Listening to the guests'),
}
BANK={
 'fed_etiquetas':[
  [('p','¿Qué estás comprobando?','What are you checking?'),
   ('npc','Que la etiqueta siga al frasco correcto. Parece una tarea pequeña hasta que alguien tiene que confiar en ella.','That the label stays with the right bottle. It seems like a small job until someone has to rely on it.'),
   ('p','¿Y si hay una duda?','What if you’re not sure?'),
   ('npc','Aparto el frasco y pregunto. Adivinar deprisa no cuenta como terminar.','I set the bottle aside and ask. A quick guess doesn’t count as finishing.')],
  [('npc','Hoy reviso los nombres antes de ordenar. Una fila muy bonita no arregla una etiqueta equivocada.','Today I’m checking the names before I sort anything. A neat row won’t fix a wrong label.'),
   ('p','¿El orden viene después?','So the tidying comes afterwards?'),
   ('npc','Después de saber qué estoy ordenando. Me ahorra tener que empezar dos veces.','After I know what I’m tidying. It saves me starting twice.')]],
 'fed_letra':[
  [('p','¿Siempre escribes tan despacio?','Do you always write that slowly?'),
   ('npc','Cuando otra persona va a leerlo, sí. Para mis notas puedo descifrarme; no voy a exigirle lo mismo a todo el mundo.','When someone else has to read it, yes. I can decipher my own notes. I shouldn’t expect everyone else to do the same.'),
   ('p','No parece una letra tan mala.','Your handwriting doesn’t look that bad.'),
   ('npc','Mientras no parezca dos palabras distintas, me sirve.','As long as it doesn’t look like two different words, it’ll do.')],
  [('npc','He descubierto una ventaja de no escribir con adornos: se nota enseguida cuando falta una letra.','I’ve found an advantage to plain handwriting: you notice a missing letter straight away.'),
   ('p','¿Nunca te apetece hacer algo más vistoso?','Don’t you ever want to make it look fancier?'),
   ('npc','En una hoja para mí, quizá. En ésta prefiero que nadie tenga que preguntarlo dos veces.','On a page of my own, perhaps. On this one, I’d rather nobody had to ask twice.')]],
 'fed_luciana':[
  [('p','¿Qué te hace repetir Luciana?','What does Luciana make you repeat?'),
   ('npc','Que una hoja tenga buen aspecto no me dice qué es. Si no sé identificarla, no la convierto en un preparado por entusiasmo.','A leaf looking healthy doesn’t tell me what it is. If I can’t identify it, enthusiasm won’t turn it into something we should prepare.'),
   ('p','No suena a una lección que se termine pronto.','That doesn’t sound like a lesson you finish quickly.'),
   ('npc','Por eso sigo preguntando. Ser aprendiz no me obliga a fingir que ya sé.','That’s why I keep asking. Being an apprentice doesn’t mean pretending I already know.')],
  [('npc','Cuando Luciana revisa una etiqueta, intento no adelantarle lo que quería escribir.','When Luciana checks a label, I try not to tell her what I meant to write.'),
   ('p','¿Para que la lea como cualquiera?','So she reads it like anyone else would?'),
   ('npc','Exacto. Si necesita mi explicación al lado, todavía le falta algo al papel.','Exactly. If it needs me standing beside it to explain, the page still needs work.')]],
 'cos_oficio':[
  [('p','¿Cómo eliges qué tocar con todo este ruido?','How do you choose what to play over all this noise?'),
   ('npc','Escuchando primero. Una mesa que quiere conversar no me ha pedido que la venza a volumen.','By listening first. A table trying to have a conversation hasn’t asked me to beat it on volume.'),
   ('p','¿Y las peticiones?','What about requests?'),
   ('npc','Las oigo. Que pueda tocar una canción no quiere decir que deba repetirla hasta echar a quien la pidió.','I listen to those too. Being able to play a song doesn’t mean repeating it until the person who asked for it leaves.')],
  [('npc','Hay noches en que el trabajo consiste en dejar de tocar a tiempo.','Some nights the job is knowing when to stop playing.'),
   ('p','No es lo primero que esperaba oír de un músico.','Not the first thing I expected a musician to say.'),
   ('npc','También arreglo instrumentos. Aprendes a distinguir un silencio de algo que se ha roto.','I repair instruments too. You learn the difference between a silence and something breaking.')]],
 'cos_ensayo':[
  [('p','¿Qué estás ensayando?','What are you practising?'),
   ('npc','Un fragmento mío. Puedo tocarlo despacio sin prometer un estreno esta noche.','A piece of my own. I can play a passage slowly without promising a premiere tonight.'),
   ('p','No hace falta que lo prometas.','You don’t have to promise.'),
   ('npc','Bien. Bastante me cuesta no buscar una cuerda que revisar cuando llego a la parte nueva.','Good. It’s hard enough not to find a string to check whenever I reach the new part.')],
  [('npc','Hoy repito el compás que suelo saltarme. Una repetición útil, para variar.','Today I’m repeating the bar I usually skip. A useful repetition, for a change.'),
   ('p','¿Te vas a dejar llegar al siguiente?','Will you let yourself reach the next one?'),
   ('npc','Voy a intentarlo sin anunciar el resultado antes.','I’ll try, without announcing the result in advance.')]],
 'cos_enzo':[
  [('p','Enzo te deja un rincón bastante tranquilo.','Enzo leaves you a fairly quiet corner.'),
   ('npc','La mesa pequeña permite escuchar sin que todo el salón tenga que callarse. Es una diferencia que agradezco.','The small table lets people listen without making the whole room go quiet. I appreciate the difference.'),
   ('p','¿Te pregunta qué vas a tocar?','Does he ask what you’re going to play?'),
   ('npc','Pregunta. No me rellena la respuesta.','He asks. He doesn’t answer for me.')],
  [('npc','Si ves a Enzo acercarse a una mesa mientras toco, no siempre viene a pedirme otra.','If you see Enzo approach a table while I’m playing, he isn’t always asking for another song.'),
   ('p','¿A veces sólo está trabajando?','Sometimes he’s just doing his job?'),
   ('npc','Eso. La taberna no deja de ser una taberna porque yo tenga un final muy importante entre manos.','Exactly. The tavern doesn’t stop being a tavern because I’m working towards a terribly important ending.')]],
 'pru_casa':[
  [('p','¿Cómo compruebo si hay sitio?','How do I check whether there’s room?'),
   ('npc','Preguntando por lo que está libre, no por lo que yo quisiera poder ofrecerte. Una bienvenida no es una reserva.','Ask what’s free, not what I wish I could offer. A welcome isn’t a reservation.'),
   ('p','Entonces confirmamos antes de traer las cosas.','Then we confirm before bringing our things.'),
   ('npc','Me harías un favor. Y a quien ya está descansando también.','You’d be doing me a favour. And whoever’s already resting, too.')],
  [('npc','Si buscas descanso, primero comprobamos el sitio y lo que se ha acordado. No se aparta una cama por haber charlado conmigo.','If you need to rest, we first check the space and what’s been agreed. Having a chat with me doesn’t set a bed aside.'),
   ('p','¿Tan fácil es entenderse mal?','Is it that easy to misunderstand?'),
   ('npc','Cuando alguien oye lo que necesita oír y yo no termino la frase, facilísimo.','When someone hears what they need to hear and I don’t finish my sentence, very easy.')]],
 'pru_descanso':[
  [('p','¿Y tú cuándo descansas?','When do you get to rest?'),
   ('npc','Cuando consigo dejar de contar las peticiones como si todas fueran una obligación mía. Todavía estoy aprendiendo a parar.','When I manage to stop counting every request as my own responsibility. I’m still learning when to stop.'),
   ('p','También necesitas un sitio.','You need a place of your own too.'),
   ('npc','Lo sé. Es curioso lo fácil que se me olvida al buscar sitio para otro.','I know. It’s strange how easily I forget while finding room for someone else.')],
  [('npc','A veces necesito sentarme antes de responder. No para que la respuesta suene más amable: para saber qué puedo hacer de verdad.','Sometimes I need to sit down before answering. Not to make the answer sound kinder, but to work out what I can actually do.'),
   ('p','Puedes tomarte ese momento.','You can take that moment.'),
   ('npc','Entonces empezaré por no llenarlo de otra promesa.','Then I’ll start by not filling it with another promise.')]],
 'pru_agata':[
  [('p','¿Conoces bien a quienes se alojan aquí?','Do you know your guests well?'),
   ('npc','Recuerdo algunas cosas. Ágata, por ejemplo, puede decirte por sí misma qué habitación esperaba. Mi lista no habla por ella.','I remember a few things. Ágata, for instance, can tell you herself which room she expected. My list doesn’t speak for her.'),
   ('p','¿Y si alguien quiere compartir?','What if someone wants to share?'),
   ('npc','Se pregunta a las dos personas. Una sola respuesta no hace dos acuerdos.','You ask both people. One answer doesn’t make two agreements.')],
  [('npc','Puedo presentarte a un huésped si quiere conversar. No voy a contarte su viaje mientras está al otro lado de una puerta.','I can introduce you to a guest if they want to talk. I won’t tell you about their travels while they’re behind a door.'),
   ('p','Entonces pregunto primero.','Then I’ll ask first.'),
   ('npc','Así la bienvenida sigue siendo una invitación, no una obligación.','That way, a welcome stays an invitation, not an obligation.')]],
}
FINISHED={
 'cos_ensayo':[
  [('p','¿Qué toca ensayar después de llegar al final?','What do you practise after reaching the end?'),
   ('npc','El compás que me cuesta. Terminar una canción no me volvió infalible; sólo dejó de ser una excusa para esconderla.','The bar I struggle with. Finishing a song didn’t make me flawless. It just stopped being an excuse to hide it.'),
   ('p','Ahora puedes decidir qué corregir.','Now you can decide what to improve.'),
   ('npc','Sin cambiar de canción en mitad de la respuesta.','Without changing songs halfway through the answer.')],
  [('npc','Hoy puedo repetir una parte porque quiero practicarla, no porque me niegue a llegar al final.','Today I can repeat a passage because I want to practise, not because I refuse to reach the end.'),
   ('p','Desde aquí se parece bastante.','From here, it looks much the same.'),
   ('npc','Lo sé. Por eso no voy a pedirte que aplaudas cada intento.','I know. That’s why I won’t ask you to applaud every attempt.')]],
 'pru_descanso':[
  [('p','¿Te has reservado tiempo para descansar?','Have you set some time aside to rest?'),
   ('npc','Esta vez no he ofrecido mi cama para tapar una equivocación. Parece poca cosa, pero esta noche podré acostarme en ella.','This time I haven’t offered my bed to cover a mistake. It sounds like a small thing, but tonight I’ll be able to sleep in it.'),
   ('p','No suena tan pequeño.','It doesn’t sound that small.'),
   ('npc','A mí tampoco, cuando lo digo sin pedir perdón al final.','Not to me either, when I say it without apologising afterwards.')],
  [('npc','He dejado de contar mi descanso como si fuera una habitación sobrante.','I’ve stopped treating my own rest like a spare room.'),
   ('p','¿Y si vuelve a faltar sitio?','What if you run out of room again?'),
   ('npc','Diré lo que hay y preguntaré qué acepta cada uno. El banco no será mi respuesta automática.','I’ll say what’s available and ask what each person agrees to. Sleeping on the bench won’t be my automatic answer.')]],
 'pru_agata':[
  [('npc','Después de lo de las reservas, prefiero comprobar con Ágata lo que entendió antes de darlo por acordado.','After the reservation mix-up, I’d rather check what Ágata understood before calling it agreed.'),
   ('p','¿Aunque tardes algo más?','Even if it takes a little longer?'),
   ('npc','He comprobado cuánto tarda arreglarlo cuando no lo hago.','I’ve seen how long it takes to put things right when I don’t.')],
  [('p','¿Hay algo distinto al recibir a los huéspedes?','Is anything different when you welcome guests now?'),
   ('npc','Les digo qué puedo ofrecer. Después escucho la respuesta entera. Parece el mismo trabajo, pero duermo mejor.','I tell them what I can offer. Then I listen to the whole answer. It looks like the same job, but I sleep better.'),
   ('p','Y nadie tiene que aceptar por compromiso.','And nobody has to accept out of obligation.'),
   ('npc','Eso intento. Una solución no mejora porque cueste decirle que no.','That’s what I’m trying for. A solution isn’t better because it’s hard to turn down.')]],
}
SHORTS={
 'fed_etiquetas':('Por aquí sigo comprobando nombres; si hay una duda, la preguntamos.','Still checking names here. If there’s a doubt, we ask.'),
 'fed_letra':('Hoy no tengo otra historia de mi letra. Al menos se entiende la etiqueta.','No more handwriting stories today. At least the label is readable.'),
 'fed_luciana':('Sigo aprendiendo; no tengo una novedad de Luciana que añadir.','I’m still learning. No further news about Luciana.'),
 'cos_oficio':('Ahora escucharé un poco la sala antes de elegir otra.','I’ll listen to the room a little before choosing another.'),
 'cos_ensayo':('Sigo practicando. Si quieres otra charla larga, hoy no tengo una nueva de este ensayo.','Still practising. I don’t have another long story about this practice session today.'),
 'cos_enzo':('Dejo que Enzo atienda sus mesas; no tengo otra historia suya que contar.','I’ll let Enzo see to his tables. No further stories about him from me.'),
 'pru_casa':('Lo que se acuerde se confirma; esta charla no aparta una cama.','Whatever we agree needs confirming. This chat doesn’t set a bed aside.'),
 'pru_descanso':('Ahora intentaré tomarme ese descanso.','Now I’ll try to take that rest.'),
 'pru_agata':('Lo que quiera contar Ágata, se lo dejamos a ella.','We’ll leave what Ágata wants to share to Ágata.'),
}
def _lineas_lumensia_base(receipt,context,english=False):
    topic=receipt['topic'];variant=receipt['variant']
    if variant is None:return [('npc',SHORTS[topic][1 if english else 0])]
    branch=receipt.get('variant_context')
    if branch is None:
        done=set(context.get('completed_stories',()))
        branch='finished' if topic=='cos_ensayo' and 'LUM-02' in done else 'settled' if topic in ('pru_descanso','pru_agata') and 'LUM-04' in done else 'default'
    bank=FINISHED if branch in ('finished','settled') and topic in FINISHED else BANK
    return [(voice,en if english else es) for voice,es,en in bank[topic][variant]]

# Next finite bank, same shared protocol; keep previous function and receipts intact.
from npc_cotidianos_oficios import TITLES as OFICIOS_TITLES, lineas as oficios_lineas
TITLES.update(OFICIOS_TITLES)
from npc_cotidianos_ballenar import TITLES as BALLENAR_TITLES, lineas as ballenar_lineas
TITLES.update(BALLENAR_TITLES)
from npc_cotidianos_oficios_ballenar import TITLES as BAL_OFICIOS_TITLES, lineas as bal_oficios_lineas
TITLES.update(BAL_OFICIOS_TITLES)
def lineas(receipt,context,english=False):
    if receipt['topic'] in BAL_OFICIOS_TITLES:return bal_oficios_lineas(receipt,context,english)
    if receipt['topic'] in BALLENAR_TITLES:return ballenar_lineas(receipt,context,english)
    if receipt['topic'] in OFICIOS_TITLES:return oficios_lineas(receipt,context,english)
    return _lineas_lumensia_base(receipt,context,english)
