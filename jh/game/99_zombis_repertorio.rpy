# Tres ataques físicos de los zombis. Sin modificar los arcos de sus vivos.
init 1210 python:
    def es_zombi_repertorio(actor):
        eid = getattr(actor,'db_id','') or ''
        return bool(getattr(actor,'trio_zombi',False) or eid == 'caballero_zombi' or eid.startswith(('zombi_','zombie_')) or eid.endswith(('_zombi','_zombie')))

    def zombi_texto(es,en):
        return en if _preferences.language == 'english' else es

    def zombi_tecnica(actor,objetivo,tecnica):
        if tecnica not in ('vida','mana','veneno'):
            raise ValueError('Tecnica zombi desconocida.')
        nombres = {'vida':zombi_texto('Golpe voraz','Ravenous strike'),'mana':zombi_texto('Golpe drenante','Mana-eating strike'),'veneno':zombi_texto('Zarpazo pútrido','Putrid claw')}
        nombre = nombres[tecnica]
        if not actor.vivo or not objetivo.vivo:
            return zombi_texto('No hay objetivo valido.','No valid target.')
        dano = calcular_dano(actor,objetivo)
        if dano <= 0:
            return zombi_texto('%s: %s falla contra %s.','%s: %s misses %s.') % (actor.nombre,nombre,objetivo.nombre)
        # Use the real physical pipeline (defence, shields, cover and overkill),
        # not the theoretical roll, when deciding how much life can be stolen.
        b = store.combate_actual
        receptores = list(b.heroes if actor.es_enemigo else b.enemies) if b else [objetivo]
        if objetivo not in receptores:
            receptores.append(objetivo)
        hp_antes = [(obj,obj.hp) for obj in receptores]
        objetivo_antes = objetivo.hp
        directo = getattr(actor,'_golpe_directo',False)
        actor._golpe_directo = True
        try:
            objetivo.recibir_dano(dano,actor)
        finally:
            actor._golpe_directo = directo
        efectivo = sum(max(0,hp-obj.hp) for obj,hp in hp_antes)
        directo_efectivo = max(0,objetivo_antes-objetivo.hp)
        texto = zombi_texto('%s usa %s contra %s: %d PV.','%s uses %s against %s: %d HP.') % (actor.nombre,nombre,objetivo.nombre,efectivo)
        if tecnica == 'vida' and efectivo:
            curado = actor.curar(efectivo)
            texto += zombi_texto(' Absorbe %d PV.',' Steals %d HP.') % curado
        elif tecnica == 'mana' and directo_efectivo:
            # 13% of current MP, floor, minimum one only when MP is present.
            robado = min(objetivo.mp,max(1,(int(objetivo.mp)*13)//100)) if objetivo.mp>0 else 0
            objetivo.mp = max(0,objetivo.mp-robado)
            recibido = min(robado,max(0,actor.mp_max-actor.mp))
            actor.mp += recibido
            objetivo.texto_flotante = zombi_texto('-%d PM','-%d MP') % robado
            texto += zombi_texto(' Drena %d PM; recupera %d PM.',' Drains %d MP; restores %d MP.') % (robado,recibido)
        elif tecnica == 'veneno' and directo_efectivo and objetivo.vivo:
            aplicado = aplicar_estado_obj(objetivo,'veneno')
            texto += zombi_texto(' Provoca veneno.',' Inflicts poison.') if aplicado else zombi_texto(' Resiste el veneno.',' Resists poison.')
        return texto

    _zombi_ia_anterior = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if not es_zombi_repertorio(actor):
            return _zombi_ia_anterior(actor)
        vivos = heroes_vivos()
        if not vivos:
            return zombi_texto('No hay objetivo.','No target.')
        objetivo = repertorio_rival(actor,vivos)
        turno = getattr(actor,'zombi_turno',0)
        actor.zombi_turno = turno+1
        return zombi_tecnica(actor,objetivo,('vida','mana','veneno')[turno%3])

    _zombi_pista_anterior = repertorio_pista
    def repertorio_pista(actor):
        if es_zombi_repertorio(actor):
            return zombi_texto('Alterna drenaje fisico de vida, drenaje del 13% de PM actuales y veneno. Ceguera y defensa reducen el golpe; prepara antidotos.','Cycles physical life steal, a drain of 13% current MP, and poison. Blindness and defence weaken its attacks; keep antidotes ready.')
        return _zombi_pista_anterior(actor)
