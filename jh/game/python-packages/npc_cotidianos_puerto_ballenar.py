"""A26f: conversaciones breves de Néstor, Esperanza y Gonzalo.
Candidato aislado; los IDs/nombres/nodos proceden del baseline Ballenar.
No concede entregas, carga, viajes ni servicios. Español con fallback conservado.
"""
TITULOS_ES = {
 'nes_paso':'Despejar el paso', 'nes_propios':'Que me encarguen por saber hacerlo', 'nes_jacinta':'Dejar trabajar a Jacinta',
 'esp_ruta':'Dar una dirección clara', 'esp_paseo':'Una calle sin encargo', 'esp_baltasar':'Comparar caminos y señales',
 'gon_barca':'Esperar a la otra barca', 'gon_casa':'El olor de ayer', 'gon_companero':'No salir cada uno por su lado',
}
TITLES = {k:(v,v) for k,v in TITULOS_ES.items()}
BANCO_ES = {
 'nes_paso':(
  (('p','¿Por qué despejas el paso si todavía queda carga?'),('npc','Porque una cosa es que quede trabajo y otra que nadie pueda llegar a las tablas. Si tapo el camino, sólo consigo que lo pendiente estorbe también.'),('p','Entonces dejas un hueco antes de seguir.'),('npc','Un hueco por donde se pueda trabajar, sí. No una caja acomodada para que parezca que ya acabé.')),
  (('npc','Cuando despejo un tramo, miro si de verdad se puede pasar. Que yo vea suelo entre dos bultos no significa que Jacinta pueda llegar a las tablas.'),('p','¿Cambias algo si no le sirve?'),('npc','Lo muevo. Prefiero corregirlo ahora que hacerle pedir sitio cada vez que vuelve al muelle.'))),
 'nes_propios':(
  (('p','¿Te gustaría que te encargaran algo más que mover bultos?'),('npc','Sí. Sé despejar un paso y ordenar la carga para que otro pueda trabajar. No todo se resuelve levantando lo primero que estorba.'),('p','¿Lo dices cuando te piden ayuda?'),('npc','Estoy aprendiendo a decir qué puedo hacer, no sólo a ofrecer los brazos.')),
  (('npc','A veces me ofrezco antes de preguntar qué hace falta.'),('p','¿Y luego te molesta que sólo te vean como fuerza de carga?'),('npc','Un poco. No es culpa de quien pregunta si yo no digo que también sé mirar el espacio y el orden. La próxima vez voy a explicarlo.'))),
 'nes_jacinta':(
  (('p','¿Te coordinas con Jacinta cuando revisa las tablas?'),('npc','Yo despejo la carga para que llegue a ellas. Ella revisa la madera; no voy a decirle qué encontró antes de que pueda mirarla.'),('p','Cada quien con su parte.'),('npc','Y dejando libre la parte del otro. Si le tapo el trabajo, no la estoy ayudando.')),
  (('npc','Jacinta puede trabajar mejor cuando no tiene que pedir que aparte cada bulto.'),('p','¿Te lo ha dicho?'),('npc','Cuando no lo dejo libre me lo hace apartar. Estoy intentando acordarme antes de que tenga que pedírmelo.'))),
 'esp_ruta':(
  (('p','¿Cómo explicas el camino al consejo?'),('npc','Desde la plaza, al norte está el registro. Desde allí, sigue al norte hasta el consejo.'),('p','¿Y si ya estoy en el registro?'),('npc','Entonces te ahorras el primer tramo. Una dirección sirve más si empieza donde estás tú.')),
  (('npc','Si alguien se pierde, intento dar un tramo por vez. La ruta completa no ayuda mucho si la primera referencia queda detrás.'),('p','¿Te preguntan mucho?'),('npc','Lo bastante para haber aprendido a preguntar dónde están antes de señalar.'))),
 'esp_paseo':(
  (('p','¿Hay alguna calle que recorras sin llevar nada?'),('npc','Estoy intentando hacerlo. Es raro pasar por una puerta conocida y no estar pensando en quién va a abrir.'),('p','¿La reconoces igual?'),('npc','Sí. La diferencia es que esta vez puedo mirar la calle y seguir andando, aunque no haya nadie esperando una entrega.')),
  (('npc','Hoy vi una ventana distinta en una casa que ya conocía. No tuve que detenerme a dejar nada para notarlo.'),('p','Parece que también conoces el barrio cuando no estás trabajando.'),('npc','Me estoy dando oportunidad de comprobarlo. Todavía me sorprende un poco.'))),
 'esp_baltasar':(
  (('p','¿Cómo se entiende una señal del puerto si no conozco el lugar?'),('npc','Baltasar cuida las señales portuarias. Yo suelo explicar por dónde se llega; él se fija en qué indican los faroles.'),('p','Dos maneras de no perderse.'),('npc','Sí. Si la señal y la calle parecen contradecirse, mejor preguntar antes de elegir la que se ve más bonita.')),
  (('npc','Nunca he comparado mis direcciones con las señales que cuida Baltasar.'),('p','¿Te gustaría hacerlo?'),('npc','Sí. Una señal puede ser precisa y aun así no decirte desde qué esquina la estás mirando. Quiero preguntarle cómo lo resuelve.'))),
 'gon_barca':(
  (('p','Si estás junto al agua, ¿puedo contar con que salgas ahora?'),('npc','No lo des por hecho. Estoy esperando al compañero de la otra barca; verme aquí no significa que esté libre para salir contigo.'),('p','Entonces tendría que preguntarte primero.'),('npc','Sí. Y una respuesta mía no habla por la otra persona. Es mejor saberlo antes de organizarse.')),
  (('npc','Me he sentado mirando las barcas y ya van dos que me preguntan si salgo. Como si sentado aquí se me hubieran soltado solas las amarras.'),('p','¿Y tú qué haces ahora?'),('npc','Espero al compañero. Si tarda mucho más, tendrá que encontrarme primero entre tanto curioso.'))),
 'gon_casa':(
  (('p','¿Tu casa huele a pescado de ayer otra vez?'),('npc','Eso dije. El de hoy todavía está en el mercado. Hay que respetar la cronología del olor.'),('p','¿Y ya abriste la ventana?'),('npc','Sí. Ahora el aire de fuera sabe algo de mi casa que quizá no necesitaba saber.')),
  (('npc','Quien entra suele tardar un momento en notar el olor.'),('p','¿Y tú lo notas siempre?'),('npc','Yo sé qué pescado llegó ayer. La nariz ajena no tiene el registro completo.'))),
 'gon_companero':(
  (('p','¿Tu compañero sabe que a veces te cuesta esperar?'),('npc','Se habrá dado cuenta; miro más veces el camino que el agua. Tengo que decírselo yo antes de que empiece a darse prisa por verme tan inquieto.'),('p','¿Lo hablarías antes de salir?'),('npc','Sí. Prefiero una conversación en tierra a descubrir en el agua que entendimos cosas distintas.')),
  (('npc','No hace falta que estemos hablando todo el tiempo mientras esperamos.'),('p','¿Entonces qué te importa?'),('npc','Que los dos sepamos que seguimos esperando juntos. El silencio no tiene por qué significar que alguien se fue.'))),
}
CIERRES_ES = {
 'nes_paso':'El paso queda despejado por ahora. La carga sigue siendo trabajo, no una novedad que pueda contarte.',
 'nes_propios':'Ya te conté lo que me gustaría que vieran en mi trabajo. No necesito convertirlo en otro encargo hoy.',
 'nes_jacinta':'Jacinta sigue revisando las tablas y yo despejo el acceso. No hay otra noticia que añadir hoy.',
 'esp_ruta':'Registro al norte de la plaza y, desde allí, consejo al norte. Si necesitas otra cosa, pregúntame desde donde estés.',
 'esp_paseo':'Otro día quizá te cuente qué calle vi. Hoy no quiero convertir el paseo en otro encargo.',
 'esp_baltasar':'Baltasar y yo miramos referencias distintas. No tengo otra historia de señales para hoy.',
 'gon_barca':'Sigo esperando al compañero de la otra barca. No tengo otra novedad del agua.',
 'gon_casa':'La casa sigue siendo la misma y el pescado de ayer también. No tengo otra defensa para el olor.',
 'gon_companero':'En cuanto llegue lo hablamos y dejamos de mirarle los remos al otro. Por hoy ya le hemos dado bastantes vueltas.',
}
def lineas(receipt, context, english=False):
    """Respeta recibo A26: topic/variant; english mantiene fallback ES como vecinos."""
    topic = receipt['topic']; variant = receipt['variant']
    if variant is None:
        return [('npc', CIERRES_ES[topic])]
    rows=list(BANCO_ES[topic][variant])
    context=context or {}
    present=set(context.get('active_two',())) & set(context.get('responsive',()))
    if topic=='nes_paso' and 'mira' in present:
        rows.append(('npc','Gracias por apartarte un momento. Así cabe la caja sin que tengáis que dar todos otra vuelta.'))
    elif topic=='esp_ruta' and 'theron' in present:
        rows.append(('npc','Si tu compañero quiere apuntarlo, que empiece por la plaza. Luego es más fácil encontrar la misma esquina en el papel.'))
    elif topic=='gon_barca' and 'wren' in present:
        rows.append(('npc','Tu compañera ha mirado primero las amarras y después las barcas. Así sí se pregunta por una salida.'))
    return rows
