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
            self.vivo = True
            self.dano_flotante = 0
            self.ctb = 0
            self.ctb_mod = 1.0   # <1 más rápido, >1 más lento

        def recibir_dano(self, dano, atacante=None):
            # GameShark: solo afecta esta build de playtest y únicamente si el tester lo activa.
            if self.es_enemigo and getattr(store, "gameshark_one_hit", False):
                dano = max(int(dano), self.hp)
            if self.defendiendo:
                dano = max(1, dano // 2)
                self.defendiendo = False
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
            if self.es_enemigo and not self.vivo:
                registrar_baja_personaje(atacante, self)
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
        b = BattleState()
        b.bg_combate = fondo_combate(bg)
        b.enemies = list(lista_enemigos)
        registrar_encuentros_batalla(b.enemies)
        # Segunda garantia: algunos arcos construyen Combatiente directamente
        # o reutilizan enemigos antes de entrar aqui. Toda batalla debe registrar
        # sus criaturas en el bestiario al comenzar.
        for _enemigo in b.enemies:
            if getattr(_enemigo, "es_enemigo", False):
                descubrir_bestiario(_enemigo.nombre)
        b.heroes = []

        pid = store.player_name or "Kael"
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

    def preview_ctb(cantidad=6):
        b = store.combate_actual
        if not b:
            return []
        vivos = [c for c in (b.heroes + b.enemies) if c.vivo]
        sim = [(c, c.ctb) for c in vivos]
        salida = []
        for _ in range(cantidad):
            if not sim:
                break
            idx = min(range(len(sim)), key=lambda i: (sim[i][1], 1 if sim[i][0].es_enemigo else 0, -sim[i][0].agi))
            actor, tick = sim[idx]
            salida.append(actor)
            sim[idx] = (actor, tick + ctb_delay(actor, "atacar"))
        return salida

    def fin_batalla_check():
        b = store.combate_actual
        if b is None:
            return False
        # Algunos combates narrativos terminan al demostrar suficiente daño,
        # sin matar al rival (Troll, Karmilla temprana, Destigio del demo).
        for e in b.enemies:
            _ratio = getattr(e, "victoria_hp_ratio", None)
            if e.vivo and _ratio is not None and e.hp <= int(e.hp_max * _ratio):
                b.ganada = True
                b.fase = "ended"
                b.exp_ganada = 0 if getattr(e, "sin_recompensa", False) else (10 + e.hp_max // 5)
                return True
        if all(not e.vivo for e in b.enemies):
            b.ganada = True
            b.fase = "ended"
            b.exp_ganada = sum(0 if getattr(e, "sin_recompensa", False) else getattr(e, "exp_recompensa", 10 + e.hp_max // 5) for e in b.enemies)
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
    modal False
    zorder 10
    $ b = store.combate_actual
    if b:
        add b.bg_combate
        # Una sola línea de turnos; la primera casilla identifica al actor actual.
        frame:
            xpos 16
            ypos 12
            xsize 1248
            ysize 48
            background Solid("#16130de8")
            padding (12, 6)
            hbox:
                spacing 6
                for _i, _c in enumerate(preview_ctb(5)):
                    if _i:
                        text ">" size 22 color "#d8c39a" yalign 0.5 xsize 18
                    frame:
                        xsize 210
                        ysize 36
                        padding (8, 6)
                        background Solid("#66502c" if _i == 0 else "#25221ccc")
                        text (_c.nombre if len(_c.nombre) <= 24 else _c.nombre[:21] + "…") size 16 color ("#ffceba" if _c.es_enemigo else "#fff1d4") xmaximum 194 layout "nobreak" yalign 0.5

        for i, e in enumerate(b.enemies):
            if e.vivo:
                $ _ex = 290 if len(b.enemies)==1 and getattr(e,"ai_profile",None)=="asalto_guardian" else 120 + i * 185
                $ _asalto_atras = asalto_protegido(e)
                if e.img:
                    add imagen_combate(e.img, 440 if len(b.enemies)==1 and getattr(e,"ai_profile",None)=="asalto_guardian" else 150 if _asalto_atras else 180, 265 if getattr(e,"ai_profile",None)=="asalto_guardian" else 240 if _asalto_atras else 260 if getattr(e,"asalto_jefe",False) else 320 if e.es_jefe else (315 if enemigo_humano(e) else 230)) xpos _ex ypos (420 if _asalto_atras else 443) xanchor 0.5 yanchor 1.0
                frame:
                    xpos _ex - 88
                    ypos 452
                    xsize 176
                    ysize 86
                    background Solid("#17130de8")
                    padding (8, 5)
                    vbox:
                        text e.nombre xalign 0.5 color "#d8c39a" size 14 xmaximum 160
                        if _asalto_atras:
                            text "Protegido · solo área" size 12 color "#efb76a"
                        if mostrar_recursos_enemigo(e):
                            text "HP [e.hp]/[e.hp_max]" xalign 0.5 color color_porcentaje(e.hp, e.hp_max) size 15
                            text "MP [e.mp]/[e.mp_max]" xalign 0.5 color "#8ca6c0" size 13
                        else:
                            text "HP ??? / MP ???" xalign 0.5 color "#b9b3a8" size 14

        for i, h in enumerate(b.heroes):
            if h.vivo and h.img:
                add imagen_combate(sprite_pose_combate(h), 205, 395) xpos (720 + i * 205) ypos 540 xanchor 0.5 yanchor 1.0

        # Acciones a la izquierda y tres tarjetas de recursos a la derecha.
        frame:
            xpos 16
            ypos 554
            xsize 1248
            ysize 150
            background Solid("#17130df2")
            padding (12, 10)
            hbox:
                spacing 8
                null width 570
                for h in b.heroes:
                    frame:
                        xsize 207
                        ysize 130
                        background Solid("#3b3023" if b.turno is h else "#25221c")
                        padding (10, 8)
                        vbox:
                            spacing 5
                            text h.nombre size 18 color ("#fff1c7" if b.turno is h else "#d8c39a")
                            text "HP [h.hp]/[h.hp_max]" size 16 color color_porcentaje(h.hp, h.hp_max)
                            bar value h.hp range max(1, h.hp_max) xsize 183 ysize 7 left_bar Solid(color_porcentaje(h.hp, h.hp_max)) right_bar Solid("#17130d") thumb None
                            text "MP [h.mp]/[h.mp_max]" size 15 color "#8ca6c0"
                            bar value h.mp range max(1, h.mp_max) xsize 183 ysize 6 left_bar Solid("#8ca6c0") right_bar Solid("#17130d") thumb None
                            if not h.vivo:
                                text "Fuera de combate" size 12 color "#c46b61"

        # Un único panel acotado para acción y aviso: nunca se superponen.
        frame:
            xpos 16 ypos 70 xsize 1248 ysize 112
            background Solid("#17130d")
            padding (12, 8)
            vbox:
                spacing 4
                text ("COMBATE · " + (b.turno.nombre if b.turno else "Preparación")) color "#d8c39a" size 14
                viewport:
                    xsize 1224 ysize 74
                    mousewheel True draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 4
                        text (b.mensaje or "Elige tu próxima acción.") color "#fff1d4" size 17 xmaximum (920 if asalto_en_curso() else 1200)
                        if getattr(b, "aviso", ""):
                            text ("Aviso: " + b.aviso) color "#efc58f" size 15 xmaximum 1200
            if getattr(b, "aviso", ""):
                timer 4.0 action Function(limpiar_aviso_combate, b, b.aviso_version)

screen battle_menu(actor):
    modal True
    zorder 20
    key "game_menu" action NullAction()
    frame:
        xpos 24
        ypos 562
        xsize 566
        ysize 134
        background None
        padding (6, 3)
        vbox:
            spacing 8
            text "[actor.nombre] — elige acción" color "#d8c39a" size 18
            grid 3 2:
                spacing 7
                for _nombre, _accion in [("Atacar", "atacar"), ("Magia / Técnica", "magic"), ("Combo", "combo"), ("Objeto", "objeto"), ("Defender", "defender"), ("Huir", "huir")]:
                    textbutton _nombre:
                        xsize 178
                        ysize 42
                        text_size 17
                        action Return(_accion)
                        sensitive (_accion != "combo" or bool(combos_disponibles(actor)))

screen battle_item_menu(actor):
    modal True
    zorder 25
    frame:
        xpos 24 ypos 175 xsize 566 ysize 375
        background Solid("#17130df2") padding (14,12)
        vbox:
            spacing 7
            text "OBJETOS — [actor.nombre]" size 18 color "#d8c39a"
            viewport:
                xsize 530 ysize 310 mousewheel True scrollbars "vertical"
                vbox:
                    spacing 5
                    textbutton "Poción x[inventario.get('pocion',0)]" text_size 17 action Return("pocion") sensitive (inventario.get("pocion",0)>0)
                    textbutton "Éter x[inventario.get('eter',0)]" text_size 17 action Return("eter") sensitive (inventario.get("eter",0)>0)
                    textbutton "Antídoto x[inventario.get('antidoto',0)]" text_size 17 action Return("antidoto") sensitive (inventario.get("antidoto",0)>0)
                    textbutton "Reanimador x[inventario.get('bateria',0)]" text_size 17 action Return("bateria") sensitive (inventario.get("bateria",0)>0)
                    for _elemento_runa in ("fuego", "agua", "tierra", "aire", "luz", "sombra"):
                        if inventario.get("runa_"+_elemento_runa,0) > 0:
                            textbutton ("Invocar " + _elemento_runa + " · " + str(inventario["runa_"+_elemento_runa])) text_size 17 action Return("runa_"+_elemento_runa)
                    textbutton "Cancelar" text_size 17 action Return(None)

screen battle_magic_menu(actor):
    modal True
    zorder 25
    $ lista = magias_actor(actor)
    frame:
        xpos 24
        ypos 270
        xsize 566
        ysize 275
        background Solid("#17130df2")
        padding (14, 12)
        vbox:
            spacing 7
            text "Magia / Técnicas — [actor.nombre]" size 18 color "#d8c39a"
            viewport:
                ysize 177
                scrollbars "vertical"
                mousewheel True
                vbox:
                    spacing 4
                    if not lista:
                        text "No hay técnicas disponibles." color "#888888"
                    for m in lista:
                        $ _mp = m.get("mp", 0)
                        $ _txt = "%s  MP:%d" % (m["nombre"], _mp)
                        textbutton _txt action Return(m) sensitive (actor.mp >= _mp)
            textbutton "Cancelar" action Return(None)

screen battle_target(enemigos):
    modal True
    zorder 20
    frame:
        xpos 24
        ypos 562
        xsize 566
        ysize 134
        background None
        padding (6, 3)
        vbox:
            spacing 8
            text "Elige objetivo:" color "#d8c39a" size 18
            viewport:
                xsize 548
                ysize 94
                scrollbars "vertical"
                mousewheel True
                vbox:
                    spacing 4
                    for e in enemigos:
                        if e.vivo:
                            textbutton e.nombre text_size 16 action Return(e)

label iniciar_batalla(lista_enemigos, bg="bg_combate_bosque", nonlethal=False):
    $ b = preparar_batalla(lista_enemigos, bg)
    $ b.nonlethal = nonlethal
    $ audio_battle_start(b)
    $ renpy.show_screen("battle_hud")

    while True:
        if fin_batalla_check():
            jump battle_end

        $ actor = elegir_actor()
        $ b.turno = actor
        $ _impedido = estado_impide_turno(actor)
        $ _estado_msgs = tick_estados(actor)
        if _estado_msgs:
            $ b.mensaje = actor.nombre + ": " + ", ".join(_estado_msgs)
        if not actor.vivo:
            $ consumir_turno(actor, "atacar")
            $ renpy.pause(0.2, hard=True)
            $ actor = None
        if actor is not None and _impedido:
            $ b.mensaje = actor.nombre + " no puede actuar."
            $ consumir_turno(actor, "atacar")
            $ renpy.pause(0.2, hard=True)
            $ actor = None

        if actor is not None and actor in b.heroes:
            $ accion = renpy.call_screen("battle_menu", actor=actor)

            if accion == "atacar":
                $ vivos = asalto_objetivos_directos()
                if len(vivos) == 1:
                    $ b.target = vivos[0]
                elif vivos:
                    $ b.target = renpy.call_screen("battle_target", enemigos=vivos)
                else:
                    $ b.target = None

                if b.target is not None:
                    $ actor.pose_arte = "ataque"
                    $ audio_weapon_attack(actor.arma)
                    $ d = calcular_dano(actor, b.target)
                    $ b.target.recibir_dano(d, actor)
                    $ audio_weapon_hit(actor.arma)
                    $ renpy.show_screen("impacto_combate", es_enemigo=b.target.es_enemigo)
                    $ b.mensaje = "%s ataca a %s por %d" % (actor.nombre, b.target.nombre, d)
                $ consumir_turno(actor, "atacar")

            elif accion == "defender":
                $ audio_sfx("guard", .60)
                $ actor.defendiendo = True
                $ b.mensaje = "%s se defiende" % actor.nombre
                $ consumir_turno(actor, "defender")

            elif accion == "huir":
                $ b.mensaje = "Escapaste"
                $ b.fase = "ended"
                $ b.ganada = False
                $ b.perdida = False
                jump battle_end

            elif accion == "objeto":
                $ _item = renpy.call_screen("battle_item_menu", actor=actor)
                if _item is None:
                    $ b.mensaje = "Acción cancelada."
                else:
                    $ _objetivos_item = [h for h in b.heroes if not h.vivo] if _item == "bateria" else asalto_objetivos_directos() if _item.startswith("runa_") else heroes_vivos()
                    if not _objetivos_item:
                        $ b.mensaje = "No hay un objetivo válido para ese objeto."
                    else:
                        $ _destinatario = renpy.call_screen("battle_ally_target", aliados=_objetivos_item)
                        if _destinatario is not None:
                            $ _usado, b.mensaje = usar_item_batalla(_item, _destinatario)
                            if _usado:
                                $ consumir_turno(actor, "objeto")
                        else:
                            $ b.mensaje = "Acción cancelada."

            elif accion == "magic":
                $ _magia = renpy.call_screen("battle_magic_menu", actor=actor)
                if _magia is None:
                    $ b.mensaje = "Acción cancelada."
                elif not isinstance(_magia, dict):
                    # Algunas versiones de la pantalla pueden devolver un
                    # booleano al cerrar/interactuar. Nunca debe llegar a
                    # ejecutar magia ni provocar .get() sobre bool.
                    $ b.mensaje = "Acción cancelada. Elegí una técnica válida."
                else:
                    $ _tipo = _magia.get("tipo")
                    $ _objetivo = None
                    if _tipo in ("ofensiva", "analizar", "debuff", "debuff_fisico") and not _magia.get("area"):
                        $ _vivos = asalto_objetivos_directos()
                        if len(_vivos) == 1:
                            $ _objetivo = _vivos[0]
                        elif _vivos:
                            $ _objetivo = renpy.call_screen("battle_target", enemigos=_vivos)
                    elif _tipo in ("cura", "cura_fija", "limpia"):
                        $ _objetivo = renpy.call_screen("battle_ally_target", aliados=heroes_vivos())
                    if _tipo in ("cura", "cura_fija", "limpia", "ofensiva", "analizar", "debuff", "debuff_fisico") and not _magia.get("area") and _objetivo is None:
                        $ b.mensaje = "Acción cancelada."
                    else:
                        $ audio_magic(_magia)
                        $ b.mensaje = ejecutar_magia(actor, _magia, _objetivo)
                        $ consumir_turno(actor, "skill")

            elif accion == "combo":
                $ _combos = combos_disponibles(actor)
                if _combos:
                    $ _combo = _combos[0]
                    $ b.mensaje = ejecutar_combo(_combo, actor)
                    if _combo["id"] not in tecnicas_desbloqueadas:
                        $ tecnicas_desbloqueadas.append(_combo["id"])
                else:
                    $ b.mensaje = "No hay técnica combinada disponible."
                $ consumir_turno(actor, "skill")

            $ renpy.pause(0.25, hard=True)
            $ limpiar_poses_combate(b)

        elif actor is not None:
            $ b.mensaje = ejecutar_ia_enemigo(actor)
            $ consumir_turno(actor, "atacar")
            $ renpy.pause(0.35, hard=True)
            $ limpiar_poses_combate(b)

label battle_end:
    hide screen impacto_combate
    $ ultima_batalla_huida = not b.ganada and not b.perdida
    hide screen notify
    $ b = store.combate_actual
    hide screen battle_hud

    while frases_bajas_pendientes:
        $ _nombre_baja, _frase_baja = frases_bajas_pendientes.pop(0)
        "[_nombre_baja]: [_frase_baja]"

    python:
        for _h in b.heroes:
            guardar_recursos_combate(_h)
            _h.estados = {}
            store.estados_party[_h.pid] = {}

    if b.ganada:
        $ _batalla_narrativa = bool(b.enemies) and all(getattr(_e, "sin_recompensa", False) for _e in b.enemies)
        if not _batalla_narrativa:
            $ audio_battle_end(won=True)
            $ combates_ganados += 1
            $ actualizar_mision("don_fuego", progreso=str(combates_ganados) + "/3") if diario_misiones_secundarias.get("don_fuego", {}).get("estado") == "activa" else None
            $ registrar_victoria()
        $ _oro_batalla = 0
        $ _loot_txt = []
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
        $ oro += _oro_batalla
        $ ultima_recompensa_oro = _oro_batalla
        if _batalla_narrativa and asalto_en_curso():
            "El paso queda despejado. ¡No pierdan tiempo!"
        elif _batalla_narrativa and asalto_jefe(b):
            "Destigio retrocede. El grupo se mantiene en pie."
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
        if getattr(b, "nonlethal", False):
            "La exhibición termina antes de que alguien resulte herido de verdad."
            python:
                for _h in b.heroes:
                    _h.vivo = True
                    _h.hp = max(1, int(_h.hp_max * .25))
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
    if _wren_evento == "reclutar":
        call wren_union_permanente
    elif _wren_evento == "retirada":
        wren "Cuatro peleas. El contrato termina aquí. Si querés repetir, buscame en el gremio. Y revisá esas vendas. Están torcidas."
    return b.ganada
