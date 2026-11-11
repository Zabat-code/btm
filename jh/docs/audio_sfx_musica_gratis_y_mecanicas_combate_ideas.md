# Braviestale — Música/SFX gratis y notas de mecánicas de combate

Documento de referencia (ideas + recursos). No sustituye decisiones de diseño final ni licencias específicas: **verifica la licencia de cada pista/asset antes de incluirlo en una build distribuible**.

## 1) Cómo usar audio gratis sin riesgo

- **Guarda evidencia:** crea `CREDITS.md` o `CREDITS.txt` con `título`, `autor`, `URL`, `licencia`, `fecha de descarga`, `cambios aplicados` (recorte, loop, normalización, mezcla).
- **Formato recomendado en Ren'Py:** OGG Vorbis para música/loops; WAV/OGG para SFX según calidad/tamaño. Normaliza volumen (evita clipping) y prueba loops sin clics.
- **Preferencia de licencia:** `CC0` / dominio público = menor fricción. `CC-BY` = usable normalmente, pero exige atribución clara. `CC-BY-SA`, `NC`, `ND`, licencias personalizadas o “gratis para uso no comercial” pueden bloquear release comercial; **no asumir**.
- **IA generativa “gratis”:** antes de usarla, confirma (1) permiso de uso comercial/distribución, (2) si puedes sublicenciar en el juego, (3) restricciones sobre contenido generado, (4) si la plataforma reclama derechos. Si hay ambigüedad, prioriza CC0 o composición propia.
- **Integración actual del proyecto:** revisar `game/00_audio.rpy` y `game/76_audio_regiones_v3.rpy` (`audio_sync_world()`, temas por zona/combate/jefe). Nombra assets por contexto: `mus_pueblo`, `mus_bosque`, `mus_templo`, `mus_batalla`, `mus_jefe`, `sfx_hit_*`, `sfx_magic_*`, `ui_*`.

## 2) Dominios y páginas útiles para música

| Dominio / página | Tipo | Qué buscar | Licencia / notas |
|---|---|---|---|
| https://pixabay.com/music/ | Música | loops de aventura, pueblo, mazmorra, combate ligero, tensión | Muchas pistas permiten uso sin pago; **revisar términos/licencia por pista** y cambios recientes de Pixabay. |
| https://opengameart.org/art-search-advanced?keys=&field_art_type_tid%5B%5D=12 | Música (juegos) | RPG, fantasy, dungeon, boss, town, ambient | Filtrar por licencia (`CC0`, `CC-BY`, `GPL` etc.). **Evitar licencias incompatibles** con tu distribución. |
| https://freepd.com/ | Música | dominio público, categorías por mood | Material en dominio público según el sitio; **confirmar ficha específica**. Útil para prototipos y base tonal. |
| https://freemusicarchive.org/ | Música | ambient, classical, chiptune, cinematic | Cada pista tiene licencia distinta; **filtrar por licencias que permitan tu uso**. |
| https://commons.wikimedia.org/wiki/Category:Audio_files | Música/SFX/voz | grabaciones, fanfarrias, piezas clásicas, sonidos | Licencias variadas; revisar archivo individual. Bueno para piezas clásicas/dominio público con procedencia clara. |
| https://musopen.org/music/ | Música clásica (grabaciones/partituras) | piezas clásicas grabadas, referencias | Distinguir **grabación** vs **composición**; ambas pueden tener condiciones distintas. |
| https://incompetech.com/music/royalty-free/music.html | Música (Kevin MacLeod) | temas por género/mood | Históricamente requiere atribución según licencia indicada; **verificar licencia actual por pista**. |
| https://soundimage.org/ | Música/SFX | loops, tracks por categoría | Revisar licencia/atribución exacta en el sitio; útil para maquetas. |
| https://www.playonloop.com/ | Música loops | loops de juego | Tiene material gratis con condiciones y opciones de pago; **verificar qué requiere atribución/licencia**. |
| https://modarchive.org/ | Música tracker (MOD/XM/IT/S3M) | chiptune/tracker fantasy | Licencias por autor/archivo; puede requerir conversión a OGG. **Verificar permiso de uso/redistribución**. |

## 3) Dominios y páginas útiles para SFX / UI / ambientes

| Dominio / página | Tipo | Qué buscar | Licencia / notas |
|---|---|---|---|
| https://freesound.org/ | SFX, ambientes, foley | golpes, magia, UI, pasos, viento, fuego, monstruos | Filtrar por `CC0`; otras licencias pueden requerir atribución. **Revisar calidad, sample rate y licencia por archivo**. |
| https://opengameart.org/art-search-advanced?keys=&field_art_type_tid%5B%5D=13 | SFX (juegos) | RPG UI, hits, spells, monsters | Igual que música: filtrar licencia cuidadosamente. |
| https://pixabay.com/sound-effects/ | SFX | UI, whoosh, impacto, ambiente | Revisar licencia/términos por efecto. |
| https://mixkit.co/free-sound-effects/ | SFX | UI, transición, impacto | Licencia propia del sitio; **leer términos antes de uso comercial**. |
| https://sonniss.com/gameaudiogdc/ | Packs SFX (GDC bundles) | bibliotecas grandes de foley/ambientes | Bundles gratuitos publicados por Sonniss; **revisar licencia incluida en cada pack**. Excelente para empezar biblioteca base. |
| https://www.zapsplat.com/ | SFX | foley, UI, criaturas | Cuenta/atribución según plan/términos; **confirmar condiciones actuales**. |
| https://kenney.nl/assets/category:Audio | SFX/UI audio (assets de juego) | UI, impactos, jingles | Kenney suele publicar assets muy permisivos; **verificar licencia del pack descargado**. |
| https://bleeoop.itch.io/interface-bleeps | UI bleeps | sonidos de interfaz | Revisar licencia en la página del asset. |
| https://sfbgames.itch.io/chiptone | Herramienta (genera SFX) | crear SFX propios (retro/UI/magia/golpe) | Generas tus propios sonidos; útil para estilo consistente y sin dependencia de licencias de terceros. |
| https://sfxr.me/ / Bfxr (búsqueda) | Herramienta (genera SFX) | explosiones, golpes, pickups, UI | Generación procedural; exporta WAV. Buena opción rápida para placeholders definitivos. |

## 4) Herramientas gratis para componer/producir

| Herramienta | Uso | Nota |
|---|---|---|
| https://lmms.io/ | DAW libre | Composición, loops, MIDI, mezcla básica. |
| https://www.audacityteam.org/ | Edición audio | Recorte, fade in/out, normalización, reducción simple de ruido, export. |
| https://ardour.org/ | DAW | Flujo más avanzado; el código es libre (ver opciones de distribución/instalación). |
| https://musescore.org/ | Notación/MIDI | Bocetar temas, exportar MIDI y renderizar con soundfonts libres. |
| https://sfz.tools/sfizz/ | Reproductor SFZ | Usar soundfonts/SFZ libres en producción. |
| https://www.reaper.fm/ | DAW (licencia evaluación económica) | No es libre/gratis ilimitado en sentido estricto; evaluar solo si aceptas su licencia. |

## 5) Mapa de necesidades de audio (sugerido para Braviestale)

| Contexto | Pista/SFX | Prioridad | Estado sugerido |
|---|---|---|---|
| Menú principal | tema corto loop | Alta | Placeholder CC0 / composición simple |
| Exploración pueblo | loop tranquilo día/tarde/noche | Alta | Variantes por franja si ya existe lógica de tiempo |
| Bosque/sendero | ambient + loop tensión suave | Alta | Reutilizable con variaciones |
| Templo | loop sagrado/etéreo | Media | Relacionar con Dones/Luz |
| Combate normal | loop energético corto | Alta | Debe cortar bien al loop |
| Jefe | loop intenso | Alta | Entrada clara |
| Victoria/derrota | jingle corto | Media | 2-4 s |
| UI | cursor, confirmar, cancelar, abrir/cerrar menú | Media | Consistencia sonora |
| Ataque físico | swing + impacto por familia de arma | Media | Reusar `audio_weapon_attack/hit` |
| Magia | casteo + impacto elemental | Media | 6 elementos + genérico |
| Estados | veneno, hielo, quemadura, cura, revive, buff/debuff | Baja/Media | Sutileza > saturación |

## 6) Ideas de mecánicas de combate (ajustadas a tus comentarios)

### 6.1 Defender → turno siguiente en la mitad de tiempo (ventana estratégica)
**Idea:** `Defender` deja de ser solo “menos daño ahora + turno normal”. En CTB, aplica un modificador temporal que reduce a **50%** el tiempo/coste hasta el próximo turno del defensor (o adelanta su siguiente acción equivalente). **No hay contraataque automático**: el beneficio es volver antes al turno y decidir manualmente (atacar, curar, usar objeto, sinergia, huir, etc.).

**Efecto buscado:** añade estrategia y ritmo sin alargar batallas. Defender pasa a ser una decisión táctica (mitigar ahora para actuar antes después), no una animación de respuesta automática.

**Implementación posible (CTB actual):**
- Al defender: marcar estado `postura_defensiva` / `turno_acelerado` con duración de 1 ciclo o hasta el próximo turno propio.
- En `consumir_turno`/cálculo CTB: si tiene la marca, usar `CTB_ACTION_COST['defender'] * 0.5` como avance o aplicar multiplicador 0.5 al delay post-defensa; consumir la marca al ejecutar el siguiente turno.
- Sin comando de contraataque automático. La “ventana” es el adelanto en la barra/orden CTB.
- Riesgo: evitar bucles con AGI/Prisa. Poner tope mínimo de CTB y que la reducción no sea acumulable.

### 6.2 Posiciones (3): frente / medio / retaguardia con peso lógico
**Idea aceptada/base:**
- **Medio:** sin bono ni penalización (posición neutra).
- **Frente:** `+10%` ataque (físico y mágico) y `-10%` defensa (física y mágica).
- **Retaguardia:** `+10%` defensa (física y mágica) y `-10%` ataque (físico y mágico).

**Notas de diseño:**
- “Defensa y ataque mágico” incluidos: afecta `atk` efectivo y/o cálculo de daño físico; afecta `mag`/potencia o mitigación mágica (`mdef`) según dónde apliques el modificador. Definir una regla única para evitar doble conteo.
- Sable no usa magia: el bono/penalización de ataque mágico existe en fórmula, pero su impacto práctico depende de sus acciones; no rompe nada.
- Interacción con armas: `proyectil` podría ignorar parte de penalización en retaguardia (opcional futuro), pero primero implementar la regla simple 3 posiciones.

**Implementación posible:**
- Añadir `formacion` por héroe: `frente|medio|retaguardia`.
- Hook en cálculo de daño infligido/recibido (`calcular_dano`, `dano_magico`, mitigación).
- UI: mostrar posición en panel de grupo/combate; permitir cambiar formación fuera de combate (o acción “Cambiar” ya existente).

### 6.3 Sinergias por estado + arma (en vez de rueda de daño elemental)
Tu observación es correcta: una “rueda elemental clásica” choca con restricciones actuales (Sombra dependiente del protagonista, 3 miembros activos, Sable sin magia, elementos repetidos). La alternativa más dinámica es **Técnica/Combo elemental-físico** estilo afinidad por condición:

| Estado/condición en objetivo | Acción/arma/elemento compatible | Efecto sugerido (moderado) | Nota |
|---|---|---|---|
| Congelado / Frío | Impacto / mazas | +daño o **Ruptura de hielo** (consume Frío, daño extra fijo/%) | `frozen + impacto` |
| Paralizado | Corte / punzante | +prob. crítico o daño extra | `paralyzed + corte/punzante` |
| Aceitoso / Engrasado (nuevo estado ligero) | Fuego | consume estado → Quemadura fuerte o daño puntual | `oiled + fuego` |
| Mojado | Hielo / Rayo si existiera; o Aire/Frío según diseño | extiende Frío o aplica penalización | evitar si complica elementos actuales |
| Quemadura | Aire (opcional) | aviva/dispersa según regla única | solo si hay iconografía clara |
| Vulnerable / Guardia rota | cualquier golpe fuerte | bono controlado | útil para enemigos/jefes |

**Reglas para no desbalancear:**
- Un estado habilita **una** sinergia clara; no apilar múltiples multiplicadores.
- Bonos sugeridos: `+10%` a `+25%` o daño fijo escalado por nivel, **nunca** ambos al inicio.
- Consumir estado (cuando aplique) es parte del costo táctico.
- **Monstruos también pueden usar sinergias:** la IA enemiga debe detectar estados en héroes y elegir acción compatible (ej. enemigo usa fuego si héroe está Aceitoso). Esto sube presión sin alargar demasiado si los bonos son leves.
- Referencia conceptual: dinámicas tipo *Persona* (golpear debilidad/estado para ventaja táctica) adaptadas a CTB, no copiar nombres/mecánicas exactas propietarias.

### 6.4 Impulso/Límite de grupo (pendiente de definir)
**Dirección útil:** cargar medidor al defender bien (aprovechar la ventaja de turno), aplicar sinergias estado+arma/elemento y ejecutar combos ya existentes. Al llenarse, permitir una técnica grupal **no rotativa** (coste claro, 1 uso por carga). Mantener batallas cortas: impulso como remate táctico, no como barra obligatoria lenta.

### 6.5 Ruptura/Stagger (pendiente de pensar)
Dado que las batallas deben ser fáciles/cortas, si se usa: reservar para **élites/jefes** o hacerlo muy simple (1 umbral, efecto breve: pierde turno o -defensa una acción). Evitar barras complejas en encuentros comunes.

## 7) Orden recomendado de prototipo

1. **Defensa CTB = mitad de espera** + feedback visual (“Listo antes”); sin contraataque automático, solo ventaja estratégica de turno.  
2. **Posiciones 3** con modificadores simples (+10/-10 ATK/DEF físico y mágico).  
3. **1-2 sinergias estado+arma** (Congelado+Impacto, Paralizado+Corte) + IA enemiga básica para usarlas.  
4. **Audio placeholders**: UI, 1 tema pueblo, 1 bosque, 1 combate, 1 jefe, SFX golpe/magia básicos (CC0 o generados).  
5. Después evaluar Impulso y Stagger según duración real de batallas.

## 8) Checklist de licencia antes de commitear audio

- [ ] URL fuente guardada.
- [ ] Licencia copiada/identificada por archivo.
- [ ] Atribución incluida si aplica (`CREDITS`).
- [ ] Uso comercial/distribución permitido.
- [ ] Ediciones registradas.
- [ ] Archivo probado en loop/volumen/contexto.
