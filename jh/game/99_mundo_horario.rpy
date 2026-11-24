# Prepared exterior lighting and geographically scoped nocturnal encounters.
init 1290 python:
    import json as _horario_json
    from copy import deepcopy as _horario_copia
    with renpy.file('data/fondos_preprocesados.json') as _horario_f:
        FONDOS_PREPROCESADOS=_horario_json.load(_horario_f)
    for _horario_alias,_horario_rutas in FONDOS_PREPROCESADOS.items():
        renpy.image(_horario_alias,ConditionSwitch(
            "bloque == 'noche'",Transform(_horario_rutas['noche'],xysize=(1280,720)),
            "bloque == 'tarde'",Transform(_horario_rutas['tarde'],xysize=(1280,720)),
            "True",Transform(_horario_rutas['dia'],xysize=(1280,720))))
        BG_VARIANTES_NOCTURNAS[_horario_alias]=dict(_horario_rutas,existente=True)
    def fondo_horario_preprocesado_activo():
        return any(tag in FONDOS_PREPROCESADOS for tag in renpy.get_showing_tags(layer='master'))

    # New nocturnal profiles reuse current art and the normal level/job curves.
    # Existing monsters and their statistics are not edited.
    for _h_id,_h_source,_h_nombre,_h_lv,_h_zona,_h_job in (
        ('murcielago_nocturno','murcielago_eco','Murciélago nocturno',4,'aldenbrock','bestia'),
        ('zombi_errante','caballero_zombi','Zombi errante',12,'ciudadela','oscuro')):
        _h_d=_horario_copia(ENEMIGOS_DB[_h_source])
        for _h_stat in ('hp','mp','atk','df','agi','mag','mdef','exp'):_h_d.pop(_h_stat,None)
        _h_d.update(nombre=_h_nombre,nivel=_h_lv,zona=_h_zona,job=_h_job,jefe=False,encuentro_aleatorio=False)
        ENEMIGOS_DB[_h_id]=_h_d
        if _h_source in ARTE_ENEMIGOS_POSTDEMO:
            ARTE_ENEMIGOS_POSTDEMO[_h_id]=_horario_copia(ARTE_ENEMIGOS_POSTDEMO[_h_source])
    POOLS_NOCTURNOS={
        'aldenbrock':('lobo_ceniza','murcielago_nocturno'),
        'ciudadela':('lobo_ceniza','murcielago_nocturno','zombi_errante'),
        'extenia':('caballero_zombi',),
    }
    renpy.image('lobo_ceniza_nocturno','images/enemigos/lobo_salvaje1-nocturno.webp')
    _horario_crear_anterior=crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        e=_horario_crear_anterior(eid,nivel_objetivo)
        if eid=='lobo_ceniza' and store.bloque=='noche' and not e.es_jefe:e.img='lobo_ceniza_nocturno'
        return e
    _horario_encuentro_anterior=generar_encuentro_zona
    def generar_encuentro_zona(zona):
        enemigos=_horario_encuentro_anterior(zona)
        # Keep tutorial protection, story formations, caves and technological zones.
        if store.bloque!='noche' or store.nivel<6 or zona not in POOLS_NOCTURNOS:
            return enemigos
        if NODOS.get(store.current_node,{}).get('bg') not in FONDOS_PREPROCESADOS:
            return enemigos
        if not enemigos or any(e.es_jefe for e in enemigos):return enemigos
        candidatos=[eid for eid in POOLS_NOCTURNOS[zona] if ENEMIGOS_DB[eid]['nivel']<=store.nivel+2]
        if not candidatos:return enemigos
        for i,e in enumerate(enemigos):
            # A mixture, not a wholesale replacement of the regional population.
            if renpy.random.random()<.5:
                e=crear_enemigo_db(renpy.random.choice(candidatos))
                if animal_encuentro_no_jefe(e) and not getattr(e,'horario_animal_aplicado',False):
                    e.evasion_bonus=min(1.,e.evasion_bonus*2.)
                    e.horario_animal_aplicado=True
                enemigos[i]=e
        return enemigos
    construir_bestiario()
