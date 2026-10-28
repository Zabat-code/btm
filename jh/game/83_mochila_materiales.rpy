# Materiales de la mochila: independientes del Don, inspirados en su arte.
init -19 python:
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
    selected_background Solid('#ffffffa0')
    selected_hover_background Solid('#ffffffd0')
    insensitive_background Solid('#ffffff20')
    padding (10,7)
style mochila_button_text is button_text:
    color '#342c23'
    hover_color '#1b242c'
    insensitive_color '#7e776c'
