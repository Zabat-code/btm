from pathlib import Path
import shutil
G=Path('game')
p=G/'09_combate.rpy';t=p.read_text();t=t.replace('textbutton "Reanimador x[inventario.get(\'bateria\',0)]" text_size 17 action Return("bateria") sensitive (inventario.get("bateria",0)>0)','textbutton "Estimulante x[inventario.get(\'estimulante\',0)]" text_size 17 action Return("estimulante") sensitive (inventario.get("estimulante",0)>0)\n                    textbutton "Batería x[inventario.get(\'bateria\',0)]" text_size 17 action Return("bateria") sensitive (inventario.get("bateria",0)>0 and tiene_desfibrilador())\n                    if inventario.get("bateria",0)>0 and not tiene_desfibrilador():\n                        text "Batería: falta desfibrilador o Wren en el equipo." size 12 color "#b9b3a8"');t=t.replace('if _item == "bateria" else asalto_', 'if _item in OBJETOS_REANIMACION else asalto_');p.write_text(t)
p=G/'11_mochila.rpy';t=p.read_text().replace('("pocion", "eter", "antidoto", "bateria")','("pocion", "eter", "antidoto", "bateria", "estimulante")');p.write_text(t)
p=G/'21_aldenbrock_dialogos.rpy';t=p.read_text();a=t.index('label tienda_miranda:');b=t.index('label dialogo_aldric:',a);s=t[a:b];s=s.replace('            "Vender ingredientes":','''            "Comprar estimulante (70 oro)" if oro >= 70 and inventario.get("estimulante",0)<10:
                $ comprar_cantidad("estimulante",70,1)
                miranda "Alquimia refinada, en una jeringa. Devuelve un punto de vida a quien ha caído; luego necesitará curación."
            "Vender ingredientes":''');p.write_text(t[:a]+s+t[b:])
p=G/'31_ciudadela_dialogos.rpy';t=p.read_text().replace('$ _pb=precio_con_carisma(80)','$ _pb=95');t=t.replace('Reanimadores: [_qb]/10','Baterías: [_qb]/10');t=t.replace('            "Comprar batería ([_pb] oro)"','''            "Comprar estimulante (70 oro)" if oro >= 70 and inventario.get("estimulante",0)<10:
                call compra_old_nessa("estimulante",70)
            "Comprar desfibrilador (1000 oro)" if oro>=1000 and not inventario.get("desfibrilador",0):
                $ comprar_desfibrilador()
                old_nessa "La máquina es reutilizable. Cada reanimación consume una batería."
            "Retirar baterías de tu inventario anterior" if flags.get("baterias_reserva_migracion",0) and inventario.get("bateria",0)<10:
                $ _retiradas=retirar_baterias_anteriores()
                old_nessa "Aquí tienes tus [_retiradas] baterías."
            "Comprar batería ([_pb] oro)"''');p.write_text(t)
p=G/'65_campana_nodos.rpy';t=p.read_text();a=t.index('        "Reanimador · 20 monedas"');b=t.index('        "Vender ingredientes":',a);t=t[:a]+'''        "Estimulante · 70 monedas" if oro>=70 and inventario.get("estimulante",0)<10:
            $ comprar_cantidad("estimulante",70,1)
            "Guardas un estimulante alquímico."
        "Batería · 95 monedas" if oro>=95 and inventario.get("bateria",0)<10:
            $ comprar_cantidad("bateria",95,1)
            "Guardas una batería para el desfibrilador."
'''+t[b:];p.write_text(t)
for n in ['66_campana_historia.rpy','67_campana_viajes.rpy','69_campana_final.rpy']:
 p=G/n;shutil.copy2(p,Path('docs/reanimacion_dialogos_20261012/antes')/n);t=p.read_text().replace('"reanimador"','"bateria"');
 if n=='67_campana_viajes.rpy':t=t.replace('"eter","bateria","antidoto"','"eter","bateria","estimulante","antidoto"')
 p.write_text(t)
p=G/'59_karmilla_auxilio.rpy';t=p.read_text().replace('store.inventario["bateria"] = store.inventario.get("bateria", 0) + 1','store.inventario["estimulante"] = store.inventario.get("estimulante", 0) + 1').replace('usar_item_fuera("bateria", pid)','usar_item_fuera("estimulante", pid)').replace('Encontré esta batería en el camino. Tomadla; usad el desfibrilador. Todavía podemos ayudar.','Encontré esta jeringa de estimulante en el camino. Tomadla. Todavía podemos ayudar.').replace('Karmilla entrega la batería y ayuda a preparar el desfibrilador.','Karmilla entrega el estimulante y ayuda a reanimar a nuestro compañero.').replace('una batería que había encontrado','un estimulante que había encontrado');p.write_text(t)
p=G/'29_examen_aldric.rpy';t=p.read_text().replace('Una reanimación; una poción o dormir no bastan','Un estimulante o una batería con desfibrilador').replace('Primero hay que reanimarlo. Las curas corrientes no levantan a un compañero caído.','El estimulante devuelve 1 PV. La batería necesita desfibrilador propio o a Wren en el equipo; las pociones y dormir no reaniman.').replace('Una batería alimenta el desfibrilador para reanimar a un compañero durante la pelea. No la bebas ni esperes que una poción haga su trabajo.','Un estimulante alquímico reanima con un punto de vida, sin máquina. Una batería necesita un desfibrilador y devuelve la salud que recuperaría una poción.').replace('    p "','    p "',1);t=t.replace('    $ agregar_diario("Apuntes del examen: poción', '    miranda "El estimulante cuesta 70 monedas y la batería 95. En Ciudadela puedes comprar la máquina por 1000; una sanadora como Wren lleva la suya. Sin ella en el equipo ni máquina propia, una batería no te servirá."\n    $ agregar_diario("Apuntes del examen: poción').replace('batería para reanimar; PM/MP','estimulante = 1 PV; batería requiere desfibrilador propio o Wren en el equipo y recupera como una poción; PM/MP');p.write_text(t)
p=G/'23_recursos_manual.rpy';t=p.read_text().replace('Está caído. Necesita una batería para reanimarlo o resurrección en el templo.','Está caído. Necesita un estimulante, una batería con desfibrilador o ayuda del templo.').replace('Una Batería permite usar el desfibrilador para reanimarlo con el 25% de su salud, en combate o desde la mochila.','El estimulante alquímico cuesta 70 monedas y lo reanima con 1 PV sin máquina. La batería cuesta 95 y requiere desfibrilador propio o a Wren en el equipo, aunque esté caída. Recupera lo mismo que una poción: 30% de salud máxima, mínimo 30, sin superar el máximo. El desfibrilador cuesta 1000 en la botica de Ciudadela y no se consume. Wren presta su máquina mientras acompaña al grupo; si muere definitivamente, la conservas. Puedes llevar diez estimulantes y diez baterías. Los objetos se usan en combate o desde Mochila y gastan una unidad; en combate consumen el turno.');p.write_text(t)
# Ornamentación compartida: marco por Don; nombres conservan su color propio.
p=G/'screens.rpy';t=p.read_text().replace('background Composite((1280, _dialogo_alto), (0, 0), Solid(dialogue_color), (3, 3), Solid("#171923f5", xysize=(1274, _dialogo_alto - 6)))','background marco_combate_don(1280, _dialogo_alto)').replace('padding (26, 12)','padding (34, 12)').replace('xmaximum 1228 size 20','xmaximum 1212 size 20');t=t.replace('    vbox:\n        xalign 0.5\n        yalign 0.5\n        spacing 10\n        for i in items:\n            textbutton i.caption action i.action','''    viewport:
        xalign .5 yalign .5 xsize 1120 ysize min(550, sum(alto_opcion_dialogo(i.caption) + 10 for i in items))
        mousewheel True scrollbars "vertical"
        vbox:
            xfill True spacing 10
            for i in items:
                $ _alto_opcion=alto_opcion_dialogo(i.caption)
                textbutton i.caption:
                    xalign .5 xsize 1080 ysize _alto_opcion padding (34,12)
                    background marco_combate_don(1080,_alto_opcion,"boton")
                    hover_background marco_combate_don(1080,_alto_opcion,"activo")
                    text_font "gui/battle_serif.ttf" text_size 20 text_color "#f3f0e8"
                    action i.action''')
t=t.replace('            use controles_rapidos\n','            use controles_rapidos_dialogo_don\n');p.write_text(t)
p=G/'29_visual_entrenamiento.rpy';t=p.read_text().replace('xmaximum=1228','xmaximum=1212').replace('render(texto, 1228','render(texto, 1212').replace('max(140, min(310, altura + 68))','max(160, min(330, altura + 90))');p.write_text(t)
p=G/'80_interfaz_combate_dones.rpy';t=p.read_text()+'''
style say_dialogue:
    font "gui/battle_serif.ttf"
style say_label:
    font "gui/battle_serif.ttf"

init -19 python:
    def alto_opcion_dialogo(caption):
        d=Text(caption, font="gui/battle_serif.ttf", size=20, xmaximum=1012)
        return max(48, int(renpy.render(d,1012,1200,0,0).get_size()[1])+24)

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
''';p.write_text(t)
print('Aplicados objetos, comercios, examen/manual, auxilio y decoración.')
