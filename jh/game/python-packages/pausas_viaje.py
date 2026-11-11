"""Optional travel pauses; no calendar, teleportation, cure or festival claim."""
from collections.abc import Mapping
from copy import deepcopy
PEOPLE=('dorian','mira','theron','wren','elyra','sable')
SAFE_STAGES=('extenia','mundo_abierto','despedida','terminada')
IDEAS=('comida','juegos','paseo')
EVENTS={'playa':{'node':'playa_ballenar','slot':'tarde','slot_cost':1},'preparativos':{'node':'rov_reunion','slot':'tarde','slot_cost':0}}

def normalizar(raw=None):
    s=deepcopy(dict(raw)) if isinstance(raw,Mapping) else {}
    s.setdefault('version',1);s.setdefault('festival_completed',False)
    if 'seen' not in s:s['seen']={}
    elif not isinstance(s['seen'],Mapping):s['invalid_legacy_seen']=s['seen'];s['seen']={};s['locked']=True
    else:s['seen']=deepcopy(dict(s['seen']))
    if 'draft' not in s:s['draft']={}
    elif not isinstance(s['draft'],Mapping):s['invalid_legacy_draft']=s['draft'];s['draft']={};s['locked']=True
    else:s['draft']=deepcopy(dict(s['draft']))
    return s

def participantes(selected):
    result=[]
    if not isinstance(selected,(list,tuple)):return ()
    for pid in selected:
        if pid in PEOPLE and pid not in result:result.append(pid)
    return tuple(result)

def ofertas(raw,node,day,slot,stage,rescued,selected,paused=False):
    s=normalizar(raw);people=participantes(selected)
    if s.get('locked') or paused or not rescued or stage not in SAFE_STAGES:return ()
    if not isinstance(day,int) or isinstance(day,bool) or day<0:return ()
    if node=='playa_ballenar' and slot=='tarde' and len(people)>=2 and 'playa' not in s['seen']:return ('playa',)
    if node=='rov_reunion' and slot=='tarde' and 'wren' in people and not s.get('festival_completed'):return ('preparativos',)
    return ()

def registrar_playa(raw,node,day,slot,stage,rescued,selected,paused=False):
    s=normalizar(raw)
    if 'playa' not in ofertas(s,node,day,slot,stage,rescued,selected,paused):return s,False
    s['seen']['playa']={'day':day,'participants':list(participantes(selected)),'time_paid':False}
    return s,True

def pagar_tanda(raw):
    s=normalizar(raw);row=s['seen'].get('playa')
    if not isinstance(row,Mapping) or row.get('time_paid',True):return s,False
    updated=dict(row);updated['time_paid']=True
    s['seen']['playa']=updated
    return s,True

def elegir_borrador(raw,idea,node,day,slot,stage,rescued,selected,paused=False):
    s=normalizar(raw)
    if idea not in IDEAS or 'preparativos' not in ofertas(s,node,day,slot,stage,rescued,selected,paused):return s,False
    if s['draft'].get('idea')==idea:return s,False
    s['draft'].update(idea=idea,day=day,planning_party=list(participantes(selected)),status='provisional_venue_and_date_unconfirmed')
    return s,True
