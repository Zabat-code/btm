"""Deterministic student itinerary. No engine, clock mutation, RNG or rewards."""
from collections.abc import Mapping
from copy import deepcopy
PEOPLE=('perrin','lia')
STEPS={0:('preparar','ciudadela_plaza'),1:('playa','playa_ballenar'),2:('salidas','muelle_ballenar')}
SPLIT={'perrin':('perrin_lum','lum_archivo'),'lia':('lia_ext','ext_taberna')}
def normalizar(raw=None,legacy=0):
    src=deepcopy(dict(raw)) if isinstance(raw,Mapping) else {}
    n=legacy if isinstance(legacy,int) and not isinstance(legacy,bool) else 0
    base={'version':1,'stage':min(3,max(0,n)),'last_day':None,'seen':{},'legacy_reunited':n>=4 and 'stage' not in src}
    base.update(src)
    stage=base.get('stage');base['stage']=min(3,max(0,stage)) if isinstance(stage,int) and not isinstance(stage,bool) else 0
    day=base.get('last_day');base['last_day']=day if isinstance(day,int) and not isinstance(day,bool) and day>=0 else None
    base['seen']=deepcopy(dict(base['seen'])) if isinstance(base.get('seen'),Mapping) else {}
    return base

def _arrived(s,day):
    return isinstance(day,int) and (s['last_day'] is None or day>s['last_day'])

def ubicacion(raw,pid,day,slot='mañana'):
    if pid not in PEOPLE or slot not in ('mañana','tarde'):return None
    s=normalizar(raw)
    if s.get('legacy_reunited'):return None
    if s['stage'] and not _arrived(s,day):return None
    return STEPS[s['stage']][1] if s['stage']<3 else SPLIT[pid][1]

def evento(raw,node,day,slot,alive=PEOPLE,paused=False):
    if paused or slot not in ('mañana','tarde') or not isinstance(day,int) or isinstance(day,bool) or day<0:return None
    s=normalizar(raw)
    if s.get('legacy_reunited'):return None
    if s['stage']<3:
        if not all(pid in alive for pid in PEOPLE):return None
        event,target=STEPS[s['stage']]
        return event if node==target and (not s['stage'] or _arrived(s,day)) else None
    for pid,(event,target) in SPLIT.items():
        if pid in alive and node==target and _arrived(s,day) and not s['seen'].get(event):return event
    return None

def reparto_visible(existing,requested,limit=4):
    base=list(dict.fromkeys(pid for pid in existing if pid not in PEOPLE))
    people=list(dict.fromkeys(pid for pid in requested if pid in PEOPLE))
    return base+people if len(base)+len(people)<=max(limit,len(base)) else base

def transicion(raw,event,node,day,slot,alive=PEOPLE,paused=False):
    s=normalizar(raw)
    if not event or evento(s,node,day,slot,alive,paused)!=event:return s
    s['seen'][event]=True
    if s['stage']<3:s['stage']+=1;s['last_day']=day
    return s
