# Interfaz por Don integrada desde el prototipo aprobado. Solo presentación.
init -20 python:
    build.classify("game/gui/battle_serif.LICENSE", "all")
    COMBATE_DONES = (None, "sombra", "fuego", "luz", "agua", "tierra", "aire")
    COMBATE_PALETAS = {
        None: ("#a69a84", "#e0d8c8", "#686158", "#38372f"),
        "sombra": ("#535f72", "#c3cfdf", "#303745", "#090d15"),
        "fuego": ("#a84048", "#f1b2b3", "#66282e", "#6e1021"),
        "luz": ("#c4d9e4", "#ffffff", "#788f9f", "#e0f1ff"),
        "agua": ("#517fbd", "#bcddff", "#2d486e", "#153d77"),
        "tierra": ("#bd9457", "#f5d7a1", "#6a5034", "#88521b"),
        "aire": ("#73b8bc", "#dcfaff", "#3f696e", "#387983"),
    }
    def combate_rgb(color):
        return tuple(int(color[i:i+2],16) for i in (1,3,5))

    def combate_mezcla(a,b,p):
        return tuple(int(x+(y-x)*p) for x,y in zip(a,b))

    class MarcoCombateDon(renpy.Displayable):
        def __init__(self, ancho, alto, don, variante="panel", **kwargs):
            super(MarcoCombateDon,self).__init__(**kwargs)
            self.ancho, self.alto, self.don, self.variante = ancho, alto, don, variante

        def render(self,width,height,st,at):
            w,h = self.ancho,self.alto
            r = renpy.Render(w,h)
            c = r.canvas()
            base,claro,oscuro,gema = [combate_rgb(x) for x in COMBATE_PALETAS[self.don]]
            # Panel opaco, con relieve fino. El fondo del combate conserva su color.
            arriba = (17,29,40)
            abajo = (7,15,23)
            if self.variante in ("activo", "turno"):
                arriba = combate_mezcla(arriba,base,.26)
                abajo = combate_mezcla(abajo,base,.11)
            for y in range(2,h-2):
                c.line(combate_mezcla(arriba,abajo,y/float(h)),(2,y),(w-3,y))
            corte = 7 if self.don is not None and self.variante != "inactivo" else 2
            puntos = [(corte,1),(w-corte-1,1),(w-2,corte),(w-2,h-corte-1),(w-corte-1,h-2),(corte,h-2),(1,h-corte-1),(1,corte)]
            c.lines((4,8,12),True,puntos,3)
            c.lines(base,True,puntos,1)
            c.line(claro,(corte+2,2),(w-corte-3,2))
            c.line(oscuro,(corte+2,h-3),(w-corte-3,h-3))
            c.lines(oscuro,False,[(6,21),(6,h-10),(10,h-6),(w-10,h-6),(w-6,h-10),(w-6,21)],1)
            if self.don is None or self.variante in ("boton", "activo", "inactivo"):
                return r
            # Filigrana y piedras facetadas en los extremos; antes del don se omiten.
            for x,y,sx,sy in ((2,2,1,1),(w-3,2,-1,1),(2,h-3,1,-1),(w-3,h-3,-1,-1)):
                def pts(points):
                    return [(int(x+u*sx),int(y+v*sy)) for u,v in points]
                c.lines(base,False,pts([(0,24),(3,19),(4,12),(12,4),(19,3),(24,0)]),2)
                c.lines(claro,False,pts([(2,24),(6,22),(8,18),(7,13),(13,7),(18,8),(22,6),(24,2)]),1)
                c.lines(oscuro,False,pts([(6,27),(10,23),(11,18),(18,11),(23,10),(27,6)]),1)
                c.polygon(base,pts([(2,9),(9,2),(13,4),(4,13)]),1)
                # Una talla diferente por familia de mineral.
                if self.don == "luz":
                    piedra=[(12,5),(18,10),(18,15),(12,20),(6,15),(6,10)]
                elif self.don == "aire":
                    piedra=[(12,4),(18,13),(15,19),(9,19),(6,13)]
                elif self.don == "tierra":
                    piedra=[(7,7),(17,7),(20,12),(17,17),(7,17),(4,12)]
                else:
                    piedra=[(12,5),(18,10),(18,14),(12,20),(6,14),(6,10)]
                c.polygon(gema,pts(piedra))
                c.polygon(base,pts(piedra),1)
                c.lines(claro,False,pts([(7,10),(12,7),(16,10)]),1)
                c.lines(oscuro,True,pts([(12,8),(16,12),(12,17),(8,12)]),1)
                c.line(claro,pts([(12,8)])[0],pts([(12,13)])[0])
                c.line(base,pts([(21,3)])[0],pts([(31,3)])[0])
            return r

    class IconoCombateDon(renpy.Displayable):
        def __init__(self,tipo,color,**kwargs):
            super(IconoCombateDon,self).__init__(**kwargs)
            self.tipo,self.color=tipo,color
        def render(self,width,height,st,at):
            r=renpy.Render(28,28); c=r.canvas(); color=combate_rgb(self.color)
            if self.tipo in ("atacar","combo"):
                c.polygon(color,[(5,21),(20,3),(24,2),(23,7),(8,24)],1)
                c.line(color,(5,18),(11,24),2); c.line(color,(6,23),(3,26),2)
                if self.tipo == "combo":
                    c.line(color,(6,4),(22,24),2); c.line(color,(17,24),(24,17),2)
            elif self.tipo == "magic":
                c.lines(color,True,[(14,2),(16,11),(25,14),(16,17),(14,26),(11,17),(2,14),(11,11)],1)
                c.circle(color,(23,5),1); c.circle(color,(5,24),1)
            elif self.tipo == "objeto":
                c.polygon(color,[(10,4),(18,4),(17,11),(23,22),(21,26),(7,26),(5,22),(11,11)],2)
                c.line(color,(10,2),(18,2),2);c.line(color,(8,19),(20,19),1)
            elif self.tipo == "defender":
                c.polygon(color,[(4,4),(14,2),(24,4),(23,16),(20,22),(14,27),(8,22),(5,16)],2)
                c.line(color,(14,5),(14,23),1)
            else:
                c.circle(color,(16,4),3)
                c.lines(color,False,[(6,10),(13,8),(18,13),(25,12)],2)
                c.lines(color,False,[(14,10),(12,17),(20,22),(19,27)],2)
                c.lines(color,False,[(12,17),(7,24),(2,24)],2)
            return r


    from functools import lru_cache

    def don_interfaz_combate():
        if getattr(store, "main_menu", False):
            return None
        don = getattr(store, "player_don", None)
        return don if don in COMBATE_PALETAS else None

    def acento_interfaz_combate():
        return COMBATE_PALETAS[don_interfaz_combate()][1]

    @lru_cache(maxsize=128)
    def _marco_combate_cache(ancho, alto, don, variante):
        return MarcoCombateDon(ancho, alto, don, variante)

    def marco_combate_don(ancho, alto, variante="panel"):
        return _marco_combate_cache(ancho, alto, don_interfaz_combate(), variante)

    class MarcoInterfazDon(renpy.Displayable):
        """El marco aprobado, ajustado al tamaño real del widget, no a una maqueta."""
        def __init__(self, variante="panel", neutro=False, **kwargs):
            super(MarcoInterfazDon, self).__init__(**kwargs)
            self.variante, self.neutro = variante, neutro

        def per_interact(self):
            # Cambiar de Don o volver al inicio no conserva un render anterior.
            renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            ancho, alto = max(1, int(width)), max(1, int(height))
            don = None if self.neutro or getattr(store, "main_menu", False) else don_interfaz_combate()
            marco = _marco_combate_cache(ancho, alto, don, self.variante)
            return renpy.render(marco, ancho, alto, st, at)

    @lru_cache(maxsize=8)
    def marco_interfaz_don(variante="panel", neutro=False):
        return MarcoInterfazDon(variante, neutro)

    def medidas_aviso_don(message):
        texto = Text(str(message), font="gui/battle_serif.ttf", size=18, xmaximum=932)
        ancho, alto = renpy.render(texto,932,1000,0,0).get_size()
        return min(1000, max(150,int(ancho)+68)), max(54,int(alto)+28)

    @lru_cache(maxsize=48)
    def _icono_combate_cache(tipo, color):
        return IconoCombateDon(tipo, color)

    def icono_accion_combate(tipo):
        return _icono_combate_cache(tipo, acento_interfaz_combate())

style combate_don_text is text:
    font "gui/battle_serif.ttf"
    color "#f3f0e8"
style combate_don_button is button:
    background None
    hover_background Solid("#ffffff20")
    padding (5, 3)
style combate_don_button_text is button_text:
    font "gui/battle_serif.ttf"
    color "#dce8ef"
    hover_color "#ffffff"
    insensitive_color "#71808a"
style combate_don_bar is bar
style combate_don_vscrollbar is vscrollbar
style combate_don_hscrollbar is hscrollbar

screen controles_rapidos_combate_don():
    style_prefix "combate_don"
    hbox:
        xalign .5 ypos 675 spacing 4
        for _titulo, _accion, _activo in [
            ("Atrás", Rollback(), True),
            ("Historial", ShowMenu("history"), True),
            ("Detener salto" if renpy.is_skipping() else "Saltar", Function(detener_salto) if renpy.is_skipping() else Skip(), True),
            ("Combate auto: sí" if getattr(combate_actual, "auto", False) else "Combate auto: no", Function(alternar_auto_combate), True),
            ("Guardar", ShowMenu("save"), False),
            ("Cargar", ShowMenu("load"), True),
            ("Opciones", ShowMenu("preferences"), True)]:
            $ _ancho = 156 if _titulo.startswith("Combate auto") else 116 if _titulo == "Detener salto" else 86
            textbutton _titulo:
                xsize _ancho ysize 38 text_size 13 text_xalign .5
                background marco_combate_don(_ancho, 38, "boton")
                hover_background marco_combate_don(_ancho, 38, "activo")
                action _accion sensitive _activo

style say_dialogue:
    font "gui/battle_serif.ttf"
style say_label:
    font "gui/battle_serif.ttf"

init -19 python:
    def ancho_opcion_dialogo(caption):
        d=Text(caption,font="gui/battle_serif.ttf",size=20,xmaximum=1012)
        return max(420,min(1080,int(renpy.render(d,1012,1200,0,0).get_size()[0])+68))
    def alto_opcion_dialogo(caption):
        ancho=ancho_opcion_dialogo(caption)-68
        d=Text(caption,font="gui/battle_serif.ttf",size=20,xmaximum=ancho)
        return max(48,int(renpy.render(d,ancho,1200,0,0).get_size()[1])+24)

screen controles_rapidos_dialogo_don():
    style_prefix "combate_don"
    hbox:
        xalign .5 ypos 675 spacing 4
        for titulo,accion in [
            ("Atrás",Rollback()),("Historial",ShowMenu("history")),
            ("Detener salto" if renpy.is_skipping() else "Saltar",Function(detener_salto) if renpy.is_skipping() else Skip()),
            ("Diálogo auto: sí" if preferences.afm_enable else "Diálogo auto: no",Preference("auto-forward","toggle")),
            ("Guardar",ShowMenu("save")),("Cargar",ShowMenu("load")),("Opciones",ShowMenu("preferences"))]:
            $ ancho=156 if titulo.startswith("Diálogo auto") else 116 if titulo=="Detener salto" else 86
            textbutton titulo:
                xsize ancho ysize 38 text_size 13 text_xalign .5
                background marco_combate_don(ancho,38,"boton")
                hover_background marco_combate_don(ancho,38,"activo")
                action accion sensitive (titulo!="Guardar" or combate_actual is None)
