"""Pure, data-only culinary orders. Recipe details are revisable game design.
No RNG, engine, clock, gold, EXP, party recruitment or general edible-mob rule.
"""
from collections.abc import Mapping
from copy import deepcopy
ORDERS={
 'greta_puchero':{'host':'greta','node':'plaza','enemy':'jabalí_acorazado','item':'cul_corte_jabali','required':2,'slot_cost':1,'min_level':4,'title':('Puchero de plaza','Village stew'),'ingredient':('Corte de jabalí para Greta','Boar cut for Greta')},
 'coral_cazuela':{'host':'coral','node':'taberna_ballenar','enemy':'cangrejo_colosal','item':'cul_carne_cangrejo','required':2,'slot_cost':1,'title':('Cazuela de la costa','Coastal crab pot'),'ingredient':('Carne de cangrejo para Coral','Crab meat for Coral')}
}
ITEMS={row['item']:qid for qid,row in ORDERS.items()}
def normalizar(raw=None):
    s=deepcopy(dict(raw)) if isinstance(raw,Mapping) else {}
    s.setdefault('version',1)
    orders=s.get('orders',{})
    orders=deepcopy(dict(orders)) if isinstance(orders,Mapping) else {}
    for qid in ORDERS:
        if qid not in orders:orders[qid]={'phase':'offered','completed_day':None,'time_paid':False}
        elif isinstance(orders[qid],Mapping):
            orders[qid]=deepcopy(dict(orders[qid]));orders[qid].setdefault('phase','offered');orders[qid].setdefault('completed_day',None);orders[qid].setdefault('time_paid',orders[qid]['phase']=='done')
        else:orders[qid]={'phase':'invalid','legacy_value':orders[qid],'completed_day':None,'time_paid':False}
    s['orders']=orders
    s['learned']=deepcopy(dict(s['learned'])) if isinstance(s.get('learned'),Mapping) else {}
    return s

def aceptar(raw,qid):
    s=normalizar(raw)
    if qid in ORDERS and s['orders'][qid]['phase']=='offered':s['orders'][qid]['phase']='accepted'
    return s

def cantidad(inv,item):
    n=inv.get(item,0) if isinstance(inv,Mapping) else 0
    return n if isinstance(n,int) and not isinstance(n,bool) and n>=0 else 0

def estado(raw,inv,qid,available=True):
    if qid not in ORDERS:return 'unknown'
    s=normalizar(raw);phase=s['orders'][qid]['phase']
    if phase=='done':return 'done'
    if not available:return 'unavailable'
    if phase=='offered':return 'offered'
    if phase!='accepted':return 'blocked'
    row=ORDERS[qid]
    return 'ready' if cantidad(inv,row['item'])>=row['required'] else 'accepted'

def botin(raw,inv,enemy_id,dead=False,excluded=False,eligible_orders=None):
    if not dead or excluded:return []
    s=normalizar(raw);extra=[]
    for qid,row in ORDERS.items():
        if eligible_orders is not None and qid not in eligible_orders:continue
        if enemy_id==row['enemy'] and s['orders'][qid]['phase']=='accepted' and cantidad(inv,row['item'])<row['required']:
            extra.append((row['item'],1,0))
    return extra

def cocinar(raw,inv,qid,node,day,slot,available=True):
    s=normalizar(raw);inventory=deepcopy(dict(inv)) if isinstance(inv,Mapping) else {}
    if qid not in ORDERS or not available:return s,inventory,False
    row=ORDERS[qid]
    if node!=row['node'] or not isinstance(day,int) or isinstance(day,bool) or day<0 or slot not in ('mañana','tarde','noche'):return s,inventory,False
    if estado(s,inventory,qid)!='ready':return s,inventory,False
    inventory[row['item']]-=row['required']
    s['orders'][qid]['phase']='done';s['orders'][qid]['completed_day']=day;s['learned'][qid]=True;s['orders'][qid]['time_paid']=False
    return s,inventory,True


def pagar_tanda(raw,qid):
    """Return a once-only clock bill; actual clock belongs to the engine."""
    s=normalizar(raw)
    if qid not in ORDERS or s['orders'][qid]['phase']!='done' or s['orders'][qid]['time_paid']:return s,False
    s['orders'][qid]['time_paid']=True
    return s,True
