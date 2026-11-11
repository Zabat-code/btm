"""Save-compatible, pure state transitions for Maque. No engine/global state."""
from copy import deepcopy

BASE = dict(version=1, lio='no_visto', fase='dormida', proxima_noche=None,
            ultima_noche=None, perdidos=(), marca=False, salas=(), foco=False,
            recompensa=False, refugiados='pendiente',rescate_dia=None,testimonios=False)
EVENTOS = frozenset(('hallar_lio','acompanar_lio','recuerdo_lio','integrar_lio',
    'activar','noche','informar_1','investigar','informar_2','preparar_guardia',
    'vigilar','entrar','zombis','aranas','foco','vencer_maque','cerrar_rescate',
    'cobrar','ofrecer_refugiados','entregar_refugiados','escuchar_testimonios'))

def normalizar(estado=None):
    resultado=deepcopy(BASE)
    if isinstance(estado,dict):resultado.update(deepcopy(estado))
    resultado['perdidos']=tuple(resultado.get('perdidos') or ())
    resultado['salas']=tuple(resultado.get('salas') or ())
    return resultado

def _siguiente_noche(s,dia,bloque):
    return max(dia+(bloque=='noche'),(s['ultima_noche']+1) if s['ultima_noche'] is not None else dia)

def transicion(estado,evento,dia,bloque,preparado=False):
    if evento not in EVENTOS:raise ValueError('Evento Maque desconocido: '+str(evento))
    s=normalizar(estado)
    fase=s['fase']
    intro={'hallar_lio':('no_visto','encontrado'),'acompanar_lio':('encontrado','entregado'),
           'recuerdo_lio':('entregado','recuerdo'),'integrar_lio':('recuerdo','integrado')}
    if evento in intro:
        antes,despues=intro[evento]
        if s['lio']==antes:s['lio']=despues
    elif evento=='activar' and fase=='dormida' and preparado and s['lio']=='integrado':
        s.update(fase='espera_1',proxima_noche=_siguiente_noche(s,dia,bloque))
    elif evento=='noche' and bloque=='noche' and fase in ('espera_1','espera_2'):
        if dia>=s['proxima_noche'] and dia!=s['ultima_noche']:
            pid='milo_orfanato' if fase=='espera_1' else 'nico_orfanato'
            s.update(fase='falta_1' if fase=='espera_1' else 'falta_2',
                     perdidos=s['perdidos']+(pid,),ultima_noche=dia)
    elif evento=='informar_1' and fase=='falta_1':s['fase']='indicios'
    elif evento=='investigar' and fase=='indicios':
        s.update(fase='espera_2',proxima_noche=_siguiente_noche(s,dia,bloque))
    elif evento=='informar_2' and fase=='falta_2':s['fase']='preparar_guardia'
    elif evento=='preparar_guardia' and fase=='preparar_guardia':
        s.update(fase='guardia',proxima_noche=_siguiente_noche(s,dia,bloque))
    elif evento=='vigilar' and fase=='guardia' and bloque=='noche' and dia>=s['proxima_noche'] and dia!=s['ultima_noche']:
        s.update(fase='rastro',marca=True,perdidos=s['perdidos']+('lio',),ultima_noche=dia)
    elif evento=='entrar' and fase in ('rastro','cueva') and bloque=='noche':s['fase']='cueva'
    elif evento=='zombis' and fase=='cueva' and 'zombis' not in s['salas']:
        s['salas']+=('zombis',)
    elif evento=='aranas' and fase=='cueva' and 'zombis' in s['salas'] and 'aranas' not in s['salas']:
        s['salas']+=('aranas',)
    elif evento=='foco' and fase=='cueva' and 'aranas' in s['salas']:s['foco']=True
    elif evento=='vencer_maque' and fase=='cueva' and s['foco']:s['fase']='rescate'
    elif evento=='cerrar_rescate' and fase=='rescate':s.update(fase='cerrada',perdidos=(),rescate_dia=dia)
    elif evento=='escuchar_testimonios' and testimonios_pendientes(s,dia,bloque):s['testimonios']=True
    elif evento=='cobrar' and fase=='cerrada':s['recompensa']=True
    elif evento=='ofrecer_refugiados' and preparado and s['refugiados']=='pendiente':s['refugiados']='encargo'
    elif evento=='entregar_refugiados' and s['refugiados']=='encargo':s['refugiados']='entregados'
    return s


def testimonios_pendientes(estado,dia,bloque,interrumpido=False):
    s=normalizar(estado)
    return bool(s['fase']=='cerrada' and not s['testimonios'] and not s['perdidos']
        and not interrumpido and bloque in ('mañana','tarde')
        and (s['rescate_dia'] is None or dia>s['rescate_dia']))

def accion_maque(turno):
    # Local technical cadence, not a new canonical spell or status.
    return ('aviso','vida','mana','sombra','paralisis','veneno','confusion')[int(turno)%7]

def requisitos_inicio(milo_tratamiento,pan_orfanato,flags):
    """Use the active care-quest state, not the obsolete QA-only history int.

    Completion means the remedy was handed to Nerea; it is not an assertion
    that the child is fully cured. No migration, reward or clock mutation.
    """
    return bool(milo_tratamiento=='completada' and pan_orfanato=='completada'
        and flags.get('orfanato_abierto') and flags.get('llegada_ciudadela')
        and not flags.get('asalto_ciudadela_iniciado')
        and not flags.get('demo_destigio_resuelto'))
