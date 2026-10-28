# Apoyo autorizado: Wren sangrado físico10%, Mira estados mágicos+10pp.
init 994 python:
    _apoyo_mira_magia = False
    _apoyo_magia_base = ejecutar_magia
    def ejecutar_magia(actor,magia,objetivo=None):
        global _apoyo_mira_magia
        anterior = _apoyo_mira_magia
        _apoyo_mira_magia = getattr(actor,"pid",None)=="mira"
        if getattr(actor,"pid",None)=="wren" and magia.get("tipo")!="tecnica":
            for e in enemigos_vivos():
                e.wren_impacto_fisico_pendiente = False
        try:
            return _apoyo_magia_base(actor,magia,objetivo)
        finally:
            _apoyo_mira_magia = anterior

    _apoyo_chance_base = chance_estado_elemental
    def chance_estado_elemental(obj,elemento,bono=0.):
        valor = _apoyo_chance_base(obj,elemento,bono)
        if _apoyo_mira_magia and obj.es_enemigo and afinidad_elemental_obj(obj,elemento) not in ("nulo","absorbe"):
            valor = min(1.,max(0.,valor+.10))
        return valor

    _apoyo_estado_base = repertorio_estado
    def repertorio_estado(obj,m):
        if not _apoyo_mira_magia or not obj.es_enemigo:
            return _apoyo_estado_base(obj,m)
        est = m.get("estado")
        if not est or not obj.vivo:
            return False
        prob = m.get("prob")
        if prob is None:
            prob = _apoyo_chance_base(obj,m.get("elemento"),m.get("chance_bonus",0))
        else:
            if obj.es_jefe:
                prob *= .4
            prob = magia_probabilidad_proteger(obj,prob)
        if m.get("elemento") and afinidad_elemental_obj(obj,m["elemento"]) in ("nulo","absorbe"):
            return False
        prob = min(1.,max(0.,prob+.10))
        return renpy.random.random()<prob and aplicar_estado_obj(obj,est,m.get("turnos"))

    _apoyo_fisico_base = calcular_dano
    def calcular_dano(atacante,defensor):
        dano = _apoyo_fisico_base(atacante,defensor)
        defensor.wren_impacto_fisico_pendiente = getattr(atacante,"pid",None)=="wren" and dano>0
        return dano

    _apoyo_recibir_base = Combatiente.recibir_dano
    def apoyo_recibir_dano(self,dano,atacante=None):
        fisico = getattr(self,"wren_impacto_fisico_pendiente",False)
        self.wren_impacto_fisico_pendiente = False
        antes = self.hp
        real = _apoyo_recibir_base(self,dano,atacante)
        if (fisico and getattr(atacante,"pid",None)=="wren" and self.hp<antes and self.vivo
                and renpy.random.random()<.10 and aplicar_estado_obj(self,"sangrado")):
            if not hasattr(self,"fuentes_estados"):
                self.fuentes_estados = {}
            self.fuentes_estados["sangrado"] = atacante
        return real
    Combatiente.recibir_dano = apoyo_recibir_dano

    def elyra_grupo_completo():
        return {"mira","dorian","theron","wren","sable"}.issubset(companeros_reclutados())
