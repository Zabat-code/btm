init 1002 python:
    rq_active=None
    rq_actor=None
    rq_combo_healer=None
    rq_combo_shared=False
    rq_tick=None
    rq_last_battle=None
    rq_enemigos=None
    def rq_id(actor):
        return getattr(actor,'pid',None) or 'sin_atribucion'
    def rq_entry(pid):
        return rq_active.setdefault(pid,{'participaciones':0,'acciones':0,'muertes':0,'dano':0,'curacion':0,'estados':0,'estados_nuevos':0})
    def rq_start_battle(b,name):
        global rq_active,rq_last_battle,rq_enemigos
        rq_active={};rq_enemigos={};rq_last_battle=b
        for h in b.heroes:rq_entry(rq_id(h))['participaciones']+=1
        combatientes=list(b.enemies)
        for e in b.enemies:
            combatientes.extend(getattr(e,'asalto_reserva',()))
        for e in combatientes:rq_enemy_entry(e)['apariciones']+=1
        b.rq_name=name
    def rq_enemy_entry(actor):
        global rq_enemigos
        key='%s|%s' % (getattr(actor,'db_id',None) or getattr(actor,'ai_profile',None) or 'enemigo',getattr(actor,'nombre','?'))
        if key not in rq_enemigos:
            rq_enemigos[key]={'id':key,'nombre':getattr(actor,'nombre','?'),'acciones':0,'dano_a_grupo':0,'bajas_causadas':0,'dano_recibido':0,'apariciones':0}
        return rq_enemigos[key]
    def rq_finish_battle_enemigos():
        global rq_enemigos
        result=cq_copy.deepcopy(rq_enemigos or {});rq_enemigos=None
        return result
    def rq_finish_battle():
        global rq_active
        result=cq_copy.deepcopy(rq_active);rq_active=None
        return result
    rq_damage_base=Combatiente.recibir_dano
    def rq_damage(self,dano,atacante=None):
        before=self.hp;alive=self.vivo
        value=rq_damage_base(self,dano,atacante)
        if rq_active is not None:
            if alive and before>0 and not self.vivo and not self.es_enemigo:rq_entry(rq_id(self))['muertes']+=1
            actual=max(0,before-self.hp)
            source=atacante or rq_actor
            if actual and self.es_enemigo:
                rq_enemy_entry(self)['dano_recibido']+=actual
            if actual and not self.es_enemigo and source is not None and getattr(source,'es_enemigo',False):
                enemy=rq_enemy_entry(source);enemy['dano_a_grupo']+=actual
                if alive and before>0 and not self.vivo:enemy['bajas_causadas']+=1
            if actual and self.es_enemigo:
                pid='combo_compartido' if rq_combo_shared else rq_id(source)
                if source is None and rq_tick is self:
                    ids={getattr(self,'rq_fuentes',{}).get(s) for s in self.estados if s in ('veneno','quemadura','incendio','eclipse','sangrado')}
                    ids.discard(None);pid=next(iter(ids)) if len(ids)==1 else 'periodico_sin_desglose'
                if source is None or not getattr(source,'es_enemigo',True):rq_entry(pid)['dano']+=actual
        return value
    Combatiente.recibir_dano=rq_damage
    rq_heal_base=Combatiente.curar
    def rq_heal(self,cant):
        value=rq_heal_base(self,cant)
        if rq_active is not None and value and not self.es_enemigo:
            pid=rq_combo_healer or rq_id(rq_actor)
            if rq_actor is None and rq_tick is self:pid=getattr(self,'rq_fuentes',{}).get('regeneracion','regeneracion_sin_atribucion')
            rq_entry(pid)['curacion']+=value
        return value
    Combatiente.curar=rq_heal
    rq_estado_base=aplicar_estado_obj
    def aplicar_estado_obj(obj,estado,turnos=None):
        before=estado in obj.estados;ok=rq_estado_base(obj,estado,turnos)
        if ok and rq_active is not None:
            source=rq_actor;pid='combo_compartido' if rq_combo_shared else rq_id(source)
            if source is None and getattr(obj,'fuentes_estados',{}).get(estado):pid=rq_id(obj.fuentes_estados[estado])
            if source is None or not source.es_enemigo:
                rq_entry(pid)['estados']+=1;rq_entry(pid)['estados_nuevos']+=int(not before)
                if not hasattr(obj,'rq_fuentes'):obj.rq_fuentes={}
                obj.rq_fuentes[estado]=pid
        return ok
    rq_magic_base=ejecutar_magia
    def ejecutar_magia(actor,magia,objetivo=None):
        global rq_actor
        old=rq_actor;rq_actor=actor
        try:return rq_magic_base(actor,magia,objetivo)
        finally:rq_actor=old
    rq_combo_base=ejecutar_combo
    def ejecutar_combo(combo,actor):
        global rq_combo_healer,rq_combo_shared
        old_shared=rq_combo_shared;rq_combo_shared=combo.get('id')=='kael_mira_dorian'
        old=rq_combo_healer;members=set(combo.get('miembros',()))
        if {'mira','wren'}.issubset(members):rq_combo_healer='combo_compartido'
        elif 'mira' in members:rq_combo_healer='mira'
        elif 'wren' in members:rq_combo_healer='wren'
        else:rq_combo_healer='combo_compartido'
        try:return rq_combo_base(combo,actor)
        finally:
            rq_combo_healer=old;rq_combo_shared=old_shared
    rq_action_base=cq_action
    def cq_action(actor):
        global rq_actor
        old=rq_actor;rq_actor=actor
        if rq_active is not None:rq_entry(rq_id(actor))['acciones']+=1
        try:
            if (getattr(store.combate_actual,'rq_name','')=='Karmilla y cuervos de la cueva'
                    and min(h.hp/h.hp_max for h in heroes_vivos())<.45):
                b=store.combate_actual;b.ganada=False;b.perdida=False;b.fase='ended'
                return 'huir'
            return rq_action_base(actor)
        finally:rq_actor=old
    rq_enemy_base=ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        global rq_actor
        old=rq_actor;rq_actor=actor
        if rq_active is not None and getattr(actor,'es_enemigo',False):rq_enemy_entry(actor)['acciones']+=1
        try:return rq_enemy_base(actor)
        finally:rq_actor=old
    rq_tick_base=tick_estados
    def tick_estados(obj):
        global rq_tick
        old=rq_tick;rq_tick=obj
        try:return rq_tick_base(obj)
        finally:rq_tick=old
