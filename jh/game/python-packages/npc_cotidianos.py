"""A26 first vertical slice. Memory policy only, no placement/scheduler/reward.
Original NPC IDs remain unchanged; persona is an existing guard presentation.
"""
from collections.abc import Mapping
from copy import deepcopy
from typing import Any
CATALOG={'guardia_muralla':('corpulento',('puesto','comida','thrain')),'guardia_coliseo_izq':('rubio_alto',('arena','cortesia','elyra'))}
CATALOG.update({
 'vec_lum_ceria':('base',('fed_etiquetas','fed_letra','fed_luciana')),
 'celin_lumensia':('base',('cos_oficio','cos_ensayo','cos_enzo')),
 'vela_lumensia':('base',('pru_casa','pru_descanso','pru_agata')),
})
CATALOG.update({
 'vec_lum_naire':('base',('luc_plantas','luc_jardin','luc_lorenzo')),
 'vec_lum_uren':('base',('enz_mesas','enz_silencio','enz_cosme')),
 'vec_lum_yuren':('base',('mar_archivo','mar_lectura','mar_luciana')),
})
CATALOG.update({
 'vec_bal_bela':('base',('bri_avisos','bri_pausa','bri_coral')),
 'vec_bal_eume':('base',('dol_entrega','dol_pasos','dol_carta')),
 'vec_bal_falen':('base',('est_envios','est_muelle','est_ciudadela')),
})
CATALOG.update({
 'vec_bal_odel':('base',('leo_bisagras','leo_marcas','leo_salome')),
 'vec_bal_lisel':('base',('sal_rayas','sal_preguntas','sal_pausa')),
 'vec_bal_otil':('base',('fer_entrega','fer_pesas','fer_mostrador')),
})
CATALOG.update({
 'vec_bal_senae':('base',('nes_paso','nes_propios','nes_jacinta')),
 'vec_bal_iria':('base',('esp_ruta','esp_paseo','esp_baltasar')),
 'vec_bal_naldo':('base',('gon_barca','gon_casa','gon_companero')),
})
DAILY_LIMIT=3
VARIANT_CONTEXTS={'fer_pesas':('pendiente','resuelto'),'bri_coral':('pendiente','resuelto'),'dol_carta':('pendiente','resuelto'),'enz_cosme':('draft','finished'),'cos_ensayo':('draft','finished'),'pru_descanso':('learning','settled'),'pru_agata':('learning','settled')}
def contexto_variante(topic,completed_stories=()):
    done=completed_stories if isinstance(completed_stories,(list,tuple,set,frozenset)) else ()
    if topic in ('cos_ensayo','enz_cosme'):return 'finished' if 'LUM-02' in done else 'draft'
    if topic in ('pru_descanso','pru_agata'):return 'settled' if 'LUM-04' in done else 'learning'
    if topic=='bri_coral':return 'resuelto' if 'BAL-04' in done else 'pendiente'
    if topic=='dol_carta':return 'resuelto' if 'BAL-02' in done else 'pendiente'
    if topic=='fer_pesas':return 'resuelto' if 'BAL-03' in done else 'pendiente'
    return 'default'


def normalizar(raw:Any=None)->dict[str,Any]:
    s=deepcopy(dict(raw)) if isinstance(raw,Mapping) else {}
    s.setdefault('version',1);s.setdefault('actors',{})
    return s

def _record(s:dict[str,Any],npc:str,persona:str,day:int):
    if not isinstance(s.get('version'),int) or isinstance(s.get('version'),bool) or s['version']!=1:return None
    if not isinstance(npc,str) or not isinstance(persona,str):return None
    if not isinstance(day,int) or isinstance(day,bool) or day<0 or npc not in CATALOG or CATALOG[npc][0]!=persona:return None
    actors=s.get('actors')
    if not isinstance(actors,Mapping):return None
    actor=actors.get(npc,{})
    if not isinstance(actor,Mapping):return None
    prior=actor.get(persona)
    if prior is None:return {'day':day,'seen':[],'counts':{}}
    if not isinstance(prior,Mapping):return None
    row=deepcopy(dict(prior));stored_day=row.get('day');seen=row.get('seen');counts=row.get('counts')
    if not isinstance(stored_day,int) or isinstance(stored_day,bool) or day<stored_day:return None
    if not isinstance(seen,(list,tuple)) or not all(isinstance(t,str) for t in seen):return None
    if not isinstance(counts,Mapping) or any(not isinstance(v,int) or isinstance(v,bool) or v<0 for v in counts.values()):return None
    if day>stored_day:row['day']=day;row['seen']=[]
    return row

def opciones(raw,npc,persona,day):
    s=normalizar(raw);row=_record(s,npc,persona,day)
    if row is None or len(set(row['seen']))>=DAILY_LIMIT:return ()
    return tuple(topic for topic in CATALOG[npc][1] if topic not in row['seen'])

def tomar(raw,npc,persona,day,topic,variant_sizes,variant_context=None):
    s=normalizar(raw)
    if topic not in opciones(s,npc,persona,day):return s,None
    row=_record(s,npc,persona,day)
    if row is None or not isinstance(variant_sizes,Mapping):return s,None
    size=variant_sizes.get(topic)
    if not isinstance(size,int) or isinstance(size,bool) or size<1:return s,None
    allowed=VARIANT_CONTEXTS.get(topic,('default',))
    if variant_context is None:variant_context=allowed[0]
    if variant_context not in allowed:return s,None
    counter_key=topic if variant_context=='default' else topic+'::'+variant_context
    used=row['counts'].get(counter_key,0);variant=used if used<size else None
    updated_row=dict(row);updated_row['seen']=list(row['seen'])+[topic]
    counts=dict(row['counts']);counts[counter_key]=min(used+1,size);updated_row['counts']=counts
    actors=dict(s['actors']);actor=dict(actors.get(npc,{}));actor[persona]=updated_row;actors[npc]=actor;s['actors']=actors
    return s,{'npc_id':npc,'persona':persona,'day':day,'topic':topic,'variant':variant,'exhausted':variant is None,'variant_context':variant_context}
