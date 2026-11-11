"""A26 first guard bank. New commissioned dialogue, finite variants, no rewards.
No new NPC IDs/names; do not use this slice as full 273-ID coverage.
"""
TITLES={'puesto':('El puesto y los relevos','The post and its relief shifts'),'comida':('Al terminar el turno','After the shift'),'thrain':('El trabajo de Thrain','Thrain’s work'),'arena':('Lo que se ve desde la puerta','What you see from the gate'),'cortesia':('El trato a quienes llegan','How he treats visitors'),'elyra':('Una invitación rechazada','A declined invitation')}
from npc_cotidianos_vecinos import TITLES as CIVIC_TITLES, lineas as civic_lineas
TITLES.update(CIVIC_TITLES)
from npc_cotidianos_puerto_ballenar import TITLES as PUERTO_BAL_TITLES, lineas as puerto_bal_lineas
TITLES.update(PUERTO_BAL_TITLES)
SIZES={topic:2 for topic in TITLES}
BANK={
'puesto':[
 [('p','¿Qué debería saber de este tramo?','What should I know about this stretch?'),('npc','Que una puerta y una muralla no se vigilan igual. Aquí miro quién viene de fuera; los de la puerta cuentan quién entra.','A gate and a wall aren’t guarded the same way. I watch who’s coming from outside; the gate guards count who goes in.'),('npc','Si ves un cierre, pregunta antes de buscar un hueco. Prefiero dar una explicación a perseguir una silueta.','If you see a closure, ask before you start looking for a gap. I’d rather explain it than chase a silhouette.')],
 [('p','¿Un relevo tranquilo?','A quiet change of shift?'),('npc','El bueno es el que recibe lo que pasó, no sólo el puesto. Si oigo algo raro lo dejo anotado para quien venga.','A good relief guard gets what happened, not just the post. If I hear anything strange, I write it down for whoever comes next.'),('p','Así no tienes que quedarte vigilando por dos.','So you don’t have to keep watch for two people.'),('npc','Exacto. Y quien sale puede salir de verdad.','Exactly. And the person leaving can actually leave.')]],
'comida':[
 [('p','¿Qué te espera cuando acabes?','What’s waiting for you when you finish?'),('npc','Si llego a tiempo a la taberna, algo caliente y pan que no lleve toda la tarde en el bolsillo.','If I reach the tavern in time, something hot and bread that hasn’t spent the whole afternoon in a pocket.'),('p','Lo tienes bastante pensado.','You’ve put some thought into this.'),('npc','La comida, sí. Lo que llegue antes del relevo prefiero no adivinarlo.','The food, yes. What arrives before my relief, I’d rather not guess.')],
 [('npc','Hoy me conformo con sentarme mientras como. Sin mirar por encima del plato hacia el camino.','Today I’d be happy to sit while I eat. Without looking over my plate towards the road.'),('p','¿No vas a pedir nada especial?','You’re not ordering anything special?'),('npc','Una mesa no se enfría cuando llegas tarde. Ya me parece buena elección.','A table doesn’t go cold if you arrive late. Sounds like a good choice to me.')]],
 'thrain':[
 [('p','¿Tratas con Thrain?','Do you deal with Thrain?'),('npc','Cuando toca revisar un cierre o una pieza. Mira dónde falla antes de preguntar quién la rompió.','When a fastening or a part needs checking. He looks at where it failed before asking who broke it.'),('p','¿Eso te gusta?','You like that?'),('npc','Me gusta que vuelva a cerrar. Discutir de culpables con la puerta abierta da corriente.','I like it closing again. Arguing about blame with the door open lets in a draught.')],
 [('npc','De Thrain me fío más cuando dice que algo no está listo.','I trust Thrain more when he says something isn’t ready.'),('p','¿Más que cuando dice que sí?','More than when he says it is?'),('npc','Decir que sí le vende una pieza. Decir que no le deja trabajo pendiente.','Saying yes sells him a piece. Saying no leaves him work to do.')]],
 'cortesia':[
 [('p','Apartas el paso antes de que te lo pidan.','You clear the way before anyone asks.'),('npc','Si estoy aquí de pie todo el turno, al menos puedo evitar que los demás tengan que detenerse.','If I’m standing here all shift, I can at least save everyone else from having to stop.')],
 [('p','¿Siempre tan atento con quienes llegan?','Are you always this attentive to visitors?'),('npc','Una entrada estrecha ya tiene bastante con las prisas. No necesita que además la ocupe yo.','A narrow entrance has enough trouble with people rushing. It doesn’t need me blocking it too.')]],
 'elyra':[
 [('npc','Una vez invité a Elyra a salir.','I once asked Elyra out.'),('p','¿Y qué dijo?','What did she say?'),('npc','No. Muy claro. No tuve que llegar a explicarle el plan.','No. Very clearly. I didn’t get as far as explaining the plan.'),('p','¿Y tú?','And you?'),('npc','Lo tomé como una respuesta, no como el comienzo de una negociación.','I took it as an answer, not the start of a negotiation.')],
 [('p','¿Volviste a insistir con aquella invitación?','Did you ask again about that invitation?'),('npc','No. Una respuesta no deja de serlo al día siguiente.','No. An answer doesn’t stop being an answer the next day.'),('p','Había quien habría buscado otra excusa.','Some people would have found another excuse.'),('npc','Prefiero poder saludarla sin obligarla a repetirse.','I’d rather be able to greet her without making her repeat herself.')]]
}
ARENA_ABSENT=[
 [('npc','Desde aquí veo entrar a los que creen que van a ganar. Cuando viene Sable, intento no estar calculando lo que me tocaría a mí contra ella.','From here I see people arrive convinced they’ll win. When Sable comes, I try not to work out how I’d fare against her.'),('p','No te he propuesto combatir.','I haven’t suggested a fight.'),('npc','Bien. Mantengamos esa parte de la conversación.','Good. Let’s keep that part of the conversation.')],
 [('npc','Hay público que pregunta quién va a perder. Yo pregunto si Sable está inscrita.','Some spectators ask who’s going to lose. I ask whether Sable has entered.'),('p','¿Por consejo profesional?','For professional reasons?'),('npc','Por tranquilidad personal. No se lo anuncies como una apuesta.','For my own peace of mind. Don’t announce it as a wager.')]]
ARENA_PRESENT=[
 [('npc','Bienvenidos. Sable, el paso está libre. ¿Venís a mirar?','Welcome. Sable, the way’s clear. Are you here to watch?'),('p','De momento.','For now.'),('npc','Entonces no os entretengo. Quien viene a observar también necesita ver la entrada.','Then I won’t keep you. People here to watch need a clear view of the entrance too.')],
 [('npc','Hoy hay bastante movimiento en la entrada. Procuraré que no os cierren el paso.','There’s plenty of traffic at the entrance today. I’ll try to keep people from blocking your way.'),('p','Podemos esperar un momento.','We can wait a moment.'),('npc','Gracias. Así nadie tendrá que abrirse sitio a empujones.','Thank you. Then nobody will need to push their way through.')]]
SHORTS={'puesto':('Sin novedad en mi puesto. Si cambia el paso, habrá aviso.','Nothing new at my post. If access changes, there’ll be a notice.'),'comida':('Hoy sigo esperando al relevo para comer tranquilo.','Today I’m still waiting for my relief so I can eat in peace.'),'thrain':('No tengo ninguna novedad del taller que añadir.','I have no further workshop news.'),'arena':('No tengo otra novedad de la entrada por ahora.','No further news from the entrance for now.'),'cortesia':('El paso sigue libre; no te retengo.','The way’s still clear. I won’t keep you.'),'elyra':('Ya te conté lo de la invitación. No hay otra historia detrás.','I told you about the invitation. There isn’t another story behind it.')}
def lineas(receipt,context,english=False):
    if receipt['topic'] in CIVIC_TITLES:return civic_lineas(receipt,context,english)
    if receipt['topic'] in PUERTO_BAL_TITLES:return puerto_bal_lineas(receipt,context,english)
    topic=receipt['topic'];variant=receipt['variant']
    if variant is None:return [('npc',SHORTS[topic][1 if english else 0])]
    active=tuple(context.get('active_two',()))[:2];responsive=set(context.get('responsive',active))
    rows=list((ARENA_PRESENT if 'sable' in active else ARENA_ABSENT)[variant]) if topic=='arena' else list(BANK[topic][variant])
    if topic=='cortesia':
        if 'mira' in active and 'mira' in responsive:rows.append(('npc','Mira, si vienes del trabajo, no hace falta que te quedes de pie esperando por mí.','Mira, if you’re coming off work, there’s no need to stand waiting on my account.'))
        if 'wren' in active and 'wren' in responsive:rows.append(('npc','Wren, te dejo sitio. No hace falta que lo pidas.','Wren, I’ll make room. You don’t need to ask.'))
        if 'mira' not in active and 'wren' not in active:rows.append(('npc','Pasa cuando quieras; estoy atento al otro lado.','Go ahead when you’re ready. I’m watching the other side.'))
    if topic=='elyra' and 'elyra' in active and 'elyra' in responsive:rows.append(('npc','Y está aquí: no voy a hablar de ti como si no pudieras oírme, Elyra. Ya entendí tu respuesta.','And she’s here: I’m not going to talk about you as though you can’t hear me, Elyra. I understood your answer.'))
    return [(voice,en if english else es) for voice,es,en in rows]
