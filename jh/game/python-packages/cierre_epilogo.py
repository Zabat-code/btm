"""Compositional ending planner for Braviestale (work copy, not installed).

Pure, deterministic, JSON-serializable; never changes a save, day, romance,
party, combat result or character's life status. 'complete' in this module
refers to an individual arc, not completion of the closure task.
"""
from collections.abc import Mapping

COMPANIONS = ('dorian','mira','theron','wren','elyra','sable')
PRESENCE = frozenset(('presente','muerto','ausente'))
FAMILY_STATES = frozenset(('alive','dead','unknown'))
LEVELS = ('inicial','parcial','completo')
SCHEMA_VERSION = 1


def _integer(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(name+' must be a nonnegative integer')
    return value


def level_for(stage):
    stage=_integer(stage,'arc_stage')
    return 'completo' if stage>=4 else 'parcial' if stage>=2 else 'inicial'


def birthday_frame(current_day, start_day=1, year_days=365):
    from aniversarios_kael import calendario
    start_day=_integer(start_day,'start_day');year_days=_integer(year_days,'year_days')
    if start_day != 1 or year_days != 365:
        raise ValueError('Use the actual approved calendar, not a custom time jump')
    data=calendario(current_day)
    return {'anchor':'game_start_birthday','start_day':1,
            'anniversary_number':data['aniversarios_cumplidos'],
            'event_day':current_day,'age':data['edad_actual'],
            'last_birthday_day':1+365*data['aniversarios_cumplidos'],
            'is_anniversary':data['es_aniversario'],
            'approximately_one_year_from_start':False,
            'late_calendar_variant':data['aniversarios_cumplidos']>1,
            'mutates_game_clock':False,'calendar_convention_provisional':False}


def build_plan(snapshot):
    if not isinstance(snapshot,Mapping):raise TypeError('Expected an explicit state snapshot')
    # Never obtain a victory by planning an ending.
    if snapshot.get('final_completed') is not True:
        return {'schema':SCHEMA_VERSION,'available':False,'reason':'final_not_completed'}
    states=dict(snapshot.get('presence',{}));stages=dict(snapshot.get('arc_stage',{}))
    flags=dict(snapshot.get('flags',{}));romance=dict(snapshot.get('romance_state',{}))
    family=dict(snapshot.get('family',{}));warnings=[]
    for person in COMPANIONS:
        states.setdefault(person,'ausente')
        if states[person] not in PRESENCE:raise ValueError('Unknown presence: '+person)
        stages[person]=_integer(stages.get(person,0),'arc_stage.'+person)
        if flags.get('arco_'+person+'_completado') and stages[person]<4:
            warnings.append('completion_flag_stage_mismatch:'+person)
    for person,state in family.items():
        if state not in FAMILY_STATES:raise ValueError('Unknown family life state: '+person)
    ysolda=snapshot.get('ysolda_status','unknown')
    if ysolda not in FAMILY_STATES:raise ValueError('Unknown Ysolda life state')
    if ysolda=='unknown':warnings.append('ysolda_life_state_missing')
    present=[p for p in COMPANIONS if states[p]=='presente']
    dead=[p for p in COMPANIONS if states[p]=='muerto']
    absent=[p for p in COMPANIONS if states[p]=='ausente']
    # Preserve all recorded relationships; no silent first-partner priority.
    recorded=[p for p in COMPANIONS if romance.get(p) in ('pareja','poly')]
    partners=[p for p in recorded if states[p]=='presente']
    lost_partners=[p for p in recorded if states[p]=='muerto']
    absent_partners=[p for p in recorded if states[p]=='ausente']
    if len(partners)>1:warnings.append('multiple_recorded_relationships_require_individual_context')
    cards=[]
    for person in COMPANIONS:
        presence=states[person];level=level_for(stages[person]);facets=[]
        if presence!='presente':
            variant=presence
        else:
            variant=level
            if person=='dorian' and level=='completo':
                if flags.get('dorian_formacion_regreso'):facets.append('formacion_regreso')
                if states['sable']=='presente' and stages['sable']>=4 and (flags.get('dorian_con_sable_epilogo') or 'mira' in partners):
                    facets.append('amistad_y_entrenamiento_sable')
            elif person=='mira' and level=='completo':
                mother=family.get('miranda','unknown')
                if flags.get('mira_madre_curada') and mother=='alive':variant='completo_madre_recuperada'
                elif mother=='dead':variant='completo_madre_ausente'
                else:variant='completo_busqueda'
            elif person=='wren' and level=='completo':
                variant={'alive':'completo_con_ralf','dead':'completo_duelo','unknown':'completo_ralf_no_confirmado'}[family.get('ralf','unknown')]
            elif person=='sable' and level=='completo':
                variant={'alive':'completo_marek_vivo','dead':'completo_duelo','unknown':'completo_marek_no_confirmado'}[family.get('marek','unknown')]
            elif person=='elyra' and level=='completo':
                variant='completo_pareja' if person in partners else 'completo_amistad'
                # The legacy child vignette is years later, not a birthday guest.
                if person in partners:facets.append('futuro_hija_requiere_horizonte_y_autoridad_separados')
        cards.append({'character':person,'presence':presence,'development':level,
                      'variant':person+'_'+variant,'facets':facets,
                      'romance':romance.get(person,'soltero'),
                      'living_romance_scene':person in partners,
                      'future_life_action_allowed':presence=='presente',
                      'asset_key':'epilogo/'+person+'/'+variant})
    # Preserve the confirmed all-six-arcs gate, independent of deaths/Ysolda.
    reunion_open=all(stages[p]>=4 for p in COMPANIONS)
    frame=birthday_frame(snapshot.get('day',1),snapshot.get('game_start_day',1))
    attendees=['prota']+present
    if family.get('bram')=='alive' and snapshot.get('bram_present',True):attendees.append('bram')
    if family.get('ralf')=='alive' and snapshot.get('ralf_present',True) and 'wren' in present:attendees.append('ralf')
    if ysolda=='alive' and snapshot.get('ysolda_present',True):attendees.append('ysolda')
    memorials=list(dead)
    if family.get('gorrak')=='dead':memorials.append('gorrak')
    if family.get('bram')=='dead':memorials.append('bram')
    if ysolda=='dead':memorials.append('ysolda')
    return {'schema':SCHEMA_VERSION,'available':True,'cards':cards,
            'companions_present':present,'companions_dead':dead,'companions_absent':absent,
            'partners_present':partners,'partners_dead':lost_partners,'partners_absent':absent_partners,
            'ysolda_status':ysolda,'ysolda_present':bool(snapshot.get('ysolda_present',True)),
            'bram_status':family.get('bram','unknown'),'bram_present':bool(snapshot.get('bram_present',True)),'bram_variant':'herrero_real' if flags.get('bram_herrero_real') else 'ciudadela_con_thrain',
            'reunion':{'good_epilogue_open':reunion_open,'place':'costa_cabana',
                       'frame':frame,'attendees':attendees if reunion_open else [],
                       'memorials':memorials if reunion_open else [],
                       'absences':absent if reunion_open else [],
                       'photo_layers':attendees if reunion_open else [],
                       'photo_is_original_cg_required':True,'photo_asset_complete':False,
                       'partial_gathering_is_not_good_epilogue':not reunion_open},
            'warnings':warnings,'art_binding_complete':False,'changes_game_state':False}


def plan_birthday(ending_plan, confirmations=None, allow_partial=False):
    # Author's latest gate: no new partial party and no date-only unlock.
    if not ending_plan.get('available'):
        return {'available':False,'reason':'final_not_completed'}
    reunion=ending_plan['reunion']
    if not reunion['good_epilogue_open']:
        return {'available':False,'reason':'six_arcs_not_complete'}
    confirmations=dict(confirmations or {})
    if set(confirmations)-set(COMPANIONS):raise ValueError('Unknown invitee')
    if any(v not in ('accepted','declined') for v in confirmations.values()):raise ValueError('Unknown reply')
    attendees=[p for p in reunion['attendees'] if confirmations.get(p)!='declined']
    if 'wren' not in attendees:attendees=[p for p in attendees if p!='ralf']
    return {'available':True,'kind':'good_reunion','good_epilogue_open':True,
            'sets_reunion_final_flag':True,'place':'costa_cabana',
            'frame':dict(reunion['frame']),'attendees':attendees,
            'eligible_invitees':[p for p in ending_plan['companions_present']],
            'absences':{p:'declined' if confirmations.get(p)=='declined' else 'muerto' if p in ending_plan['companions_dead'] else 'ausente'
                        for p in COMPANIONS if p not in attendees},
            'partners_present':[p for p in ending_plan['partners_present'] if p in attendees],
            'memorials':list(reunion['memorials']),'photo_layers':list(attendees),
            'photo_asset_complete':False,'original_illustration_layers_required':True,
            'new_partial_content_not_preexisting_canon':False,'changes_game_state':False}


def normalizar_estado(estado, legacy_reunion=False):
    # Preserve foreign/future data; never repair by silently clearing a save.
    if estado is not None and not isinstance(estado,Mapping):
        return {'ok':False,'estado':estado,'motivo':'not_mapping'}
    data=dict(estado or {})
    version=data.get('version',1)
    if isinstance(version,bool) or not isinstance(version,int) or version!=1:
        return {'ok':False,'estado':estado,'motivo':'unknown_version'}
    vistos=data.get('vistos',[]);celebrada=data.get('celebrada',False)
    if not isinstance(vistos,(list,tuple)) or any(not isinstance(x,str) for x in vistos) or not isinstance(celebrada,bool):
        return {'ok':False,'estado':estado,'motivo':'invalid_fields'}
    data.update(version=1,vistos=list(dict.fromkeys(vistos)),celebrada=celebrada or bool(legacy_reunion))
    return {'ok':True,'estado':data,'motivo':None}
