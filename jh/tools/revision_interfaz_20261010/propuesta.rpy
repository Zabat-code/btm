# Prototipo de revisión. Este archivo solo se copia al proyecto aislado de QA.
# No sustituye battle_hud ni battle_menu en JH.
init 980 python:
    PROPUESTA_DONES = (None, "sombra", "fuego", "luz", "agua", "tierra", "aire")
    PROPUESTA_PALETAS = {
        None: ("#a69a84", "#e0d8c8", "#686158", "#38372f"),
        "sombra": ("#535f72", "#c3cfdf", "#303745", "#090d15"),
        "fuego": ("#a84048", "#f1b2b3", "#66282e", "#6e1021"),
        "luz": ("#c4d9e4", "#ffffff", "#788f9f", "#e0f1ff"),
        "agua": ("#517fbd", "#bcddff", "#2d486e", "#153d77"),
        "tierra": ("#bd9457", "#f5d7a1", "#6a5034", "#88521b"),
        "aire": ("#73b8bc", "#dcfaff", "#3f696e", "#387983"),
    }
    def propuesta_rgb(color):
        return tuple(int(color[i:i+2],16) for i in (1,3,5))

    def propuesta_mezcla(a,b,p):
        return tuple(int(x+(y-x)*p) for x,y in zip(a,b))

    class MarcoPropuesta(renpy.Displayable):
        def __init__(self, ancho, alto, don, variante="panel", **kwargs):
            super(MarcoPropuesta,self).__init__(**kwargs)
            self.ancho, self.alto, self.don, self.variante = ancho, alto, don, variante

        def render(self,width,height,st,at):
            w,h = self.ancho,self.alto
            r = renpy.Render(w,h)
            c = r.canvas()
            base,claro,oscuro,gema = [propuesta_rgb(x) for x in PROPUESTA_PALETAS[self.don]]
            # Panel opaco, con relieve fino. El fondo del combate conserva su color.
            arriba = (17,29,40)
            abajo = (7,15,23)
            if self.variante == "activo":
                arriba = propuesta_mezcla(arriba,base,.26)
                abajo = propuesta_mezcla(abajo,base,.11)
            for y in range(2,h-2):
                c.line(propuesta_mezcla(arriba,abajo,y/float(h)),(2,y),(w-3,y))
            corte = 7 if self.don is not None else 2
            puntos = [(corte,1),(w-corte-1,1),(w-2,corte),(w-2,h-corte-1),(w-corte-1,h-2),(corte,h-2),(1,h-corte-1),(1,corte)]
            c.lines((4,8,12),True,puntos,3)
            c.lines(base,True,puntos,1)
            c.line(claro,(corte+2,2),(w-corte-3,2))
            c.line(oscuro,(corte+2,h-3),(w-corte-3,h-3))
            c.lines(oscuro,False,[(6,21),(6,h-10),(10,h-6),(w-10,h-6),(w-6,h-10),(w-6,21)],1)
            if self.don is None or self.variante in ("boton", "activo"):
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

    class IconoPropuesta(renpy.Displayable):
        def __init__(self,tipo,color,**kwargs):
            super(IconoPropuesta,self).__init__(**kwargs)
            self.tipo,self.color=tipo,color
        def render(self,width,height,st,at):
            r=renpy.Render(28,28); c=r.canvas(); color=propuesta_rgb(self.color)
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

screen propuesta_barra(actual,maximo,ancho,color):
    fixed:
        xsize ancho ysize 8
        add Solid("#02070b") xsize ancho ysize 8
        add Solid("#273744") xpos 1 ypos 1 xsize (ancho-2) ysize 6
        add Solid(color) xpos 1 ypos 1 xsize max(1,int((ancho-2)*actual/float(maximo))) ysize 6
        add Solid("#ffffff35") xpos 1 ypos 1 xsize max(1,int((ancho-2)*actual/float(maximo))) ysize 1

screen propuesta_combate(don):
    zorder 200
    $ acento = PROPUESTA_PALETAS[don][1]
    add "bg_combate_coliseo"

    # Franja de turnos: seis puestos como en la referencia, sin una segunda fila.
    add MarcoPropuesta(1248,36,don) xpos 16 ypos 10
    for i,nombre in enumerate(("Bandido","Gorrak","Goblin","Kael","Mira","Wren")):
        if i == 0:
            add MarcoPropuesta(190,30,don,"activo") xpos 46 ypos 13
        text nombre xpos (140+i*178) ypos 28 xanchor .5 yanchor .5 size 17 font "propuesta_serif.ttf" color "#f1ebe2"
        if i < 5:
            text "›" xpos (254+i*178) ypos 28 xanchor .5 yanchor .5 size 26 color acento

    # 180 × 64 en 1280 × 720 = 225 × 80 en la referencia 1600 × 900.
    for i,nombre in enumerate(("Bandido","Gorrak","Goblin")):
        $ ex = (30,234,438)[i]
        add MarcoPropuesta(180,64,don) xpos ex ypos 70
        text nombre xpos (ex+90) ypos 78 xanchor .5 size 17 font "propuesta_serif.ttf" color "#f5eee5"
        fixed:
            xpos (ex+20) ypos 101
            use propuesta_barra((80,93,67)[i],100,140,"#83da69")
        fixed:
            xpos (ex+20) ypos 115
            use propuesta_barra((54,76,28)[i],100,140,"#54d5ee")

    add imagen_combate("bandido_costero1",177,245) xpos 100 ypos 447 xanchor .5 yanchor 1.0
    add imagen_combate("gorrak1",225,285) xpos 316 ypos 447 xanchor .5 yanchor 1.0
    add imagen_combate("goblin1",165,200) xpos 490 ypos 447 xanchor .5 yanchor 1.0
    add imagen_combate("images/sprites/combate/kael-v1.png",178,290) xpos 799 ypos 449 xanchor .5 yanchor 1.0
    add imagen_combate("images/sprites/combate/mira-v1.png",208,318) xpos 974 ypos 459 xanchor .5 yanchor 1.0
    add imagen_combate("combate_wren",181,295) xpos 1162 ypos 458 xanchor .5 yanchor 1.0

    add MarcoPropuesta(1248,58,don) xpos 16 ypos 463
    add IconoPropuesta("combo",acento) xpos 36 ypos 479
    text "COMBATE" xpos 77 ypos 473 size 12 color acento font "propuesta_serif.ttf"
    text "Bandido prepara su siguiente golpe. Gorrak y Goblin mantienen la formación." xpos 77 ypos 493 size 17 color "#f3f0e8" font "propuesta_serif.ttf"

    add MarcoPropuesta(592,139,don) xpos 16 ypos 527
    text "Kael — elige acción" xpos 43 ypos 537 size 20 color acento font "propuesta_serif.ttf"
    add Solid(PROPUESTA_PALETAS[don][0]) xpos 235 ypos 546 xsize 345 ysize 1
    for i,(nombre,tipo) in enumerate((("Atacar","atacar"),("Magia / Técnica","magic"),("Combo","combo"),("Objeto","objeto"),("Defender","defender"),("Huir","huir"))):
        $ bx,by=31+(i%3)*188,565+(i//3)*49
        button:
            xpos bx ypos by xsize 177 ysize 42 padding (0,0)
            background MarcoPropuesta(177,42,don,"activo" if i == 0 else "boton")
            hover_background MarcoPropuesta(177,42,don,"activo")
            action NullAction()
            add IconoPropuesta(tipo,acento if i == 0 else "#dce8ef") xpos 12 ypos 7
            text nombre xpos 112 ypos 21 xanchor .5 yanchor .5 size (14 if tipo=="magic" else 17) color "#f2f2ee" font "propuesta_serif.ttf"

    for i,(nombre,hp,mp) in enumerate((("Kael",162,36),("Mira",188,68),("Wren",197,77))):
        $ hx=616+i*218
        add MarcoPropuesta(212,139,don) xpos hx ypos 527
        text nombre xpos (hx+25) ypos 540 size 21 color "#f4efe8" font "propuesta_serif.ttf"
        add Solid("#344553") xpos (hx+23) ypos 567 xsize 165 ysize 1
        text ("HP  %d/%d" % (hp,hp)) xpos (hx+23) ypos 578 size 16 color "#a6e7ec" font "propuesta_serif.ttf"
        fixed:
            xpos (hx+23) ypos 599
            use propuesta_barra(hp,hp,166,"#87ef65")
        text ("MP  %d/%d" % (mp,mp)) xpos (hx+23) ypos 618 size 16 color "#a6e7ec" font "propuesta_serif.ttf"
        fixed:
            xpos (hx+23) ypos 639
            use propuesta_barra(mp,mp,166,"#51def0")

    $ _qx=291
    for texto,ancho in (("Atrás",75),("Historial",84),("Saltar",80),("Combate auto: no",154),("Guardar",86),("Cargar",83),("Opciones",86)):
        add MarcoPropuesta(ancho,38,don,"boton") xpos _qx ypos 675
        text texto xpos (_qx+ancho//2) ypos 694 xanchor .5 yanchor .5 size 14 color "#e9e8e3" font "propuesta_serif.ttf"
        $ _qx += ancho+6

label qa_propuesta_interfaz:
    $ renpy.pause(.1,hard=True)
    $ renpy.set_physical_size((1280,720))
    $ quick_menu=False
    $ bloque="mañana"
    $ config.overlay_screens=[]
    $ renpy.music.stop()
    $ renpy.scene()
    python:
        from pathlib import Path
        _qa_interfaz_out=Path(config.basedir)/"capturas"
        _qa_interfaz_out.mkdir(exist_ok=True)
    $ _qa_indice = 0
    while _qa_indice < len(PROPUESTA_DONES):
        $ _qa_don = PROPUESTA_DONES[_qa_indice]
        show screen propuesta_combate(_qa_don)
        $ renpy.pause(.35,hard=True)
        $ renpy.screenshot(str(_qa_interfaz_out/(("sin-don" if _qa_don is None else _qa_don)+".png")))
        hide screen propuesta_combate
        $ _qa_indice += 1
    $ (_qa_interfaz_out/"PASS.txt").write_text("Siete propuestas renderizadas en Ren'Py 8.5.3. No modifican las pantallas de combate activas de JH.\n")
    $ renpy.quit()
