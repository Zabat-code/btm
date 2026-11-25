# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 09_combate.rpy
#  CTB: orden visible, sin reloj en tiempo real y coste distinto por acción.
# ════════════════════════════════════════════════════════════════

default combate_actual = None

init python:
    import random

    CTB_ACTION_COST = {
        "atacar": 1.00,
        "skill": 1.30,
        "objeto": 0.85,
        "defender": 0.70,
        "cambiar": 0.80,
        "huir": 1.00,
    }

    class Combatiente:
        def __init__(self, nombre, hp, mp, atk, df, agi,
                     elemento="tierra", arma="impacto",
                     es_jefe=False, es_enemigo=False, img=None,
                     pid=None, mag=1, mdef=1, sab=1, per=1, sue=1):
            self.nivel = store.nivel
            self.nombre = nombre
            self.hp = hp
            self.hp_max = hp
            self.mp = mp
            self.mp_max = mp
            self.atk = atk
            self.df = df
            self.agi = agi
            self.elemento = elemento
            self.arma = arma
            self.es_jefe = es_jefe
            self.es_enemigo = es_enemigo
            self.img = img
            self.pid = pid or nombre.lower()
            self.mag = mag
            self.mdef = mdef
            self.sab = sab
            self.per = per
            self.sue = sue
            self.estados = {}
            self.evasion_bonus = 0.0
            self.afinidades_elementales = {}
            self.defendiendo = False
            self.huyendo = False
            self.intento_huir_turno = False
            self.vivo = True
            self.dano_flotante = 0
            self.ctb = 0
            self.ctb_mod = 1.0   # <1 más rápido, >1 más lento
            self.turnos_combo_pendientes = 0

        def recibir_dano(self, dano, atacante=None):
            # GameShark: solo afecta esta build de playtest y únicamente si el tester lo activa.
            if self.es_enemigo and getattr(store, "gameshark_one_hit", False):
                dano = max(int(dano), self.hp)
            if "escudo" in self.estados or self.defendiendo or getattr(self, "guardia_permanente", False):
                dano = max(1, dano // 2)
                self.defendiendo = bool(getattr(self, "guardia_permanente", False))
            if (not self.es_enemigo) and getattr(store, "gameshark_god_mode", False):
                self.hp = max(1, self.hp - dano)
            else:
                self.hp = max(0, self.hp - dano)
            if self.hp == 0:
                self.vivo = False
                if not self.es_enemigo:
                    nombre = self.pid
                    if nombre not in store.caidos:
                        store.caidos[nombre] = 1
                    _tiempos = getattr(store, "caidos_tiempo", None)
                    if _tiempos is not None and nombre not in _tiempos:
                        _tiempos[nombre] = {"dia": getattr(store, "dia", getattr(store, "dia_ciudadela", 1)),
                                            "bloque": getattr(store, "bloque", "mañana")}
            if self.es_enemigo and not self.vivo:
                registrar_baja_personaje(atacante, self)
                registrar_baja_prueba_bram(atacante, self)
            self.dano_flotante = dano
            if not self.es_enemigo and dano > 0:
                self.pose_arte = "dano"
            return dano

        def curar(self, cant):
            if not self.vivo or self.hp <= 0:
                return 0
            antes = self.hp
            self.hp = min(self.hp_max, self.hp + max(0, int(cant)))
            return self.hp - antes

        def usar_mp(self, costo):
            if self.mp >= costo:
                self.mp -= costo
                return True
            return False

    def crear_heroe(nombre, hp, mp, atk, df, agi, elemento, arma, img=None,
                     pid=None, mag=1, mdef=1, sab=1, per=1, sue=1):
        return Combatiente(nombre,hp,mp,atk,df,agi,elemento,arma,False,False,img,pid,mag,mdef,sab,per,sue)

    def crear_enemigo(nombre,hp,mp,atk,df,agi,elemento,arma,es_jefe=False,img=None):
        e=Combatiente(nombre,hp,mp,atk,df,agi,elemento,arma,es_jefe,True,img,bestiario_id(nombre))
        # No hay rueda de daño. Esto solo controla estados/anulación/absorción.
        e.afinidades_elementales = {
            "fuego":"normal", "agua":"normal", "tierra":"normal",
            "aire":"normal", "luz":"normal", "sombra":"normal",
        }
        if elemento == "sombra":
            e.afinidades_elementales["sombra"] = "resiste"
        if es_jefe:
            # Jefes: los estados siguen funcionando, pero son menos fiables.
            for _el in list(e.afinidades_elementales.keys()):
                e.afinidades_elementales[_el] = "resiste"
        _dm = mult_dificultad_enemigo() if "mult_dificultad_enemigo" in globals() else {"atk":1.0,"hp":1.0}
        e.atk = max(1, int(e.atk * _dm.get("atk",1.0)))
        e.agi = max(1, int(e.agi * _dm.get("agi",1.0)))
        e.hp_max = max(1, int(e.hp_max * _dm.get("hp",1.0)))
        e.hp = e.hp_max
        return e

    class BattleState:
        def __init__(self):
            self.heroes = []
            self.enemies = []
            self.encuentros_antes = {}
            self.turno = None
            self.target = None
            self.mensaje = "Comienza el encuentro. Revisa el orden de turnos y elige tu acción."
            self.aviso = ""
            self.aviso_version = 0
            self.fase = "fight"
            self.ganada = False
            self.perdida = False
            self.exp_ganada = 0
            self.bg_combate = "bg_combate_bosque"
            self.auto = False
            self.intentos_huir = set()
            self._intro_anim = False
            self._escape_anim = False
            self._victoria_anim = False

    def ctb_delay(actor, accion="atacar"):
        # AGI importa, pero con rendimientos controlados para evitar romper el juego.
        base=max(18,int(105-(actor.agi**0.72)*4.1))
        mod_estado=1.0
        if "prisa" in getattr(actor,"estados",{}): mod_estado*=.70
        if "fangoso" in getattr(actor,"estados",{}): mod_estado*=1.20
        return max(12,int(base*CTB_ACTION_COST.get(accion,1.0)*actor.ctb_mod*mod_estado))

    def ctb_inicial(actor):
        return max(0,int(70-(actor.agi**0.70)*3.0))+random.randint(0,6)

    def preparar_batalla(lista_enemigos, bg="bg_combate_bosque"):
        renpy.hide_screen("notify")
        # Solo pueden hablar quienes alcanzan el umbral con una baja de esta pelea.
        store.frases_bajas_pendientes[:] = []
        b = BattleState()
        b.bg_combate = fondo_combate(bg)
        b.enemies = list(lista_enemigos)
        registrar_encuentros_batalla(b.enemies, b)
        # Segunda garantia: algunos arcos construyen Combatiente directamente
        # o reutilizan enemigos antes de entrar aqui. Toda batalla debe registrar
        # sus criaturas en el bestiario al comenzar.
        for _enemigo in b.enemies:
            if getattr(_enemigo, "es_enemigo", False):
                descubrir_bestiario(_enemigo.nombre)
        b.heroes = []

        pid = store.player_name or "Protagonista"
        elem = store.player_don or "tierra"
        arma = store.arma_elegida or "manolimpia"

        pvit=stat_prota("vit"); psab=stat_prota("sab")
        prota=crear_heroe(pid,*maximos_personaje("prota"),
            int((5+stat_prota("fue"))*mult_fatiga()),int((3+stat_prota("def"))*mult_fatiga()*bonus_defensa_adaptativa()),int(stat_prota("agi")*mult_fatiga()),
            elem,arma,"combate_prota","prota",int((5+stat_prota("int"))*mult_fatiga()),int((3+stat_prota("vol"))*mult_fatiga()),
            stat_prota("sab"),stat_prota("per"),stat_prota("sue"))
        _rp, _hpmax, _mpmax = asegurar_recursos("prota")
        prota.hp = min(prota.hp_max, _rp["hp"])
        prota.mp = min(prota.mp_max, _rp["mp"])
        prota.vivo = prota.hp > 0
        b.heroes.append(prota)

        for p in store.party_activa:
            datos=ARMAS_PERSONAJE.get(p)
            if not datos or p not in ARQUETIPOS: continue
            elem_p,arma_p=datos
            s=stats_companero(p)
            h=crear_heroe(p.capitalize(),*maximos_personaje(p),
                int((5+s["fue"])*mult_fatiga()),int((3+s["def"])*mult_fatiga()*bonus_defensa_adaptativa()),int(s["agi"]*mult_fatiga()),elem_p,arma_personaje(p), ("combate_"+p if renpy.has_image("combate_"+p) else p+"1"),p,
                int((5+s["int"])*mult_fatiga()),int((3+s["vol"])*mult_fatiga()),s["sab"],s["per"],s["sue"])
            _rp, _hpmax, _mpmax = asegurar_recursos(p)
            h.hp = min(h.hp_max, _rp["hp"])
            h.mp = min(h.mp_max, _rp["mp"])
            h.vivo = h.hp > 0
            b.heroes.append(h)

        # Seguridad: protagonista + máximo dos aliados activos.
        b.heroes = b.heroes[:3]

        for c in b.heroes + b.enemies:
            c.ctb = ctb_inicial(c)

        b._intro_anim = True
        store.combate_actual = b
        return b

    def elegir_actor():
        b = store.combate_actual
        vivos = [c for c in (b.heroes + b.enemies) if c.vivo]
        if not vivos:
            return None
        return min(vivos, key=lambda c: (c.ctb, 1 if c.es_enemigo else 0, -c.agi))

    def consumir_turno(actor, accion):
        actor.ctb += ctb_delay(actor, accion)
        # Prisa cuenta acciones efectivas, no turnos cedidos a un combo.
        if "prisa" in actor.estados and not getattr(actor, "turnos_combo_pendientes", 0):
            if getattr(actor, "prisa_recien_aplicada", False):
                actor.prisa_recien_aplicada = False
            else:
                actor.estados["prisa"] -= 1
                if actor.estados["prisa"] <= 0:
                    actor.estados.pop("prisa", None)

    def preview_ctb(cantidad=6):
        if cantidad <= 0:
            return []
        b = store.combate_actual
        if not b:
            return []
        vivos = [c for c in (b.heroes + b.enemies) if c.vivo]
        sim = [(c, c.ctb, getattr(c, "turnos_combo_pendientes", 0)) for c in vivos]
        salida = []
        for _ in range(cantidad + sum(p for c,t,p in sim)):
            if not sim:
                break
            idx = min(range(len(sim)), key=lambda i: (sim[i][1], 1 if sim[i][0].es_enemigo else 0, -sim[i][0].agi))
            actor, tick, pendiente = sim[idx]
            if pendiente:
                sim[idx] = (actor, tick + ctb_delay(actor, "skill"), pendiente - 1)
            else:
                salida.append(actor)
                sim[idx] = (actor, tick + ctb_delay(actor, "atacar"), 0)
                if len(salida) == cantidad:
                    break
        return salida

    def fin_batalla_check():
        b = store.combate_actual
        if b is None:
            return False
        # Algunos combates narrativos terminan al demostrar suficiente daño,
        # sin matar al rival (Troll, Karmilla temprana, Forastero del demo).
        for e in b.enemies:
            _ratio = getattr(e, "victoria_hp_ratio", None)
            if e.vivo and _ratio is not None and e.hp <= int(e.hp_max * _ratio):
                b.ganada = True
                b.fase = "ended"
                b.exp_ganada = 0 if getattr(e, "sin_recompensa", False) else int((10 + e.hp_max // 5) * getattr(store, "exp_multiplicador", 1.0))
                return True
        if all(not e.vivo for e in b.enemies):
            b.ganada = True
            b.fase = "ended"
            b.exp_ganada = int(sum(0 if getattr(e, "sin_recompensa", False) else getattr(e, "exp_recompensa", 10 + e.hp_max // 5) for e in b.enemies) * getattr(store, "exp_multiplicador", 1.0))
            return True
        if all(not h.vivo for h in b.heroes):
            b.perdida = True
            b.fase = "ended"
            return True
        return False

    def enemigos_vivos():
        return [e for e in store.combate_actual.enemies if e.vivo]

    def heroes_vivos():
        return [h for h in store.combate_actual.heroes if h.vivo]

    def color_porcentaje(actual, maximo):
        if maximo <= 0:
            return "#ff0000"
        p = float(actual) / maximo
        if p > 0.8: return "#7ea66a"
        if p > 0.6: return "#b7b56a"
        if p > 0.4: return "#c99b58"
        if p > 0.2: return "#bd714f"
        return "#a94c4c"

screen battle_hud():
    style_prefix "combate_don"
    modal False
    zorder 10
    $ b = store.combate_actual
    if b:
        add ritual_fondo(b)
        # Una sola línea de turnos; la primera casilla identifica al actor actual.
        frame:
            xpos 16
            ypos 12
            xsize 1248
            ysize 48
            background marco_combate_don(1248, 48)
            padding (12, 6)
            hbox:
                spacing 6
                for _i, _c in enumerate(preview_ctb(5)):
                    if _i:
                        text ">" size 22 color acento_interfaz_combate() yalign 0.5 xsize 18
                    frame:
                        xsize 190
                        ysize 36
                        padding (8, 6)
                        background marco_combate_don(190, 36, "activo" if _i == 0 else "boton")
                        text (_c.nombre if len(_c.nombre) <= 21 else _c.nombre[:18] + "…") size 16 color ("#ffceba" if _c.es_enemigo else "#fff1d4") xmaximum 174 layout "nobreak" yalign 0.5

        for i, e in enumerate(b.enemies):
            if e.vivo or reaccion_activa(e):
                $ _ex = posicion_enemigo_combate(i, b)
                $ _fx = _ex
                $ _fy = 74 + (i // 3) * 94 if len(b.enemies) > 3 else 74
                $ _fw = 160 if len(b.enemies) > 3 else 176
                $ _fh = 90 if len(b.enemies) > 3 else 108
                $ _asalto_atras = asalto_protegido(e)
                if e.img:
                    $ _imagen_enemigo, _ew, _eh = perfil_enemigo_combate(i, b)
                    add _imagen_enemigo at transform_reaccion(e), orientar_rival_combate(e) xpos _ex ypos (510 if _asalto_atras else 540) xanchor 0.5 yanchor 1.0 id ("combate-enemigo-%d" % i)
                if mostrar_recursos_enemigo(e):
                    frame:
                        id ("combate-ficha-enemigo-%d" % i)
                        xpos _fx - _fw // 2
                        ypos _fy
                        xsize _fw
                        ysize _fh
                        background marco_combate_don(_fw, _fh)
                        padding (26, 14)
                        vbox:
                            xfill True spacing 10
                            text (e.nombre if len(b.enemies) <= 3 or len(e.nombre) <= 18 else e.nombre[:15] + "…") xalign 0.5 color acento_interfaz_combate() size (12 if len(b.enemies) > 3 else 14) xmaximum (_fw - 52) text_align 0.5
                            if _asalto_atras:
                                text "Protegido · área" size 12 color "#efb76a"
                            bar value e.hp range max(1, e.hp_max) xsize (_fw - 52) ysize 10 left_bar Solid(color_porcentaje(e.hp, e.hp_max)) right_bar Solid("#17130d") thumb None id ("combate-vida-enemigo-%d" % i)
                            bar value e.mp range max(1, e.mp_max) xsize (_fw - 52) ysize 7 left_bar Solid("#8ca6c0") right_bar Solid("#17130d") thumb None

        for i, h in enumerate(b.heroes):
            if (h.vivo or reaccion_activa(h)) and h.img and h not in combo_actores_activos and not (ritual_actor_activo is h and (ritual_pose_disponible(h) or ritual_punos_activo)):
                # A stable layout boundary prevents Transform state from the previous
                # pose (fit dimensions) being merged with the next pose's crop zoom.
                $ _hzoom = -1.0 if getattr(h, "huyendo", False) else 1.0
                $ _hbase = posicion_heroe_combate(i, b)
                $ _hx = _hbase
                if getattr(b, "_escape_anim", False) and getattr(h, "huyendo", False):
                    $ _hx = _hbase + 620
                elif getattr(b, "_victoria_anim", False):
                    $ _hx = _hbase - 320
                add Fixed(imagen_combate(sprite_pose_combate(h), 205, 395), fit_first=True) at transform_reaccion(h) xpos _hx ypos 540 xanchor 0.5 yanchor 1.0 xzoom _hzoom id ("combate-heroe-%d" % i)

        add marco_combate_don(580, 126) xpos 16 ypos 540

        # Acciones a la izquierda y tres tarjetas de recursos a la derecha.
        frame:
            xpos 16
            ypos 540
            xsize 1248
            ysize 126
            background None
            padding (12, 0)
            fixed:
                for _i, h in enumerate(b.heroes):
                    frame:
                        xpos int(posicion_heroe_combate(_i,b) - 103.5 - 28)
                        xsize 207
                        ysize 126
                        background marco_combate_don(207, 126, "turno" if b.turno is h else "inactivo")
                        padding (24, 8)
                        vbox:
                            spacing 12
                            text h.nombre size 18 color ("#ffffff" if b.turno is h else "#bdc4cc")
                            bar value h.hp range max(1, h.hp_max) xsize 155 ysize 7 left_bar Solid(color_porcentaje(h.hp, h.hp_max)) right_bar Solid("#17130d") thumb None
                            bar value h.mp range max(1, h.mp_max) xsize 155 ysize 6 left_bar Solid("#8ca6c0") right_bar Solid("#17130d") thumb None
                            if not h.vivo:
                                text "Fuera de combate" size 12 color "#c46b61"

        # Un único panel acotado para acción y aviso: nunca se superponen.
        frame:
            xpos 620 ypos 70 xsize 644 ysize 112
            background marco_combate_don(644, 112)
            padding (34, 14)
            vbox:
                spacing 4
                text ("COMBATE · " + (b.turno.nombre if b.turno else "Preparación")) color acento_interfaz_combate() size 14 xmaximum 360
                viewport:
                    xsize 576 ysize 68
                    mousewheel True draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 4
                        text mensaje_visible_combate(b) id 'mensaje-combate-texto' color "#fff1d4" size 17 xmaximum 550
                        if getattr(b, "aviso", ""):
                            text ("Aviso: " + b.aviso) color "#efc58f" size 15 xmaximum 595
            if getattr(b, "aviso", ""):
                timer .15 repeat True action Function(actualizar_aviso_combate, b)

screen battle_menu(actor):
    if getattr(store.combate_actual, "auto", False):
        timer .08 action Return(comando_auto(actor))
    style_prefix "combate_don"
    modal True
    zorder 20
    key "game_menu" action NullAction()
    frame:
        xpos 24
        ypos 548
        xsize 566
        ysize 116
        background None
        padding (6, 3)
        vbox:
            spacing 6
            hbox:
                spacing 12
                text "[actor.nombre] — elige acción" color acento_interfaz_combate() size 18 xsize 285
                if gorrak_publico_disponible(actor):
                    button:
                        id 'gorrak-publico-abrir'
                        xsize 245 ysize 22 padding (3,0)
                        background marco_combate_don(245,22,'boton')
                        hover_background marco_combate_don(245,22,'activo')
                        action Show('gorrak_publico_gestos',battle=store.combate_actual)
                        text 'Dirigirse a las gradas' size 14 xalign .5 yalign .5
            grid 3 2:
                spacing 7
                for _nombre, _accion in [("Atacar", "atacar"), ("Magia / Técnica", "magic"), ("Combo", "combo"), ("Objeto", "objeto"), ("Defender", "defender"), ("Huir", "huir")]:
                    button:
                        id ("combate-accion-" + _accion)
                        xsize 178 ysize 36 padding (0, 0)
                        background marco_combate_don(178, 36, "boton")
                        hover_background marco_combate_don(178, 36, "activo")
                        action Return(_accion)
                        sensitive (_accion != "combo" or bool(combos_disponibles(actor)))
                        add icono_accion_combate(_accion) xpos 8 ypos 4
                        text _nombre xpos 111 ypos 18 xanchor .5 yanchor .5 size (14 if _accion == "magic" else 16) color "#f2f2ee"

screen battle_item_menu(actor):
    style_prefix "combate_don"
    modal True
    zorder 25
    default _action_info = None
    frame:
        xpos 24 ypos 175 xsize 566 ysize 365
        background marco_combate_don(566,365)
        padding (20,18)
        vbox:
            spacing 6
            text ayuda_idioma("Objetos","Items") size 24 color acento_interfaz_combate()
            viewport:
                xsize 526 ysize 246 mousewheel True draggable True
                vbox:
                    spacing 3
                    for it,c in inventario.items():
                        if c>0 and item_combate_valido(it):
                            fixed:
                                xsize 526 ysize 38
                                textbutton localize_presentation(nombre_item_visible(it)):
                                    id ('item-'+it)
                                    action Return(it)
                                    hovered SetScreenVariable('_action_info',ayuda_objeto(actor,it))
                                    text_size 18
                                    xfill True
                                    ysize 38
            textbutton ayuda_idioma("Cancelar","Cancel") action Return(False) text_size 18 xfill True ysize 34
    use battle_action_help(_action_info,ayuda_idioma("Señala un objeto para ver para que sirve y sus requisitos.","Point to an item to see its effect and requirements."))
    key "game_menu" action Return(False)

screen battle_magic_menu(actor, magias=None):
    if magias is None:
        $ magias = magias_actor(actor)
    style_prefix "combate_don"
    modal True
    zorder 25
    default _action_info = None
    frame:
        xpos 24 ypos 175 xsize 566 ysize 365
        background marco_combate_don(566,365)
        padding (20,18)
        vbox:
            spacing 6
            text (ayuda_idioma("Magia de %s", "%s's magic") % actor.nombre) size 24 color acento_interfaz_combate()
            viewport:
                xsize 526 ysize 246 mousewheel True draggable True
                vbox:
                    spacing 3
                    for m in magias:
                        fixed:
                            xsize 526 ysize 38
                            textbutton localize_presentation(m['nombre']):
                                id ('magic-'+m['id'])
                                action If(repertorio_usable(actor,m),Return(m),NullAction())
                                text_color ("#f2e6d2" if repertorio_usable(actor,m) else "#777777")
                                text_hover_color ("#fff3db" if repertorio_usable(actor,m) else "#777777")
                                hovered SetScreenVariable('_action_info',ayuda_magia(actor,m))
                                text_size 18
                                xfill True
                                ysize 38
            textbutton ayuda_idioma("Cancelar","Cancel") action Return(False) text_size 18 xfill True ysize 34
    use battle_action_help(_action_info,ayuda_idioma("Señala una magia para ver su coste y efecto.","Point to a spell to see its cost and effect."))
    key "game_menu" action Return(False)

screen battle_target(enemigos):
    modal True
    zorder 30
    key "game_menu" action Return("cancelar")
    use objetivos_por_sprite(enemigos, True)

screen objetivos_por_sprite(objetivos, enemigos=False):
    modal True
    zorder 30
    key "game_menu" action Return("cancelar")
    $ b = store.combate_actual
    for _objetivo in objetivos:
        if enemigos:
            $ _indice = b.enemies.index(_objetivo)
            $ _imagen, _ancho, _alto = perfil_enemigo_combate(_indice, b)
            $ _x = posicion_enemigo_combate(_indice, b)
            $ _pie = 510 if asalto_protegido(_objetivo) else 540
        else:
            $ _indice = b.heroes.index(_objetivo)
            $ _imagen = imagen_combate(sprite_pose_combate(_objetivo), 205, 395)
            $ _ancho, _alto = renpy.render(_imagen, 1280, 720, 0, 0).get_size()
            $ _x = posicion_heroe_combate(_indice, b)
            $ _pie = 540
        button:
            id ("objetivo-sprite-%d" % _indice)
            xpos int(_x - _ancho / 2) ypos int(_pie - _alto)
            xsize int(_ancho) ysize int(_alto)
            padding (0, 0)
            background None
            focus_mask _imagen
            action Return(_objetivo)
            tooltip _objetivo.nombre
            text "▼" align (.5, .02) size 22 color "#ffe6a2"
    frame:
        xpos 30 ypos 550 xsize 550 ysize 106
        background None
        vbox:
            spacing 8
            text "Selecciona el sprite del objetivo" size 18 color acento_interfaz_combate()
            if GetTooltip():
                text GetTooltip() size 17 color "#fff1d4"
            textbutton "Cancelar" action Return("cancelar") text_size 18

label iniciar_batalla(lista_enemigos, bg="bg_combate_bosque", nonlethal=False, derrota_narrativa=None):
    # La escena de combate contiene solamente los sprites del combate.
    $ renpy.scene()
    $ renpy.show(bg)
    $ b = preparar_batalla(lista_enemigos, bg)
    $ b.nonlethal = nonlethal
    $ b.derrota_narrativa = derrota_narrativa
    $ audio_battle_start(b)
    $ renpy.show_screen("battle_hud")
    $ renpy.show_screen("ritual_ritmo")

    while True:
        if fin_batalla_check():
            jump battle_end

        $ actor = elegir_actor()
        $ b.turno = actor
        $ _impedido = estado_impide_turno(actor)
        $ _confundido = "confusion" in actor.estados
        $ _estado_msgs = tick_estados(actor)
        if _estado_msgs:
            $ b.mensaje = actor.nombre + ": " + ", ".join(_estado_msgs)
        if not actor.vivo:
            $ consumir_turno(actor, "atacar")
            $ renpy.pause(0.2, hard=True)
            $ actor = None
        if actor is not None and consumir_turno_combo_pendiente(actor):
            $ renpy.pause(0.2, hard=True)
            $ actor = None
        if actor is not None and _impedido:
            $ b.mensaje = actor.nombre + " no puede actuar."
            $ consumir_turno(actor, "atacar")
            $ renpy.pause(0.2, hard=True)
            $ actor = None

        if actor is not None and _confundido:
            $ _confusion_msg = resolver_confusion_turno(actor)
            if _confusion_msg:
                $ b.mensaje = _confusion_msg
                $ consumir_turno(actor, "atacar")
                $ renpy.pause(0.6, hard=True)
                $ actor = None

        if actor is not None and actor in b.heroes:
            # Resolución de huida en el turno acelerado del personaje
            if getattr(actor, "intento_huir_turno", False):
                $ actor.intento_huir_turno = False
                $ actor.huyendo = False
                if any(e.es_jefe and e.vivo for e in b.enemies):
                    $ b.mensaje = "No puedes huir de una batalla contra un jefe."
                    $ renpy.pause(0.35, hard=True)
                else:
                    $ b.intentos_huir.add(getattr(actor, "pid", actor.nombre))
                    $ _prob_huir = min(60, 20 * len(b.intentos_huir))
                    if random.randint(1, 100) <= _prob_huir:
                        $ b.mensaje = "Escapaste"
                        $ renpy.pause(0.2, hard=True)
                        # Animación: vivos se retiran a la derecha y salen
                        $ b._escape_anim = True
                        python:
                            for _hh in b.heroes:
                                if _hh.vivo:
                                    _hh.huyendo = True
                        $ renpy.pause(0.35, hard=True)
                        $ b.fase = "ended"
                        $ b.ganada = False
                        $ b.perdida = False
                        jump battle_end
                    else:
                        $ b.mensaje = "Intento de huida fallido (%d%%)." % _prob_huir
                        $ renpy.pause(0.35, hard=True)

            label elegir_accion_combate:
            $ accion = comando_auto(actor) if getattr(b, "auto", False) else renpy.call_screen("teatro_menu_batalla" if getattr(b, "teatro_audicion", False) else "battle_menu", actor=actor)

            if accion == "atacar":
                $ vivos = asalto_objetivos_directos()
                if len(vivos) == 1:
                    $ b.target = vivos[0]
                elif vivos:
                    $ b.target = elegir_objetivo_combate(actor, vivos, "battle_target")
                else:
                    $ b.target = None

                if b.target is not None:
                    $ ritual_accion_fisica(actor, b.target)
                    $ actor.pose_arte = "ataque"
                    $ audio_weapon_attack(actor.arma)
                    $ d = calcular_dano(actor, b.target)
                    $ actor._golpe_directo = True
                    $ actor._ataque_normal_drenaje = True
                    $ d = b.target.recibir_dano(d, actor)
                    $ actor._ataque_normal_drenaje = False
                    $ actor._golpe_directo = False
                    if d > 0:
                        $ b.target.estados.pop("sueno", None)
                    if d > 0:
                        $ audio_weapon_hit(actor.arma)
                    $ b.mensaje = ("%s falla contra %s" % (actor.nombre, b.target.nombre)) if d == 0 else "%s ataca a %s por %d" % (actor.nombre, b.target.nombre, d)
                if b.target is None:
                    jump elegir_accion_combate
                if b.target is not None:
                    $ recordar_comando(actor, "atacar", b.target)
                    $ consumir_turno(actor, "atacar")

            elif accion == "defender":
                $ audio_sfx("guard", .60)
                $ recordar_comando(actor, "defender")
                $ actor.defendiendo = True
                $ b.mensaje = "%s se defiende" % actor.nombre
                $ consumir_turno(actor, "defender")

            elif accion == "huir":
                $ recordar_comando(actor, "huir")
                $ actor.huyendo = True
                $ actor.intento_huir_turno = True
                if any(e.es_jefe and e.vivo for e in b.enemies):
                    $ b.mensaje = "%s intenta huir, pero no hay escapatoria ante un jefe." % actor.nombre
                else:
                    $ b.mensaje = "%s se prepara para huir." % actor.nombre
                $ consumir_turno(actor, "huir")

            elif accion == "objeto":
                $ _item = getattr(actor, "ultimo_comando", {}).get("detalle") if getattr(b, "auto", False) else renpy.call_screen("battle_item_menu", actor=actor)
                if not item_combate_valido(_item):
                    $ b.mensaje = "Acción cancelada."
                    $ recordar_comando(actor, "atacar") if getattr(b, "auto", False) else None
                    jump elegir_accion_combate
                else:
                    $ _objetivos_item = objetivos_objeto_og(_item) if objeto_og_especial(_item) else [h for h in b.heroes if not h.vivo] if _item in OBJETOS_REANIMACION else asalto_objetivos_directos() if _item.startswith("runa_") and _item not in OBJETOS_RUNAS_DUPLES else heroes_vivos()
                    if not _objetivos_item:
                        $ b.mensaje = "No hay un objetivo válido para ese objeto."
                        $ recordar_comando(actor, "atacar") if getattr(b, "auto", False) else None
                        jump elegir_accion_combate
                    else:
                        $ _destinatario = _objetivos_item[0] if objeto_og_grupal(_item) else elegir_objetivo_combate(actor, _objetivos_item, "battle_ally_target")
                        if _destinatario is not None:
                            $ _usado, b.mensaje = usar_item_batalla(_item, _destinatario)
                            if _usado:
                                $ recordar_comando(actor, "objeto", _destinatario, _item)
                                $ consumir_turno(actor, "objeto")
                            else:
                                $ recordar_comando(actor, "atacar") if getattr(b, "auto", False) else None
                                jump elegir_accion_combate
                        else:
                            $ b.mensaje = "Acción cancelada."
                            jump elegir_accion_combate

            elif accion == "magic":
                $ _magia = getattr(actor, "ultimo_comando", {}).get("detalle") if getattr(b, "auto", False) else renpy.call_screen("battle_magic_menu", actor=actor)
                if _magia is None:
                    $ b.mensaje = "Acción cancelada."
                    jump elegir_accion_combate
                elif not isinstance(_magia, Mapping):
                    # Algunas versiones de la pantalla pueden devolver un
                    # booleano al cerrar/interactuar. Nunca debe llegar a
                    # ejecutar magia ni provocar .get() sobre bool.
                    $ b.mensaje = "Acción cancelada. Elegí una técnica válida."
                    jump elegir_accion_combate
                else:
                    $ _tipo = _magia.get("tipo")
                    $ _objetivo = None
                    $ _vivos = repertorio_objetivos(actor, _magia)
                    if repertorio_hostil(_magia) and not _magia.get("area"):
                        if len(_vivos) == 1:
                            $ _objetivo = _vivos[0]
                        elif _vivos:
                            $ _objetivo = elegir_objetivo_combate(actor, _vivos, "battle_target")
                    elif not _magia.get("area") and _tipo not in ("cura_grupo", "apoyo_grupo"):
                        $ _objetivo = actor if _magia.get("solo_self") else elegir_objetivo_combate(actor, _vivos, "battle_ally_target") if _vivos else None
                    if not _vivos or (not _magia.get("area") and _tipo not in ("cura_grupo", "apoyo_grupo") and _objetivo is None):
                        $ b.mensaje = "Acción cancelada."
                        jump elegir_accion_combate
                    else:
                        $ recordar_comando(actor, "magic", _objetivo, _magia)
                        $ audio_magic(_magia)
                        $ b.mensaje = ejecutar_magia(actor, _magia, _objetivo)
                        if not getattr(b, "magia_ejecutada", False):
                            jump elegir_accion_combate
                        if _tipo == "analizar":
                            $ _texto_analisis = b.mensaje.removeprefix("Theron: ")
                            theron "[_texto_analisis]"
                            if getattr(b,"analisis_consulta_gratis",False):
                                $ b.auto=False
                                jump elegir_accion_combate
                        $ consumir_turno(actor, "skill")

            elif accion == "combo":
                $ _combos = combos_disponibles(actor)
                if not _combos:
                    $ b.mensaje = "No hay técnica combinada disponible."
                    jump elegir_accion_combate
                $ _combo = elegir_combo_combate(actor, _combos)
                if not isinstance(_combo, dict):
                    jump elegir_accion_combate
                $ _combo = next((c for c in combos_disponibles(actor) if c["id"] == _combo["id"]), None)
                if _combo is None:
                    jump elegir_accion_combate
                $ b.combo_ejecutado = True
                $ recordar_comando(actor, "combo", detalle=_combo)
                $ b.mensaje = ejecutar_combo(_combo, actor)
                if not b.combo_ejecutado:
                    jump elegir_accion_combate
                if _combo["id"] not in tecnicas_desbloqueadas:
                    $ tecnicas_desbloqueadas.append(_combo["id"])
                $ consumir_turno(actor, "skill")

            $ renpy.pause(0.08 if getattr(b, "auto", False) else 0.25, hard=True)
            $ limpiar_poses_combate(b)
            call ladrones_revelaciones

        elif actor is not None:
            $ b.mensaje = ejecutar_ia_enemigo(actor)
            $ consumir_turno(actor, "atacar")
            # A20 integration: save/load resumes AFTER B's paid action and CTB cost.
            # A standalone checkpoint statement cannot replay charge/payment on load.
            if getattr(actor, "btm_final_phase", None) in (1, 2, 3):
                $ renpy.checkpoint()
            $ renpy.pause(0.12 if getattr(b, "auto", False) else 0.35, hard=True)
            $ limpiar_poses_combate(b)
            call ladrones_revelaciones

label battle_end:
    call ladrones_revelaciones
    hide screen ritual_ritmo
    hide screen ritual_secuencia
    $ ritual_actor_activo = None
    $ ritual_bg_activo = None
    hide screen impacto_combate
    if store.combate_actual and store.combate_actual.ganada and not getattr(store.combate_actual, "perdida", False):
        $ store.combate_actual._victoria_anim = True
        $ renpy.pause(0.22, hard=True)
    $ b = store.combate_actual
    $ ultima_batalla_huida = b is not None and not b.ganada and not b.perdida
    hide screen notify
    hide screen battle_hud

    $ tiempo_contar_pelea(b)
    if getattr(b, "teatro_audicion", False):
        $ _teatro_exito = bool(b.ganada and not b.teatro_cancelada)
        $ teatro_cerrar_audicion(b)
        return _teatro_exito

    python:
        for _h in b.heroes:
            guardar_recursos_combate(_h)
            _h.estados = {}
            store.estados_party[_h.pid] = {}

    $ contar_goblins_encargo(b)
    $ confirmar_prueba_bram(b)
    $ kael_ko_sincronizar() if "kael_ko_sincronizar" in globals() else None
    if b.ganada:
        $ _batalla_narrativa = bool(b.enemies) and all(getattr(_e, "sin_recompensa", False) for _e in b.enemies)
        if not _batalla_narrativa:
            $ audio_battle_end(won=True)
            $ combates_ganados += 1
            $ registrar_victoria()
        $ _oro_batalla = 0
        $ _loot_txt = []
        $ registrar_ents_tonico_nessa(b)
        python:
            # Registrar la derrota desbloquea la capa de comportamiento del
            # bestiario sin obligar a usar Analizar.
            for _e in b.enemies:
                if getattr(_e, "es_enemigo", False):
                    derrotar_bestiario(_e.nombre)
            for _e in b.enemies:
                if getattr(_e, "sin_recompensa", False):
                    continue
                _items, _oro = recompensa_enemigo(_e) if "recompensa_enemigo" in globals() else ([],1)
                _oro_batalla += _oro
                for _item, _cant, _valor in _items:
                    _real = recibir_botin_combate(_item, _cant)
                    if _real:
                        _nombre_item = (nombre_item_visible(_item)
                                        if "nombre_item_visible" in globals()
                                        else str(_item).replace("_", " ").capitalize())
                        _loot_txt.append("%s x%d%s" % (_nombre_item, _real, " (bolsa de Wren)" if flags.get("wren_reclutada") and _item in OBJETOS_RAROS_WREN else ""))
        $ _oro_batalla = int(_oro_batalla * getattr(store, "oro_multiplicador", 1.0))
        $ oro += _oro_batalla
        $ ultima_recompensa_oro = _oro_batalla
        if _batalla_narrativa and all(getattr(_e,"trio_zombi",False) for _e in b.enemies):
            "Los cuerpos dejan de moverse. El grupo guarda silencio."
        elif _batalla_narrativa and asalto_en_curso():
            "El paso queda despejado. ¡No pierdan tiempo!"
        elif _batalla_narrativa and asalto_jefe(b):
            "El Forastero retrocede. El grupo se mantiene en pie."
        elif _batalla_narrativa:
            "El combate se interrumpe antes de llegar a un desenlace mortal."
        else:
            "¡Victoria! +[b.exp_ganada] EXP / +[_oro_batalla] oro"
        if _loot_txt:
            "Botín: [_loot_txt]"
        $ _recuerdo_goblin = loot_narrativo_por_goblins(b.enemies) if "loot_narrativo_por_goblins" in globals() else None
        if _recuerdo_goblin:
            "Entre lo que cargaban los goblins encontraste: [_recuerdo_goblin]."
            "No parece botín. Probablemente alguien en Aldenbrock lo reconozca."
        if not _batalla_narrativa:
            $ ganar_exp(b.exp_ganada)
            $ tutorial_enemigo_matado() if "tutorial_enemigo_matado" in globals() else None
    elif b.perdida:
        if getattr(b, "derrota_narrativa", None) == "calabozo":
            "Los soldados desarman al grupo y llaman a los carceleros."
            $ cerrar_combate_wren(b)
            $ store.combate_actual = None
            $ audio_restore_world()
            return False
        if getattr(b, "nonlethal", False):
            if getattr(b, "derrota_narrativa", None) == "ren_control":
                "La patrulla nos hace retroceder. Ren se pierde entre quienes esperan en la puerta y vuelve a reunirse con nosotros dentro de la ciudad."
            elif getattr(b, "derrota_narrativa", None) == "ladrones":
                "La banda obliga al grupo a retroceder. Consiguen apartarse antes de quedar rodeados."
            else:
                "La exhibición termina antes de que alguien resulte herido de verdad."
            python:
                for _h in b.heroes:
                    _h.vivo = True
                    _h.hp = 1
                    store.caidos.pop(_h.pid, None)
                    guardar_recursos_combate(_h)
            $ _wren_evento = cerrar_combate_wren(b)
            $ store.combate_actual = None
            $ audio_restore_world()
            if _wren_evento == "reclutar":
                call wren_union_permanente
            return False
        $ audio_battle_end(lost=True)
        if asalto_en_curso():
            $ asalto["fase"] = "fracaso"
        $ registrar_derrota()
        "Has caído..."
        $ store.combate_actual = None
        jump game_over

    $ _wren_evento = cerrar_combate_wren(b)
    $ store.combate_actual = None
    $ audio_restore_world()
    call comentario_bestiario_postcombate(b)
    if _wren_evento == "reclutar":
        call wren_union_permanente
    elif _wren_evento == "retirada":
        wren "Cuatro peleas. El contrato termina aquí. Si quieres repetir, búscame en el gremio. Y revisa esas vendas. Están torcidas."
    if b.ganada and any(h.pid == "mira" and h.vivo for h in b.heroes) and puede_aprender_combo_mira():
        scene expression NODOS[current_node]["bg"]
        $ audio_dialogue_mode(True, "mira")
        call aprender_combo_kael_mira
        $ limpiar_reparto()
        $ audio_dialogue_mode(False)
    if b.ganada:
        call aprender_combos_freemium_batalla(b)
    return b.ganada
