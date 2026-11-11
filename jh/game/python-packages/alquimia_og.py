"""Reglas y voces de Danques/OG. Sin acceso a archivos, red ni estado global."""
APOYO_OG={'runa_og_ataque':'runa_ataque_doble','runa_og_defensa':'runa_defensa_doble','runa_og_velocidad':'runa_velocidad_doble'}
ELEMENTOS_OG={'runa_og_'+e:e for e in ('fuego','agua','tierra','aire','luz','sombra')}
RUNAS_OG={it:{'nombre':'Runa OG '+it.removeprefix('runa_og_').capitalize(),'precio':210,
    'descripcion':('Duplica '+{'ataque':'el ataque físico y mágico','defensa':'la defensa física y mágica','velocidad':'la agilidad'}[it.removeprefix('runa_og_')]+' del equipo activo durante tres turnos. No acumula multiplicadores con la runa individual.') if it in APOYO_OG else 'Invoca '+ELEMENTOS_OG[it]+' contra todos los enemigos vivos. Respeta las afinidades de cada objetivo.'}
    for it in tuple(APOYO_OG)+tuple(ELEMENTOS_OG)}
MEDICINAS={
 'solucion_medica_t':('Solución médica T','Restaura el 100% de los PV de un aliado vivo. Exclusiva de Quazelia.'),
 'dutonico':('Dutónico','Recupera el doble de PM que un tónico corriente, hasta el máximo.'),
 'tritonico':('Tritónico','Restaura el 100% de los PM de un aliado vivo. Danques habilita su venta en Extenia.'),
 'berrodio':('Berrodio','Restaura todos los PV y PM de un aliado vivo.'),
 'berrodio_triple':('Berrodio triple','Restaura todos los PV y PM del equipo activo que siga en pie. No reanima ni alcanza reservas o cautivos.')}
PROTOTIPOS={'danques_senuelo':('Señuelo experimental','Atrae un ejemplar semejante al enemigo elegido. Solo durante la primera escolta.'),
 'danques_granada':('Granada experimental','Runa mecánica de daño no elemental. Temporizador experimental: no manipular. Solo durante la primera escolta.'),
 'danques_pocion':('Poción experimental de Danques','Prueba supervisada de recuperación. Solo en la segunda escolta; [player_name!q] será el voluntario.')}

def restauracion(item,hp,mp,hmax,mmax):
 if hp<=0:return hp,mp
 if item=='solucion_medica_t':hp=hmax
 elif item=='dutonico':mp=min(mmax,mp+2*max(20,int(mmax*.25)))
 elif item=='tritonico':mp=mmax
 elif item in ('berrodio','berrodio_triple'):hp,mp=hmax,mmax
 elif item=='danques_pocion':hp,mp=min(hmax,hp+int(hmax*.75)),mmax
 return hp,mp

def repulsivo(enemigos):
 """Per-encounter reaction, never a global bestiary mutation or timed buff."""
 import copy
 if not enemigos or any(getattr(e,'danques_berserk',False) for e in enemigos):return enemigos
 if len(enemigos)!=1:raise ValueError('El ensayo comienza con un solo enemigo')
 enemigos.extend(copy.deepcopy(enemigos[0]) for _ in range(2))
 for e in enemigos:
  e.danques_base=(e.atk,e.df,e.mdef)
  e.atk=max(1,int(e.atk*1.4));e.df*=2;e.mdef*=2
  e.danques_berserk=True
 return enemigos

def dano_granada(hp,hmax):return max(0,min(hp-1,max(1,int(hmax*.40))))

# No se intercambian parlamentos entre personajes. Cada entrada responde al
# mismo hecho desde un criterio distinto: cuidado, lealtad, oficio, método,
# memoria de daños o distancia social. Solo habla quien esté realmente allí.
VOCES={
 'senuelo':{
  'mira':'Danques, ahora hay dos. ¿La medicina es para después de que nos muerdan?',
  'dorian':'¡Ya entendí! No espanta a la bestia: le consigue refuerzos. Yo me encargo de este lado.',
  'wren':'Dos pacientes y una sola paga. Danques, eso se llama ampliar el contrato.',
  'theron':'Ha respondido otro ejemplar a la señal. Es un resultado útil; ahora anota también que nos supera el riesgo previsto.',
  'elyra':'La segunda no parece agradecida por la invitación. Dejémosle espacio al grupo, no a ella.',
  'sable':'Una llamada discreta habría bastado. Esa cosa acaba de anunciar nuestra posición.'},
 'granada':{
  'mira':'No ha pasado nada. No confundamos eso con que sea seguro acercarse.',
  'dorian':'¿Ya? Porque el de enfrente no parece dispuesto a esperar el ensayo.',
  'wren':'Sigue sin explotar. El enemigo, en cambio, está cumpliendo su parte perfectamente.',
  'theron':'Que no observemos la detonación no demuestra que el mecanismo se haya detenido.',
  'elyra':'El ruido más preocupante sigue siendo el de sus dientes. Primero salgamos de aquí.',
  'sable':'Perfecto. Un explosivo que mantiene el suspense y revela dónde estamos.'},
 'advertencia':{
  'mira':'Recoger un explosivo supuestamente activo no me parece una buena idea. ¿No podemos aislarlo sin tocarlo?',
  'dorian':'Lo acerco con una rama. No me mires así: iba a buscar una rama larga.',
  'wren':'Nadie va a probarlo con la cara. Y no sabemos si congelarlo lo estabiliza o lo rompe.',
  'theron':'El frío sería otra variable sin medir. Prefiero distancia y una barrera, no sumar un experimento al anterior.',
  'elyra':'Podemos seguir vivos sin recuperar ese objeto. Me gustaría que esa siguiera siendo una opción.',
  'sable':'No existe una forma elegante de volver por una granada armada. Lo digo para evitar propuestas.'},
 'pocion':{
  'mira':'Después de lo anterior, quiero un templo cerca antes de llamar a esto una medicina. Y no pienso dársela a nadie a escondidas.',
  'dorian':'Puedo vigilar la puerta, pelear con otro lobo... ¿Por qué la tarea de beber eso me está mirando a mí?',
  'wren':'Lo otro explotó tarde. Si esto cura tarde, me avisan antes de que me toque expedir el certificado.',
  'theron':'Quiero conocer la dosis y los ingredientes. Sí, también después de oír que la prueba anterior fue "casi puntual".',
  'elyra':'Mi edad no me convierte en inmune a los experimentos. Ni a que me señalen todos al mismo tiempo.',
  'sable':'Sé reconocer una invitación a envenenarse. Esta incluso viene en una botella con nombre.'},
 'recogida':{
  'mira':'¡Quieto! Déjame ver la quemadura antes de que intentes reírte. Luego discutimos quién tenía razón.',
  'dorian':'Estoy bien. Duele. Las dos cosas pueden ser verdad. ¿Alguien conserva mis cejas?',
  'wren':'Nada roto. Mucha dignidad perdida. Lo segundo no entra en mi botiquín.',
  'theron':'El tiempo de detonación ya está medido. Hubiera preferido un método que no incluyera mi cara.',
  'elyra':'He visto armas antiguas más consideradas con quienes las recogen. Dame un momento.',
  'sable':'Si alguien pregunta, era una maniobra de distracción. Y nadie tiene por qué preguntar.'},
 'final':{
  'mira':'Entonces esto se queda, lo otro no se vende y nadie más tiene que recogerlo. Es una mejora.',
  'dorian':'Ponle una etiqueta grande. La botella buena y la granada no deberían parecer primas.',
  'wren':'Una fórmula reproducible, instrucciones claras y cero explosivos en el mostrador. Ya podemos hablar de medicina.',
  'theron':'Conserva los fallos en el informe. Si buscas ese puesto, demostrar lo que descartaste vale más que fingir que todo funcionó.',
  'elyra':'A veces lo que sirve cabe en un frasco pequeño. No hace falta que un descubrimiento haga temblar el camino.',
  'sable':'El tritónico sí se puede vender. Para los otros dos, recomiendo una caja que nadie abra.'}}

def texto_companero(pid,evento):return VOCES.get(evento,{}).get(pid,'Mantengamos la distancia y terminemos la prueba con cuidado.')

VOCES_UNICA = {'mira': {'senuelo': 'En cuanto terminemos, quiero revisarles las heridas. A nosotros. A ellos no voy a acercarme más.', 'granada': 'Si decides cogerla, no pongas la cara encima. Y Danques, prepara vendas. No otro invento.', 'pocion': 'Primero dime los ingredientes y la dosis. No pienso beberla solo porque a [player_name!q] ya le haya tocado la peor parte.', 'efecto': 'De acuerdo, probaré la dosis. Espera... siento que recupero energía, y la magia vuelve con ella. Esto sí podría ayudar a mucha gente.'}, 'dorian': {'senuelo': 'La próxima vez avisa si el repelente viene con invitaciones para los amigos.', 'granada': 'Yo me apartaría un poco más. No de ti, [player_name!q]. De eso que vas a recoger.', 'pocion': 'Puedo cargar la mochila, vigilar el camino... ¿Por qué el trabajo de beber eso siempre acaba mirándome?', 'efecto': 'Bueno. Un sorbo, porque quiero, no porque sea mi turno de salir volando. Eh... me siento con fuerzas. Y con magia. ¿No podíamos empezar por esta?'}, 'wren': {'senuelo': 'Tres pacientes furiosos y ninguno piensa pagar la consulta. Danques, tu producto tiene un problema comercial.', 'granada': 'Yo no he recetado recoger explosivos. Que conste antes de que alguien confunda esto con consejo médico.', 'pocion': 'La última muestra explotó tarde. Si esta cura tarde, prefiero saberlo antes de firmar el certificado.', 'efecto': 'La fórmula y la dosis parecen razonables. La probaré. Hm. Recuperación de magia, menos agotamiento y ninguna detonación. Al fin una consulta sin sorpresas.'}, 'theron': {'senuelo': 'Anota ambos efectos por separado. Atracción de ejemplares y aumento de agresividad. Y deja espacio para lo que todavía no comprendemos.', 'granada': 'La ausencia de una explosión no demuestra que el mecanismo se haya detenido. Esa es precisamente la dificultad de tu propuesta.', 'pocion': 'Quiero ver la fórmula, la concentración y qué has probado antes. Haber sobrevivido a las otras dos cosas no es un método de selección.', 'efecto': 'Con esa dosis, acepto. La recuperación es perceptible... No, no escribas extraordinaria todavía. Escribe la cantidad y el tiempo. Y luego repetimos las mediciones.'}, 'elyra': {'senuelo': 'He visto bestias defender su territorio. Estas parecían dispuestas a perseguirnos hasta el siguiente reino.', 'granada': 'Podemos seguir vivos sin recuperar ese objeto. Me gustaría que esa opción constara en la conversación.', 'pocion': 'Mi edad no me hace inmune a los experimentos. Ni convierte esa botella en una buena idea.', 'efecto': 'Conozco los ingredientes. Probaré esa pequeña dosis. Es... cálida. La energía vuelve sin esa presión desagradable. Guarda la fórmula, Danques. Esta merece conservarse.'}, 'sable': {'senuelo': 'Si lo vendes como repelente, no aceptes devoluciones. Los clientes vendrán acompañados.', 'granada': '[player_name!q], cuando dices que vas a echarle una mano, no creo que esa sea la clase de mano que te está pidiendo el objeto.', 'pocion': 'Bonito argumento. Tú explotas y yo bebo lo que sobre. ¿También se reparten así los beneficios?', 'efecto': 'Está bien. Esa dosis, y porque yo acepto. Oh. Esto sí me devuelve magia y energía. No sonrías tanto, Danques: todavía te quedan dos fracasos que explicar.'}}
