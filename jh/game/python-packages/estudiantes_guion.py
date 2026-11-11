"""Bilingual authored implementation of the existing students' travel thread.
Scene details are revisable writing, not additional author-confirmed world lore.
"""
SCENES={
 'preparar':[
 ('_','Perrin mantiene una mano sobre el cuaderno mientras Lía extiende una lista de pasajes. No están mirando la misma página.','Perrin keeps a hand on his notebook while Lía unfolds a list of fares. They are not looking at the same page.'),
 ('perrin','Ya reuní para salir. No para recorrer el mundo entero; para empezar sin pedirte que pagues por nosotros.','I have enough to leave. Not enough to travel the whole world. Enough to start without asking you to pay our way.'),
 ('lia','También reservamos para comer. Lo anoté antes de que se gastara todo en otro cuaderno.','We set aside money for food, too. I wrote that down before he spent it on another notebook.'),
 ('perrin','Era papel resistente al agua.','It was water-resistant paper.'),
 ('lia','Entonces lo compartimos. Tú anotas lo que encuentras y yo lo que cuesta volver.','Then we share it. You write down what you find. I write down what it costs to get back.'),
 ('p','Eso suena más a un plan que competir por ver quién tiene razón.','That sounds more like a plan than a contest to see who is right.'),
 ('perrin','Sin un Don todavía puedo observar. Sólo tengo que aprender a escribir «no lo sé» sin sentir que desperdicié el día.','I can still observe without a Gift. I just have to learn to write “I don’t know” without feeling I wasted the day.'),
 ('lia','Y yo puedo querer ver una playa sin dejarlo solo con todas las cuentas.','And I can want to see a beach without leaving him to handle all the bills.'),
 ('_','Su primera parada acordada es Ballenar. La lista de pasajes sigue siendo asunto de ellos.','Their first agreed stop is Ballenar. Their fares remain their own responsibility.')],
 'playa':[
 ('_','Lía sostiene una esquina del cuaderno contra la brisa. Perrin ha dejado la última línea sin terminar.','Lía holds down a corner of the notebook against the breeze. Perrin has left the last line unfinished.'),
 ('lia','Antes de que lo diga: encontré una playa. Esa parte de la investigación está cerrada.','Before he says anything: I found a beach. That part of the research is settled.'),
 ('perrin','Yo encontré tres descripciones que podrían ser del mismo animal. No tres especies nuevas.','I found three descriptions that might be the same animal. Not three new species.'),
 ('p','¿Y cómo vas a saberlo?','How will you find out?'),
 ('perrin','Volviendo a mirar. Sin acercarme más de lo que pueda salir corriendo.','By looking again. Without getting so close that I can’t run away.'),
 ('lia','Esta última parte la puse yo. También propuse esperar aquí y observar sin perseguir nada.','That last part was mine. I also suggested staying here and watching instead of chasing anything.'),
 ('perrin','Tuve que tachar una página. Pero ahora sé por qué.','I had to cross out a page. But now I know why.'),
 ('p','Entonces sí aprendiste algo.','Then you did learn something.'),
 ('lia','Bien. Descanso de investigadores. No voy a llamarlo vacaciones delante de su cuaderno.','Good. Research break. I won’t call it a holiday in front of his notebook.')],
 'salidas':[
 ('_','En el muelle, Lía y Perrin comparan dos papeles. Sus nombres coinciden con la reserva; los destinos, no.','At the wharf, Lía and Perrin compare two slips. Their names match the bookings. The destinations do not.'),
 ('perrin','El mío dice Lumensia.','Mine says Lumensia.'),
 ('lia','El mío, Extenia. El horario que copiamos era de la fila de al lado.','Mine says Extenia. We copied the timetable from the next row.'),
 ('p','¿Podéis corregirlo?','Can you change them?'),
 ('lia','Ya preguntamos. Podemos seguir con estos pasajes. Cambiarlos nos dejaría sin dinero para volver.','We asked. We can use these tickets. Changing them would leave us without enough money to get back.'),
 ('perrin','Habíamos planeado ir juntos. No quiero fingir que me da igual.','We planned to go together. I don’t want to pretend I don’t mind.'),
 ('lia','A mí tampoco. Pero no tenemos que convertir el error en una despedida para siempre. Primero llegamos. Luego buscamos cómo avisarnos.','Neither do I. But we don’t have to turn a mistake into goodbye forever. First we get there. Then we work out how to get word to each other.'),
 ('p','Si veo a uno de vosotros, le contaré cómo está el otro.','If I see either of you, I’ll pass on news of the other.'),
 ('_','Anotan dónde buscarán alojamiento y se guardan los papeles por separado. No hay un reencuentro resuelto de antemano.','They write down where they intend to stay and put their tickets away separately. Their reunion has not already been arranged.')],
 'perrin_lum':[
 ('_','Perrin tiene dos columnas abiertas: lo que observó y lo que todavía necesita comprobar.','Perrin has two columns open: what he observed and what he still needs to check.'),
 ('perrin','Ahora me sobra espacio en la mesa. Pensé que iba a gustarme.','I have plenty of room at the table now. I thought I would like that.'),
 ('p','¿Has podido seguir con el cuaderno?','Have you been able to keep working on the notebook?'),
 ('perrin','Sí. No es lo mismo que tener a alguien que te pregunte si comiste antes de empezar otra página.','Yes. It isn’t the same as having someone ask if you ate before you start another page.'),
 ('perrin','Todavía quiero viajar. También quiero contárselo a ella, no sólo dejarlo escrito.','I still want to travel. I also want to tell her about it, not just write it down.')],
 'lia_ext':[
 ('_','Lía aparta sus cuentas para hacer sitio a otro plato. Después se da cuenta y vuelve a juntarlas.','Lía moves her accounts aside to make room for another plate. Then she notices and gathers them back up.'),
 ('lia','No me perdí por no saber leer. Copié una fila mal y no la comprobamos ninguno de los dos.','I didn’t get lost because I couldn’t read. I copied the wrong row, and neither of us checked it.'),
 ('p','No iba a decir eso.','I wasn’t going to say that.'),
 ('lia','Bien. Ya me lo dije yo suficientes veces.','Good. I’ve told myself often enough.'),
 ('lia','Todavía me gusta conocer lugares. Resulta que también me gustaba discutir con él sobre lo que estábamos viendo.','I still like seeing new places. It turns out I also liked arguing with him about what we were looking at.')],
 'repeat':[
 ('perrin','El cuaderno sigue aquí. No necesito convertir cada saludo en otra salida de viaje.','The notebook is still here. I don’t need to turn every greeting into another trip.'),
 ('lia','Podemos hablar un rato. Sin equivocarnos de barco otra vez.','We can talk for a while. Without mixing up our boats again.')]
}
def lineas(event,seen=(),english=False,pid=None):
 rows=list(SCENES[event])
 if event=='repeat' and pid:rows=[r for r in rows if r[0]==pid]
 if event=='perrin_lum':
  rows += [('p','Vi a Lía en Extenia. Está bien.','I saw Lía in Extenia. She’s all right.')] if 'lia_ext' in seen else [('p','Todavía no he vuelto a verla. No voy a inventarte una noticia.','I haven’t seen her again yet. I won’t make up news for you.')]
  rows += [('perrin','Gracias. Si la ves, dile que guardé la página de la playa.','Thank you. If you see her, tell her I kept the page from the beach.')]
 if event=='lia_ext':
  rows += [('p','Vi a Perrin en Lumensia. Sigue con el cuaderno.','I saw Perrin in Lumensia. He’s still working on the notebook.')] if 'perrin_lum' in seen else [('p','Todavía no he hablado con él. Si lo encuentro, le contaré que estás bien.','I haven’t spoken to him yet. If I find him, I’ll tell him you’re all right.')]
  rows += [('lia','Y que guarde la página de la playa. Quiero leer lo que acabó tachando.','And tell him to keep the page from the beach. I want to read what he ended up crossing out.')]
 return [(voice,row[2] if english else row[1]) for row in rows for voice in [row[0]]]
