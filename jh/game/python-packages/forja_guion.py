"""A25b new dialogue candidate, not additional historical canon.
No presumed partner, companion reply, village death or future revelation.
"""
TITLES={'pulso':('Pedirle ayuda para practicar','Ask him to help you practise'),'carga':('Pedir consejo sin decidir por otros','Ask for advice without deciding for others'),'oficio':('Trabajar un rato a su lado','Work alongside him for a while')}
SCENES={
'pulso':[
('_','Bram aparta un trozo de metal sin terminar y deja libre una esquina del banco.','Bram moves an unfinished piece of metal aside, clearing a corner of the bench.'),
('p','Cuando me miran mientras hago algo, intento acabar antes.','When people watch me do something, I try to finish faster.'),
('bram','Se nota.','It shows.'),
('p','Podrías disimular un poco.','You could at least pretend it doesn’t.'),
('_','Bram coloca una planchuela sin filo sobre el banco y señala dos marcas trazadas en ella.','Bram sets a blunt practice plate on the bench and points to two marks drawn on it.'),
('bram','Mira las dos marcas. Dime cuál está fuera.','Look at those two marks. Tell me which one is off.'),
('p','La derecha.','The one on the right.'),
('bram','Entonces no golpees todavía.','Then don’t strike yet.'),
('_','[player_name!q] vuelve a comprobar la medida. Bram espera sin corregirla por él.','[player_name!q] checks the measurement again. Bram waits instead of correcting it for him.'),
('p','¿Y si el error ya está hecho?','What if I’ve already made the mistake?'),
('bram','Primero lo ves. Después decides qué puedes salvar. Dar otro golpe no borra el anterior.','First you notice it. Then you work out what can be saved. Another blow won’t erase the last one.'),
('p','No estabas hablando sólo del metal.','You weren’t only talking about the metal.'),
('bram','Ahora sí. La marca sigue fuera.','I am now. That mark’s still off.'),
('_','[player_name!q] corrige la medida. Esta vez termina más despacio. Bram recoge la pieza sólo cuando él se aparta.','[player_name!q] corrects the measurement. This time he finishes more slowly. Bram only picks up the piece after he steps back.')],
'carga':[
('_','Bram retira de un asiento lo que estaba clasificando. No pregunta de inmediato qué ha ocurrido.','Bram clears the things he was sorting off a seat. He doesn’t immediately ask what happened.'),
('p','Si alguien decide seguirme, ¿cómo sé que no lo estoy llevando a algo que no entiende?','If someone chooses to follow me, how do I know I’m not leading them into something they don’t understand?'),
('bram','¿Se lo has contado?','Have you told them?'),
('p','Lo que sé. No siempre sé suficiente.','What I know. I don’t always know enough.'),
('bram','Eso también se dice.','Then say that too.'),
('p','Pensaba que pedirte consejo iba a ser más cómodo.','I thought asking you for advice would make this easier.'),
('_','Bram apoya una pieza en el suelo en vez de continuar sujetándola mientras habla.','Bram puts the piece down instead of continuing to hold it while they talk.'),
('bram','Si me preguntas qué decisión tomar, puedo equivocarme por ti. Si me dices qué te falta, quizá pueda ayudarte.','If you ask me which decision to make, I can make the wrong one for you. If you tell me what you’re missing, I might be able to help.'),
('p','¿Y cuando lo que falta es una certeza?','What if it’s certainty I’m missing?'),
('bram','No tengo de ésas guardadas.','I don’t keep any of those in stock.'),
('_','[player_name!q] mira las piezas separadas por tamaño, todavía sin montar.','[player_name!q] looks at the pieces, sorted by size and not yet assembled.'),
('p','Puedo empezar por separar lo que sé de lo que estoy suponiendo.','I can start by separating what I know from what I’m assuming.'),
('bram','Y deja que te corrijan. No hace falta que cargues también con sus respuestas.','And let people correct you. You don’t have to carry their answers for them too.'),
('p','¿Eso lo aprendiste siendo padre o siendo herrero?','Did you learn that as a father or as a blacksmith?'),
('bram','En los dos oficios tardé más de lo que debía.','I took longer than I should have in both trades.')],
'oficio':[
('_','Bram deja sitio en el banco de Thrain y separa dos piezas que estaba comprobando.','Bram makes room at Thrain’s workbench and sets aside two parts he was checking.'),
('p','¿Qué puedo hacer sin estorbar?','What can I do without getting in the way?'),
('bram','Comprobar estas medidas. Luego me dices dónde no coinciden.','Check these measurements. Then tell me where they don’t match.'),
('p','¿No sería más rápido que lo hicieras tú?','Wouldn’t it be quicker if you did it?'),
('bram','Hoy, sí.','Today, yes.'),
('_','[player_name!q] revisa las marcas. Bram continúa con otra tarea y vuelve cuando él lo llama, no antes.','[player_name!q] checks the marks. Bram works on something else and comes back when he calls him, not before.'),
('p','Esta pieza no encaja con la otra.','This piece doesn’t fit the other one.'),
('bram','Enséñame por dónde falla.','Show me where it goes wrong.'),
('_','En lugar de cambiarla, Bram gira ambas para que puedan comparar el mismo borde.','Instead of replacing it, Bram turns both pieces so they can compare the same edge.'),
('p','Así parece un error distinto.','It looks like a different mistake from here.'),
('bram','Por eso no se discute una medida desde lados distintos del banco.','That’s why you don’t argue about a measurement from opposite sides of the bench.'),
('p','¿Thrain te deja usar esa frase con él?','Does Thrain let you use that line on him?'),
('bram','Aquí tiene frases propias.','He has his own lines here.'),
('_','[player_name!q] termina la revisión. Antes de apartarse, Bram comprueba el resultado con él, no a sus espaldas.','[player_name!q] finishes checking. Before he moves away, Bram checks the result with him, not behind his back.'),
('bram','Mañana trabajaré con esto. Necesitaba que estuviera bien.','I’ll be working with this tomorrow. I needed it done properly.'),
('p','Entonces sí te he ayudado.','Then I really did help.'),
('bram','Eso te pedí.','That’s what I asked you to do.')]
}
SOTANO=[('p','No te estoy pidiendo que arregles lo que me contaste en el sótano.','I’m not asking you to fix what you told me in the basement.'),('bram','Bien. Tampoco voy a decidir tu vida para corregir la mía.','Good. And I’m not going to decide your life to correct my own.')]
def lineas(scene,english=False,sotano=False):
    rows=list(SCENES.get(scene,()))
    if scene=='carga' and sotano:rows[-2:-2]=SOTANO
    return [(voice,en if english else es) for voice,es,en in rows]
