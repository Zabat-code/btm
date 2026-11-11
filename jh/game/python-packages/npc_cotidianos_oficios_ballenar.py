"""A26e: fuente española única, identidades existentes y oficio revisable.

No entrega equipo/comida/monedas ni resuelve BAL03. english conserva contrato
con fallback ES explícito: traducción y QA localizada al preparar beta.
"""
TITULOS_ES = {
    'leo_bisagras':'Las piezas que no lucen',
    'leo_marcas':'Revisar antes de golpear',
    'leo_salome':'Dejar comprobar el trabajo',
    'sal_rayas':'Una raya y dos',
    'sal_preguntas':'Preguntar a tiempo',
    'sal_pausa':'Soltar el martillo un momento',
    'fer_entrega':'La entrega a la vista',
    'fer_pesas':'La misma medida para todos',
    'fer_mostrador':'Lo que se conversa en el mercado',
}
TITLES = {k:(v,v) for k,v in TITULOS_ES.items()}
BANCO_ES = {
'leo_bisagras':(
 (('p','Tienes más bisagras que adornos en la mesa.'),('npc','Un adorno torcido ofende a quien lo mira. Una bisagra torcida deja una puerta suelta cuando el barco se mueve.'),('p','Y esa sí acaba llamando la atención.'),('npc','Cuando hace ruido ya lleva un rato pidiendo que la revisen.')),
 (('p','¿También reconoces tus piezas cuando ya están montadas?'),('npc','Si no las reconozco por la marca, prefiero reconocerlas porque funcionan. No todo lo que hago necesita un público.'))),
'leo_marcas':(
 (('p','Has vuelto a dejar el martillo.'),('npc','La marca estaba un poco corrida. Otro golpe sólo habría dejado más claro el error.'),('p','¿Medir otra vez no retrasa el trabajo?'),('npc','Menos que empezar otra pieza.')),
 (('npc','Primero miro dónde está gastada. Si sólo le das forma a lo que se ve, la pieza vuelve con el mismo problema.'),('p','¿Y si quien la trae tiene prisa?'),('npc','Le digo lo que falta. Las prisas no sujetan una puerta.'))),
'leo_salome':(
 (('p','Salomé espera a que revises sus marcas.'),('npc','Y yo tengo que mirarlas, no asentir desde la otra punta del taller. Si pido que compruebe el trabajo, también debo dedicarle tiempo.'),('p','No suena a una revisión muy rápida.'),('npc','La prisa no hace más fácil preguntar la próxima vez.')),
 (('npc','A veces veo el fallo y espero un momento antes de señalarlo.'),('p','¿Para que lo encuentre ella?'),('npc','Si lo encuentra, que me lo explique. Y si no, para eso estoy aquí. No es una trampa.'))),
'sal_rayas':(
 (('p','¿Qué significan esas rayas?'),('npc','Una: terminé la pieza. Dos: alguien comprobó cómo quedó. No significan lo mismo aunque al principio me gustara pensar que sí.'),('p','¿Y una pieza sin marca?'),('npc','Que todavía no debería salir de esta mesa.')),
 (('npc','Ahora dejo sitio para la segunda raya antes de guardar las herramientas.'),('p','¿Para no olvidarte?'),('npc','Para no dar por hecho que todo estaba bien sólo porque tenía ganas de terminar.'))),
'sal_preguntas':(
 (('p','¿Te cuesta pedir otra explicación?'),('npc','Me costaba más cuando creía que nadie notaba que no había entendido. Después la pieza hablaba por mí, y bastante peor.'),('p','La pieza no podía volver a preguntar.'),('npc','Exacto. Yo sí puedo.')),
 (('npc','Hoy pregunté antes de calentar la pieza.'),('p','¿Y perdiste mucho tiempo?'),('npc','Menos del que llevaba preparando una excusa para no preguntar.'))),
'sal_pausa':(
 (('p','Llevas un rato moviendo la misma mano.'),('npc','Estoy acostumbrada a tener algo que hacer con ella. La dejo quieta y me parece que falta un golpe.'),('p','Podrías dejar que la mesa gane esta vez.'),('npc','La mesa no tiene ninguna prisa por terminar.')),
 (('npc','Por un momento sólo estoy mirando cómo cae la luz en las marcas.'),('p','¿Eso cuenta como trabajo?'),('npc','Ahora mismo cuenta como no echar a perder una pieza por seguir cansada. Me basta.'))),
'fer_entrega':(
 (('p','¿Prefieres que revisen la entrega delante de ti?'),('npc','Así discutimos sobre el mismo lote, no sobre lo que cada uno recuerda cuando ya se fue la carreta.'),('p','¿No resulta incómodo?'),('npc','Más incómodo es tener razón al día siguiente y no poder enseñarla.')),
 (('npc','Miro el lote pequeño con el mismo cuidado. Una diferencia pequeña no deja de repetirse porque hoy parezca poca.'),('p','Acabas contándola al final de la semana.'),('npc','Cuando ya no puedes devolver la semana.'))),
'fer_pesas':(
 (('p','¿Por qué insistes tanto en ver la balanza?'),('npc','Porque una promesa no pesa igual que el pescado. Quiero poder mirar la medida que estamos usando, sin tener que adivinar de quién es la confianza.')),
 (('npc','Violante habla de la entrega y yo traigo mis recibos. Si falta algo, prefiero que quede dicho antes de empezar con el siguiente lote.'),('p','¿Y si la conversación sale mal?'),('npc','El lote seguirá siendo el mismo. Callarme no va a cambiar su peso.'))),
'fer_mostrador':(
 (('p','¿Aquí todo acaba en una discusión sobre precios?'),('npc','También hablamos del tiempo, de los barcos y de quién lleva demasiadas horas de pie. Pero cuando toca pesar, terminamos la frase y miramos.'),('p','¿Para no mezclar las cosas?'),('npc','Para poder seguir hablando después.')),
 (('npc','Me sirve que alguien se quede a mirar sin venir ya de parte de uno.'),('p','¿Aunque no diga nada?'),('npc','Mirar con atención ya es distinto de esperar a que acabe la discusión para irse.'))),
}
PESAS_RESUELTO_ES = (
 (('p','¿Cómo va el acuerdo de la balanza?'),('npc','La medida y lo acordado están a la vista. Ahora, cuando llega un lote, empezamos por eso. No necesito que todos salgamos siendo amigos.'),('p','Te basta con que cumplan.'),('npc','Y con poder señalar qué falta si no lo hacen.')),
 (('npc','Hoy esperamos a comprobar el lote. Antes esas esperas parecían una ofensa; ahora forman parte de la entrega.'),('p','¿Ya nadie protesta?'),('npc','No he dicho eso. He dicho que esperamos.')),
)
CIERRES_ES = {
 'leo_bisagras':'De momento sigo con estas piezas. El mostrador lleva las compras; esta charla no encarga ni entrega equipo.',
 'leo_marcas':'La marca ya está revisada. No tengo otra historia de esta pieza por hoy.',
 'leo_salome':'Si Salomé quiere contarte lo suyo, tiene voz para hacerlo.',
 'sal_rayas':'La segunda raya sigue significando lo mismo: comprobado, no sólo terminado.',
 'sal_preguntas':'Si me falta una explicación, volveré a pedirla. No hace falta inventar otra duda para alargar la charla.',
 'sal_pausa':'Voy a dejar descansar la mano. La pieza seguirá aquí cuando vuelva a ella.',
 'fer_entrega':'Cuando llegue la próxima entrega, la comprobaremos. Esta charla no mueve ningún lote.',
 'fer_pesas':'No tengo otra novedad que añadir sobre la medida.',
 'fer_mostrador':'El mercado sigue con sus asuntos; no todo lo que se dice aquí es una venta.',
}

def lineas(receipt, context, english=False):
    topic=receipt['topic'];variant=receipt['variant']
    if variant is None:return [('npc',CIERRES_ES[topic])]
    bank=PESAS_RESUELTO_ES if topic=='fer_pesas' and receipt.get('variant_context')=='resuelto' else BANCO_ES[topic]
    return list(bank[variant])
