from pathlib import Path
import hashlib,json,shutil
R=Path('/home/gerardo/Desktop/btm/jh');W=Path('/home/gerardo/Desktop/Braviestale-Wiki');O=R/'docs/revision_agentes_20261012'
series=[]
for f in ('QA_RESULTADOS.json','QA_COMPLEMENTARIA_RESULTADOS.json','QA_REINTENTOS_RESULTADOS.json','QA_PLAZA_RESULTADOS.json'):series+=json.loads((O/f).read_text())
final={}
aliases={'ladrones_final':'ladrones','ladrones_cierre_final':'ladrones_cierre','plaza_final':'plaza'}
for x in series:
 if x['grupo'] in ('ladrones_integracion','ladrones_cierre','plaza','plaza_final'):continue
 final[aliases.get(x['grupo'],x['grupo'])]=x
assert len(final)==19, list(final)
assert all(x['codigo']==0 and x['resultado'] for x in final.values()),[(k,x['codigo']) for k,x in final.items()]
assert all(x['resultado'].get('estado',x['resultado'].get('resultado','PASS')).startswith('PASS') for x in final.values())
before=json.loads((O/'JH_INICIO.json').read_text());changes=[]
for x in before:
 p=R/x['path']
 if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:changes.append(x['path'])
assert not changes,changes
qa=json.loads((O/'QA_REINTENTOS_SNAPSHOT.json').read_text());assert all(hashlib.sha256((R/'game'/p).read_bytes()).hexdigest()==h for p,h in qa.items())
(O/'RESULTADO_FINAL.json').write_text(json.dumps({'estado':'PASS','alcance':'11 y 12 octubre 2026','grupos':list(final),'pruebas':final,'codigo_jh_cambios':changes,'snapshot_actual_verificado':True,'iteraciones_anteriores_conservadas':True,'limites':['No recorrido completo de campaña ni todos los guardados históricos','Balance no ratificado','Ramas narrativas de batalla se abrevian en los arneses que así lo declaran','No compilación Windows/APK ni intervención en partida abierta']},ensure_ascii=False,indent=2))
text='''REVISIÓN DE TRABAJOS DEL 11 Y 12 OCTUBRE 2026 · JH

RESULTADO
Las diecinueve suites de regresión finales pasan con el código actual de JH; lint sin incidencias. No se encontró una regresión jugable atribuible a las integraciones recientes en el alcance probado. Los scripts/datos de game coinciden con el inventario tomado al abrir esta revisión: no se revirtió ni sobrescribió trabajo de otros agentes.

COMPARACIÓN
Se revisaron 27 registros de entrega/cierre de estos dos días. Las demos mantienen base anterior: el único script exclusivo de demo es su delimitador. La copia del disco es anterior; no contiene cambios de ayer/hoy por integrar. En wiki visual test, los tres scripts exclusivos son delimitador de demo y dos laboratorios; su cambio reciente en screens corresponde a WebP/controles de laboratorio. Las poses aprobadas (incluido Kael v7), espíritus y materiales de ritual ya están en JH y conservan las huellas de su entrega. No había una mejora reciente aprobada pendiente de traslado desde esas copias.
Los 142 fondos nuevos de ciudades y el interior de avión están íntegros y conservados en JH/escritorio como revisión. La integración de esos fondos y el requisito jugable de dos pilotos siguen pendientes; no se convirtieron muestras en arte activo sin revisión.

COMPROBACIONES NATIVAS
Magia, templos, Holy, Proteger/Disipar, estados, costes/turnos de combos, render, armas/botín/forja, daño físico, casino/teatro, catorce canciones V3, diez peleas por tanda, arcos/calendarios/día30, mochila, diálogos/Milo, encuentros, fauna norte/galerías, escolta Ren, diez goblins, dos ramas del trío, formación Dorian, diecisiete escenas de convivencia, Destigio/prueba Sombra/laboratorio, seis planes de ladrones, jefe/imitadores, plazos, F10 y bendición/despedida de Ralf compatibles con Holy tardío. Guardar/cargar representativo en las suites correspondientes.
Pruebas en una copia aislada, un proceso de RenPy cada vez, CPU limitada y nice19. No se usaron partidas del autor. No es un recorrido completo de campaña ni un balance aprobado; el arnés de Destigio simula sus fases finales, y las rutas de ladrones abrevian combates narrativos aunque incluyen un combate real de rey/imitadores.

DOCUMENTACIÓN Y FUENTES
Wiki actualizada al 12: elimina contradicciones de Holy/Disipar/templos/Sombra ya implementados; registra diecinueve combos, dieciséis armas, música V3 activa, casino/teatro, tandas, ladrones y 142 fondos. Conserva pendientes reales (balance, UI por Don, arte definitivo, emblemas y revisión de fondos/avión). Fuentes previas intactas; fuentes nuevas con SHA-256 y lector/buscador regenerado. El índice local incluye ahora las páginas vigentes de wiki, además de sus fuentes anteriores. La recopilación wiki_lore del 8 apunta a la wiki vigente.
Invisibilidad tiene comportamiento/icono y reutiliza provisionalmente Vuelo: dibujo exclusivo pendiente; no se produjo nuevo arte en esta revisión.

ARNÉSES ANTIGUOS
Conservados los intentos anteriores. Se reconciliaron expectativas de 14→16 armas y 38→39 estados (38 dibujos + alias Invisibilidad), despedida explícita del soldado, Holy de Wren por nivel y la preparación aislada de la prueba de ladrones (alias del combate real y controlador automático dentro del contexto F10). Sus fallos/esperas no se atribuyeron al juego ni se ocultaron. Los ajustes solo viven en herramientas/copias de QA.

LÍMITES Y ENTREGA
Demos, originales de arte/audio y partida abierta conservados. No se recompiló ni reinició el juego del autor. Reiniciar JH para cargar cambios recientes de otros agentes si seguía abierto desde antes.
Plaza: topología/carga y primer diálogo del soldado verificados; el controlador antiguo de clics se detuvo antes de completar esa suite. Sus intentos quedan como cobertura parcial, no PASS, y se conserva como pendiente de automatización. El retorno de conversaciones sí pasa en la suite de Milo/Rebeca.
Balance humano de post-game, rutas completas, precios/tandas, y Windows/APK nativos quedan para playtest. No se garantiza ausencia de cualquier bug fuera del alcance probado.
Evidencia: RESULTADO_FINAL.json, COMPARACION.json, INTEGRIDAD_RECURSOS.json, QA_*_SNAPSHOT.json, lint.log, qa/*, WIKI_VERIFICACION.json y respaldos antes/.
'''
(O/'ENTREGA.txt').write_text(text)
# Registro breve dentro de JH sin modificar las reglas del juego.
p=R/'AGENTS.md';p.write_text(p.read_text()+'''\n\n## Revisión conjunta del 11 y 12 octubre · 12 octubre 2026\n\nGerardo limita la revisión a trabajos de hoy y ayer. Diecinueve suites nativas del código actual y lint pasan en copia aislada de un solo worker, nice19. No se modifican scripts/datos jugables ni se sobrescriben cambios ajenos: las mejoras aprobadas del laboratorio ya estaban integradas; demos/disco conservan base anterior. Wiki actualizada, fuentes S130–S139 y lector/indexado locales sincronizados; fondos 142 y avión permanecen para revisión. Arneses antiguos reconciliados con equipo16, estado39/despedidas/Holy tardío/contextoF10. Originales y partidas conservados. Balance y recorrido completo no certificados. Entrega: [docs/revision_agentes_20261012/ENTREGA.txt](docs/revision_agentes_20261012/ENTREGA.txt).\n''')
records=json.loads((W/'fuentes/MANIFIESTO.json').read_text());assert max(int(x['id'][1:]) for x in records)==137
for sid,src,kind in [('S138',R/'AGENTS.md','instrucciones de JH actualizadas; incluye historia sustituida'),('S139',O/'ENTREGA.txt','revisión de integración y cobertura de pruebas')]:
 q=W/'fuentes'/(sid+src.suffix);assert not q.exists();shutil.copy2(src,q);records.append({'id':sid,'copia':str(q.relative_to(W)),'original':str(src),'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'tipo':kind})
(W/'fuentes/MANIFIESTO.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
p=W/'fuentes.md';p.write_text(p.read_text().replace('\n[Volver al índice]', '\n| [S138](fuentes/S138.md) | JH/AGENTS.md actualizado | Instrucciones y registro actual; apartados antiguos conservan condición histórica |\n| [S139](fuentes/S139.txt) | JH/docs/revision_agentes_20261012/ENTREGA.txt | Revisión y pruebas del conjunto |\n\n[Volver al índice]'))
(W/'revision-reciente.md').write_text('''# Revisión del trabajo del 11 y 12 de octubre

Las diecinueve suites de regresión finales y el lint pasan con el código actual de JH. No se detectó una regresión jugable de las integraciones recientes en el alcance probado. Las demos y la copia del disco conservan una base anterior; las mejoras aprobadas del laboratorio visual ya están integradas en JH.

La wiki recoge el estado actual: Holy/Disipar/templos, combos, música V3, armas, casino y teatro, tandas y ladrones. Las fuentes anteriores permanecen intactas. Los 142 fondos de ciudades y la imagen del avión están conservados para revisión, pendientes de integración.

Las pruebas cubren comportamiento, costes, turnos, render, rutas representativas y guardar/cargar en una copia aislada. No son un recorrido completo de campaña ni certifican balance o todos los guardados antiguos. Los intentos con arneses anteriores se conservan y sus expectativas fueron reconciliadas con las reglas vigentes; no provocaron modificaciones del código del juego.

[Informe de revisión](fuentes/S139.txt) · [Estado actual](estado-implementacion.md) · [Pendientes](pendientes.md) · [Volver al índice](README.md)
''')
print('PASS: diecinueve suites; entrega y wiki registradas.')
