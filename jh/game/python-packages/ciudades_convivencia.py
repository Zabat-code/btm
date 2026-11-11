"""Deterministic urban routines and bounded social memory for Braviestale.
Pure policy: no RenPy import, RNG, clock/party/romance mutation or NPC artwork.
The adapter must pass real life/recruitment/scene/access state, not infer it.
"""
from collections.abc import Mapping
from itertools import combinations

PEOPLE=('dorian','mira','theron','wren','elyra','sable')
SLOTS=('mañana','tarde','noche')
# Old friendships are not reset to strangers by installing this feature.
BASE_BONDS={'dorian|mira':3}


def empty_social_state():
    return {'version':1,'last_city':None,'seen':{},'pairs':{},'pair_last_day':{},'personal':{},'personal_last_day':{}}


def _nonnegative(value,name):
    if isinstance(value,bool) or not isinstance(value,int) or value<0:raise ValueError(name)
    return value


def _preferred(person,day,slot):
    if person=='sable':return {'mañana':('arena','walk'),'tarde':('work','walk'),'noche':('bar','meal')}[slot]
    if person=='theron':return ('study','inn')
    if person=='wren':
        return ('care','inn') if slot=='mañana' else ('study','inn') if slot=='noche' or day%2 else ('care','inn')
    if person=='mira':
        return ('care','inn') if slot=='mañana' else ('break','care') if slot=='tarde' and not day%2 else ('care','break') if slot=='tarde' else ('inn','meal')
    if person=='dorian':
        return ('walk','plaza') if slot=='mañana' else ('break','care') if slot=='tarde' and not day%2 else ('care','break') if slot=='tarde' else ('inn','meal')
    if person=='elyra':
        return ('walk','plaza') if slot=='mañana' else ('break','study') if slot=='tarde' else ('theatre','bar','meal') if day%3==2 else ('bar','meal')
    raise ValueError('Unknown companion')


def plan_routines(snapshot,cities,known_nodes):
    """Reserve positions do not depend on player node, partner presence or bond.

    That makes walking/reopening a menu/recruiting someone incapable of
    rerolling existing positions. Only date, slot, access or actual story state
    can change them. An active member follows the player and is never removed.
    Story reservations cannot override death or create an ambient captive.
    """
    if not isinstance(snapshot,Mapping):raise TypeError('Explicit snapshot required')
    day=_nonnegative(snapshot.get('day',1),'day');slot=snapshot.get('slot','mañana')
    if slot not in SLOTS:raise ValueError('Unknown time slot')
    city=snapshot.get('city');current=snapshot.get('current_node')
    known=set(known_nodes);allowed=set(snapshot.get('allowed_nodes',()))
    if not allowed<=known:raise ValueError('Unverified accessible node')
    if current is not None and current not in known:raise ValueError('Unverified current node')
    roles=cities.get(city,{})
    if {n for n in roles.values() if n}-known:raise ValueError('City role references unknown node')
    members=snapshot.get('members',{});story=dict(snapshot.get('story_locations',{}))
    if set(story)-set(PEOPLE) or set(story.values())-known:raise ValueError('Unverified story reservation')
    enabled=bool(snapshot.get('enabled')) and bool(roles)
    plan={}
    for person in PEOPLE:
        member=members.get(person,{})
        entry={'person':person,'mode':'passthrough','node':None,'ambient_node':None,'social_available':False,'role':None}
        alive=member.get('alive')
        if alive is False:entry.update(mode='unavailable',reason='dead')
        elif alive is not True:entry.update(mode='unresolved',reason='life_state_unknown')
        elif person in story:entry.update(mode='story',node=story[person],reason='explicit_story_reservation')
        elif member.get('recruited') is not True:entry.update(mode='unrecruited',reason='preserve_original_recruitment_schedule')
        elif member.get('available') is not True or member.get('injured') is True:entry.update(mode='unavailable',reason='story_or_injury')
        elif not enabled:entry.update(reason='original_scene_or_nonurban_area')
        elif member.get('active') is True:entry.update(mode='with_player',node=current,social_available=current is not None,reason='combat_selection_preserved')
        else:
            preferred=_preferred(person,day,slot)+('inn','meal','plaza')
            selected=next(((role,roles.get(role)) for role in preferred if roles.get(role) in allowed),None)
            if selected:
                role,node=selected;entry.update(mode='reserve_routine',node=node,ambient_node=node,social_available=True,role=role)
            else:entry.update(mode='unavailable',reason='no_accessible_urban_place')
        plan[person]=entry
    return {'city':city,'day':day,'slot':slot,'enabled':enabled,'people':plan,'changes_party':False,'changes_clock':False,'uses_random':False}


def companions_here(plan,node):
    return [p for p in PEOPLE if plan['people'][p]['social_available'] and plan['people'][p]['node']==node]


def scene_options(plan,node,cities):
    if not plan['enabled']:return []
    roles=cities[plan['city']];here=set(companions_here(plan,node));options=[]
    def add(context,actors):
        if set(actors)<=here:options.append({'context':context,'actors':list(actors),'city':plan['city'],'node':node,'day':plan['day'],'slot':plan['slot']})
    if node==roles.get('care'):add('medical_notes',('mira','wren'))
    if node in (roles.get('study'),roles.get('inn')):add('shared_reading',('theron','wren'))
    if node in (roles.get('bar'),roles.get('meal')):add('evening_company',('elyra','sable'))
    if node in (roles.get('care'),roles.get('break'),roles.get('inn')):add('childhood_friends',('dorian','mira'))
    for person in PEOPLE:
        if person not in here:continue
        if person=='sable' and node==roles.get('arena'):context='arena_advice'
        elif person=='sable' and node==roles.get('work'):context='guild_advice'
        elif person=='sable' and node==roles.get('bar'):context='bar_conversation'
        elif person in ('theron','wren') and node in (roles.get('study'),roles.get('inn')):context='own_reading'
        elif person=='mira' and node==roles.get('care'):context='care_break'
        elif person=='elyra' and node==roles.get('theatre'):context='theatre_evening'
        else:context='local_pause'
        add(context,(person,))
    return options


def _pair(a,b):
    if a not in PEOPLE or b not in PEOPLE or a==b:raise ValueError('Invalid social pair')
    return '|'.join(sorted((a,b)))


def scene_key(scene):
    actors=scene.get('actors',[])
    if not actors or len(set(actors))!=len(actors) or set(actors)-set(PEOPLE):raise ValueError('Invalid scene cast')
    if scene.get('slot') not in SLOTS:raise ValueError('Invalid scene slot')
    _nonnegative(scene.get('day'),'scene day')
    if not all(isinstance(scene.get(k),str) and scene[k] for k in ('city','node','context')):raise ValueError('Incomplete scene identity')
    return '|'.join((scene['city'],scene['node'],scene['context'],','.join(sorted(actors))))


def social_tier(state,actors):
    actors=list(actors)
    if not actors or set(actors)-set(PEOPLE):raise ValueError('Invalid social cast')
    if len(actors)==1:value=state.get('personal',{}).get(actors[0],0)
    else:
        values=[]
        for a,b in combinations(actors,2):
            key=_pair(a,b);values.append(BASE_BONDS.get(key,0)+state.get('pairs',{}).get(key,0))
        value=min(values)
    return 3 if value>=6 else 2 if value>=3 else 1 if value>=1 else 0


def remember_scene(state,scene):
    """Record a completed conversation, at most one bond step per pair/day.

    No affinity/romance rewards or time costs. Position plans never consult
    this data, so progress cannot teleport anyone during the same time slot.
    The log is bounded by fixed city/node/context/cast keys, not total days.
    """
    key=scene_key(scene);day=scene['day'];token=str(day)+':'+scene['slot']
    result=empty_social_state();result.update({k:v for k,v in state.items() if k in result})
    for field in ('seen','pairs','pair_last_day','personal','personal_last_day'):
        result[field]=dict(result.get(field,{}))
    if result['seen'].get(key)==token:return result,False
    result['seen'][key]=token
    for person in scene['actors']:
        if result['personal_last_day'].get(person)!=day:
            result['personal'][person]=min(20,result['personal'].get(person,0)+1);result['personal_last_day'][person]=day
    for a,b in combinations(scene['actors'],2):
        pair=_pair(a,b)
        if result['pair_last_day'].get(pair)!=day:
            result['pairs'][pair]=min(20,result['pairs'].get(pair,0)+1);result['pair_last_day'][pair]=day
    return result,True


def memory_for_dialogue(state,legacy_moments,legacy_registry):
    """Read-only bridge to already experienced nightly scenes.

    Do not persist these derived offsets into the new counters: that would
    count the same old moment again at every interaction/load.
    """
    result=empty_social_state();result.update({k:v for k,v in state.items() if k in result})
    for field in ('seen','pairs','pair_last_day','personal','personal_last_day'):
        result[field]=dict(result.get(field,{}))
    seen_ids=set(legacy_moments)
    processed=set()
    for scene in legacy_registry:
        sid=scene.get('id')
        if sid not in seen_ids or sid in processed:continue
        processed.add(sid)
        cast=sorted(set(scene.get('reparto',()))&set(PEOPLE))
        for person in cast:result['personal'][person]=min(20,result['personal'].get(person,0)+1)
        for a,b in combinations(cast,2):
            pair=_pair(a,b);result['pairs'][pair]=min(20,result['pairs'].get(pair,0)+1)
    return result


def habitual_label(campaign_active,ciudadela_arrived,ciudadela_node):
    """Mirror the actual world-controller dispatcher without moving actors."""
    if campaign_active:return 'campana_conversacion'
    if ciudadela_arrived and ciudadela_node:return 'conversacion_npc_ciudadela'
    return 'conversacion_npc'


# Ephemeral adapter memo only. It has no RenPy/store/module objects, is not
# social memory, and must be cleared on each interaction and after loading.
RUNTIME_CACHE={}
