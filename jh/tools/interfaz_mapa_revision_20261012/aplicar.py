from pathlib import Path
import shutil,hashlib,json
R=Path('/home/gerardo/Desktop/btm/jh');D=R/'docs/interfaz_mapa_revision_20261012';names=['09_combate.rpy','04_nodos_base.rpy','11_mochila.rpy','65_campana_nodos.rpy','23_recursos_manual.rpy','59_revision_playtest.rpy']
for n in names:
 p=R/'game'/n;dest=D/'antes'/n;assert not dest.exists(),dest;shutil.copy2(p,dest)
checks=[]
def update(name,old,new):
 p=R/'game'/name;t=p.read_text();assert old in t,(name,old[:60]);p.write_text(t.replace(old,new,1))
update('09_combate.rpy','$ _fx = (100 + (i % 3) * 176) if len(b.enemies) > 3 else posicion_ficha_enemigo_combate(i, b)','$ _fx = _ex')
update('09_combate.rpy','padding (16, 10)\n                        vbox:', 'padding (26, 14)\n                        vbox:\n                            xfill True spacing 10')
update('09_combate.rpy','xmaximum (_fw - 32)','xmaximum (_fw - 52) text_align 0.5')
update('09_combate.rpy','                            text "HP [e.hp]/[e.hp_max]" xalign 0.5 color color_porcentaje(e.hp, e.hp_max) size 15\n                            text "MP [e.mp]/[e.mp_max]" xalign 0.5 color "#8ca6c0" size 13', '''                            bar value e.hp range max(1, e.hp_max) xsize (_fw - 52) ysize 10 left_bar Solid(color_porcentaje(e.hp, e.hp_max)) right_bar Solid("#17130d") thumb None id ("combate-vida-enemigo-%d" % i)
                            bar value e.mp range max(1, e.mp_max) xsize (_fw - 52) ysize 7 left_bar Solid("#8ca6c0") right_bar Solid("#17130d") thumb None''')
update('09_combate.rpy','spacing 5\n                            text h.nombre','spacing 12\n                            text h.nombre')
update('09_combate.rpy','                            text "HP [h.hp]/[h.hp_max]" size 16 color color_porcentaje(h.hp, h.hp_max)\n','')
update('09_combate.rpy','                            text "MP [h.mp]/[h.mp_max]" size 15 color "#8ca6c0"\n','')
update('09_combate.rpy','padding (12, 8)\n            vbox:\n                spacing 4\n                text ("COMBATE','padding (34, 14)\n            vbox:\n                spacing 4\n                text ("COMBATE')
update('09_combate.rpy','xsize 620 ysize 74','xsize 576 ysize 68')
update('09_combate.rpy','size 17 xmaximum 595','size 17 xmaximum 550')
update('59_revision_playtest.rpy','        # La cabeza del troll grande queda despejada; su ficha usa el puesto libre.\n        if len(b.enemies) == 1 and b.enemies[i].es_jefe:\n            return 120\n','        # La ficha comparte el centro del sprite, también para los jefes.\n')
update('04_nodos_base.rpy','background Solid("#17130ddd") padding (14, 8)','background marco_combate_don(430, 82) padding (34, 10)')
update('04_nodos_base.rpy','background Solid("#17130ddd") padding (10, 8)','background marco_combate_don(390, 82) padding (26, 12)')
update('04_nodos_base.rpy','xsize 116 spacing 2','xsize 104 spacing 9')
update('04_nodos_base.rpy','                    text ("HP %d/%d" % (_rec["hp"], _maxhp)) size 14 color color_porcentaje(_rec["hp"], _maxhp) layout "nobreak"\n                    text ("PM %d/%d" % (_rec["mp"], _maxmp)) size 14 color "#8ca6c0" layout "nobreak"', '''                    bar value _rec["hp"] range max(1, _maxhp) xsize 104 ysize 8 left_bar Solid(color_porcentaje(_rec["hp"], _maxhp)) right_bar Solid("#17130d") thumb None
                    bar value _rec["mp"] range max(1, _maxmp) xsize 104 ysize 6 left_bar Solid("#8ca6c0") right_bar Solid("#17130d") thumb None''')
update('11_mochila.rpy','background Solid("#17130dcc")','background marco_combate_don(64,64,"boton")')
update('65_campana_nodos.rpy','background Solid("#17130dc7")','background marco_combate_don(380,90)')
p=R/'game/11_mochila.rpy';t=p.read_text();a=t.index('screen mochila_mapa():');b=t.index('screen mochila_party():',a);t=t[:a]+'''screen mochila_mapa():
    $ _vista = vista_mapa_continental(current_node)
    $ _objetivos = destinos_objetivo_principal()
    vbox:
        spacing 9
        text ("MAPA · " + _vista["titulo"]) size 26 color "#d8c39a"
        text "Tu lugar está en el centro · Arrastra para explorar" size 15 color "#c6bda9"
        viewport:
            id "mapa-continente"
            xsize 685 ysize 355
            xinitial _vista["scroll_x"] yinitial _vista["scroll_y"]
            draggable True mousewheel True arrowkeys True
            fixed:
                xsize _vista["ancho"] ysize _vista["alto"]
                add Solid("#101b24") xsize _vista["ancho"] ysize _vista["alto"]
                for _n, (_x, _y) in _vista["puntos"].items():
                    for _dest in NODOS.get(_n, {}).get("conexiones", {}).values():
                        if _dest in _vista["puntos"]:
                            $ _dx, _dy = _vista["puntos"][_dest]
                            add Line(("#5e7180"), (_x, _y), (_dx, _dy), 3)
                for _n, (_x, _y) in _vista["puntos"].items():
                    $ _cerrado = not nodo_abierto_por_horario(_n) or _n not in _vista["alcanzables"]
                    $ _actual = _n == current_node
                    frame:
                        id ("mapa-nodo-" + _n)
                        xpos _x ypos _y xanchor .5 yanchor .5
                        xsize 142 ysize 54 padding (12,10)
                        background marco_combate_don(142,54,"activo" if _actual else "boton")
                        text (("★ " if _actual else "◆ " if _n in _objetivos else "× " if _cerrado else "") + nombre_nodo_mapa(_n)) size 13 xalign .5 yalign .5 text_align .5 xmaximum 118 color ("#ffe2a2" if _actual else "#f1e3c5")
        hbox:
            spacing 18
            text "Norte ↑ · ★ Estás aquí · ◆ Objetivo · × Cerrado" size 14 color "#d8c39a"
            textbutton "Centrar" text_size 15 action Function(centrar_mapa_continental)
        text "Solo aparecen lugares visitados. El mapa no permite viajar." size 14 color "#c6bda9"

'''+t[b:];p.write_text(t)
update('23_recursos_manual.rpy','En la mochila, Mapa ofrece cuatro vistas: Ciudadela, Montañas del norte, Bosque del sur y Subsuelo.','En la mochila, Mapa muestra el continente actual y abre centrado en tu ubicación. Arrastra para explorar el recorrido; solo aparecen lugares visitados, sin revelar nombres ni datos de lugares desconocidos. Centrar devuelve la vista a tu nodo actual.')
(D/'RESPALDO.json').write_text(json.dumps({n:hashlib.file_digest((D/'antes'/n).open('rb'),'sha256').hexdigest() for n in names},indent=2))
