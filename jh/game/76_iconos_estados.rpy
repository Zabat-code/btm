# Indicadores visuales de estados aprobados por Gerardo: a los pies, sin números.
init 985 python:
    import json as _estado_ui_json
    with renpy.file('data/estados_tooltips.json') as _estado_ui_file:
        DESCRIPCIONES_ESTADOS_UI = _estado_ui_json.load(_estado_ui_file)
    def texto_estado_ui(obj, estado):
        english = _preferences.language == 'english'
        lang = 'en' if english else 'es'
        kind = ('Buff' if es_estado_positivo(estado) else 'Debuff') if english else ('Beneficioso' if es_estado_positivo(estado) else 'Perjudicial')
        name = localize_presentation(estado.replace('_', ' ').capitalize())
        effect = DESCRIPCIONES_ESTADOS_UI.get(estado, {}).get(lang, 'Effect not documented.' if english else 'Efecto no documentado.')
        remaining = ('Remaining: ' if english else 'Restante: ') + str(obj.estados.get(estado, 0))
        return name + ' · ' + kind + '\n' + effect + '\n' + remaining

    ICONOS_ESTADOS_DIR = 'images/estados_iconos_20261012/'
    ICONOS_ESTADOS = {estado:ICONOS_ESTADOS_DIR+estado+'.webp' for estado in ESTADOS
                      if renpy.loadable(ICONOS_ESTADOS_DIR+estado+'.webp')}

    def iconos_estados_ocultos(b):
        if not b:return True
        if store.ritual_actor_activo is not None:return True
        if any(renpy.get_screen(nombre) for nombre in
               ('ritual_secuencia','repertorio_efecto_magia','triple_puente_destello')):
            return True
        return any(reaccion_activa(obj) or getattr(obj,'pose_arte',None) in ('ataque','dano')
                   for obj in b.heroes+b.enemies)

    def iconos_estados_actor(obj):
        # No guardar copias de estados: desaparición/Disipar se reflejan inmediatamente.
        if not obj.vivo:return []
        return [e for e in ICONOS_ESTADOS if e in obj.estados]

    class IconosEstadosPies(renpy.Displayable):
        def render(self,width,height,st,at):
            r=renpy.Render(1280,720);b=store.combate_actual
            self._regions=[]
            self._tooltip_text=None
            renpy.redraw(self,.05)
            if iconos_estados_ocultos(b):return r
            for enemigos,equipo in ((True,b.enemies),(False,b.heroes)):
                for i,obj in enumerate(equipo):
                    estados=iconos_estados_actor(obj)
                    if not estados:continue
                    x=posicion_enemigo_combate(i,b) if enemigos else posicion_heroe_combate(i,b)
                    pie=505 if enemigos and asalto_protegido(obj) else 535
                    filas=(len(estados)+2)//3
                    for j,estado in enumerate(estados):
                        fila,col=divmod(j,3);cantidad=min(3,len(estados)-fila*3)
                        icono=Transform(ICONOS_ESTADOS[estado],xysize=(26,26))
                        rr=renpy.render(icono,26,26,st,at)
                        ix=int(x-cantidad*28/2+col*28);iy=pie-filas*28+fila*28
                        r.blit(rr,(ix,iy))
                        self._regions.append((ix,iy,26,26,obj,estado))
            hovered=getattr(self,'_hover',None)
            if hovered and any(obj is hovered[0] and estado==hovered[1] for ix,iy,w,h,obj,estado in self._regions):
                self._tooltip_text=texto_estado_ui(*hovered)
                text=Text(self._tooltip_text,size=16,color='#fff1d4',xmaximum=336)
                tr=renpy.render(text,336,300,st,at)
                cw,ch=360,int(tr.get_size()[1])+24
                mx,my=getattr(self,'_mouse',(640,500))
                left=max(12,min(int(mx+16),1280-cw-12));top=max(65,min(int(my-ch-12),720-ch-12))
                r.blit(renpy.render(Solid('#101826f2'),cw,ch,st,at),(left,top))
                r.blit(tr,(left+12,top+12))
            return r

        def event(self,ev,x,y,st):
            self._mouse=(x,y)
            hovered=next(((obj,estado) for ix,iy,w,h,obj,estado in getattr(self,'_regions',[]) if ix<=x<ix+w and iy<=y<iy+h),None)
            if hovered!=getattr(self,'_hover',None):
                self._hover=hovered
                renpy.redraw(self,0)
            return None

    # Sustituye la capa ambiente anterior; no altera hechizos ni contadores.
    # ritual_ritmo ya se muestra/oculta junto al HUD del combate.
    RitualEstados = IconosEstadosPies
