"""B09 phase helpers. Never mutates BattleState.fase ('fight'/'won'/...)."""
from copy import deepcopy
from btm_final_policy import PHASE_ACTIONS
SELECCIONADOR_POR_FASE={0:'ninguno',1:'sombra_riffle',2:'lucyfer_volante',3:'coloso_obsidiana'}
ORDEN_FASES=[1,2,3]
RECURSOS_VISIBLES=[{'id':a,'tipo':'accion','nombre':a} for a in PHASE_ACTIONS[3]]

def seleccionar_ia(fase):
    return SELECCIONADOR_POR_FASE.get(fase,'ninguno')

def es_transicion_valida(origen,destino):
    return (origen,destino) in ((0,1),(1,2),(2,3))

def transicion(al_participante,destino,estado_antiguo):
    if not es_transicion_valida(al_participante,destino):
        return {'valido':False,'error':'Transición fuera de secuencia; migrar/reintentar explícitamente'}
    r={'valido':True,'desde':al_participante,'hasta':destino,'guardado':deepcopy(estado_antiguo)}
    if destino==2:r['grupo_en_tierra']=True
    if destino==3:r['suelo']='derrumbado'
    return r

def recursos_disponibles(fase):
    return [{'id':a,'tipo':'accion','nombre':a} for a in PHASE_ACTIONS.get(fase,())]
