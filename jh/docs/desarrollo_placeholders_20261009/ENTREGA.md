# Fondos y personajes provisionales · 9 octubre 2026

Gerardo pide trabajar por capas: probar el guion y los recorridos con rectángulos de colores que lleven el nombre, desarrollar después a los personajes y dejar el arte definitivo para el final.

## Uso

Desde la raíz de JH:

```bash
python3 tools/generar_placeholders.py
```

Para actualizar también la página local:

```bash
python3 tools/generar_placeholders.py --visor /home/gerardo/Desktop/Mapa-Ciudadela-borrador/placeholders
```

Si cambian los mapas, exportar primero los visores y volver a importar su catálogo:

```bash
python3 docs/continuacion_jugable_20261008/exportar_visores.py
python3 tools/generar_placeholders.py --catalogo /home/gerardo/Desktop/Mapa-Ciudadela-borrador/revision-datos.js --visor /home/gerardo/Desktop/Mapa-Ciudadela-borrador/placeholders
```

En JH: **F10 → Fondos y personajes provisionales**. La pantalla permite consultar lugares y reparto declarado; su botón activa o desactiva la presentación en la partida. El modo comienza apagado y se desactiva al cargar una partida. No altera conexiones, permisos de historia, horarios, inventario, progreso ni muertes. Las presencias de la página son un inventario de trabajo; el juego conserva sus condiciones reales de disponibilidad.

Página: <http://127.0.0.1:8765/mapa-borrador/placeholders/>. Conserva el recorrido del catálogo actual y permite añadir personajes a la vista sin cambiar el guion. También se accede desde las cuatro páginas anteriores con «Provisionales».

## Fichas y archivos

- Script: `tools/generar_placeholders.py`; requiere Pillow, ya instalado en esta PC.
- Fichas editables: `game/tools/placeholders/fichas.json`. Permite editar `nombre`, `color` (`#RRGGBB`), `nota`, y `nodos_extra` para probar un nuevo habitante en lugares existentes. Agregar un personaje a una ficha/visor no inventa sus diálogos ni lo incorpora a la historia.
- Catálogo conservado: `game/tools/placeholders/catalogo.json`; procede del exportador local de los mapas.
- Manifiesto de ejecución: `game/tools/placeholders/manifiesto.json`.
- PNG de trabajo: `game/images/dev_placeholders/`.
- Integración opcional: `game/99_dev_placeholders.rpy`; el botón de exploración consulta el marcador solo cuando el modo está activo. Las escenas conservan sus imágenes originales bajo un selector de presentación.

Generados: **190 fondos por nodo, 93 marcadores de personajes y 76 fondos para escenas nombradas**. Los personajes usan transparencia alrededor del rectángulo, con el mismo lienzo de 1024×1536 que los sprites base; los fondos miden 1280×720. Colores y nombres permanecen estables. Una nueva ejecución conserva las fichas editadas y no vuelve a escribir PNG sin cambios. Los archivos obsoletos inventariados por el generador se archivan bajo `game/tools/placeholders/anteriores/`.

Los PNG llevan el prefijo `dev_ph_` para evitar que el escaneo automático de Ren'Py los confunda con imágenes de historia. Se excluyen de las distribuciones junto con herramientas y manifiestos. No se reconstruyeron ni modificaron demos.

## Morwena

Gerardo aclara que el aspecto de humo es un defecto del recorte transparente de su sprite. Se retira la interpretación incorrecta de las fichas, la wiki y el marcador; no es un rasgo del personaje. La revisión del recorte conserva su diseño y el archivo anterior.

## Límites y continuidad

Esta entrega construye la capa de presentación provisional. No añade habitantes con personalidades inventadas ni convierte fichas antiguas en canon confirmado. Los servicios de ciudades posteriores siguen utilizando el guion actual, que aún necesita revisión.

La distribución del regreso a Aldenbrock todavía necesita conservar el orden del mapa inicial. Las demás observaciones de la revisión previa quedan registradas en `REVISION_PREVIA.md`. Tampoco se aplicó el feedback de testers pausado en `docs/FEEDBACK_DEMO_PENDIENTE_20261008.md`.

Comprobaciones de archivos: `VERIFICACION_ARCHIVOS.json`. La prueba aislada de Ren'Py se prepara con `qa/preparar_qa.py`; no ejecuta recorridos de campaña ni utiliza las guardadas habituales.
