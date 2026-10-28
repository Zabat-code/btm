# Repertorio propio de JH. Carga tardía conserva IA narrativa, combos e IDs.
init 920 python:
    import json as _rep_json
    import copy as _rep_copy
    from collections.abc import Mapping
    with renpy.file("data/repertorio_20261011.json") as _rep_file:
        REPERTORIO = _rep_json.load(_rep_file)
    MAGIAS.update(REPERTORIO["companeros"])
    MAGIA_PROTA.update(REPERTORIO["dones"])
    DEFINITIVAS['mira']['area']=True
    MAGIAS_ESPIRITU['wren']['magia'].update(nivel=56,mp=30)
    for _estado, _datos in ESTADOS.items():
        _datos["turnos"] = 1 if _estado == "aturdido" else 2 if _estado in ("sueno", "congelado") else 3
    ESTADOS.update({
        "silencio": {"positivo":False,"turnos":3,"persistente":False},
        "cubrir": {"positivo":True,"turnos":3,"persistente":False},
        "provocar": {"positivo":True,"turnos":3,"persistente":False},
        "precision": {"positivo":True,"turnos":3,"persistente":False},
    })
    REP_CONTROL = {"sueno", "congelado", "aturdido", "paralisis", "confusion"}

    _rep_aplicar_original = aplicar_estado_obj
    def aplicar_estado_obj(obj, estado, turnos=None):
        if estado in getattr(obj, "inmunidades_estados", ()):
            return False
        if estado == "confusion" and "claridad" in getattr(obj, "estados", {}):
            return False
        if getattr(obj, "es_jefe", False):
            if estado == "condena":
                return False
            if estado in REP_CONTROL and getattr(obj, "control_reciente", 0):
                return False
            if estado in REP_CONTROL:
                turnos = 1
        resultado = _rep_aplicar_original(obj, estado, turnos)
        if resultado:
            # Un estado aplicado/renovado durante esta acción no gasta su duración.
            getattr(obj, "_estados_inicio", {}).pop(estado, None)
            if getattr(obj,"es_jefe",False) and estado in REP_CONTROL:
                obj.control_reciente = 2
        return resultado

    def tick_estados(obj):
        # Las duraciones se consumen al FINAL de la acción afectada, no antes.
        obj._estados_inicio = dict(obj.estados)
        mensajes=[]
        for estado in list(obj.estados):
            fuente = getattr(obj,"fuentes_estados",{}).get(estado)
            frac = {"veneno":.05,"quemadura":.03,"incendio":.06,"eclipse":.04,"sangrado":.03}.get(estado)
            if frac and obj.vivo:
                antes=obj.hp
                obj.recibir_dano(max(1,int(obj.hp_max*frac)), fuente)
                mensajes.append("%s -%d" % (estado, antes-obj.hp))
            elif estado == "regeneracion" and obj.vivo:
                mensajes.append("Regeneración +%d" % obj.curar(max(1,int(obj.hp_max*.05))))
            elif estado == "condena" and obj.estados[estado] <= 1 and obj.vivo:
                obj.recibir_dano(obj.hp, fuente)
                mensajes.append("Condena")
        return mensajes

    _rep_consumir_original = consumir_turno
    def consumir_turno(actor, accion):
        # Prisa ya se descuenta en el motor anterior; conservar su efecto en CTB.
        _rep_consumir_original(actor, accion)
        for estado in list(getattr(actor,"_estados_inicio",{})):
            if estado != "prisa" and estado in actor.estados:
                actor.estados[estado] -= 1
                if actor.estados[estado] <= 0:
                    actor.estados.pop(estado,None)
        actor._estados_inicio = {}
        actor.control_reciente = max(0,getattr(actor,"control_reciente",0)-1)

    _rep_ctb_original = ctb_delay
    def ctb_delay(actor, accion="atacar"):
        d=_rep_ctb_original(actor,accion)
        st=actor.estados
        if any(e in st for e in ("frio","pesado","desorientado")):
            d=int(d*1.2)  # No sumar tres ralentizaciones sobre el mismo actor.
        return max(12,d)

    _rep_fisico_original = calcular_dano
    def calcular_dano(atacante, defensor):
        a=_rep_copy.copy(atacante); d=_rep_copy.copy(defensor)
        st=atacante.estados; dst=defensor.estados
        if not getattr(atacante,"golpe_certero",False):
            fallo=.35 if "ceguera" in st else .15 if "mareo" in st else 0.0
            if fallo and renpy.random.random()<fallo:
                return 0
            if "vuelo" in dst:
                d.evasion_bonus=min(.45,getattr(d,"evasion_bonus",0)+.20)
            if "mojado" in dst:
                d.evasion_bonus=max(0,getattr(d,"evasion_bonus",0)-.15)
        else:
            d.evasion_bonus=0
        if "coraza" in dst:
            d.df=int(d.df*1.25)
        if "vulnerable" in dst:
            d.df=max(1,int(d.df*2./3))
        valor=_rep_fisico_original(a,d)
        if valor and "precision" in st and renpy.random.random()<.25:
            valor=int(valor*1.5)
            defensor.impacto_critico=True
        return valor

    _rep_magico_original = dano_magico
    def dano_magico(actor, objetivo, poder, elemento=None, no_elemental=False):
        a=_rep_copy.copy(actor); d=_rep_copy.copy(objetivo)
        st=actor.estados; dst=objetivo.estados
        if "bendicion" in st: a.mag=int(a.mag*1.2)
        if "maldicion" in st: a.mag=max(1,int(a.mag*2./3))
        if "coraza" in dst: d.mdef=int(d.mdef*1.25)
        if "calor" in dst: d.mdef=max(1,int(d.mdef*2./3))
        # La absorción debe sanar al objetivo real, nunca a la copia de cálculo.
        af=afinidad_elemental_obj(objetivo,elemento) if elemento and not no_elemental else None
        if af == "absorbe":
            valor,_=_rep_magico_original(a,d,poder,None,True)
            objetivo.curar(valor)
            return -valor,True
        valor,absorbe=_rep_magico_original(a,d,poder,elemento,no_elemental)
        if valor>0 and "santuario" in dst: valor=max(1,int(valor*.75))
        return valor,absorbe

    _rep_recibir_original = Combatiente.recibir_dano
    def _rep_recibir(self, dano, atacante=None):
        if dano <= 0:
            self.dano_flotante=0
            return 0
        # Daño de estados no es redirigido por Cubrir. El ejecutor indica directo.
        if atacante and getattr(atacante,"_golpe_directo",False) and not getattr(self,"_cubriendo",False):
            b=store.combate_actual
            aliados=(b.enemies if self.es_enemigo else b.heroes) if b else []
            protector=next((h for h in aliados if h is not self and h.vivo and "cubrir" in h.estados),None)
            if protector:
                parte=int(dano*.5)
                protector._cubriendo=True
                try:
                    _rep_recibir_original(protector,parte,atacante)
                    dano-=parte
                finally:
                    protector._cubriendo=False
        antes=self.hp
        _rep_recibir_original(self,dano,atacante)
        return max(0,antes-self.hp)
    Combatiente.recibir_dano = _rep_recibir

    _rep_magias_original = magias_actor
    def magias_actor(actor):
        lista=list(_rep_magias_original(actor))
        if actor.pid == "prota":
            lista += [m for m in REPERTORIO["kael_fisicas"] if store.nivel >= m["nivel"]]
        return sorted([m for m in lista if not m.get("requiere") or store.flags.get(m["requiere"])],key=lambda m:(m.get("nivel",1),m["id"]))

    _rep_curacion_original=cantidad_curacion
    def cantidad_curacion(magia,sab,hp_max):
        return hp_max if magia.get("cura_total") else _rep_curacion_original(magia,sab,hp_max)

    _rep_curativa_fuera_original=magia_curativa_fuera
    def magia_curativa_fuera(pid):
        return [m for m in _rep_curativa_fuera_original(pid) if not m.get('requiere') or store.flags.get(m['requiere'])]

    def repertorio_bandos(actor):
        b=store.combate_actual
        if not b: return [],[]
        return (b.enemies,b.heroes) if actor.es_enemigo else (b.heroes,b.enemies)

    def repertorio_hostil(m):
        return m.get("tipo") in ("ofensiva","tecnica","debuff","debuff_fisico","analizar","disipa","gravedad","drena_mp","ultimate_theron","ultimate_prota")

    def repertorio_objetivos(actor,m):
        aliados,rivales=repertorio_bandos(actor)
        if m.get("solo_self"): return [actor] if actor.vivo else []
        equipo=rivales if repertorio_hostil(m) else aliados
        objetivos=[c for c in equipo if (not c.vivo if m.get("tipo")=="revivir" else c.vivo)]
        if repertorio_hostil(m) and not m.get("area") and not actor.es_enemigo:
            objetivos=[c for c in objetivos if not asalto_protegido(c)]
        return objetivos

    def repertorio_usable(actor,m):
        if not isinstance(m,Mapping) or not actor.vivo: return False
        if m.get("tipo")=="analizar" and any(analisis_ya_conocido(e) for e in repertorio_objetivos(actor,m)):
            return True  # Recordar notas no requiere PM ni lanzar un hechizo.
        if actor.mp < m.get("mp",0): return False
        if "silencio" in actor.estados and not m.get("fisica") and m.get("tipo") not in ("cura_fija","ultimate_sable","ultimate_dorian"):
            return False
        return not m.get("armas") or actor.arma in m["armas"]

    def repertorio_estado(obj,m):
        est=m.get("estado")
        if not est or not obj.vivo: return False
        prob=m.get("prob")
        if prob is None:
            prob=chance_estado_elemental(obj,m.get("elemento"),m.get("chance_bonus",0))
        elif getattr(obj,"es_jefe",False):
            prob*=.4
        if m.get("elemento") and afinidad_elemental_obj(obj,m["elemento"]) in ("nulo","absorbe"):
            return False
        return renpy.random.random()<prob and aplicar_estado_obj(obj,est,m.get("turnos"))

    _rep_ejecutar_original = ejecutar_magia
    def repertorio_definitiva(actor,magia,objetivo):
        tipo=magia['tipo']; aliados,rivales=repertorio_bandos(actor)
        actor.usar_mp(magia.get('mp',0))
        vivos=[h for h in aliados if h.vivo]
        total=0
        if tipo=='ultimate_wren':
            for h in aliados:
                if not h.vivo:
                    h.vivo=True;h.hp=max(1,int(h.hp_max*.6));h.estados={}
                    reprogramar_reanimado(h)
                    if not h.es_enemigo: store.caidos.pop(h.pid,None)
                else: h.curar(int(h.hp_max*.6))
                curar_estados_obj(h,'purificacion')
            return 'Fénix reanima y restaura al grupo.'
        if tipo=='ultimate_elyra':
            for h in vivos:
                curar_estados_obj(h,'purificacion')
                aplicar_estado_obj(h,'prisa');aplicar_estado_obj(h,'foco')
            return 'Viento Purificador limpia, acelera y potencia al grupo.'
        if tipo=='ultimate_sable':
            for h in vivos:
                for e in ('prisa','precision','fuerza'): aplicar_estado_obj(h,e)
            return 'Warcry aumenta velocidad, fuerza y críticos durante tres acciones.'
        if tipo=='ultimate_dorian':
            for h in vivos:
                aplicar_estado_obj(h,'escudo');aplicar_estado_obj(h,'coraza')
            aplicar_estado_obj(actor,'cubrir')
            return 'Juramento de Aldenbrock protege al grupo y Dorian cubre a sus aliados.'
        if tipo in ('ultimate_mira','ultimate_theron','ultimate_prota'):
            m={'tipo':'ofensiva','mp':0,'repertorio':True,'poder':58,'multiplicador':2.8}
            if tipo=='ultimate_mira': m.update(elemento='agua',estado='frio',area=True,chance_bonus=.5)
            elif tipo=='ultimate_theron': m.update(no_elemental=True,multiplicador=3.2)
            else: m.update(elemento=store.player_don,poder=54,multiplicador=2.6,estado={'agua':'mojado','aire':'desorientado','fuego':'quemadura','tierra':'pesado','sombra':'eclipse'}.get(store.player_don),chance_bonus=.45)
            txt=ejecutar_magia(actor,m,None if tipo=='ultimate_mira' else objetivo)
            if tipo=='ultimate_mira':
                for h in vivos: h.curar(int(h.hp_max*.25))
                txt+=' El grupo recupera vida.'
            return magia['nombre']+': '+txt
        return 'Sin efecto.'

    def ejecutar_magia(actor,magia,objetivo=None):
        b=store.combate_actual
        if b:
            b.magia_ejecutada=False
            b.analisis_consulta_gratis=False
        if isinstance(magia,Mapping) and magia.get("tipo")=="analizar" and actor.vivo:
            candidatos=repertorio_objetivos(actor,magia)
            consulta=objetivo or (candidatos[0] if candidatos else None)
            if consulta in candidatos and analisis_ya_conocido(consulta):
                if b:
                    b.magia_ejecutada=True
                    b.analisis_consulta_gratis=True
                return mensaje_analisis_theron(consulta)+" "+repertorio_pista(consulta)
            if actor.mp < magia.get("mp",0) or "silencio" in actor.estados:
                return "No puede analizar una especie nueva: necesita 2 PM y poder hablar."
        if not repertorio_usable(actor,magia):
            return "No puede usar esa técnica: revisa PM, silencio y arma."
        candidatos=repertorio_objetivos(actor,magia)
        tipo=magia["tipo"]
        if not candidatos:
            return "No hay un objetivo válido. No se gastan PM ni turno."
        if objetivo is not None and objetivo not in candidatos:
            return "Objetivo inválido. No se gastan PM ni turno."
        objetivos=candidatos if magia.get("area") or tipo in ("cura_grupo","apoyo_grupo") else [objetivo or candidatos[0]]
        if renpy.get_screen('battle_hud') and persistent.ritmo_rituales != 'instantanea':
            color={'fuego':'#f2a16d','agua':'#7bc9df','tierra':'#cfb775','aire':'#a3dccb','luz':'#f4e4a3','sombra':'#b195d0'}.get(magia.get('elemento') or getattr(actor,'elemento',None),'#dbc79d')
            renpy.show_screen('repertorio_efecto_magia',actor=actor,objetivos=objetivos,color=color)
        if tipo.startswith('ultimate_'):
            if b: b.magia_ejecutada=True
            return repertorio_definitiva(actor,magia,objetivo)
        if not magia.get("repertorio"):
            if b: b.magia_ejecutada=True
            return _rep_ejecutar_original(actor,magia,objetivos[0])
        actor.usar_mp(magia.get("mp",0))
        if b: b.magia_ejecutada=True
        anterior=store.asalto_contexto_dano
        store.asalto_contexto_dano="area" if magia.get("area") else "directo"
        mensajes=[]
        foco="foco" in actor.estados and tipo=="ofensiva"
        try:
            for obj in objetivos:
                if tipo in ("cura","cura_fija","cura_grupo"):
                    cant=obj.hp_max if magia.get("cura_total") else cantidad_curacion(magia,actor.sab,obj.hp_max)
                    if tipo != "cura_fija":
                        cant=int(cant*(1.+arco_bonus(actor.pid,"cura"))*(1.2 if "bendicion" in actor.estados else 1.))
                    mensajes.append("%s recupera %d PV."%(obj.nombre,obj.curar(cant)))
                elif tipo == "revivir":
                    obj.vivo=True;obj.hp=max(1,int(obj.hp_max*magia.get("poder",25)/100.))
                    reprogramar_reanimado(obj)
                    if not obj.es_enemigo: store.caidos.pop(obj.pid,None)
                    mensajes.append("%s vuelve con %d PV."%(obj.nombre,obj.hp))
                elif tipo in ("apoyo","apoyo_grupo"):
                    for e in magia.get("limpia",[]): obj.estados.pop(e,None)
                    ok=aplicar_estado_obj(obj,magia.get("efecto"))
                    mensajes.append("%s: %s."%(obj.nombre,magia.get("efecto") if ok else "sin efecto"))
                elif tipo == "limpia":
                    if magia.get("limpia"):
                        for e in magia["limpia"]: obj.estados.pop(e,None)
                    else: curar_estados_obj(obj,"purificacion")
                    mensajes.append("%s queda purificado."%obj.nombre)
                elif tipo == "analizar":
                    analizar_bestiario(obj.nombre)
                    mensajes.append(mensaje_analisis_theron(obj)+" "+repertorio_pista(obj))
                elif tipo == "disipa":
                    obj.estados={}
                    obj.fuentes_estados={}
                    obj._estados_inicio={}
                    if getattr(obj,"rep_carga",False): obj.rep_carga=False
                    mensajes.append("%s pierde todos los estados positivos y negativos y su preparación mágica."%obj.nombre)
                elif tipo in ("debuff","debuff_fisico"):
                    ok=repertorio_estado(obj,magia)
                    mensajes.append("%s: %s."%(obj.nombre,magia.get("estado") if ok else "resiste"))
                elif tipo in ("gravedad","drena_mp"):
                    af=afinidad_elemental_obj(obj,magia.get("elemento"))
                    if af in ("nulo","absorbe"):
                        mensajes.append("%s bloquea la técnica."%obj.nombre)
                        continue
                    if tipo=="drena_mp":
                        real=min(obj.mp,magia.get("poder",18),actor.mp_max-actor.mp)
                        obj.mp-=real;actor.mp+=real
                        mensajes.append("%s roba %d PM."%(actor.nombre,real))
                    else:
                        real=obj.recibir_dano(max(1,int(obj.hp*(.05 if obj.es_jefe else .25))),actor)
                        mensajes.append("%s: Gravedad causa %d PV."%(obj.nombre,real))
                elif tipo in ("ofensiva","tecnica"):
                    total=0
                    for _ in range(magia.get("golpes",1)):
                        if not obj.vivo: break
                        if magia.get("rompe"): obj.defendiendo=False
                        for e in magia.get("disipa",[]): obj.estados.pop(e,None)
                        if tipo=="tecnica":
                            actor.golpe_certero=magia.get("certero",False)
                            try: valor=calcular_dano(actor,obj)
                            finally: actor.golpe_certero=False
                            if magia.get("critico") and valor: valor=int(valor*1.5);obj.impacto_critico=True
                        else:
                            # Afinidad se resuelve después del multiplicador para absorber el total.
                            af=afinidad_elemental_obj(obj,magia.get("elemento")) if not magia.get("no_elemental") else "normal"
                            if af=="nulo": valor=0
                            elif af=="absorbe":
                                bruto,_=dano_magico(actor,obj,magia.get("poder",12),None,True)
                                obj.curar(int(bruto*magia.get("multiplicador",1.)*(1.4 if foco else 1.)))
                                mensajes.append("%s absorbe la magia."%obj.nombre)
                                valor=0
                            else: valor,_=dano_magico(actor,obj,magia.get("poder",12),magia.get("elemento"),magia.get("no_elemental",False))
                        valor=int(valor*magia.get("multiplicador",1.)*(1.4 if foco else 1.))
                        if tipo=="ofensiva" and magia.get("invocacion_wren") and af not in ("nulo","absorbe"):
                            valor=max(1,valor)
                        actor._golpe_directo=not magia.get("area")
                        try: real=obj.recibir_dano(valor,actor)
                        finally: actor._golpe_directo=False
                        total+=real
                        if magia.get("drenaje") and real: actor.curar(int(real*magia["drenaje"]))
                        if tipo=="tecnica" and real: obj.estados.pop("sueno",None)
                        if real: repertorio_estado(obj,magia)
                    mensajes.append("%s recibe %d PV."%(obj.nombre,total))
            if foco: actor.estados.pop("foco",None)
        finally:
            store.asalto_contexto_dano=anterior
        return " / ".join(mensajes)

    MANUAL_SECCIONES += [("Repertorio y estados", "Cada Don conserva su elemento. Grados superiores y áreas cuestan más PM; los hechizos de área hacen el mismo daño por rival. Los estados habituales duran tres acciones de quien los recibe; sueño y congelación dos. Silencio impide magia, no técnicas físicas. Cubrir divide daño directo. Guardar PM, limpiar estados, disipar y proteger son alternativas a atacar. Las definitivas exigen su historia, incluso al nivel 100.")]

transform repertorio_pulso:
    alpha 0.0
    linear .12 alpha .55
    linear .45 alpha 0.0

screen repertorio_efecto_magia(actor,objetivos,color):
    zorder 14
    $ b = combate_actual
    if b:
        for obj in list(dict.fromkeys([actor]+objetivos)):
            if obj in b.heroes and obj.img:
                $ i=b.heroes.index(obj)
                add Transform(imagen_combate(sprite_pose_combate(obj),205,395),matrixcolor=TintMatrix(color)) at repertorio_pulso xpos posicion_heroe_combate(i,b) ypos 540 xanchor .5 yanchor 1.
            elif obj in b.enemies and obj.img:
                $ i=b.enemies.index(obj)
                $ sprite, w, h=perfil_enemigo_combate(i,b)
                add Transform(sprite,matrixcolor=TintMatrix(color)) at repertorio_pulso, orientar_rival_combate(obj) xpos posicion_enemigo_combate(i,b) ypos (510 if asalto_protegido(obj) else 540) xanchor .5 yanchor 1.
    timer .6 action Hide('repertorio_efecto_magia')
