"""A25b bounded scene memory; scene writing is separate from author canon.
No game globals, rewards, RNG, automatic companion or clock mutation.
"""
from collections.abc import Mapping
from copy import deepcopy
SCENES=('pulso','carga','oficio')
def normalizar(raw=None):
    s=deepcopy(dict(raw)) if isinstance(raw,Mapping) else {}
    s.setdefault('version',1)
    if 'seen' not in s:s['seen']={}
    return s

def disponibles(raw,context):
    s=normalizar(raw)
    if not isinstance(s.get('seen'),Mapping):return ()
    if not context.get('bram_present') or context.get('story_busy') or not context.get('initial_weapon'):return ()
    node=context.get('node');arrival=context.get('arrival');hired=context.get('hired')
    out=[]
    if not arrival and node=='forja':out.append('pulso')
    if arrival and node in ('barrio_refugiados','herreria_thrain'):out.append('carga')
    if hired and node=='herreria_thrain':out.append('oficio')
    return tuple(sid for sid in out if sid not in s['seen'])

def iniciar(raw,scene,context,day):
    s=normalizar(raw)
    if not isinstance(day,int) or isinstance(day,bool) or day<0 or scene not in disponibles(s,context):return s,False
    s['seen']=dict(s['seen']);s['seen'][scene]={'day':day,'node':context['node'],'time_paid':False}
    return s,True

def pagar(raw,scene):
    s=normalizar(raw)
    seen=s.get('seen')
    if not isinstance(seen,Mapping):return s,False
    row=seen.get(scene)
    if not isinstance(row,Mapping) or row.get('time_paid',True):return s,False
    updated_seen=dict(seen)
    updated_row=dict(row)
    updated_row['time_paid']=True
    updated_seen[scene]=updated_row
    s['seen']=updated_seen
    return s,True
