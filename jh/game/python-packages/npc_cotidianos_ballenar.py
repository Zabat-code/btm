"""A26d: fuente española. Inglés pendiente de beta; no traducción paralela.
El argumento english se conserva por contrato y usa fallback ES sólo aquí.
Metadatos/arcos V2 activos, redacción revisable, no canon ratificado nuevo.
"""
TITULOS_ES={
 'bri_avisos':'Lo que dice un aviso',
 'bri_pausa':'Salir del registro un momento',
 'bri_coral':'La mesa de la taberna',
 'dol_entrega':'Cuando falta el destinatario',
 'dol_pasos':'Un rato sin recorrer calles',
 'dol_carta':'Una esquina de la carta',
 'est_envios':'Cómo se organiza un envío',
 'est_muelle':'Mirar el muelle sin una lista',
 'est_ciudadela':'Las necesidades de Ciudadela',
}
TITLES={k:(v,v) for k,v in TITULOS_ES.items()}
BANCO_ES={
 'bri_avisos':[
  [('p','¿Qué necesitas para registrar una noticia?'),
   ('npc','Fecha, lugar y quién la trae. En ese orden, si puede ser. Ya habrá tiempo de contarla con más emoción.'),
   ('p','¿Y cuando vienen varios con la misma historia?'),
   ('npc','Compruebo si son varios testigos o la misma historia dando una vuelta al puerto. No es lo mismo.')],
  [('npc','Dejo los avisos de búsqueda a la vista. Lo que no hago es completarles los nombres porque alguien crea reconocer una embarcación.'),
   ('p','El hueco debe de pesar.'),
   ('npc','Pesa. Pero no voy a cambiárselo a una familia por un nombre que no puedo sostener.')]],
 'bri_pausa':[
  [('p','¿Consigues salir de aquí al terminar?'),
   ('npc','Si puedo, doy un paseo corto. Sin buscar números de puerta ni preguntar quién dejó un recado.'),
   ('p','¿Te cuesta no mirar cada aviso?'),
   ('npc','Un poco. Por eso intento recordar que también se puede caminar por el puerto sin estar siguiendo una pista.')],
  [('npc','Hay ratos en que necesito apartarme de la mesa antes de leer otra hoja. Las letras no mejoran porque yo siga sentada.'),
   ('p','Podemos hablar después.'),
   ('npc','Gracias. Una pausa pequeña sigue siendo una pausa; no me la conviertas en una cita con otro expediente.')]],
 'bri_coral':[
  [('npc','Coral atiende una taberna donde también se sienta gente que busca noticias. Conviene que una mesa y un aviso no prometan lo mismo.'),
   ('p','¿Qué haces si llega una noticia de allí?'),
   ('npc','Le pido lo mismo que a cualquier otra persona: qué vio, qué oyó y de quién. No le cierro la puerta, pero tampoco salto la comprobación.')],
  [('p','¿El registro y una mesa pueden ayudar de formas distintas?'),
   ('npc','Desde luego. Coral puede acompañar a alguien mientras come. Yo tengo que dejar claro qué noticia está confirmada.'),
   ('p','¿Y si no hay una nueva?'),
   ('npc','Entonces no la hay. Eso no vuelve inútil la compañía ni me autoriza a inventar un regreso.')]],
 'dol_entrega':[
  [('p','¿Qué haces si no encuentras a quien buscas?'),
   ('npc','Vuelvo al registro. Una puerta cerrada no convierte una carta importante en algo que pueda dejar bajo una piedra.'),
   ('p','¿Aunque tengas que repetir el camino?'),
   ('npc','Repetir un camino cansa. Tener que averiguar quién recogió una carta perdida cansa bastante más.')],
  [('npc','Primero compruebo el destinatario. No entrego una carta al primer nombre parecido que oigo en la calle.'),
   ('p','¿Te lo agradecen siempre?'),
   ('npc','No siempre les gusta esperar. La carta sigue necesitando llegar a la persona correcta, aunque no me sonría.')]],
 'dol_pasos':[
  [('p','¿Cómo descansas después de recorrer tantas calles?'),
   ('npc','Sentándome donde no tenga que levantarme al oír una puerta. Un rato basta para que los pies dejen de anticiparse a mí.'),
   ('p','¿También dejas de mirar por dónde se sale?'),
   ('npc','Eso me cuesta más. Si eliges el banco, que tenga una vista distinta de la siguiente esquina.')],
  [('npc','A veces quiero oír el agua sin calcular cuánto tardaré en volver. No hace falta convertir cada paseo en un recado.'),
   ('p','¿Y si alguien te pide uno?'),
   ('npc','Pregunto si puede esperar. Descansar no debería exigirme fingir que no he oído a nadie.')]],
 'dol_carta':[
  [('npc','Tengo una carta para el dispensario. Una esquina rota tapó el nombre de Cipriano; una cosa pequeña puede dar una vuelta enorme.'),
   ('p','¿La entregarías por lo que parece decir?'),
   ('npc','No. Que ahora sospeche a quién va no sustituye comprobarlo. Tampoco voy a darla por entregada mientras hablo contigo.')],
  [('p','¿Una carta puede retrasarse por un trozo de papel tan pequeño?'),
   ('npc','Si ahí iba el nombre, sí. El resto del sobre puede estar impecable y seguir faltando lo que más necesito.'),
   ('p','¿Qué queda por hacer?'),
   ('npc','Aclararlo con quien corresponda. Esta charla no termina ese recado ni entrega la carta por mí.')]],
 'est_envios':[
  [('p','¿Puedes organizar suministros desde aquí?'),
   ('npc','Cuando el consejo aprueba el envío. Antes preparo qué se pide, qué hay y qué se puede mover. Son tres listas distintas.'),
   ('p','¿No podrías apartar algo mientras tanto?'),
   ('npc','No voy a concederte un envío por una conversación de pasillo. Alguien más podría estar contando con esos mismos sacos.')],
  [('npc','Una lista larga no llena un almacén. Me sirve más saber qué hace falta primero y qué hemos conseguido realmente.'),
   ('p','¿Y lo que no puedes cubrir?'),
   ('npc','Lo dejo señalado. No lo tacho para que el papel parezca más satisfecho que la gente.')]],
 'est_muelle':[
  [('p','¿Puedes mirar un barco sin contar su carga?'),
   ('npc','Eso intento cuando acaba el turno. Ir al muelle a mirar un rato, no a buscarle otra columna a la lista.'),
   ('p','¿No te llevas los papeles?'),
   ('npc','Si me los llevo, ya sé cómo termina el paseo. Prefiero comprobar que también puedo volver con las manos vacías.')],
  [('npc','Me gusta ver un barco hacerse pequeño sin tener que explicarle a nadie cuánto espacio queda en la bodega.'),
   ('p','Suena a una forma bastante concreta de descansar.'),
   ('npc','El oficio se me pega. Al menos puedo dejar que se quede en la orilla cuando el barco se va.')]],
 'est_ciudadela':[
  [('p','¿Seguís atendiendo lo que necesita Ciudadela?'),
   ('npc','No hemos dejado de hacerlo. Que aparezca otra necesidad aquí no borra la de allí; toca explicar qué podemos cubrir y qué sigue faltando.'),
   ('p','No parece una conversación fácil.'),
   ('npc','No mejora si prometo dos veces el mismo saco. Prefiero una respuesta limitada que pueda sostener.')],
  [('npc','A veces quieren que una sola salida lleve todo lo que falta. No hay un saco capaz de contenerlo, por mucho que lo apriete en la lista.'),
   ('p','¿Cómo decides qué sale?'),
   ('npc','Con la aprobación que corresponde y las existencias reales. Esta charla no sustituye esa decisión ni crea un cargamento.')]],
}
RESUELTO_ES={
 'bri_coral':[
  [('p','¿Cambió algo con las noticias que llevaba Coral?'),
   ('npc','Dejamos claro que aquel aviso no traía nombres confirmados. La mesa podía seguir puesta sin prometer a quién iba a sentarse.'),
   ('p','¿Y si llega otro aviso?'),
   ('npc','Lo comprobaré. Haber aclarado uno no vuelve cierto el siguiente antes de leerlo.')],
  [('npc','Coral puede volver al registro con quien necesite hacerlo. Eso no les asegura una noticia distinta cada vez.'),
   ('p','Pero no tienen que comprobarlo a solas.'),
   ('npc','Exacto. Acompañar no es añadirle un nombre al aviso. Conviene conservar las dos cosas separadas.')]],
 'dol_carta':[
  [('p','Después de aquella carta, ¿compruebas cada esquina?'),
   ('npc','Compruebo lo que necesito para entregarla bien. Lo de Cipriano no me dio permiso para reconocer por intuición al siguiente destinatario.'),
   ('p','Un caso aclarado no resuelve los demás.'),
   ('npc','Eso. Y tampoco convierte esta charla en otro recado terminado.')],
  [('npc','La próxima carta tendrá su propio nombre. Prefiero leerlo a sentirme tan satisfecha por lo anterior que deje de preguntar.'),
   ('p','No vas a olvidar la esquina rota.'),
   ('npc','No necesito recordarla todo el día. Con que me acuerde al comprobar un sobre, me sirve.')]],
}
CIERRES_ES={
 'bri_avisos':'Hoy no tengo otra novedad confirmada. Los avisos importantes siguen a la vista.',
 'bri_pausa':'Voy a dejarme ese momento de pausa, si puedo.',
 'bri_coral':'La mesa y el registro siguen cumpliendo cosas distintas. No tengo un regreso nuevo que anunciar.',
 'dol_entrega':'Si falta el destinatario, vuelvo al registro. Hoy no tengo otro caso que contarte.',
 'dol_pasos':'Ahora me vendría bien un rato sin contar pasos.',
 'dol_carta':'El siguiente sobre habrá que comprobarlo por sí mismo; no tengo otra novedad de ése.',
 'est_envios':'Los envíos se confirman por su cauce. Hablar de ellos no los concede.',
 'est_muelle':'Me guardaré ese rato para mirar el agua sin una lista.',
 'est_ciudadela':'Las necesidades pendientes no desaparecen de la lista. Hoy no tengo un envío nuevo que anunciar.',
}
def lineas(receipt,context,english=False):
    """Contrato compatible; fallback ES intencional y pendiente de traducción beta."""
    topic=receipt['topic'];variant=receipt['variant']
    if variant is None:return [('npc',CIERRES_ES[topic])]
    branch=receipt.get('variant_context')
    if branch is None:
        mid={'bri_coral':'BAL-04','dol_carta':'BAL-02'}.get(topic)
        branch='resuelto' if mid in context.get('completed_stories',()) else 'pendiente'
    bank=RESUELTO_ES if branch=='resuelto' and topic in RESUELTO_ES else BANCO_ES
    return list(bank[topic][variant])
