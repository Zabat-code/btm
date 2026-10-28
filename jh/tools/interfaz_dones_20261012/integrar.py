from pathlib import Path
R=Path(__file__).resolve().parents[2]; G=R/'game'
if (G/'80_interfaz_combate_dones.rpy').exists():
 raise SystemExit('Integración ya aplicada; no sobrescribir revisiones posteriores. Consultar respaldo y entrega.')
# El dibujo aprobado pasa de maqueta a fondos reutilizables; sin datos ficticios.
t=(R/'tools/revision_interfaz_20261010/propuesta.rpy').read_text().split('screen propuesta_barra')[0]
t=t[t.index('init 980 python:'):].replace('init 980 python:', 'init -20 python:')
for a,b in [('PROPUESTA_DONES','COMBATE_DONES'),('PROPUESTA_PALETAS','COMBATE_PALETAS'),('propuesta_rgb','combate_rgb'),('propuesta_mezcla','combate_mezcla'),('MarcoPropuesta','MarcoCombateDon'),('IconoPropuesta','IconoCombateDon')]: t=t.replace(a,b)
t+='''
    from functools import lru_cache

    def don_interfaz_combate():
        don = getattr(store, "player_don", None)
        return don if don in COMBATE_PALETAS else None

    def acento_interfaz_combate():
        return COMBATE_PALETAS[don_interfaz_combate()][1]

    @lru_cache(maxsize=128)
    def _marco_combate_cache(ancho, alto, don, variante):
        return MarcoCombateDon(ancho, alto, don, variante)

    def marco_combate_don(ancho, alto, variante="panel"):
        return _marco_combate_cache(ancho, alto, don_interfaz_combate(), variante)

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
'''
(G/'80_interfaz_combate_dones.rpy').write_text('# Interfaz por Don integrada desde el prototipo aprobado. Solo presentación.\n'+t)
p=G/'09_combate.rpy';t=p.read_text();start=t.index('screen battle_hud():');end=t.index('label iniciar_batalla(',start);ui=t[start:end]
ui=ui.replace('    modal ', '    style_prefix "combate_don"\n    modal ')
ui=ui.replace('background Solid("#16130de8")','background marco_combate_don(1248, 48)')
ui=ui.replace('background Solid("#66502c" if _i == 0 else "#25221ccc")','background marco_combate_don(210, 36, "activo" if _i == 0 else "boton")')
ui=ui.replace('background Solid("#17130de8")','background marco_combate_don(136 if len(b.enemies) > 3 else 176, 108)')
ui=ui.replace('ysize 160\n            background Solid("#17130df2")','ysize 126\n            background None')
ui=ui.replace('        # Acciones a la izquierda', '        add marco_combate_don(580, 126) xpos 16 ypos 540\n\n        # Acciones a la izquierda')
ui=ui.replace('ysize 138\n                        background Solid("#3b3023" if b.turno is h else "#25221c")','ysize 106\n                        background marco_combate_don(207, 106, "activo" if b.turno is h else "panel")')
ui=ui.replace('background Solid("#17130d")','background marco_combate_don(674, 112)')
ui=ui.replace('color "#d8c39a"','color acento_interfaz_combate()')
ui=ui.replace('color ("#fff1c7" if b.turno is h else "#d8c39a")','color ("#ffffff" if b.turno is h else acento_interfaz_combate())')
# Bajada del menú rápido despejada: no se mueve el escenario ni los pies.
ui=ui.replace('ysize 142','ysize 116').replace('spacing 8\n            text "[actor.nombre]', 'spacing 6\n            text "[actor.nombre]')
ui=ui.replace('''                    textbutton _nombre:
                        xsize 178
                        ysize 40
                        text_size 17
                        action Return(_accion)
                        sensitive (_accion != "combo" or bool(combos_disponibles(actor)))''','''                    button:
                        id ("combate-accion-" + _accion)
                        xsize 178 ysize 36 padding (0, 0)
                        background marco_combate_don(178, 36, "boton")
                        hover_background marco_combate_don(178, 36, "activo")
                        action Return(_accion)
                        sensitive (_accion != "combo" or bool(combos_disponibles(actor)))
                        add icono_accion_combate(_accion) xpos 8 ypos 4
                        text _nombre xpos 111 ypos 18 xanchor .5 yanchor .5 size (14 if _accion == "magic" else 16) color "#f2f2ee"''')
ui=ui.replace('background Solid("#17130df2") padding (14,12)','background marco_combate_don(566, 375) padding (14,12)')
ui=ui.replace('background Solid("#17130df2")\n        padding (14, 12)','background marco_combate_don(566, 405)\n        padding (14, 12)')
ui=ui.replace('ysize 68 mousewheel','ysize 54 mousewheel')
assert 'id ("combate-accion-"' in ui
p.write_text(t[:start]+ui+t[end:])
# Submenús que comparten el HUD, incluidas selección aliada y audición.
for filename,screenname in [('15_tecnicas_combinadas.rpy','battle_combo_menu'),('59_combos_freemium.rpy','battle_combo_elyra_objetos'),('28_revision_jugabilidad.rpy','battle_ally_target'),('77_ocio_teatro_casino.rpy','teatro_menu_batalla')]:
 p=G/filename;t=p.read_text();start=t.index('screen '+screenname+'(');tail=t[start:];ends=[v for v in [tail.find('\nscreen ',1),tail.find('\nlabel ',1),tail.find('\ninit ',1)] if v!=-1];end=start+min(ends) if ends else len(t);u=t[start:end]
 u=u.replace('    modal True','    style_prefix "combate_don"\n    modal True').replace('color "#d8c39a"','color acento_interfaz_combate()').replace('color "#eed19b"','color acento_interfaz_combate()')
 u=u.replace('background Solid("#17130df2")','background marco_combate_don(566, 375)').replace('background Solid("#171e2bda")','background marco_combate_don(566, 116)').replace('ysize 142','ysize 116')
 p.write_text(t[:start]+u+t[end:])
p=G/'screens.rpy';t=p.read_text();t=t.replace('''        use controles_rapidos

screen controles_rapidos():''','''        if combate_actual is not None and renpy.get_screen("battle_hud"):
            use controles_rapidos_combate_don
        else:
            use controles_rapidos

screen controles_rapidos():''');p.write_text(t)
print('Integrado: siete temas, HUD y submenús. Mecánicas sin cambios.')
