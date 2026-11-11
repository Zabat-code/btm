# Guardias y arte aprobado · 2026-10-31

## Guardias de Ciudadela

Se conservan los IDs, diálogos y estados existentes. La presentación normal muestra como máximo un guardia del grupo por nodo/BG y tanda, también en el menú de personas adicionales.

- Entrada del Coliseo: rubio alto.
- Norte: morena y corpulento, con relevos deterministas por día/tanda.
- Sur: genérico y mujer, con los mismos relevos estables.
- Otros puestos: genérico como respaldo; no repetir al rubio dentro y fuera del Coliseo.
- Salir y volver al mismo puesto durante una tanda no cambia su aspecto.
- El soldado de Aldenbrock y las imágenes de combate no se reemplazan globalmente.
- Los marcadores F10 siguen disponibles.

El módulo `guardias_plan.py` contiene la política pura; `99_guardias_ciudadela_20261031.rpy` adapta presentación y reparto. La pantalla de nodos solicita la variante sin modificar el ID de conversación. La descripción de la captura de Ren se ajusta a un guardia, sin cambiar decisiones o recompensas.

## Tres religiosos aprobados para usar ahora

La lámina autorizada se separó sin modificar su original:

- Águeda (`vec_bal_toria`), devota de `templo_ballenar`: mujer de cabello corto rizado.
- Benito (`vec_bal_calen`), cuidador del mismo templo: hombre corpulento.
- Fabiola (`vec_lum_aneth`), cuidadora del campanario de `lum_templo`: mujer de trenza rojiza.

Se sustituyen exclusivamente sus marcadores. No se reemplaza a Nerea, al sacerdote de Ciudadela ni a protagonistas. Nombres, oficio, diálogos, historias y requisitos se conservan. El autor aceptó el acabado actual y pospuso su pulido; no se declara que sea idéntico al de Kael y Mira.

## Verificación y límites

Pruebas puras de política; recorridos nativos aislados ES/EN con comprobaciones de nodo/día/tanda, botones reales de los cinco guardias y tres religiosos, y guardado/carga. Las capturas muestran el arte en los escenarios del juego. No equivale a recorrer toda la campaña ni a verificar su balance.

El ensayo adicional con las pruebas históricas completas de Ren/Leandro no acabó dentro del límite de tiempo; no se anuncia como aprobado. Las expectativas antiguas de dos guardias se actualizan a uno. El lint termina con código 0 pero conserva avisos, incluidas prioridades de init altas necesarias para instalar después de los adaptadores existentes.

Las ideas de recetas, eventos, ropa de dormir y ampliación de base se registran aparte en la documentación de Hermes; esta integración no las implementa.
