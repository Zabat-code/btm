# Ajustes autorizados por Gerardo: Gorrak II y escoltas de Destigio.
# Probabilidad por impacto dañino, físico o mágico. Crítico: daño x1.5.
init 980 python:
    _jefes_dano_magico_base = dano_magico
    def dano_magico(actor, objetivo, poder, elemento=None, no_elemental=False):
        dano, absorbido = _jefes_dano_magico_base(actor, objetivo, poder, elemento, no_elemental)
        reduccion = getattr(objetivo, "reduccion_magica_jefes", 0.0)
        if dano > 0 and reduccion:
            dano = max(1, int(dano * (1.0 - reduccion)))
        return dano, absorbido

    _jefes_recibir_dano_base = Combatiente.recibir_dano
    def jefes_recibir_dano(self, dano, atacante=None):
        if dano > 0:
            dano = max(1, int(dano * getattr(atacante, "mult_dano_jefes", 1.0)))
        probabilidad = getattr(atacante, "prob_critico_jefes", 0.0)
        # Espalda expuesta al huir: crítico forzado a 60% (tope solicitado)
        if getattr(self, "huyendo", False) and not self.es_enemigo and dano > 0:
            probabilidad = 0.60
        if dano > 0 and probabilidad and renpy.random.random() < probabilidad:
            dano = max(1, int(dano * 1.5))
            self.impacto_critico = True
        real = _jefes_recibir_dano_base(self, dano, atacante)
        # Drenaje de MP en ataques normales (Greg, murciélagos de cueva, etc.)
        _cfg = getattr(atacante, "drenaje_mp_ataque", None) if atacante else None
        if real > 0 and _cfg and getattr(atacante, "_ataque_normal_drenaje", False):
            _prob, _pct = _cfg
            if (not self.es_enemigo) and self.vivo and getattr(self, "mp", 0) > 0 and renpy.random.random() < _prob:
                _perdido = max(1, int(self.mp_max * _pct)) if _pct < 1 else int(_pct)
                _perdido = min(_perdido, self.mp)
                if _perdido > 0:
                    self.mp -= _perdido
                    b = getattr(store, "combate_actual", None)
                    if b:
                        b.mensaje = (b.mensaje or "") + " %s pierde %d PM." % (self.nombre, _perdido)
        if (getattr(self, "gorrak_fases", False) and not getattr(self, "gorrak_fase_dos", False)
                and self.vivo and self.hp * 2 <= self.hp_max):
            self.gorrak_fase_dos = True
            self.atk *= 2
            self.agi = max(1, int(self.agi * 1.50))
            self.df = self.mdef = 20
            self.gorrak_aviso_fase = "Los fans de Gorrak vociferan su nombre. ¡Gorrak se llena de ánimo!"
            renpy.notify(self.gorrak_aviso_fase)
        return real
    Combatiente.recibir_dano = jefes_recibir_dano

# Misma configuración en encuentros originales y escoltas, una sola aplicación.
init 992 python:
    def reforzar_animal_asalto(e):
        if not getattr(e, "animal_asalto_reforzado", False):
            e.hp_max *= 2
            e.hp = e.hp_max
            e.prob_critico_jefes = .50
            e.animal_asalto_reforzado = True
        return e

    _feroz_crear_base = crear_enemigo
    def crear_enemigo(nombre,hp,mp,atk,df,agi,elemento,arma,es_jefe=False,img=None):
        e = _feroz_crear_base(nombre,hp,mp,atk,df,agi,elemento,arma,es_jefe,img)
        if not e.es_jefe:
            e.agi_antes_refuerzo_feroz = e.agi
            e.agi = max(1, int(e.agi * 1.40))
            e.prob_critico_jefes = .25
        return e

    _feroz_db_base = crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        e = _feroz_db_base(eid,nivel_objetivo)
        if eid in ("lince_cristal","cuervo_montanes","asalto_sabueso","asalto_coloso","asalto_grifo","asalto_grifo_avanzada"):
            reforzar_animal_asalto(e)
        return e

    _feroz_guardian_base = asalto_guardian
    def asalto_guardian(nodo):
        e = _feroz_guardian_base(nodo)
        if nodo in ("taberna_marta","barrio_refugiados","coliseo","muralla"):
            reforzar_animal_asalto(e)
        return e

    def escoltas_destigio_originales():
        # Sin el refuerzo de sus encuentros propios; Fácil sigue desactivado.
        guardias = [_feroz_guardian_base("taberna_marta"),
                    _feroz_guardian_base("barrio_refugiados"),
                    _feroz_guardian_base("coliseo"),
                    _feroz_db_base("buitre_risco"),
                    _feroz_db_base("lince_cristal"),
                    _feroz_db_base("cuervo_montanes")]
        for e in guardias:
            # Las escoltas tampoco reciben el refuerzo general de encuentros.
            if hasattr(e, "agi_antes_refuerzo_feroz"):
                e.agi = e.agi_antes_refuerzo_feroz
            e.prob_critico_jefes = 0.0
        return guardias

# Ajustes de encuentros y horario; sólo al generar encuentros aleatorios.
init 993 python:
    _fase_db_base = crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        e = _fase_db_base(eid,nivel_objetivo)
        if eid in ("guardian_codice","dragon_falla"):
            e.hp_max *= 2
            e.hp = e.hp_max
            e.mult_dano_jefes = 2.0
        return e

    _fase_ia_base = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        aviso = getattr(actor, "gorrak_aviso_fase", "")
        if aviso:
            actor.gorrak_aviso_fase = ""
        mensaje = _fase_ia_base(actor)
        return aviso + " " + mensaje if aviso else mensaje

    def animal_encuentro_no_jefe(e):
        eid = getattr(e,"db_id",getattr(e,"pid","")) or ""
        prefijos = ("lobo","jabali","jabalí","cuervo","lince","cabra","buitre","murcielago","arana","araña","escarabajo","armadillo","cangrejo","tiburon","tiburón","basilisco","manticora","sabueso","grifo","quimera","serpiente","escorpion","escorpión","acechador_pangolin")
        return not e.es_jefe and (getattr(e,"job",None)=="bestia" or eid.startswith(prefijos))

    _fase_encuentro_base = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        import copy as _fase_copy
        enemigos = _fase_encuentro_base(zona)
        if not enemigos:
            return []
        # Conserva especies/variantes elegidas; completa grupos pequeños con copias nuevas.
        originales = list(enemigos)
        while len(enemigos) < 3:
            enemigos.append(_fase_copy.deepcopy(renpy.random.choice(originales)))
        enemigos = enemigos[:3]
        for e in enemigos:
            if animal_encuentro_no_jefe(e) and not getattr(e,"horario_animal_aplicado",False):
                if store.bloque == "noche":
                    e.evasion_bonus = min(1.0,e.evasion_bonus*2.0)
                elif store.bloque == "mañana":
                    e.df = max(1,int(e.df*1.40))
                e.horario_animal_aplicado = True
        return enemigos

# Ajustes de la tanda comparativa 2026-10-13.
init 995 python:
    _ultima_crear_enemigo = crear_enemigo
    def crear_enemigo(nombre,hp,mp,atk,df,agi,elemento,arma,es_jefe=False,img=None):
        e = _ultima_crear_enemigo(nombre,hp,mp,atk,df,agi,elemento,arma,es_jefe,img)
        if nombre in ("Karmilla", "Karmilla Arpía"):
            e.atk = max(1, e.atk - 2)
        if nombre in ("Destigio", "Forastero"):
            e.df = max(0, e.df - 6)
            e.mdef = max(0, e.mdef - 4)
        return e

    _ultima_crear_enemigo_db = crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        e = _ultima_crear_enemigo_db(eid,nivel_objetivo)
        if eid == "dragon_falla":
            e.atk = max(1, e.atk - 5)
        elif eid == "cuervo_del_bosque":
            e.atk = max(1, e.atk - 2)
            e.prob_critico_jefes = max(0.0, getattr(e,"prob_critico_jefes",0.0) - .20)
        return e

    _ultima_crear_troll_dorian = crear_troll_rescate_dorian
    def crear_troll_rescate_dorian():
        e = _ultima_crear_troll_dorian()
        e.df = max(0, e.df - 5)
        return e

    _ultima_formacion_destigio = asalto_formacion_destigio
    def asalto_formacion_destigio():
        enemigos = _ultima_formacion_destigio()
        jefe = next((e for e in enemigos if getattr(e,"asalto_jefe",False)),None)
        if jefe is not None:
            # La defensa física se reduce al construirlo, antes de asignar su perfil.
            jefe.mdef = max(0,jefe.mdef-4)
        return enemigos

    _ultima_sable_duelo = enemigo_sable_coliseo
    def enemigo_sable_coliseo():
        e = _ultima_sable_duelo()
        e.agi += 4
        e.prob_critico_jefes = .40
        return e

    _fase_incursion_base = asalto_incursion
    def asalto_incursion():
        import copy as _fase_copy
        enemigos = _fase_incursion_base()
        if not enemigos:
            return []
        originales = list(enemigos)
        while len(enemigos) < 3:
            enemigos.append(_fase_copy.deepcopy(renpy.random.choice(originales)))
        enemigos = enemigos[:3]
        for e in enemigos:
            if animal_encuentro_no_jefe(e) and not getattr(e,"horario_animal_aplicado",False):
                if store.bloque == "noche":
                    e.evasion_bonus = min(1.0,e.evasion_bonus*2.0)
                elif store.bloque == "mañana":
                    e.df = max(1,int(e.df*1.40))
                e.horario_animal_aplicado = True
        return enemigos
