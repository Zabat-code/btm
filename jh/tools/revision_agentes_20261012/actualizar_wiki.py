from pathlib import Path
import hashlib,json,shutil,re,markdown
R=Path('/home/gerardo/Desktop/btm/jh');W=Path('/home/gerardo/Desktop/Braviestale-Wiki');O=R/'docs/revision_agentes_20261012';B=O/'antes/wiki';B.mkdir(parents=True,exist_ok=True)
updates={}
updates['estado-implementacion.md']='''# Estado del juego y del archivo

Actualizado el 12 de octubre de 2026 con las entregas del 11 y 12. JH es el proyecto de desarrollo; las demos conservan su edición independiente hasta el hospital. Modificar JH no recompila esos paquetes.

| Área | Estado actual en JH |
| --- | --- |
| Plaza, Avenida y Ruk | Plaza y Avenida separadas, horarios restaurados y Ruk civil propio |
| Diálogos y mochila | Cuerpo continuo detrás del texto, temas con despedida y Grupo permanece abierto |
| Encuentros y convivencia | Encuentros locales y diecisiete escenas de convivencia, con disponibilidad y condiciones |
| Dorian y Destigio | Formación de cuatro días; revisión de voz, prueba de Sombra y diario personal de Ysolda aplicada |
| Norte, galerías y dragón | Fauna táctica; galerías 12/14/16/18 y dragón en cámara 5 después del rescate de Dorian |
| Ren, goblins y trío | Escolta con ramas, diez bajas de goblins y dos desenlaces del trío |
| Magia y templos | Disipar ambos signos, Proteger, debilitamientos, espíritus/dioses, especiales de Kael y Sombra conectada |
| Holy | Wren por nivel 56 provisional; Kael/Luz por su prueba. Accesos antiguos aprendidos se conservan |
| Combos | Diecinueve técnicas: seis dobles de Kael, cinco triples, Unión y siete dobles heredados |
| Estados visuales | Treinta y ocho dibujos a los pies; Invisibilidad usa provisionalmente el icono de Vuelo |
| Música | Catorce canciones V3 activas, con prioridad de combate/viajes/puente y lluvia de Karmilla conservada |
| Armas | Dieciséis piezas, botín, tiendas, selector de forja y equipo para activos y reservas con aumento de ATQ |
| Tandas | Una por diez peleas y una por avance nuevo de arco; aplicación al volver a explorar, prueba de balance |
| Casino y teatro | Cuatro juegos; música, ocho chistes, audición ficticia y poesía de Mira |
| Ladrones y piratas | Rehén, planes, plazo, jefe e imitadores, encuentros marítimos y casa obtenible |
| UI de combate por Don | Sigue siendo un prototipo separado de la interfaz activa |
| Nuevos fondos de ciudades | 109 fondos de día/interiores y 33 nocturnos, 142 vigentes; revisión e integración pendientes |
| Avión interior nuevo | Imagen conservada en JH y escritorio para revisión; dos puestos y literas, sin integración ni requisito jugable de dos pilotos |

El repertorio y el comportamiento están implementados; el balance de campaña, post-game, economía y tandas sigue provisional. Las pruebas de entrega son acotadas: no certifican toda la campaña ni todos los guardados antiguos. [Acuerdos de magia](magia-acuerdos.md) detalla diferencias entre funcionalidad y balance.

## Copias y fuentes

Las demos y la copia del disco tienen código anterior. El laboratorio visual contiene controles de prueba y recursos aprobados que ya se trasladaron a JH mediante la entrega de rituales. Los límites de demo y los arneses del laboratorio permanecen en sus proyectos propios. Las muestras de ciudades y avión esperan revisión del autor.

La wiki conserva fuentes numeradas con SHA-256; las decisiones sustituidas permanecen como historia. Los originales y registros de archivo conservan su procedencia. [Limpieza y ubicación](archivo.md).

[Revisión reciente](revision-reciente.md) · [Fuentes](fuentes.md) · [Volver al índice](README.md)
'''
p=(W/'pendientes.md').read_text();p=p[p.index('# Decisiones y revisiones pendientes'):];p=p[:p.index('\n\n## Decisiones posteriores al análisis de magia')]
p=p.replace('- Aplicar o revisar el combo físico Kael y Dorian, afinidad por batalla y pérdida en reserva.','- Revisar balance de los diecinueve combos. El doble físico Kael/Dorian ya está aplicado; afinidad por batalla y pérdida en reserva requieren confirmar regla e intervalo.')
p=p.replace('- Revisar e integrar fondos nuevos, producir noche donde corresponde y mantener identidad regional.','- Revisar e integrar los 142 fondos de ciudades ya producidos: 109 día/interiores y 33 noches. Revisar materiales de Extenia, futurismo de Quazelia y misticismo de Slevferia. El interior de avión con dos puestos/literas sigue como muestra; requisito jugable de dos pilotos pendiente.')
p=p.replace('[Volver al índice](README.md)','''## Magia, equipos y actividades

- Balance de dioses verdaderos, defensas extremas y desgaste de toda la campaña. Espíritus, dioses contenidos y verdaderos ya tienen selección/repertorios distintos; diseños divinos originales siguen pendientes.
- Confirmar nivel definitivo de Holy de Wren (56 provisional), nombres de especiales distintas de Holy y presentación de fases de Sombra. La especial Kael/Luz, Disipar ambos signos y acceso Sombra exclusivo de ese Don ya están aplicados.
- Compañero/recompensa de Kael sigue fuera del alcance, sin eliminar contenido existente.
- Aclarar tres acciones frente a tres rondas y reglas generales de probabilidad. Proteger y debilitamientos actuales ya ejecutan los acuerdos provisionales.
- Playtest de precios/ATQ, copias equipadas, botín y recetas de armas; reliquias finales de maestría siguen referencias.
- Revisar coste de tandas, apuestas, audición y planes/plazo de ladrones en una partida normal. Arte propio de teatro/ladrones y dibujo exclusivo de Invisibilidad pendientes.

[Revisión reciente](revision-reciente.md) · [Volver al índice](README.md)''')
updates['pendientes.md']=p
p=(W/'combate-magia.md').read_text();p=p[p.index('# Combate magia y armas'):]
p=p.replace('el nivel exacto no está fijado','el nivel exacto canónico no está fijado; el código usa 56 provisional').replace('## Implementación documentada al 11 de octubre','## Implementación al 12 de octubre')
p=p.replace('El ejecutor vigente de Disipar elimina beneficios e interrumpe la preparación marcada como rep_carga. El canon posterior exige eliminar TODOS los estados positivos y negativos, sin límite; esa corrección aún no está aplicada.','Disipar elimina todos los estados positivos y negativos sin límite e interrumpe la preparación marcada como rep_carga. Proteger reduce a la mitad el daño recibido y no duplica la reducción al coexistir con Defender; el caso especial conserva la regla acordada 50→30. [Implementación y límites](magia-acuerdos.md).')
p=p.replace('La mochila tiene pestaña Armas para activos, reservas y Wren temporal, con copias reales y bonos de botín o forja. No se añadieron armaduras. El equipo nuevo participa en la regla de pérdida durante el naufragio.','La mochila equipa activos, reservas y Wren temporal con copias reales. Hay dieciséis piezas distribuidas en botín, tiendas y forja; las piezas aparecen antes de las familias genéricas y muestran el ATQ previsto. El poder físico propio se suma a sus atributos y aumenta el daño de los compañeros, también con arco. La forja permite elegir receta. Las ventas protegen armas equipadas y el naufragio mantiene la pérdida narrativa. No se añadieron armaduras. [Entrega](fuentes/S134.txt).')
p=p.replace('El código actual no entrega Holy a Kael; Wren la aprende por visita porque init 965 sustituye el nivel 56 de init 920 por 1. Ambas discrepancias quedan pendientes de implementación.','El código vigente entrega Holy a Kael/Luz al vencer su prueba. Wren la aprende por nivel 56 provisional; se conserva el acceso legado de guardadas que ya la aprendieron por visita.')
updates['combate-magia.md']=p
p=(W/'espiritus-templos.md').read_text();p=p[p.index('# Espíritus de los templos'):]
p=p.replace('el nivel exacto queda por definir','el nivel canónico exacto queda por definir; implementación provisional al nivel 56')
a=p.index('Don elemental cuesta provisionalmente');z=p.index('\n\n## Decisiones de Wren',a)
p=p[:a]+'''Don elemental conserva coste provisional de 35 PM, salvo el apoyo de Wren: 24 PM, daño leve a hasta dos primeros rivales vivos y curación de su equipo vivo. Holy de Wren cuesta 30 PM y se aprende por nivel 56 provisional. Kael/Luz obtiene Holy al vencer su prueba. Las guardadas que ya aprendieron Holy antes conservan ese acceso. Sombra mantiene su efecto frente a enemigos comunes y daño frente a jefes, respetando inmunidades, anulación y absorción. Las animaciones permiten ritmo completo, rápido o instantáneo. [Reglas aplicadas](magia-acuerdos.md).'''+p[z:]
a=p.index('## Canon y código actual');z=p.index('\n\n## Fuentes',a)
p=p[:a]+'''## Canon y código actual

Los templos y diarios eligen espíritu, dios contenido si coincide el Don de Kael o dios verdadero tras Destigio. Se conserva nivel mínimo 50 de entrada. La victoria de Kael concede su especial: Holy en Luz; los otros nombres y parámetros son provisionales. El dios verdadero accede al catálogo elemental actualmente disponible, con carga anunciada, apoyo y otras magias. Repertorios divinos originales y balance post-game quedan pendientes; el dibujo del espíritu sigue siendo representación provisional de los dioses.

En el Continente Perdido, Kael Sombra está conectado al recorrido solo con Don de Sombra, nivel 50 y prueba no ganada. No ocurre con los otros Dones. Disipar elimina ambos signos de estados y cancela cargas; estas reglas ya están implementadas. [Entrega vigente](magia-acuerdos.md).'''+p[z:]
updates['espiritus-templos.md']=p
p=(W/'arte-regional.md').read_text().replace('El registro de ciudades contiene 79 fondos de día o interiores constantes guardados en JH. Siguen sin integrarse al recorrido activo; las variantes nocturnas restantes y su revisión están pendientes. La producción de imágenes se detuvo por la última indicación del autor. Esta consolidación no produce ni sustituye imágenes.','El registro de ciudades contiene 109 fondos de día/interiores y 33 variantes nocturnas: 142 imágenes vigentes para 109 ubicaciones (90 existentes y 19 propuestas), más ocho versiones anteriores conservadas. La galería del escritorio y JH conservan esas imágenes para revisión; su integración al recorrido activo está pendiente. Extenia requiere revisar materiales con inspiración estadounidense; Quazelia debe ser futurista y Slevferia mística. [Entrega](fuentes/S136.txt).\n\nEl interior de avión de Quazelia con dos puestos de pilotaje y literas está generado y conservado en JH y escritorio, como muestra para revisión. No establece capacidad definitiva ni requisito jugable de dos pilotos. [Ficha](fuentes/S137.json).')
updates['arte-regional.md']=p
p=(W/'interfaz-audio.md').read_text();p=p.replace('## Fuentes','''## Música y estados activos

Catorce temas V3 están activos en JH para ciudades, cuevas, secta, continente final, viajes, Dragón de la Falla y fases finales de Miasma. Las 81 pistas anteriores y versiones V1/V2 permanecen conservadas. El reproductor distingue la versión aplicada. No se integraron nuevos SFX ni ambientes por este permiso. [Entrega](fuentes/S131.txt).

Treinta y ocho iconos de estados aparecen a los pies de aliados/enemigos vivos, sin números ni texto; desaparecen durante rituales, ataques, reacciones y combos. Invisibilidad del rey de los ladrones añade un estado positivo y reutiliza provisionalmente el dibujo de Vuelo; su icono exclusivo queda pendiente.

## Fuentes''');updates['interfaz-audio.md']=p
p=(W/'tiempo-viajes.md').read_text();p=p.replace('## Avión','''## Tandas por actividad

Prueba vigente: una tanda cada diez peleas terminadas y una por cada avance nuevo completado de arco. Una formación cuenta como una pelea; victoria, derrota y retirada se registran una vez. La audición ficticia no cuenta. El resto persiste al dormir y cargar.

El coste se aplica al volver a explorar, después de los textos; se aplaza durante el rescate del asalto. Repetir temas, cancelar o abrir la mochila no cobra. Etapas, escenas y flags de un mismo avance se deduplican; las actividades que ya consumían tiempo conservan su coste. Los dos tipos de tandas son independientes. El calendario global y el de Ciudadela se concilian sin duplicar descanso/espera ni cargos retroactivos. Balance provisional. [Entrega](fuentes/S133.txt).

## Avión''')
p=p.replace('Sin Theron, Kael puede pilotar.','Sin Theron, Kael puede pilotar en el código actual. La petición visual posterior exige dos puestos de pilotaje y espacio para dormir; la muestra está hecha, pero el requisito jugable de dos personas sigue pendiente de integración.')
updates['tiempo-viajes.md']=p
p=(W/'decisiones-sustituidas.md').read_text().replace('Wren aprende Holy mucho más adelante por nivel; nivel exacto no fijado | Aclaración canónica S127; el código aún usa visita','Wren aprende Holy por nivel tardío; 56 provisional en JH | Aclaración S127 y aplicación S128')
p+='''\n## Estados documentales sustituidos el 12 de octubre

Las notas que describían Disipar solo positivo, Holy de Kael ausente, Holy de Wren por visita, prueba de Sombra sin acceso y templos sin selección post-game quedaron sustituidas por la entrega S128. El doble Kael/Dorian pendiente quedó sustituido por S129. Las cifras de 79 fondos y noches incompletas correspondían a una producción anterior: la entrega actual tiene 142 imágenes, aún pendientes de revisión e integración. Las músicas V3 pasaron de maqueta a activas por autorización posterior. Los textos originales se conservan en las fuentes numeradas.\n''';updates['decisiones-sustituidas.md']=p
updates['README.md']=(W/'README.md').read_text().replace('Canon consolidado al 11 de octubre de 2026','Canon consolidado al 12 de octubre de 2026').replace('- [Estado del juego y del archivo](estado-implementacion.md)','- [Estado del juego y del archivo](estado-implementacion.md)\n- [Revisión del trabajo del 11 y 12](revision-reciente.md)')
# Antes de modificar, comprobar las páginas frente al respaldo tomado al abrir la revisión.
for name in updates:
 old=B/name
 if old.exists():assert old.read_bytes()==(W/name).read_bytes(), 'Cambio concurrente: '+name
for name,text in updates.items():
 if not (B/name).exists():shutil.copy2(W/name,B/name)
 (W/name).write_text(text.rstrip()+'\n')
manifest=W/'fuentes/MANIFIESTO.json';shutil.copy2(manifest,B/'FUENTES_MANIFIESTO.json')
records=json.loads(manifest.read_text());assert max(int(x['id'][1:]) for x in records)==129
sources=[('S130',O/'DECISIONES_AUTOR.txt','autorización y alcance de revisión'),('S131',R/'docs/audio_ampliacion_20261011/integracion_20261012/ENTREGA.txt','entrega de implementación'),('S132',R/'docs/ocio_20261012/ENTREGA.txt','entrega de implementación'),('S133',R/'docs/tandas_20261012/ENTREGA.txt','entrega de implementación'),('S134',R/'docs/armas_accesibles_20261012/ENTREGA.txt','entrega de implementación'),('S135',R/'docs/ladrones_jugables_20261012/ENTREGA.txt','entrega de implementación'),('S136',R/'docs/arte/ciudades_20261011/ENTREGA.txt','arte para revisión no integrado'),('S137',R/'docs/arte/avion_20261011_190938/FICHA_Y_PROMPT.json','arte para revisión no integrado')]
for sid,src,kind in sources:
 q=W/'fuentes'/(sid+src.suffix);assert not q.exists();shutil.copy2(src,q)
 records.append({'id':sid,'copia':str(q.relative_to(W)),'original':str(src),'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'tipo':kind})
manifest.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
f=(W/'fuentes.md').read_text()+'\n## Entregas y revisión del 12 de octubre\n\n| Fuente | Procedencia | Estado |\n| --- | --- | --- |\n'
for sid,src,kind in sources:f+='| ['+sid+'](fuentes/'+sid+src.suffix+') | '+str(src.relative_to(R))+' | '+kind+' |\n'
(W/'fuentes.md').write_text(f)
# El lector conserva su plantilla y se sincroniza con las páginas locales editables.
pages=[];targets=[q.name for q in W.glob('*.md')]
for q in [W/'README.md']+sorted(q for q in W.glob('*.md') if q.name!='README.md'):
 text=q.read_text();body=markdown.markdown(text,extensions=['tables','fenced_code'])
 for target in targets:body=body.replace('href="'+target+'"','href="#'+Path(target).stem+'"')
 pages.append(dict(id=q.stem,title=next((l.lstrip('# ') for l in text.splitlines() if l.startswith('# ')),q.stem),text=text,body=body))
t=(W/'index.html').read_text();a=t.index('const pages=')+len('const pages=');z=t.index(';const links=',a);t=t[:a]+json.dumps(pages,ensure_ascii=False).replace('</','<\\/')+t[z:];t=t.replace('11 octubre 2026','12 octubre 2026');(W/'index.html').write_text(t)
(O/'WIKI_CAMBIOS.json').write_text(json.dumps({'paginas':list(updates),'fuentes':[sid for sid,_,_ in sources]},ensure_ascii=False,indent=2))
print('Actualizadas',len(updates),'páginas y',len(sources),'fuentes. Lector regenerado.')
