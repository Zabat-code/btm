"""B10: route/read-only decision + local versioned save migration.
No clock edits, rewards, epilogues, global resets or 12-turn substitutes.
"""
from copy import deepcopy

CONFIG_FASE_TARDE={'umbral_dias':15,'hp':2.0,'agi':1.20,'df':1.15,'mdef':1.15}

def route_status(day,avion):
    days=day-avion.get('dia_obtencion',day)  # matches 69's missing-field fallback
    late=days>=CONFIG_FASE_TARDE['umbral_dias']
    return {'days_since_plane':days,'late':late,'entry_phase':3 if late else 1,
            'ysolda_survives':bool(avion.get('ruta_directa_ysolda',False)
                                   and not avion.get('salio_del_continente',False) and not late)}

def migrate_final(final,active_actor=None,late=False):
    """Copy migration, never mutate supplied final. Caller explicitly adopts it.
    Legacy phase1/2 = human victories -> completed new human1. Legacy phase3
    victory is grandfathered: do NOT reopen an already won final for the colossus.
    In-flight old Lucyfer retains current HP/MP/CTB, is reattached as new phase2.
    """
    result=deepcopy(final)
    if 'btm_b' not in result:
        old=int(result.get('fase',0))
        if old not in (0,1,2,3):raise ValueError('Fase legacy desconocida')
        completed=3 if result.get('terminado') or old==3 else 1 if old in (1,2) else 0
        result['btm_b']={'version':2,'completed':completed,'legacy_fase':old,
                         'legacy_snapshot':deepcopy(final),'late':bool(late),
                         'committed':[],'transitions':[],'legacy_active':False}
    data=result['btm_b']
    if late and data['completed'] < 3:
        data['late']=True  # re-entry after day15 also skips remaining early phases
    if data.get('version')!=2:raise ValueError('Versión futura de final: no degradar')
    if active_actor is not None and not result.get('terminado'):
        profile=getattr(active_actor,'ai_profile',None)
        if profile in ('lucifer_campana','destigio_final') and not hasattr(active_actor,'btm_final_phase'):
            active_actor.btm_final_phase=2 if profile=='lucifer_campana' else 1
            active_actor.btm_final_data=None
            # Old pending fixed charge cannot create a free/unannounced new hit.
            active_actor.cargando_ataque=False
            data['legacy_active']=True
    return result

def new_attempt(final):
    data=final['btm_b']
    if final.get('terminado') or data['completed']>=3:return None
    return 3 if data['late'] else data['completed']+1

def complete_phase(final,phase,won):
    data=final['btm_b']
    if won is not True or phase in data['committed'] or phase<=data['completed']:
        return False
    expected=new_attempt(final)
    if phase!=expected:raise ValueError('Victoria fuera de secuencia')
    data['completed']=phase
    data['committed'].append(phase)
    final['fase']=phase  # numeric meaning is explicitly versioned by btm_b
    return True

def transition_once(final,key):
    seen=final['btm_b']['transitions']
    if key in seen:return False
    seen.append(key)
    return True

def scale_late(actor):
    if getattr(actor,'btm_late_scaled',False):return actor
    actor.hp_max*=2
    actor.hp=actor.hp_max
    for stat in ('agi','df','mdef'):
        setattr(actor,stat,int(getattr(actor,stat)*CONFIG_FASE_TARDE[stat]))
    actor.btm_late_scaled=True
    return actor
