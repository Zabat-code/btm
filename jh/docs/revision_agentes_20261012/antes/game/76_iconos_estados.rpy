# Indicadores visuales de estados aprobados por Gerardo: a los pies, sin números.
init 985 python:
    ICONOS_ESTADOS_DIR = 'images/estados_iconos_20261012/'
    ICONOS_ESTADOS = {estado:ICONOS_ESTADOS_DIR+estado+'.png' for estado in ESTADOS
                      if renpy.loadable(ICONOS_ESTADOS_DIR+estado+'.png')}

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
                        r.blit(rr,(int(x-cantidad*28/2+col*28),pie-filas*28+fila*28))
            return r

    # Sustituye la capa ambiente anterior; no altera hechizos ni contadores.
    # ritual_ritmo ya se muestra/oculta junto al HUD del combate.
    RitualEstados = IconosEstadosPies
