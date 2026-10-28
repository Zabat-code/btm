# Experimento musical — Braviestale

**Fecha:** 2026-10-22
**Autor:** Hernesto
**Estado:** material de experimento, **no** forma parte del juego.
**Disco:** `/mnt/320gb` (159 GB libres) vía symlink `~/Desktop/btm`.

---

## 1. Contenido

| Archivo | Origen | Duración | Tamaño |
|---|---|---|---|
|| `battle_folk_suave.ogg` | ACE-Step 1.5 Turbo (mío) | 122.0 s | 2.0 MB |
|| `battle_folk_suave_master.ogg` | La misma, con mastering | 122.0 s | 2.6 MB |
|| `GOOFY sound theme.ogg` | `/mnt/320gb/Ordenar/public/` (recortado 30 s) | 210.3 s | 4.2 MB |
|| `GOOFY sound theme_original.ogg` | Copia de seguridad del original completo | 240.3 s | 4.7 MB |
|| `jefe_dos_corsarios.flac` | `/mnt/320gb/Ordenar/public/` (recortado 29 s) | 211.3 s | 35.9 MB |
|| `jefe_dos_corsarios_original.flac` | Copia de seguridad del original completo | 240.3 s | 40.6 MB |

> **Nota:** `GOOFY sound theme.ogg` y `jefe_dos_corsarios.flac` son el mismo tema
> (ver §2). Se recortaron los primeros 30 s y 29 s respectivamente por solicitud.
> Los originales completos se conservaron como `*_original.*`.

---

## 2. CORRECCIÓN — "GOOFY sound theme" es solo un nombre de archivo

**Hallazgo del 2026-10-22 (verificado por SHA-256).** Al mover la búsqueda a
`~/.hermes/piratas/` apareció la procedencia real de estos dos archivos:

| Archivo | SHA-256 |
|---|---|
| `GOOFY sound theme.ogg` | `9ec09cc1a8facda24b56a8703fc6cf1c0d5c1accbed57811e1a1a70b084a52ca` |
| `jefe_dos_corsarios.flac` | `0e1ff2944da83ee7d8cea3ddce484e38d13bbcdb2eb89ef90a00bc320cec4105` |
| `~/.hermes/piratas/audio/jefe_dos_corsarios.ogg` | `9ec09cc1…a52ca` ← **idéntico al .ogg** |
| `~/.hermes/piratas/docs/masters/jefe_dos_corsarios.flac` | `0e1ff294…c4105` ← **idéntico al .flac** |

**Son el mismo tema, compuesto y verificado localmente** (no es un tema de
Disney ni material ajeno). El nombre `GOOFY sound theme.ogg` era solo el nombre
de archivo con el que quedó en `/mnt/320gb/Ordenar/public/`; el contenido es
**"Jefe · Los dos corsarios"**.

### Ficha canónica de la pieza

| Campo | Valor |
|---|---|
| ID | `jefe_dos_corsarios` |
| Título | **Jefe · Los dos corsarios** |
| BPM | 136 (negra) |
| Compás | 4/4 |
| Compases | 136 |
| Duración | 239.999744 s |
| Notas totales | 3613 (en 7 tracks) |
| Verificación | **PASS musical de partitura completa** |
| Anclajes verificados | 351 |
| Eventos armónicos verificados | 1823 |
| Notas fuera de rejilla | **0** |
| Programas MIDI | 31, 30, 24, 33, 42 |

**Estructura por secciones** (136 compases, 9 secciones):

| Sección | Compás inicial | Compases | Notas |
|---|---|---|---|
| A | 1 | 16 | 434 |
| B | 17 | 16 | 434 |
| Avar | 33 | 16 | 438 |
| C | 49 | 16 | 336 |
| Bvar | 65 | 16 | 434 |
| H | 81 | 16 | 438 |
| Solo | 97 | 16 | 434 |
| Return | 113 | 16 | 454 |
| Link | 129 | 8 | 211 |

**Descripción cultural:** tema de jefe para batalla de dos barcos piratas,
años dorados de la piratería. Folklore marinero (caja marcial 4/4, acordeón,
cuerdas pulsadas) con modo menor de cuarta elevada, color frigio-lidio de época.
Material original: no canta ni versiona melodías de bandas sonoras conocidas.
Compuesto y renderizado localmente con FluidR3_GM.sf2.

**Material fuente disponible** (en `~/.hermes/piratas/`):
- `docs/midi/jefe_dos_corsarios-v1.mid` — el MIDI editable (32 KB)
- `docs/scores/jefe_dos_corsarios-v1.json` — la partitura completa (933 KB)
- `docs/masters/jefe_dos_corsarios.flac` — el master sin pérdida (40.6 MB)
- `audio/jefe_dos_corsarios.ogg` — la versión de entrega (4.7 MB)

---

## 3. Recorte aplicado (2026-10-22)

Por solicitud del usuario:

| Archivo | Recorte | Resultado |
|---|---|---|
| `GOOFY sound theme.ogg` | **-30 s** al inicio | 240.3 → **210.3 s** |
| `jefe_dos_corsarios.flac` | **-29 s** al inicio | 240.3 → **211.3 s** |

Se usó `-c:a copy` (sin recodificar), por lo que la calidad es idéntica a la
original. Los originales completos se conservan como `*_original.*`.

**Dato relevante para el recorte:** la pieza arranca con la sección **A**
(compases 1-16) que a 136 BPM en 4/4 dura ~28.2 s. El recorte de 30 s en el
`.ogg` y de 29 s en el `.flac` cae al final de la sección A / inicio de B.

---

## 4. `battle_folk_suave` — ficha técnica

### Qué es

Tema de batalla en **power metal**, generado con **ACE-Step 1.5 Turbo** vía
LocalAI + `acestep-cpp` (1 hilo, CPU). No es el tema del juego: es un
experimento para explorar si el modelo puede producir material aprovechable.

### Prompt exacto usado

```
Original instrumental power metal battle theme for the video game Braviestale.
Fast galloping dual electric guitars, driving double-bass drums, heroic soaring
lead guitar melody, epic and aggressive but earthy. Scene: a common roadside
battle on the road. Instruments: electric guitars, electric bass, double-kick
drums, orchestral hits; no vocals, no synth pads. Mood: brawly, nervous, heroic.
Keep the same melodic character and instrumentation, but at a calmer sustained
intensity: moderate volume, no walls of sound, leave space between phrases so it
can sit under dialogue and gameplay.
```

### Parámetros

| Parámetro | Valor |
|---|---|
| BPM | 88 (medido: **89.3**) |
| Escala | D menor |
| Compás | 6/8 |
| Duración | 122.0 s |
| Influencia del prompt | 0.9 |
| SHA-256 | `2fcfe3b29b76042c3257b97e03d9a025f1673a57ace5f7c9ff91c04c2cd19ed6` |
| Tiempo de generación | 5562.7 s (93 min) |

### Medición de repetición (antes → mastering)

| Métrica | Antes | Master | Original del juego |
|---|---|---|---|
| Loop dominante | 0 s (sin loop) | 0 s | 7 s |
| Similitud espectral media | 0.376 | — | 0.686 |
| Centroide | 321 Hz | — | 515 Hz |
| Ventanas de cresta < 8 dB | 20/243 | **12/243** | 0/243 |
| Sub-graves (20-100 Hz) | 17.4% | **9.4%** | 6.1% |
| Medios-altos (1-3k) | 18.4% | **24.7%** | 21.0% |
| Presencia (3-8k) | 17.4% | **21.6%** | 21.3% |

### Veredicto

**El usuario lo consideró aprovechable para otra cosa** ("suena muchísimo mejor,
excelente, pero sigue sin ser lo que pedí, creo que lo reciclaré para otra cosa").

**No es el tema de batalla del juego.** El material del juego usa ~66 BPM en este
slot; este experimento va a 89. El carácter también difiere (más cercano a rock
pesado que a folk medieval).

---

## 4. Causa raíz del sonido "explotado" (resuelto)

El audio **no estaba recortado digitalmente**: cero muestras en el techo, pico a
-2.0 dBFS, y el backend no aplica limitador ni normalización.

El problema real era **espectral**:
1. El modelo inyecta **17.4% de sub-graves** (el juego usa 6.1%).
2. Recorta medios-altos y presencia.
3. Hay fragmentos de cresta aplastada (dinámica muerta).

**Corrección aplicada (mastering, segundos):**

```bash
ffmpeg -i battle_folk_suave.ogg -af "\
highpass=f=80:poles=2,\
acompressor=threshold=-18dB:ratio=2:attack=15:release=150:makeup=1,\
equalizer=f=250:t=q:w=1.5:g=-3,\
equalizer=f=2000:t=q:w=1.2:g=2.5,\
equalizer=f=6000:t=q:w=1.2:g=2.5,\
alimiter=level_in=1:level_out=1:limit=0.89:attack=5:release=50:level=disabled,\
loudnorm=I=-14:TP=-1.5:LRA=11" \
-c:a libvorbis -q:a 4 battle_folk_suave_master.ogg
```

Resultado: el perfil espectral se acercó al del juego y el usuario confirmó que
"suena muchísimo mejor".

**Esto corrige el balance, no la composición.**

---

## 5. Pendiente

- **No** se reanudan las alternativas de música de BTM: el usuario lo dejó en
  pausa por espacio en disco.
- El material queda aquí como referencia para un experimento futuro.
- Documentación completa en `~/.hermes/documentacion/hermesmusic/`.
