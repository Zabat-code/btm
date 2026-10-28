from pathlib import Path
import shutil
R=Path('/home/gerardo/Desktop/btm/jh');D=R/'docs/mochila_ui_20261012/antes'
for n in ['11_mochila.rpy','13_diario_campo.rpy','09_combate.rpy','80_interfaz_combate_dones.rpy','79_armas_accesibles.rpy']:
 assert not (D/n).exists();shutil.copy2(R/'game'/n,D/n)
p=R/'game/13_diario_campo.rpy';s=p.read_text().replace('    def mostrar_recursos_enemigo(enemigo):\n','''    def mostrar_recursos_enemigo(enemigo):
        # Los jefes nunca revelan ficha, aunque ya se hayan combatido o analizado.
        bid = getattr(enemigo, "db_id", None) or bestiario_id(enemigo.nombre)
        if getattr(enemigo, "es_jefe", False) or ENEMIGOS_DB.get(bid, {}).get("jefe", False) or bid == "gorrak":
            return False
''',1);p.write_text(s)
p=R/'game/80_interfaz_combate_dones.rpy';s=p.read_text().replace('if self.variante == "activo":','if self.variante in ("activo", "turno"):',1).replace('corte = 7 if self.don is not None else 2','corte = 7 if self.don is not None and self.variante != "inactivo" else 2',1).replace('self.variante in ("boton", "activo")','self.variante in ("boton", "activo", "inactivo")',1);p.write_text(s)
p=R/'game/09_combate.rpy';s=p.read_text().replace('marco_combate_don(207, 126, "activo" if b.turno is h else "panel")','marco_combate_don(207, 126, "turno" if b.turno is h else "inactivo")',1).replace('else acento_interfaz_combate())\n                            bar value h.hp','else "#bdc4cc")\n                            bar value h.hp',1);p.write_text(s)
p=R/'game/11_mochila.rpy';s=p.read_text();a=s.index('screen pantalla_mochila(');b=s.index('init python:',a);s=s[:a]+'''screen pantalla_mochila(tab_inicial="inventario", detalle_bestiario=False):
    style_prefix "mochila"
    modal True
    zorder 50
    default tab = tab_inicial
    add Solid("#00000088")
    frame:
        align (.5,.5) xsize 904 ysize 564 padding (2,2)
        background panel_mochila(904,564,"cuero")
        hbox:
            spacing 0
            frame:
                xsize 165 ysize 560 padding (8,16)
                background panel_mochila(165,560,"cuero")
                vbox:
                    spacing 4
                    hbox:
                        spacing 6
                        add _mochila_icon() xysize (34,40)
                        text "MOCHILA" size 18 color "#f0dcc2" yalign .5
                    null height 6
                    for tab_id, tab_name, tab_icon in MOCHILA_TABS:
                        button:
                            id ("mochila-tab-"+tab_id)
                            xsize 149 ysize 42 padding (9,6)
                            background panel_mochila(149,42,tab_id,tab==tab_id)
                            hover_background panel_mochila(149,42,tab_id,True)
                            action SetScreenVariable("tab",tab_id)
                            hbox:
                                spacing 8
                                add IconoMochila(tab_id,tinta_mochila(tab_id) if tab==tab_id else "#e9d7b8") yalign .5
                                text tab_name size 15 color (tinta_mochila(tab_id) if tab==tab_id else "#e9d7b8") yalign .5
            frame:
                xsize 735 ysize 560 padding (22,16)
                background panel_mochila(735,560,tab,True)
                vbox:
                    if tab == "inventario":
                        use mochila_inventario(tab)
                    elif tab == "magia":
                        use mochila_magia(tab)
                    elif tab == "mapa":
                        use mochila_mapa(tab)
                    elif tab == "party":
                        use mochila_party(tab)
                    elif tab == "equipo":
                        use mochila_equipo(tab)
                    elif tab == "stats":
                        use mochila_stats(tab)
                    elif tab == "bestiario":
                        use mochila_bestiario(detalle_bestiario,tab)
                    elif tab == "diario":
                        use mochila_diario(tab)
                    elif tab == "manual":
                        use mochila_manual(tab)
                    elif tab == "guardar":
                        use mochila_guardar(tab)
    textbutton "✕":
        xpos 1046 ypos 84 text_size 25
        text_color tinta_mochila(tab) text_hover_color "#963c31"
        background None hover_background None
        action Return("cerrar")
    key "game_menu" action Return("cerrar")

'''+s[b:]
# Explicit theme argument prevents stale colors during tab changes or save/load.
import re
for name in ['inventario','magia','manual','mapa','party','diario','guardar','stats']:
 s=s.replace('screen mochila_'+name+'():','screen mochila_'+name+'(tema="'+name+'"):\n    style_prefix "mochila"')
s=s.replace('screen mochila_bestiario(detalle_inicial=False):','screen mochila_bestiario(detalle_inicial=False, tema="bestiario"):\n    style_prefix "mochila"')
a=s.index('screen mochila_inventario');before=s[:a];after=s[a:]
# Flat rows inherit the active material; paper pages keep their own ink details.
for bg in ['#14142a','#1b1b31','#1a1414','#122018','#101020']:
 after=after.replace('Solid("'+bg+'")','Solid(fondo_tarjeta_mochila(tema))')
for col in set(re.findall(r'(?<!_)\bcolor "(#[0-9a-fA-F]{6})"',after)):
 if col.lower() in ('#403020','#5c4933','#3d2c1e','#786348','#705a3b','#665239','#473625'):continue
 role='titulo' if col.lower() in ('#d8c39a','#e6c987','#f2d27b') else 'texto'
 after=after.replace('color "'+col+'"','color tinta_mochila(tema,"'+role+'")')
after=after.replace('add Solid("#101b24")','add Solid("#d4bd80")').replace('background marco_combate_don(142,54,"activo" if _actual else "boton")','background panel_mochila(142,54,"mapa",_actual)').replace('("#ffe2a2" if _actual else "#f1e3c5")','("#784712" if _actual else "#392a15")')
s=before+after;p.write_text(s)
p=R/'game/79_armas_accesibles.rpy';s=p.read_text();a=s.index('screen mochila_equipo():');tail=s[a:];tail=tail.replace('screen mochila_equipo():','screen mochila_equipo(tema="equipo"):\n    style_prefix "mochila"',1)
for col in set(re.findall(r'(?<!_)\bcolor [\"\'](#[0-9a-fA-F]{6})[\"\']',tail)):
 tail=tail.replace("color '"+col+"'",'color tinta_mochila(tema)').replace('color "'+col+'"','color tinta_mochila(tema)')
s=s[:a]+tail;p.write_text(s)
