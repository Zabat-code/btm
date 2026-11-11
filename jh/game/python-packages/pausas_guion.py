"""Travel pause scenes, no romance/cure/calendar or finished festival assertion."""
from pausas_viaje import participantes
BEACH={
 'dorian':[
 ('dorian','Iba a preguntar qué había que hacer. Ya sé. Esa era la idea.','I was about to ask what needed doing. I know. That was the point.'),
 ('dorian','Entonces me siento. Si me levanto a los dos minutos, no es que quiera irme.','Then I’ll sit. If I get up two minutes later, it doesn’t mean I want to leave.')],
 'mira':[
 ('mira','Hay unos pececillos pegados a las rocas. Iba a señalarlos y he pensado que enseguida acabaría organizando una excursión.','There are tiny fish by the rocks. I was going to point them out, then realised I’d end up organising an expedition.'),
 ('mira','Voy a mirar yo primero. Después, si quieren, vienen.','I’ll have a look first. You can join me afterwards if you like.')],
 'theron':[
 ('theron','Desde aquí no se ve el camino. Me cuesta acostumbrarme a que eso pueda ser una ventaja.','You can’t see the road from here. It’s hard to get used to that being an advantage.'),
 ('p','Podemos sentarnos mirando hacia el camino.','We can sit facing the road.'),
 ('theron','No. Quiero mirar el agua un rato.','No. I want to look at the water for a while.')],
 'wren':[
 ('wren','Ya estaba calculando cuánto iba a perder aquí. No han dicho nada. Lo sé.','I was already working out how much time I’d lose here. You haven’t said anything. I know.'),
 ('wren','No me den una tarea para justificar que me quede. Eso lo hago bastante bien yo sola.','Don’t give me a task to justify staying. I’m good enough at that on my own.')],
 'elyra':[
 ('_','Elyra traza una línea en la arena. No intenta corregirla cuando el agua borra la mitad.','Elyra draws a line in the sand. When the water wipes out half of it, she does not try to fix it.'),
 ('elyra','Pensé que me iba a molestar. Pero puedo dibujar otra. O dejarlo así.','I thought that would bother me. But I can draw another one. Or leave it like that.')],
 'sable':[
 ('sable','Iba a quedarme de pie. Así parecía que sólo estaba esperando.','I was going to stay standing. That way it would look like I was just waiting.'),
 ('sable','¿Me hacen un sitio?','Can you make some room?')]
}
DRAFT_IDEAS={
 'comida':('Una mesa compartida, sin concurso ni obligación de cocinar para todos.','A shared table, without a contest or anyone being made to cook for everyone.'),
 'juegos':('Juegos por turnos que permitan retirarse sin perder nada; sin apuestas forzadas.','Turn-taking games people can leave without losing anything; no compulsory bets.'),
 'paseo':('Un recorrido corto y un sitio donde sentarse; elegir ir no obliga a terminarlo.','A short walk with somewhere to sit; choosing to go does not mean having to finish it.')}

def lineas(event,selected,english=False,ralf_status='unknown',ralf_outing_known=False,repeat=False,idea=None):
    people=participantes(selected)
    rows=[]
    if event=='playa':
        rows=[('_','El grupo elige un punto de la orilla donde puede sentarse. Nadie tiene que entrar al agua.','The group chooses a spot on the shore to sit. Nobody has to go into the water.'),('p','Podemos quedarnos un rato sin decidir qué viene después.','We can stay for a while without deciding what comes next.')]
        for pid in people:
            if pid=='wren' and ralf_status=='dead':
                rows.extend([('wren','No quiero convertir esto en otra despedida. Si estoy callada, pueden quedarse.','I don’t want to turn this into another goodbye. If I’m quiet, you can still stay.'),('wren','No tienen que encontrar algo perfecto que decir.','You don’t have to find the perfect thing to say.')])
            elif pid=='wren' and ralf_status=='alive' and ralf_outing_known:
                rows.extend([('wren','Ralf me pidió pan para la próxima salida. No remedios. Pan.','Ralf asked me to bring bread on our next outing. Not medicine. Bread.'),('wren','Me vino bien que lo aclarara.','It helped that he made that clear.')])
            else:rows.extend(BEACH[pid])
        if 'mira' in people and 'wren' in people:
            rows.extend([('mira','Hay sitio junto a las rocas. También se ve bien desde aquí.','There’s room by the rocks. You can see just as well from here, too.'),('wren','Me quedo aquí. No es que no quiera ir contigo.','I’ll stay here. It’s not that I don’t want to go with you.'),('mira','Lo sé. Luego vuelvo.','I know. I’ll be back in a bit.')])
        rows.append(('_','Cuando recogen sus cosas, los asuntos pendientes siguen pendientes. El rato compartido no necesita convertirse en otra promesa.','When they pick up their things, the unfinished business is still unfinished. Their time together does not have to become another promise.'))
    elif event=='preparativos' and 'wren' in people:
        if repeat:
            rows=[('wren','Podemos cambiar el borrador. Todavía no se lo hemos anunciado a nadie.','We can change the draft. We haven’t announced it to anyone yet.')]
        else:
            rows=[('wren','No quiero que cualquier reunión acabe siendo otro turno de trabajo. Ni que nos pongan a todos a sonreír para demostrar que ya pasó lo peor.','I don’t want every gathering to turn into another shift. Or everyone being made to smile to prove the worst is over.'),('p','Podemos empezar por lo que no quieres que sea.','We can start with what you don’t want it to be.'),('wren','Y preguntar a los demás. No estoy diciendo que no quiera una fiesta.','And ask the others. I’m not saying I don’t want a celebration.'),('wren','Escribir una idea no es decidir por toda la aldea.','Writing down an idea isn’t deciding for the whole village.')]
        if ralf_status=='alive':rows.append(('wren','A Ralf le preguntaré qué le gustaría hacer. No le vamos a rellenar la tarde sin escucharlo.','I’ll ask Ralf what he’d like to do. We’re not filling his afternoon without listening to him.'))
        elif ralf_status=='dead':rows.append(('wren','Y no escriban su nombre para conseguir que vaya. Si quiero recordarlo allí, lo elegiré yo.','And don’t put his name on it to get me to go. If I want to remember him there, I’ll choose to.'))
        if idea in DRAFT_IDEAS:
            es,en=DRAFT_IDEAS[idea];rows.append(('p',es,en));rows.append(('wren','Así sí puedo llevarlo como una propuesta. No como un compromiso que ya hicimos por los demás.','That I can bring as a suggestion. Not as a commitment we’ve already made for everyone else.'))
        rows.append(('_','El borrador queda anotado, sin convocatoria, fecha o recinto definitivos. No significa que el festival ya se haya celebrado.','They write down the draft, without a final invitation, date or venue. It does not mean the festival has already taken place.'))
    return [(pid,en if english else es) for pid,es,en in rows]
