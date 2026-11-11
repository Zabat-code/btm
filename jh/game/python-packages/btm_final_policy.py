"""
btm_final_policy.py — Motor de política de la batalla final (Bloque B).
Versionado 2026-10-31.

Este módulo es puro Python (sin dependencias de Ren'Py). Su propósito es:
  * Definir el estado del combate y las transiciones de fase.
  * Procesar la energía de Sombra de la Fase 1.
  * Exponer la recepción del ataque de Lucyfer (Fase 2).
  * Exponer la recepción de un ataque de coloso (Fase 3).
  * Exponer el guardado/carga de los datos persistentes.

A puede integrar este módulo en la lógica existente de `09_combate.rpy`
(la cual es la causa de la parte de entrada/salida y de pantallas).
"""

from __future__ import annotations
from copy import deepcopy

# PROVISIONAL balance, not author-approved. The game owns CTB, HP and rewards.
DEFAULT_CONFIG = {
    "weights": {"rafaga_sombra":4,"rayo_sombra":3,"onda_sombra":2,"esperar":0,
                "lanza":5,"luz":3,"sombra":3,"unholy":0.25,"mal_de_ojo":1,
                "manos":5,"guardia":1,"esfera_miasma":1,"brazo_extensible":1},
    "costs": {"rafaga_sombra":4,"rayo_sombra":4,"onda_sombra":6,"luz":6,
              "sombra":6,"unholy":24,"mal_de_ojo":12,"esfera_miasma":8},
    "powers": {"rafaga_sombra":18,"rayo_sombra":22,"onda_sombra":26,
               "luz":28,"sombra":28,"unholy":90,"esfera_miasma":32},
    "cooldowns": {"unholy":5,"mal_de_ojo":3},
    "unholy_scope":"single", "mal_scope":"single", "allow_lethal":False,
    "optional_coloso":[], "mal_duration":None,  # effective catalog/wrappers by default
}
PHASE_ACTIONS = {
    1:("rafaga_sombra","rayo_sombra","onda_sombra","esperar"),
    2:("lanza","luz","sombra","unholy","mal_de_ojo","guardia"),
    3:("manos","unholy","mal_de_ojo","guardia"),
}
# Explicit catalogue. Includes controls; excludes only lethal condena until decision.
MAL_NEGATIVES = ("calor","quemadura","incendio","mojado","frio","congelado",
    "mareo","desorientado","confusion","pesado","aturdido","paralisis",
    "vulnerable","maldicion","eclipse","veneno","ceguera","fangoso",
    "sueno","sangrado","debilidad","silencio")

class BattlePorts:
    """Callbacks are looked up by adapter each action (do not freeze old wrappers)."""
    def __init__(self, pay, physical, magical, apply, catalog, protect=lambda o,p:p):
        self.pay, self.physical, self.magical = pay, physical, magical
        self.apply, self.catalog, self.protect = apply, catalog, protect


# Constantes del contrato formal (ver B03).
FASE_NADA = 0
FASE_HISTORIA = 1
FASE_LUCYFER = 2
FASE_COLOSO = 3

# Umbral para que aparezcan venas/grietas negras (Fase 1).
UMBRAL_VENAS = 6

# Máxima intensidad de energía oscura que se puede acumular sin
# provocar un "derrumbe" inapropiado.
MAX_ENERGIA_OSCURA = 20

# Daño de comprobación de Fase 2 (Lucyfer) — una onda de luz amarilla negra.
# Se devolverá por referencia; no se usa para calcular daño real.
DATO_VERIFICACION_LUCYFER = 1

# Daño de comprobación de Fase 3 (coloso) — distribución por impacto.
DATO_VERIFICACION_COLOSO = 2


class CombateBState:
    """Estado del combate B. Es mutable y serializable (para guardar/cargar)."""

    __slots__ = (
        "fase",
        "derrumbo",
        "lucyfer_vuela",
        "estado_grupo_tierra",
        "proceso_energia",
        "mana_corriente",
        "magias_usadas_fase",
        "testeo", "version", "charge", "cooldowns", "recover", "actions",
        "victories", "rewards", "interrupted", "extras",
    )

    def __init__(self) -> None:
        self.fase = FASE_NADA
        self.derrumbo = False
        self.lucyfer_vuela = False
        self.estado_grupo_tierra = True
        self.proceso_energia = 0
        self.mana_corriente = 0
        self.magias_usadas_fase = []
        self.version = 2
        self.charge = None
        self.cooldowns = {}
        self.recover = False
        self.actions = 0
        self.victories = []
        self.rewards = []
        self.interrupted = False
        self.extras = {}
        self.testeo = {
            "intentos_mal_de_ojo": 0,
            "intentos_exitosos": 0,
            "resistentes": 0,
            "limite_estados_real": 0,
        }

    def copiar(self) -> "CombateBState":
        return CombateBState.desde_serializable(self.serializable())

    def serializable(self) -> dict:
        return {name: deepcopy(getattr(self, name)) for name in self.__slots__}

    @classmethod
    def desde_serializable(cls, datos: dict) -> "CombateBState":
        estado = cls()
        for name in cls.__slots__:
            if name in datos:
                setattr(estado, name, deepcopy(datos[name]))
        counts=cls().testeo
        counts.update(estado.testeo)
        estado.testeo=counts
        estado.extras.update({k:deepcopy(v) for k,v in datos.items() if k not in cls.__slots__})
        if estado.fase not in (0,1,2,3):
            raise ValueError('Fase de guardado no válida')
        estado.version = 2
        # Inconsistent charge cannot create an unpaid/free hit after load.
        charge = estado.charge
        if charge and (not isinstance(charge,dict) or charge.get('phase') != estado.fase
                       or not charge.get('paid') or not charge.get('targets')):
            estado.charge = None
            estado.interrupted = True
        return estado


class BTMFinalPolicy:
    """Motor de política del bloque B.

    Se diseño para ser inyectado en la lógica de combate sin reemplazar el
    mecanismo de turnos y de entrada/salida de `09_combate.rpy`.
    """

    def __init__(self, estado: CombateBState | None = None, config=None) -> None:
        self.estado = estado or CombateBState()
        self.config = deepcopy(DEFAULT_CONFIG)
        if config:
            for key,value in config.items():
                if isinstance(value,dict) and isinstance(self.config.get(key),dict):
                    self.config[key].update(deepcopy(value))
                else:
                    self.config[key] = deepcopy(value)
        self.validate_config()

    def validate_config(self):
        from math import isfinite
        for group in ('weights','costs','powers','cooldowns'):
            for value in self.config[group].values():
                if not isinstance(value,(int,float)) or not isfinite(value) or value < 0:
                    raise ValueError('Balance negativo/no finito')
                if group in ('costs','cooldowns') and int(value) != value:
                    raise ValueError('Coste/cooldown debe ser entero')
        for scope in ('unholy_scope','mal_scope'):
            if self.config[scope] not in ('single','party'):
                raise ValueError('Alcance inválido')
        if any(self.config['costs'].get(a,0)<=0 for a in ('unholy','mal_de_ojo','rafaga_sombra','rayo_sombra','onda_sombra','luz','sombra','esfera_miasma')):
            raise ValueError('Magia no puede ser gratuita')

    # ------------------------------------------------------------------
    # Fronteras del dominio (solo acciones dentro de los permisos B).
    # ------------------------------------------------------------------

    def establecer_fase(self, fase: int) -> str:
        """Cambiar la fase activa. Devuelve un mensaje descriptivo."""
        if fase not in (FASE_NADA, FASE_HISTORIA, FASE_LUCYFER, FASE_COLOSO):
            raise ValueError(f"Fase no reconocida: {fase}")
        if self.estado.fase and fase not in (self.estado.fase, self.estado.fase+1):
            raise ValueError('Retroceso/salto requiere migración explícita o nuevo intento')
        if fase != self.estado.fase:
            self.estado.charge = None
            self.estado.recover = False
        self.estado.fase = fase
        self.estado.lucyfer_vuela = fase == 2
        self.estado.derrumbo = fase == 3
        return f"Fase establecida: {fase}"

    def siguiente_fase(self) -> str:
        """Transición a la siguiente fase. Soporta 0→1→2→3."""
        proxima = self.estado.fase + 1
        if proxima > FASE_COLOSO:
            return f"La fase {self.estado.fase} es la última; no hay siguiente."
        self.establecer_fase(proxima)
        return f"Transición a fase: {proxima}"

    # ------------------------------------------------------------------
    # Procesado de energía (Fase 1 — Sombra)
    # ------------------------------------------------------------------

    def procesar_energia_sombra(self, intensidad: int = 1) -> dict:
        """Acumula la energía oscura en `proceso_energia`.

        Cuando se supera `UMBRAL_VENAS`, el acumulador se reinicia e
        indica que deben renderizarse venas/grietas. Devuelve el estado
        como un diccionario para pruebas.
        """
        self.estado.proceso_energia += int(intensidad)
        if self.estado.proceso_energia > MAX_ENERGIA_OSCURA:
            self.estado.proceso_energia = MAX_ENERGIA_OSCURA

        if self.estado.proceso_energia >= UMBRAL_VENAS:
            self.estado.proceso_energia = 0
            return {
                "tipo": "energia_superada",
                "energia_actual": 0,
                "venas_activas": True,
            }
        return {
            "tipo": "sin_evento",
            "energia_actual": self.estado.proceso_energia,
            "venas_activas": False,
        }

    # ------------------------------------------------------------------
    # Fase 2 — Lucyfer
    # ------------------------------------------------------------------

    def ejecutar_ataque_lucyfer(self, ataque: str, objetivo: str) -> dict:
        """Simula un ataque de Lucyfer (luz amarilla + negro).

        Sin llegar a calcular daño real (ese es el rol del motor de combate),
        demuestra que la recepción del ataque es la correcta.
        """
        resultado = {
            "tipo": "ataque_lucyfer",
            "ataque": ataque,
            "objetivo": objetivo,
            "destinatario": objetivo,
            "energia_visible": DATO_VERIFICACION_LUCYFER,
            "fase": self.estado.fase,
        }
        if self.estado.fase != FASE_LUCYFER:
            resultado["error"] = "No se puede ejecutar Lucyfer fuera de la Fase 2."
        return resultado

    # ------------------------------------------------------------------
    # Fase 3 — Coloso
    # ------------------------------------------------------------------

    def ejecutar_ataque_coloso(self, ataque: str, objetivo: str) -> dict:
        """Simula un ataque de coloso (manos, alternativas).

        La distribución es por impacto; no se implementa daño multilple
        por defecto (regla de la variante de dos manos).
        """
        resultado = {
            "tipo": "ataque_coloso",
            "ataque": ataque,
            "objetivo": objetivo,
            "energia_visible": DATO_VERIFICACION_COLOSO,
            "fase": self.estado.fase,
        }
        if self.estado.fase != FASE_COLOSO:
            resultado["error"] = "No se puede ejecutar coloso fuera de la Fase 3."
        return resultado

    # ------------------------------------------------------------------
    # Mal de ojo (B07)
    # ------------------------------------------------------------------

    def registrar_intento_mal_de_ojo(self, exitoso: bool, resistente: bool) -> dict:
        """Registra un intento de Mal de ojo.

        Distingue intentos independientes, resistencias y el límite real de
        estados — sin falsificar probabilidad.
        """
        self.estado.testeo["intentos_mal_de_ojo"] += 1
        if resistente:
            self.estado.testeo["resistentes"] += 1
        if exitoso:
            self.estado.testeo["intentos_exitosos"] += 1
        return self.estado.testeo

    def emitir_resumen_testeo(self) -> dict:
        """Devuelve las estadísticas puras de prueba."""
        datos = dict(self.estado.testeo)
        total = datos.get("intentos_mal_de_ojo", 0)
        exitosos = datos.get("intentos_exitosos", 0)
        datos["tasa_exitos_total"] = (
            round(exitosos / total, 3) if total else 0.0
        )
        return datos

    # ------------------------------------------------------------------
    # Guardado y carga (B10)
    # ------------------------------------------------------------------

    def guardar(self) -> dict:
        """Devuelve la representación serializada del estado."""
        datos = self.estado.serializable()
        datos['policy_config'] = deepcopy(self.config)
        return datos

    def cargar(self, datos: dict) -> str:
        """Carga el estado desde un diccionario serializado."""
        self.estado = CombateBState.desde_serializable(datos)
        if 'policy_config' in datos:
            self.config = deepcopy(datos['policy_config'])
        self.validate_config()
        self.estado.extras.pop('policy_config',None)
        return "Estado cargado correctamente."

    # ------------------------------------------------------------------
    # Estado del grupo (B09)
    # ------------------------------------------------------------------

    def grupo_en_tierra(self) -> bool:
        """El grupo jugable sigue en tierra; NO incluye Ysolda/cápsula."""
        return self.estado.estado_grupo_tierra

    def establecer_grupo_en_tierra(self, en_tierra: bool) -> str:
        """Usado por la transición de Fase 2-3 (no convertir el grupo en puente)."""
        self.estado.estado_grupo_tierra = bool(en_tierra)
        return f"Grupo en tierra: {self.estado.estado_grupo_tierra}."

    # Executable policy; adapters alone own UI and the CTB action debit.
    def legal_actions(self, actor, heroes):
        if not actor.vivo or not any(h.vivo for h in heroes):
            return []
        actions = list(PHASE_ACTIONS.get(self.estado.fase,()))
        if self.estado.fase == 3:
            actions += [a for a in self.config['optional_coloso']
                        if a in ('esfera_miasma','brazo_extensible')]
        return [a for a in actions if self.estado.cooldowns.get(a,0) <= 0
                and actor.mp >= self.config['costs'].get(a,0)
                and (not self.config['costs'].get(a,0) or 'silencio' not in actor.estados)]

    def choose(self, actor, heroes, rng):
        legal = self.legal_actions(actor,heroes)
        weighted = [(a,max(0,float(self.config['weights'].get(a,0)))) for a in legal]
        total = sum(w for a,w in weighted)
        if total <= 0:
            return 'esperar' if 'esperar' in legal else 'guardia' if 'guardia' in legal else None
        draw = rng.random()*total
        for action,weight in weighted:
            draw -= weight
            if draw < 0:
                return action
        return weighted[-1][0]

    def interrupt(self):
        if self.estado.charge:
            self.estado.charge = None
            self.estado.interrupted = True
        self.estado.recover = False

    def finish(self, result):
        self.interrupt()
        if result != 'victory' or self.estado.fase in self.estado.victories:
            return False
        self.estado.victories.append(self.estado.fase)
        return True

    def reward_once(self, token):
        # Idempotency gate only. Never distributes EXP or loot itself.
        if token in self.estado.rewards:
            return False
        self.estado.rewards.append(token)
        return True

    def mal_eligible(self, catalog, allow_lethal=None):
        allow = self.config['allow_lethal'] if allow_lethal is None else allow_lethal
        return [e for e in MAL_NEGATIVES + (('condena',) if allow else ())
                if e in catalog and not catalog[e].get('positivo')]

    def mal_de_ojo(self, actor, targets, ports, rng, eligible=None, shuffle=True):
        eligible = self.mal_eligible(ports.catalog) if eligible is None else list(eligible)
        if len(set(eligible)) != len(eligible) or any(e not in ports.catalog or ports.catalog[e]['positivo'] for e in eligible):
            raise ValueError('Mal de ojo exige estados negativos existentes sin duplicados')
        reports=[]
        for target in targets:
            if not target.vivo:
                continue
            order=list(eligible)
            if shuffle:
                rng.shuffle(order)  # random permutation, no incidental catalogue-last bias
            before=dict(target.estados)
            success, trials = [], []
            for effect in order:
                prob=ports.protect(target,.35)
                if getattr(target,'es_jefe',False):
                    prob *= .4  # explicit probability branch of 75; not a second RNG
                roll=rng.random()  # one independent roll even for immune targets
                accepted=False
                if roll < prob:
                    accepted=bool(ports.apply(target,effect,self.config['mal_duration']))
                    if accepted:
                        # Explicit source, without mutating combate_actual.turno in tests.
                        if not hasattr(target,'fuentes_estados'):
                            target.fuentes_estados={}
                        target.fuentes_estados[effect]=actor
                        success.append(effect)
                trials.append({'effect':effect,'roll':roll,'probability':prob,'applied':accepted})
                self.registrar_intento_mal_de_ojo(accepted,roll<prob and not accepted)
            final=[e for e in success if e in target.estados]
            final=list(dict.fromkeys(final))
            evicted=[e for e in list(before)+success if e not in target.estados]
            reports.append({'target':target.pid,'trials':trials,'successes':success,
                            'final':final,'remaining':list(target.estados),
                            'evicted':list(dict.fromkeys(evicted)),
                            'durations':{e:target.estados[e] for e in final}})
        return reports

    def act(self, actor, heroes, ports, rng, forced=None):
        s=self.estado
        heroes=[h for h in heroes if h.vivo and h.hp > 0]
        result={'action':None,'stage':'idle','hits':[],'phase':s.fase,'hands':2 if s.fase==3 else 1}
        if not actor.vivo or actor.hp <= 0 or not heroes:
            self.interrupt()
            return result
        if s.interrupted:
            s.interrupted=False
            result['stage']='cancel'
            return result
        # Cooldowns count boss actions, not days or an invented party round.
        s.actions += 1
        if s.charge:
            charge=s.charge
            s.charge=None  # consume before damage; callback cannot discharge twice
            targets=[h for h in heroes if h.pid in charge['targets']]
            if ('silencio' in actor.estados or len(targets)!=len(charge['targets'])
                    or charge['phase']!=s.fase):
                result.update(action='unholy',stage='cancel')
            else:
                result.update(action='unholy',stage='impact',targets=[h.pid for h in targets])
                self._magic_hits(actor,targets,ports,'unholy',result)
                s.recover=True
            return result
        for key in list(s.cooldowns):
            s.cooldowns[key]=max(0,s.cooldowns[key]-1)
        if s.recover:
            s.recover=False
            result.update(action='unholy',stage='recover')
            return result
        action=forced if forced is not None else self.choose(actor,heroes,rng)
        if action not in self.legal_actions(actor,heroes):
            result['stage']='illegal'
            return result
        cost=self.config['costs'].get(action,0)
        if cost and not ports.pay(actor,cost):
            result.update(action=action,stage='illegal')
            return result
        result.update(action=action,stage='impact')
        scope=self.config['unholy_scope'] if action=='unholy' else self.config['mal_scope'] if action=='mal_de_ojo' else 'single'
        if scope not in ('single','party'):
            raise ValueError('Alcance desconocido')
        targets=list(heroes) if scope=='party' else [rng.choice(heroes)]
        result['targets']=[h.pid for h in targets]
        if action=='unholy':
            s.charge={'targets':result['targets'],'phase':s.fase,'paid':True,'hands':result['hands']}
            s.cooldowns[action]=self.config['cooldowns'][action]
            result['stage']='charge'
        elif action=='mal_de_ojo':
            result['states']=self.mal_de_ojo(actor,targets,ports,rng)
            s.cooldowns[action]=self.config['cooldowns'][action]
        elif action in ('lanza','manos','brazo_extensible'):
            target=targets[0]
            calculated=ports.physical(actor,target)
            if calculated > 0:
                before=target.hp
                target.recibir_dano(calculated,actor)
                result['hits'].append({'target':target.pid,'damage':before-target.hp})
            else:
                result['hits'].append({'target':target.pid,'damage':0})
        elif action=='guardia':
            actor.defendiendo=True
            result['stage']='guard'
        elif action=='esperar':
            result['stage']='wait'
        else:
            self._magic_hits(actor,targets,ports,action,result)
            if s.fase==1:
                result['deterioration']=self.procesar_energia_sombra()
        return result

    def _magic_hits(self, actor, targets, ports, action, result):
        element = 'luz' if action=='luz' else 'sombra'
        non_elemental = action=='unholy'
        for target in targets:
            before=target.hp
            damage,absorbed=ports.magical(actor,target,self.config['powers'][action],element,non_elemental)
            # Effective dano_magico already heals absorption. Never heal twice;
            # never call recibir_dano(0), whose guard branch can turn it into 1.
            if damage > 0:
                target.recibir_dano(damage,actor)
            result['hits'].append({'target':target.pid,'damage':before-target.hp})

