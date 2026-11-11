# Forjas Bram–Thrain · encargo y estado real

## Confirmado / autorizado
Unificar libertad de comercio con la aldea; Thrain con oficio útil, consejo sobre equipo/progresión; ampliar consejo/ayuda y colaboración Bram–Kael sin anticipar sólo a Ysolda. Bram y Thrain NO eran amigos previos. Nuevas escenas no deben duplicar cumpleaños/arma inicial, flor de Diara, sótano o decisión de herrero real.

## Aplicado: comercio y panel compartido
Thrain abre el selector de materiales ya usado por Bram, mediante el diff mínimo en31. Compra sigue usando el mismo motor para ambos. Venta individual, cancelación libre, copia equipada protegida y venta de sobrantes. El defecto previo del vendedor compartido dejaba vender la última arma equipada; backend y botón se corrigen juntos. Stock regional, precios/descuentos, seis familias y progresión no se modifican.

Panel heredado ampliado de255 a440 y viewport112 a295: cinco filas completas y desplazamiento hasta el final sin compras/ventas. Se conserva el marco/estilo del juego, no una UI genérica. Leyendas EN completas para48 IDs principales distintos y81 principales/materiales; no nombres híbridos por sustitución parcial. Los60 escalones de familia incluyen IDs repetidos: no inventar60 armas únicas a partir de esos slots.

## Evidencia
Baseline nativo negativo antes de parche. Seis unitarias de funciones reales extraídas, lint0 con advertencias heredadas, ES/EN finales:18 acciones NPC,36 elecciones,2 guardadas/cargas dentro del comercio sin compra duplicada. Botones sin oro/tope10/equipo protegido deshabilitados de verdad; venta vacía/cancelar operativos. Matrices de stock por región y niveles1/4/13/30 iguales al baseline. Archivo31 por hunk y79 por bloques únicos, no copia completa sobre trabajo concurrente. Código instalado igual por hash al probado en staging. Sin reiniciar partida visible.

## Sigue pendiente: NO declarar todo A25 terminado
Inspección/consejo útil de Thrain y nuevas escenas familiares de Bram con condiciones, traducción, memoria y acceso real. No se certifica campaña completa, todos los saves publicados, balance global o arte aceptado. Cadenas heredadas de HUD/notificaciones generales pueden usar traducciones previas; esta intervención no equivale a localización total de todo el juego.

Evidencia: `A25-forja-bram/APLICACION-COMERCIO.json` en raíz de coordinación.


## Actualización A25b · ya aplicado, no sólo encargo

Se integraron tres escenas Bram–protagonista adaptadas a aldea/refugio/forja, sin repetir la flor/arma/sótano/candidatura real. Una tanda cada una, sin recompensa material/afinidad y con memoria guardable; cancelar no gasta. El comentario sobre el sótano exige `bram_sotano_completado`. No se fabrica muerte de Bram ni se fuerza pareja. Es guion de implementación revisable, no hechos históricos adicionales ratificados.

Thrain ahora aporta inspección del equipo de protagonistas presentes: ATQ actual y preview de opción compatible, precio real con carisma y siguiente apertura del surtido según la misma política regional. No presume desgaste, no cobra reparaciones ni equipa/compra automáticamente. Se puede saltar al mostrador real y volver sin comprar. No teletransporta reservas.

Evidencia: 8 puras/lint0; ES/EN14 acciones NPC,44 menús y2 cargas reales. Cada línea escrita de las tres escenas se comprobó en pantalla; se corrigió un fallo por el deduplicador de saludos. Regresión de comercio ES/EN pasó después de insertar opciones. Fuente instalada igual por hash a la probada. `A25b-oficio-familia/APLICACION.json`. No se certifica campaña completa, todos los saves o las futuras ramas de amnesia/final todavía no integradas. El estado pendiente del apartado anterior queda superado sólo para este primer bloque funcional y sus tres escenas; el enriquecimiento global continúa con A26 y propuestas01–12.
