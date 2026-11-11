"""Thin actor-bound adapter for the existing policy; no CTB/reward engine."""
from btm_final_policy import BTMFinalPolicy
from fase2_lucyfer import configure
from fase10_ysolda_rutas import scale_late

def attach(actor,phase,config=None):
    if phase not in (1,2,3):raise ValueError('Fase inválida')
    if getattr(actor,'btm_final_data',None) and getattr(actor,'btm_final_phase',None)==phase:
        return actor
    actor.btm_final_phase=phase
    p=BTMFinalPolicy(config=config);p.establecer_fase(phase)
    actor.btm_final_data=p.guardar()
    actor.btm_final_result=None
    return actor

def dispatch(actor,heroes,ports,rng,previous,forced=None):
    phase=getattr(actor,'btm_final_phase',None)
    if phase not in (1,2,3):return previous(actor)
    if not getattr(actor,'btm_final_data',None):attach(actor,phase)
    p=BTMFinalPolicy();p.cargar(actor.btm_final_data)
    # Crucial: no policy singleton; data follows this actor through save/load.
    result=p.act(actor,heroes,ports,rng,forced=forced)
    actor.btm_final_data=p.guardar()
    actor.btm_final_result=result
    return result

def carry_action_state(actor,previous):
    """New battle actor, same final: carry rarity counters, never HP/MP/charge."""
    if previous:
        from copy import deepcopy
        data=actor.btm_final_data
        data['cooldowns']=deepcopy(previous.get('cooldowns',{}))
        data['actions']=previous.get('actions',0)
    return actor

def after_load(enemies):
    for actor in enemies:
        if getattr(actor,'btm_final_data',None):
            p=BTMFinalPolicy();p.cargar(actor.btm_final_data)
            actor.btm_final_data=p.guardar()
            actor.btm_final_result=None

def cancel_actor(actor):
    if getattr(actor,'btm_final_data',None):
        p=BTMFinalPolicy();p.cargar(actor.btm_final_data);p.interrupt()
        actor.btm_final_data=p.guardar()
    actor.btm_final_result=None

def make_enemy(factory,phase,late,assets,config=None):
    data={1:('Destigio',38,'campana_destigio',1.5,'sombra'),
          2:('Lucyfer',40,'campana_lucifer',2.1,'luz'),
          3:('Destigio',40,assets.get('coloso.idle'),2.1,'sombra')}
    name,lv,img,scale,element=data[phase]
    if not img:raise FileNotFoundError('coloso.idle: falta sprite separado aprobado')
    actor=factory(name,lv,img,scale,element,'btm_final_b')
    if phase==2:configure(actor)
    if phase==3 and late:scale_late(actor)
    return attach(actor,phase,config)

def pose_key(result):
    phase,action,stage=result['phase'],result.get('action'),result['stage']
    prefix={1:'humano',2:'lucyfer',3:'coloso'}[phase]
    if stage=='charge':return prefix+('.unholy_dos_manos' if phase==3 else '.unholy_carga')
    if action=='lanza':return prefix+'.lanza_impacto'
    if action in ('manos','brazo_extensible'):return prefix+'.manos_impacto'
    if stage=='guard':return prefix+'.cubrir_alas' if phase==2 else prefix+'.guardia'
    if stage=='recover':return prefix+'.conjuro_recuperar'
    return prefix+'.conjuro' if stage=='impact' else prefix+'.idle'

STATE_NAMES = {
 'calor':('Calor','Heat'),'quemadura':('Quemadura','Burn'),'incendio':('Incendio','Ablaze'),
 'mojado':('Mojado','Wet'),'frio':('Frío','Chill'),'congelado':('Congelado','Frozen'),
 'mareo':('Mareo','Dizziness'),'desorientado':('Desorientado','Disorientation'),
 'confusion':('Confusión','Confusion'),'pesado':('Pesado','Heavy'),'aturdido':('Aturdido','Stun'),
 'paralisis':('Parálisis','Paralysis'),'vulnerable':('Vulnerable','Vulnerability'),
 'maldicion':('Maldición','Curse'),'eclipse':('Eclipse','Eclipse'),'veneno':('Veneno','Poison'),
 'ceguera':('Ceguera','Blindness'),'fangoso':('Fangoso','Mired'),'sueno':('Sueño','Sleep'),
 'sangrado':('Sangrado','Bleeding'),'debilidad':('Debilidad','Weakness'),
 'silencio':('Silencio','Silence'),'condena':('Condena','Doom')}
ACTION_NAMES={'rafaga_sombra':('Ráfaga de Sombra','Shadow burst'),'rayo_sombra':('Rayo de Sombra','Shadow ray'),
 'onda_sombra':('Onda de Sombra','Shadow wave'),'lanza':('Lanza','Spear'),'luz':('Luz','Light'),
 'sombra':('Sombra','Shadow'),'manos':('Manos','Hands'),'esfera_miasma':('Esfera de Miasma','Miasma orb'),
 'brazo_extensible':('Brazo de Miasma','Reaching arm'),'unholy':('unholy','unholy')}

def result_text(result,english=False):
    action=result.get('action') or ('acción' if not english else 'action')
    action=ACTION_NAMES.get(action,(action,action))[int(english)]
    stage=result['stage']
    if stage=='charge':
        return ('unholy: una esfera negra y blanca se concentra. Defender reduce el impacto; la carga termina en la próxima acción del jefe.' if not english else
                'unholy: a black-and-white orb gathers. Defending reduces the impact; the boss fires on its next action.')
    if stage=='cancel':return 'La carga se disipa.' if not english else 'The charge dissipates.'
    if stage=='recover':return 'Recupera la postura tras unholy.' if not english else 'Recovers after unholy.'
    if stage=='guard':return 'Se cubre.' if not english else 'Takes a defensive stance.'
    if stage=='wait':return 'No puede conjurar: conserva sus recursos y espera.' if not english else 'Unable to cast, it waits without restoring MP.'
    if stage in ('idle','illegal'):return 'Sin acción válida.' if not english else 'No valid action.'
    if result.get('states') is not None:
        parts=[]
        for report in result['states']:
            names=', '.join(STATE_NAMES.get(e,(e,e))[int(english)] for e in report['final']) or ('ninguno' if not english else 'none')
            parts.append(report['target']+': '+names)
        return ('Mal de ojo — efectos finales: ' if not english else 'Evil eye — remaining effects: ')+ '; '.join(parts)
    damage=sum(hit['damage'] for hit in result['hits'])
    return '%s: %d %s.'%(action,damage,'daño' if not english else 'damage')
