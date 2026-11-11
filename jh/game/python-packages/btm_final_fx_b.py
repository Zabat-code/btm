"""Procedural technical FX geometry. No BG/sprite pixels, no damage or UI text.
Canvas coordinates are supplied from the live actor layout, not desktop captures.
"""
from math import atan2,degrees,hypot
DURATIONS={'charge':.65,'impact':.32,'recover':.18,'guard':.35,'wait':0,'idle':0,'cancel':0,'illegal':0}

def beam_geometry(origin,target,width=14):
    dx,dy=target[0]-origin[0],target[1]-origin[1]
    return {'origin':origin,'target':target,'length':hypot(dx,dy),'angle':degrees(atan2(dy,dx)),'width':width}

def asset_path(registry,key,loadable):
    path=registry.get(key)
    if not path or not loadable(path):raise FileNotFoundError(key+': missing/unapproved asset')
    return path

def frame(action,stage,origin,targets,elapsed,hands=1):
    duration=DURATIONS.get(stage,0)
    if elapsed<0 or elapsed>=duration:return []
    progress=elapsed/duration
    x,y=origin
    shapes=[]
    def circle(center,radius,color,role):
        shapes.append({'kind':'circle','center':center,'radius':max(1,int(radius)), 'color':color,'role':role})
    def line(start,end,color,width,role):
        shapes.append({'kind':'line','start':start,'end':end,'color':color,'width':max(1,int(width)),'role':role})
    if action=='unholy':
        if stage=='charge':
            for offset in ((-13,13) if hands==2 else (0,)):
                circle((x+offset,y),10+16*progress,'#080810','orb')
                circle((x+offset+3,y-3),3+4*progress,'#ffffff','core')
        elif stage=='impact':
            for target in targets:
                line(origin,target,'#080810',18*(1-progress)+3,'beam')
                line(origin,target,'#ffffff',5*(1-progress)+1,'beam')
                circle(target,6+16*progress,'#bdbdc9','impact')
    elif stage=='guard':
        circle(origin,25,'#ffd23f','guard')
    elif action in ('lanza','manos','brazo_extensible'):
        for tx,ty in targets:
            # Compact slash at actual target, not a stretched photo or body shift.
            line((tx-15,ty+18),(tx+15,ty-18),'#d4c8a8',3,'physical_impact')
            if action=='brazo_extensible':
                end=(x+(tx-x)*progress,y+(ty-y)*progress)
                line(origin,end,'#2a2a3a',12,'segmented_arm')
    elif action=='mal_de_ojo':
        for target in targets:circle(target,14+12*progress,'#7d568d','evil_eye')
    else:
        for tx,ty in targets:
            color='#ffd23f' if action=='luz' else '#0a0a1a'
            if action=='rayo_sombra':line(origin,(tx,ty),color,6,'ray')
            elif action=='onda_sombra':circle((tx,ty),10+38*progress,color,'wave')
            else:
                center=(x+(tx-x)*progress,y+(ty-y)*progress)
                circle(center,10,color,'projectile')
                if action=='luz':
                    circle((center[0]+3,center[1]+2),5,'#0a0a1a','black_reflection')
    return shapes
