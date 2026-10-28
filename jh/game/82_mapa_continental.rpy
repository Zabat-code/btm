# Vista continental a partir de la geometría activa; no modifica conexiones.
init 998 python:
    def mapa_continente_actual(nodo):
        region = next((k for k, grid in CAMPANA_MAPAS.items() if nodo in grid), None)
        continente = ('islas' if region in ('BAL','ROV','WYN','BASE') else
                      'lumensia' if region in ('LUM','SLV') else
                      'quazelia' if region == 'QAZ' else
                      'perdido' if region == 'FINAL' else
                      'viajes' if region == 'BARCO' else 'principal')
        titulos = {'principal':'Continente principal', 'islas':'Islas', 'lumensia':'Lumensia',
                   'quazelia':'Quazelia', 'perdido':'Continente Olvidado', 'viajes':'Barco'}
        grid = {}
        def agregar(origen, offset):
            for n, (x,y) in origen.items():
                if n in NODOS and n not in grid:
                    grid[n] = (x + offset[0], y + offset[1])
        if continente == 'principal':
            agregar(MAPAS_CIUDADELA['ciudad'], (0,0))
            for k in ('norte','sur','subsuelo'):
                agregar(MAPAS_CIUDADELA[k], MAPAS_CIUDADELA_OFFSETS[k])
            regreso = region == 'ALD_REGRESO' or (campana_activa() and getattr(store,'campana_etapa','') not in ('previa','recuperacion'))
            agregar(CAMPANA_MAPAS['ALD_REGRESO'] if regreso else MAPA_GRID, (-6,7))
            agregar(CAMPANA_MAPAS['EXT'], (0,-12))
            agregar(CAMPANA_MAPAS['PALACIO'], (0,-17))
        else:
            fuentes = {'islas':(('BAL',(0,0)),('ROV',(9,0)),('WYN',(18,0)),('BASE',(20,-3))),
                       'lumensia':(('LUM',(0,0)),('SLV',(9,0))),
                       'quazelia':(('QAZ',(0,0)),), 'perdido':(('FINAL',(0,0)),),
                       'viajes':(('BARCO',(0,0)),)}
            for k, offset in fuentes[continente]:
                agregar(CAMPANA_MAPAS[k], offset)
        # Rutas especiales conservan sus IDs; la posición actual nunca queda fuera.
        if nodo not in grid:
            grid[nodo] = (0,0)
        return titulos[continente], grid

    def vista_mapa_continental(nodo):
        titulo, grid = mapa_continente_actual(nodo)
        visibles = {n:xy for n,xy in grid.items() if nodo_descubierto(n)}
        visibles[nodo] = grid[nodo]
        minx = min(x for x,y in visibles.values())
        miny = min(y for x,y in visibles.values())
        maxx = max(x for x,y in visibles.values())
        maxy = max(y for x,y in visibles.values())
        puntos = {n:(342+(x-minx)*154,177+(y-miny)*84) for n,(x,y) in visibles.items()}
        cx,cy = puntos[nodo]
        return {'titulo':titulo,'puntos':puntos,'ancho':685+(maxx-minx)*154,
                'alto':355+(maxy-miny)*84,'scroll_x':int(cx-342), 'scroll_y':int(cy-177),
                'alcanzables':nodos_alcanzables_desde(nodo)}

    class RutasMapaContinental(renpy.Displayable):
        def __init__(self, vista, **kwargs):
            super(RutasMapaContinental,self).__init__(**kwargs)
            self.vista = vista
        def render(self,width,height,st,at):
            v = self.vista
            r = renpy.Render(v['ancho'],v['alto'])
            c = r.canvas()
            for n, origen in v['puntos'].items():
                for destino in NODOS.get(n,{}).get('conexiones',{}).values():
                    if destino in v['puntos']:
                        c.line((94,113,128),origen,v['puntos'][destino],3)
            return r

    def centrar_mapa_continental():
        viewport = renpy.get_widget('pantalla_mochila','mapa-continente')
        if viewport:
            v = vista_mapa_continental(store.current_node)
            viewport.set_xoffset(v['scroll_x'])
            viewport.set_yoffset(v['scroll_y'])
            renpy.restart_interaction()
