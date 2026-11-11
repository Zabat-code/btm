"""Staged birthday/support scenes. New partial gathering stays distinct from
confirmed all-arcs good epilogue. No CG is fabricated or unlocked here.
"""
from cierre_guion import ROMANCE

NAMES={'dorian':'Dorian','mira':'Mira','theron':'Theron','wren':'Wren','elyra':'Elyra','sable':'Sable','gorrak':'Gorrak','ysolda':'Ysolda','bram':'Bram','ralf':'Ralf'}


def _nodes(rows, language):
    if language not in ('es','en'):raise ValueError('Unsupported language')
    index=1 if language=='es' else 2
    return [{'speaker':r[0],'text':r[index]} for r in rows]


def render_support(ending_plan, language='es'):
    if not ending_plan.get('available'):return {'scenes':[],'available':False}
    royal=ending_plan['bram_variant']=='herrero_real'
    rows=[(None,'Bram vuelve a ejercer como herrero real en Extenia. El cargo no le quita el hollín de las manos ni hace más fáciles las palabras que siempre le costaron.' if royal else 'Bram sigue trabajando con Thrain en Ciudadela. El fuego de la forja y las herramientas tienen un lugar; las conversaciones difíciles todavía requieren una pausa.',
                'Bram returns to his work as royal smith in Extenia. The position does not remove the soot from his hands or make the words he always struggled with come any more easily.' if royal else 'Bram keeps working with Thrain in the Citadel. The forge fire and the tools have their places. Difficult conversations still require a pause.'),
          ('bram','Si vas a quedarte mirando, aparta eso de la mesa. Luego hablamos.','If you are going to stand there watching, move that off the table. We will talk after.'),
          (None,'Cuando termina, deja el martillo. No inventa otro encargo para retrasar el momento.','When he finishes, he puts the hammer down. He does not invent another job to put the moment off.')]
    scenes=[{'id':'bram_'+ending_plan['bram_variant'],'nodes':_nodes(rows,language),'living_actors':['bram'],'new_cg_complete':False}] if ending_plan.get('bram_status')=='alive' and ending_plan.get('bram_present',True) else []
    ysolda=ending_plan['ysolda_status']
    if ysolda=='alive' and ending_plan.get('ysolda_present',True):
        rows=[(None,'Ysolda conserva su bastón y su manera de mirar antes de responder. Acepta ayuda cuando el cansancio llega; esta vez no hace falta que una crisis se lo imponga.','Ysolda keeps her staff and her habit of looking carefully before answering. She accepts help when she tires. This time, it does not take a crisis to make her do so.'),
              ('ysolda','Podemos seguir cuidando a los demás sin fingir que ninguno necesita sentarse. Empieza tú. Yo voy después.','We can keep caring for people without pretending none of us needs to sit down. You first. I will follow.'),
              (None,'Sobrevivir no vuelve pequeño lo que hizo. Le deja días que todavía puede elegir, y personas con quienes compartirlos.','Surviving does not diminish what she did. It leaves her days she can still choose, and people to share them with.')]
        scenes.append({'id':'ysolda_alive','nodes':_nodes(rows,language),'living_actors':['ysolda'],'new_cg_complete':False})
    elif ysolda=='dead':
        rows=[(None,'El bastón de Ysolda queda junto a la puerta. A veces una pregunta llega hasta la garganta antes de que el silencio recuerde que ya no puede contestarla.','Ysolda’s staff remains beside the door. Sometimes a question reaches the throat before the silence reminds them she can no longer answer.'),
              (None,'Su nombre sí puede decirse. No borra la despedida ni trae otra respuesta del lago; permite recordar también los días en que hizo falta una manta, una cama o alguien que no levantara la voz.','Her name can be spoken. It does not erase the farewell or bring another answer from the lake. It makes room to remember the days when what was needed was a blanket, a bed or someone who did not raise their voice.')]
        scenes.append({'id':'ysolda_dead','nodes':_nodes(rows,language),'living_actors':[],'new_cg_complete':False})
    return {'available':True,'scenes':scenes,'needs_state_reconciliation':ysolda=='unknown','changes_game_state':False}


def render_birthday(ending_plan, birthday, language='es'):
    if not birthday.get('available'):return {'available':False,'nodes':[]}
    attendees=set(birthday['attendees']);rows=[]
    edad=birthday['frame']['age']
    inicio='La cabaña del sur vuelve a llenarse de preparativos. Han dispuesto '+str(edad)+' velas para celebrar el cumpleaños que el viaje dejó pendiente.'
    rows.append((None,inicio,inicio))  # New Spanish source; reconcile English at beta.
    if birthday['kind']=='partial_birthday':
        rows.append((None,'La mesa no tiene por qué fingir que todos los caminos terminaron juntos. Se prepara para quienes pueden y eligieron venir.','The table does not have to pretend every road ended together. It is set for the people who could come and chose to.'))
    else:
        rows.append((None,'Los sitios se acomodan al llegar, entre una mochila que estorba y una silla que alguien acerca desde la pared. Nadie tiene aspecto de estar esperando una orden.','Places are made as people arrive, between a bag in the way and a chair brought over from the wall. Nobody looks as though they are waiting for an order.'))
    if 'bram' in attendees:
        rows.extend([
            (None,'Bram llega con hollín en una mano. Lo descubre al buscar dónde apoyarla y la esconde un momento contra el delantal.','Bram arrives with soot on one hand. He notices it while looking for somewhere to rest it and briefly hides it against his apron.'),
            ('bram','Feliz cumpleaños, [player_name!q]. Este año no voy a mandarte a entregar nada.','Happy birthday, [player_name!q]. I am not sending you out on a delivery this year.'),
            ('prota','¿Ni siquiera si me quedo sentado?','Not even if I stay seated?'),
            ('bram','Prueba.','Try it.'),
        ])
    if 'ysolda' in attendees and 'bram' in attendees:
        rows.extend([
            ('ysolda','Yo apoyo la prueba. Pero primero, Bram, las manos.','I approve of the experiment. Your hands first, though, Bram.'),
            (None,'Ysolda aparta una taza para él y se sienta antes de ofrecerse a resolver otra cosa.','Ysolda moves a cup aside for him and sits down before offering to take care of anything else.'),
        ])
    elif 'ysolda' in attendees:
        texto='Podemos sentarnos un rato. Lo demás puede esperar.'
        rows.append(('ysolda',texto,texto))
    if 'ralf' in attendees:
        texto='Wren guarda un sitio para Ralf y deja que sea él quien escoja dónde sentarse.'
        rows.append((None,texto,texto))
    if 'mira' in attendees:
        rows.append((None,'Mira deja una jarra y busca su propio sitio antes de volver a ordenar la mesa.','Mira puts down a jug and looks for her own seat before doing any more tidying.'))
        if 'wren' in attendees:
            rows.extend([
                ('wren','Aquí. No es un turno de trabajo.','Here. This is not a shift.'),
                ('mira','Ya lo sé. Estaba buscando la silla, no otra tarea.','I know. I was looking for the chair, not another job.'),
                ('wren','Entonces vamos mejorando.','Then we are making progress.'),
            ])
        else:rows.append(('mira','Si alguien necesita algo, puede levantarse. Hoy pienso comprobar si eso funciona.','If anyone needs something, they can get up. Today I intend to find out whether that works.'))
    elif 'wren' in attendees:
        rows.append(('wren','He reservado la tarde entera. No me miren así: sé reconocer una urgencia. Esto no lo es.','I saved the whole afternoon. Do not look at me like that. I know an emergency when I see one. This is not one.'))
    if 'dorian' in attendees:
        rows.append(('dorian','Vine sin armadura. Pensé que convenía dejar alguna posibilidad de sentarme.','I came without armour. I thought I should leave myself a chance of sitting down.'))
        if 'sable' in attendees:
            rows.extend([
                ('sable','Podrías empezar por intentarlo. Llevas un rato vigilando la puerta.','You could start by trying. You have been watching the door for a while.'),
                ('dorian','Estaba buscando dónde dejar la mochila.','I was looking for somewhere to put my bag.'),
                ('sable','Claro. Una mochila muy peligrosa.','Of course. A very dangerous bag.'),
            ])
    elif 'sable' in attendees:
        rows.append(('sable','Si esto acaba en un discurso, avisen antes. Quiero tener algo en la mano para distraerme.','If this is going to turn into a speech, warn me first. I want something in my hand to distract me.'))
    if 'theron' in attendees:
        rows.append(('theron','No preparé un discurso. Sólo unas notas para evitar omitir algo importante.','I did not prepare a speech. Only a few notes to avoid leaving out anything important.'))
        if 'elyra' in attendees:
            rows.extend([
                ('elyra','Qué considerado. ¿Cuántas páginas?','How thoughtful. How many pages?'),
                ('theron','Es una hoja plegada.','It is one folded sheet.'),
                ('elyra','Ah. Una distinción importantísima.','Ah. A very important distinction.'),
            ])
    elif 'elyra' in attendees:
        rows.append(('elyra','Otro cumpleaños y todavía consigues encontrar problemas interesantes. Espero que no estés pensando en corregirte.','Another birthday and you still manage to find interesting trouble. I hope you are not planning to mend your ways.'))
    if birthday['memorials']:
        names=', '.join(NAMES[p] for p in birthday['memorials'])
        rows.append((None,'Hay un momento para nombrar a quienes faltan: '+names+'. Nadie intenta llenar sus sitios hablando por ellos.','There is a moment to name those who are missing: '+names+'. Nobody tries to fill their places by speaking for them.'))
    for partner in birthday['partners_present']:
        es,en=ROMANCE[partner];rows.append((partner,es,en))
    if len(attendees)>1:
        rows.append(('prota','Me alegra que estén aquí.','I am glad you are here.'))
    else:
        texto='Todavía me queda lo que compartimos.'
        rows.append(('prota',texto,texto))
    if 'bram' in attendees:
        rows.append((None,'Bram acerca la silla con el pie. Esta vez, [player_name!q] se sienta antes de buscar otra cosa que hacer.','Bram nudges the chair out with his foot. This time, [player_name!q] sits down before finding something else to do.'))
    else:
        texto='[player_name!q] acerca una silla y se sienta. Los lugares vacíos no necesitan que nadie hable por ellos.'
        rows.append((None,texto,texto))
    if birthday.get('photo_asset_complete'):
        rows.append((None,'El clic de la cámara guarda ese instante, con quienes de verdad pudieron compartirlo.','The camera’s click keeps that moment, with the people who were truly able to share it.'))
    nodes=_nodes(rows,language)
    assert all(n['speaker'] is None or n['speaker'] in attendees for n in nodes),'Non-attendee given dialogue'
    return {'available':True,'nodes':nodes,'kind':birthday['kind'],
            'photo_scene_ready':bool(birthday.get('photo_asset_complete')),
            'pending_stage_direction':None if birthday.get('photo_asset_complete') else 'Original illustrated birthday CG not created/bound; do not substitute a dialogue-sprite lineup.',
            'changes_game_state':False}
