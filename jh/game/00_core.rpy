# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 00_core.rpy
#  Configuración principal, variables globales, start
# ════════════════════════════════════════════════════════════════

init -10 python:
    gui.init(1280, 720)
    config.check_conflicting_properties = True


# ═══════════════════════════════════════════════════════════════
#  MATERIALES DE MOCHILA (versión cuero / parche / metal)
# ═══════════════════════════════════════════════════════════════

    MOCHILA_MATERIALES = {
        'cuero':('#553623','#2e201a','#b99359','#edd4ad'),
        'inventario':('#cfb18a','#bb966e','#795334','#39291e'),
        'magia':('#bfc6d2','#a8b5c4','#69778a','#17212c'),
        'mapa':('#e6cb83','#c9ad68','#8b682a','#3c2b16'),
        'party':('#c2c4a8','#aaad8c','#777955','#202616'),
        'stats':('#c8bda7','#b2a58e','#857357','#342e23'),
        'equipo':('#c4cbd0','#a5afb7','#6e7b85','#273039'),
        'diario':('#eee1bb','#dacba4','#9b8050','#443421'),
        'bestiario':('#e8dbb7','#d2c4a0','#978050','#443522'),
        'manual':('#e0d6bd','#cdc0a4','#978361','#40372b'),
        'guardar':('#d7e0e6','#b9c9d4','#8da5b8','#293c4b'),
    }
    def tinta_mochila(tema, rol='texto'):
        p=MOCHILA_MATERIALES.get(tema,MOCHILA_MATERIALES['inventario'])
        return p[3]  # Títulos y cuerpo mantienen contraste sobre papel/metal.
    def fondo_tarjeta_mochila(tema):
        return '#ffffff50' if tema=='guardar' else '#fff8e550'
    class PanelMochila(renpy.Displayable):
        def __init__(self,w,h,tema,activo=False,**kwargs):
            super(PanelMochila,self).__init__(**kwargs)
            self.w,self.h,self.tema,self.activo=w,h,tema,activo
        def render(self,width,height,st,at):
            w,h,t=self.w,self.h,self.tema
            p=MOCHILA_MATERIALES.get(t,MOCHILA_MATERIALES['inventario'])
            top,bottom,borde,_=[combate_rgb(v) for v in p]
            if h<70 and not self.activo:
                top=combate_mezcla(top,(42,31,25),.70);bottom=combate_mezcla(bottom,(42,31,25),.70)
            r=renpy.Render(w,h);c=r.canvas()
            for y in range(h):
                color=combate_mezcla(top,bottom,y/float(max(1,h)))
                c.line(color+((210,) if t=='guardar' else (255,)),(0,y),(w,y))
            c.rect(borde,(1,1,w-2,h-2),1)
            if h>70:
                # Leather stitching or quiet grain on parchment/metal.
                for x in range(10,w-10,12):
                    c.line(borde,(x,7),(x+5,7));c.line(borde,(x,h-8),(x+5,h-8))
                for y in range(14,h-14,12):
                    c.line(borde,(7,y),(7,y+5));c.line(borde,(w-8,y),(w-8,y+5))
                if t in ('mapa','diario','bestiario','manual'):
                    for y in range(25,h-20,23):
                        c.line(top,(18,y),(w-18,y),1)
            else:
                for x in (5,w-6):c.circle(borde,(x,h//2),2)
                if self.activo:c.line(combate_rgb(p[3]),(w-3,8),(w-3,h-8),3)
            return r
    from functools import lru_cache as _mochila_cache
    @_mochila_cache(maxsize=96)
    def panel_mochila(w,h,tema,activo=False):
        return PanelMochila(w,h,tema,activo)
    class IconoMochila(renpy.Displayable):
        def __init__(self,tema,color,**kwargs):
            super(IconoMochila,self).__init__(**kwargs);self.tema,self.color=tema,color
        def render(self,width,height,st,at):
            r=renpy.Render(26,26);c=r.canvas();color=combate_rgb(self.color);t=self.tema
            def line(a,b):c.line(color,a,b,2)
            if t in ('diario','bestiario','manual'):
                c.lines(color,False,[(3,5),(12,7),(13,23),(22,20),(22,4),(13,7),(3,3),(3,20),(13,23)],2)
                if t=='bestiario':c.circle(color,(7,12),2);c.circle(color,(18,11),2)
                elif t=='manual':line((16,11),(19,11));line((16,15),(19,15))
            elif t=='mapa':
                c.lines(color,True,[(2,6),(9,3),(17,6),(24,3),(24,21),(17,24),(9,21),(2,24)],2)
                line((9,3),(9,21));line((17,6),(17,24));c.circle(color,(13,13),2)
            elif t=='equipo':
                c.polygon(color,[(4,21),(17,3),(21,2),(20,6),(7,24)],1);line((3,18),(10,23));line((4,23),(2,25))
            elif t=='party':
                for x,y in [(13,6),(5,12),(21,12)]:c.circle(color,(x,y),3)
                c.lines(color,False,[(8,24),(8,17),(10,14),(16,14),(18,17),(18,24)],2);line((3,18),(3,24));line((23,18),(23,24))
            elif t=='stats':
                for x,h in [(4,7),(11,13),(18,20)]:c.rect(color,(x,24-h,4,h),1)
            elif t=='magia':
                c.polygon(color,[(13,2),(16,10),(24,13),(16,16),(13,24),(10,16),(2,13),(10,10)],1)
            elif t=='guardar':
                c.circle(color,(13,13),9,1);c.polygon(color,[(13,4),(18,13),(13,22),(8,13)],1);c.circle(color,(13,13),2)
            else:
                c.rect(color,(5,8,16,16),1);c.lines(color,False,[(8,8),(8,4),(10,2),(16,2),(18,4),(18,8)],2);c.rect(color,(8,15,10,6),1)
            return r
style mochila_text is text:
    color '#342c23'
style mochila_button is button:
    background Solid('#ffffff40')
    hover_background Solid('#ffffffb0')
    padding (10,7)
style mochila_button_text is button_text:
    color '#342c23'
    hover_color '#1b242c'
    insensitive_color '#7e776c'

# ════════════════════════════════════════════════════════════════
#  VARIABLES GLOBALES
# ════════════════════════════════════════════════════════════════

default player_name = "Kael"
default player_don = None
default arma_elegida = "manolimpia"

# Stats base — rango 1-100; equipo puede aportar bonos visibles
default fuerza = 1
default defensa = 1
default agilidad = 1
default vitalidad = 1
default intelecto = 1
default sabiduria = 1
default percepcion = 1
default suerte = 1
default carisma = 1
default voluntad = 1

# Progresión
default nivel = 1
default exp_actual = 0
default puntos_stat = 0

# Dificultad: "facil" (2x), "normal" (1.5x), "dificil" (1x)
default dificultad = "normal"
default exp_multiplicador = 1.5
default oro_multiplicador = 1.5

# Economía
default oro = 0
default inventario = {
    "pocion": 3,
    "eter": 0,
    "antidoto": 1,
    "hierba": 0,
    "carta_elric": 0,
    "foto_diara": 0,
    "bateria": 0,
    "diario_occam": 0,
    "planta_alraune": 0,
    "carta_hernes": 0,
    "fenix": 0,
}

# Recursos persistentes entre combates
default recursos_party = {}
default manual_leido = []
default tutorial_guiado = False

# Party
default party_activa = []
default party_reserva = []

# Afinidad (0-100)
default afinidad = {
    "dorian": 0,
    "mira": 0,
    "theron": 0,
    "wren": 0,
    "elyra": 0,
    "sable": 0,
}

# Romance: "soltero", "pareja", "poly", "roto"
default romance_state = {
    "dorian": "soltero",
    "mira": "soltero",
    "theron": "soltero",
    "wren": "soltero",
    "elyra": "soltero",
    "sable": "soltero",
}

default heartbroken = {
    "mira": False,
    "wren": False,
    "elyra": False,
    "sable": False,
}

# Arcos: 0=no iniciado, 1=iniciado, 2=desarrollo, 3=confrontación, 4=resuelto
default arc_stage = {
    "dorian": 0,
    "mira": 0,
    "theron": 0,
    "wren": 0,
    "elyra": 0,
    "sable": 0,
}

# Caídos (sistema de muerte)
default caidos = {}

# Diario
default DIARIO_EVENTOS = []
default diario_objetivo_principal = {
    "titulo": "Elegir mi Don",
    "prosa": "Nací en Aldenbrock y conozco a su gente. Antes de partir debo decidir qué Don quiero recibir y demostrarle a su portador que estoy preparado.",
    "objetivo": "Hablar con Bram, Aldric, Nadia, Ysolda, el Soldado o el forastero y completar una de sus pruebas.",
    "completado": False,
}
default diario_misiones_secundarias = {}

# Tiempo
default dia = 1
default bloque = "mañana"
default current_node = "forja"
default nodos_visitados = ["forja"]

# Tutorial
default tinte_luz = 0
default tinte_sombra = 0
default contador_agresivo = 0
default contador_tranquilo = 0
default contador_noble = 0
default tutorial_decisiones_hechas = 0
default tutorial_enemigos_matados = 0
default tutorial_completo = False

# Misiones
default mision_lobos = False
default lobos_matados = 0
default misiones_activas = []
default misiones_completadas = []
default dorian_reto_estado = "no_iniciado"
default dorian_goblins_matados = 0
default dorian_goblins_final = 0

# Sistemas RPG v4
default nivel_arma = {
    "corte": 1, "punzante": 1, "mazas": 1,
    "impacto": 1, "proyectil": 1, "manolimpia": 1,
}
default bestiario_descubiertos = {}
default bestiario_analizados = {}
default bestiario_derrotados = {}
default estados_party = {
    "prota": {},
    "dorian": {}, "mira": {}, "theron": {},
    "wren": {}, "elyra": {}, "sable": {},
}
default tecnicas_desbloqueadas = []
default eventos_stat_descubiertos = []
default combates_ganados = 0
default ultima_recompensa_oro = 0


# Sistemas v6: sueño, dificultad, crafting y progreso
default dias_sin_dormir = 0
default ultima_noche_dormida = 1
default fatiga_nivel = 0
default muertes_recientes = 0
default victorias_recientes = 0
default ajuste_dificultad = 0   # -1 ayuda suave, 0 normal, +1 presión
default maestria_personajes = {
    "prota": 0, "dorian": 0, "mira": 0, "theron": 0,
    "wren": 0, "elyra": 0, "sable": 0
}
default definitivas_desbloqueadas = []
default ultima_tabla_loot = []
default crafting_descubierto = []

# Flags globales — TODAS acá
default flags = {
    "tutorial_don_obtenido": False,
    "arma_inicial": False,
    "guardia_superado": False,
    "don_nivel5_ofrecido": False,
    "nivel_5": False,
    "ataque_aldea": False,
    "bram_herrero_real": False,
    "bram_sotano_completado": False,
    "dorian_perdido": False,
    "dorian_recuperado": False,
    "mira_en_party": False,
    "mira_madre_congelada": False,
    "mira_madre_curada": False,
    "ralf_vivo": True,
    "ralf_initial_state_version": 1,
    "morwena_derrotada": False,
    "ysolda_muerta": False,
    "llegada_ciudadela": False,
    "templo_refugio": False,
    "gremio_conocido": False,
    "dorian_reclutado": False,
    "mira_reclutada": False,
    "theron_reclutado": False,
    "wren_reclutada": False,
    "elyra_reclutada": False,
    "sable_reclutada": False,
    "mision_occam": False,
    "mision_alraune": False,
    "mision_hernes": False,
    "mision_coliseo": False,
    "secta_conocida": False,
    "expedicion_puerto_ballenar": False,
    "regreso_aldenbrock": False,
    "caleta_rovena_visitada": False,
    "bahia_wyndmere_visitada": False,
    "lumenia_visitada": False,
    "slevferia_visitada": False,
    "extenia_visitada": False,
    "secta_ballenar": False,
    "barco_ballenar": False,
    "tiburon_arena_derrotado": False,
    "arco_mira_iniciado": False,
    "arco_mira_completado": False,
    "arco_dorian_iniciado": False,
    "arco_dorian_completado": False,
    "arco_wren_iniciado": False,
    "arco_wren_completado": False,
    "arco_theron_iniciado": False,
    "arco_theron_completado": False,
    "arco_elyra_iniciado": False,
    "arco_elyra_completado": False,
    "arco_sable_iniciado": False,
    "arco_sable_completado": False,
    "final_malo": False,
    "destino_escapo": False,
    "ysolda_sacrificada": False,
    "bunker_veltes_abierto": False,
    "mision_theron_lyanwe": False,
    "bestiario_lore_final": False,
    "prueba_don_completada": False,
    "sombra_interior_derrotada": False,
    "destigio_muerto": False,
    "quimera_laboratorio_derrotada": False,
    "dolor_derrotado": False,
    "tristeza_derrotada": False,
}

# ════════════════════════════════════════════════════════════════
#  LABEL START — único en todo el proyecto
# ════════════════════════════════════════════════════════════════

label start:
    if renpy.os.environ.get("BTM_QA") == "revision06":
        jump qa_playtest_start
    if renpy.os.environ.get("BTM_QA") == "asalto":
        jump qa_asalto_ciudadela
    if renpy.os.environ.get("BTM_QA") == "pendientes":
        jump qa_pendientes_sin_arte
    if renpy.os.environ.get("BTM_QA") == "wren_gorrak":
        jump qa_wren_gorrak
    if renpy.os.environ.get("BTM_QA") == "revision":
        jump qa_revision_octubre
    if renpy.os.environ.get("BTM_QA") == "1":
        jump qa_regresion_aldea
    call screen elegir_idioma
    call screen elegir_dificultad
    call screen elegir_nombre
    $ player_name = _return
    $ current_node = "forja"
    $ audio_sync_world()
    scene bg_habitacion_kael
    "Despiertas en tu habitación. La luz de la mañana entra por la ventana."
    "Aldenbrock ya está despierta. Conoces cada campana, cada camino y casi todas las voces que llegan desde la plaza."
    "Hace tiempo que piensas en qué Don elegir. Hoy decidiste dejar de posponerlo y hablar con quienes pueden transmitirte uno."
    $ oro = 200
    bram "[player_name!q]. Cuando bajes, pasa por la forja. Y desayuna antes de hacerte el héroe."
    jump nodo_loop

# ════════════════════════════════════════════════════════════════
#  LABEL after_load — asegura flags nuevas
# ════════════════════════════════════════════════════════════════

label after_load:
    python:
        for k, v in {
            "tutorial_don_obtenido": False,
            "arma_inicial": False,
            "guardia_superado": False,
            "don_nivel5_ofrecido": False,
            "ataque_aldea": False,
            "dorian_perdido": False,
            "llegada_ciudadela": False,
            "final_malo": False,
            "destino_escapo": False,
            "prueba_don_completada": False,
            "sombra_interior_derrotada": False,
    "destigio_muerto": False,
    "quimera_laboratorio_derrotada": False,
    "dolor_derrotado": False,
    "tristeza_derrotada": False,
        }.items():
            flags.setdefault(k, v)
        if "asegurar_estado_progreso" in globals():
            asegurar_estado_progreso()
        sincronizar_rutas_don()
        reparar_equipo_guardado()
        sincronizar_notas_theron()
        migrar_ajustes_sin_arte()
        normalizar_ubicacion_actual()
        for _pid in ARQUETIPOS:
            asegurar_recursos(_pid)
    $ audio_sync_world()
    if campana_activa() and combate_actual is None and asalto.get("fase") == "terminado" and campana_etapa == "recuperacion":
        # Restore after_load dynamic values (notably _begin_rollback) before
        # leaving its call. Otherwise future progress is lost on loading.
        $ renpy.pop_call()
        jump campana_loop
    return

# ════════════════════════════════════════════════════════════════
#  PAUSA
# ════════════════════════════════════════════════════════════════

screen menu_pausa():
    modal True
    zorder 100
    frame:
        xalign 0.5
        yalign 0.5
        xsize 400
        ysize 320
        background marco_combate_don(400, 320)
        padding (20, 20)
        vbox:
            spacing 15
            text "PAUSA" size 28 color "#ffd700" xalign 0.5
            textbutton "Mochila" action [Hide("menu_pausa"), Function(abrir_mochila_contexto)] sensitive (combate_actual is None)
            textbutton "Atributos" action Show("pantalla_stats_rapida")
            textbutton "Guardar" action ShowMenu("save") sensitive (combate_actual is None)
            textbutton "Cargar" action ShowMenu("load")
            textbutton "Volver al juego" action Return()
            textbutton "Salir al menú" action MainMenu()

# ════════════════════════════════════════════════════════════════
#  GAME OVER
# ════════════════════════════════════════════════════════════════

label game_over:
    scene black
    "Game Over"
    "El grupo ha caído."
    $ renpy.full_restart()
    return


screen pantalla_stats_rapida():
    modal True
    zorder 130
    add Solid("#000000bb")
    frame:
        xalign 0.5 yalign 0.5
        xsize 600 ysize 500
        background marco_combate_don(600, 500)
        padding (24,20)
        vbox:
            spacing 9
            text "[player_name] — Nivel [nivel]" size 28 color "#d8c39a"
            text ("Arma: " + ARMAS_NOMBRES.get(arma_elegida or "manolimpia", "Puño limpio")) size 17 color "#aaaaaa"
            for _cod,_nom in [("fue","FUE"),("def","DEF"),("agi","AGI"),("vit","VIT"),("int","INT"),("sab","SAB"),("per","PER"),("sue","SUE"),("car","CAR"),("vol","VOL")]:
                $ _base=valor_stat(_cod)
                $ _b=bonus_arma_actual().get(_cod,0)
                $ _tot=stat_prota(_cod)
                text "[_nom]: [_base] + [_b] arma = [_tot]" size 17 color "#eeeeee"
            textbutton "Cerrar" action Hide("pantalla_stats_rapida")

label game_over_cansancio:
    scene black
    "Tu cuerpo ya no responde."
    "Llevas demasiado tiempo sin descansar."
    "Game Over — Agotamiento."
    $ renpy.full_restart()
    return
