# Integración de la música del PDF — 2026-10-01

Las 32 piezas completas están renderizadas en OGG Vorbis, estéreo, 44100 Hz, calidad 5, en `game/audio/music`. Normalización a -20 LUFS, pico máximo -2 dB, cola de reverberación de dos segundos. Los MIDI originales están en `game/docs_audio/sources/midi/pdf_20261001` junto con su generador y catálogo. Ren’Py reproduce OGG; no depende de un sintetizador ni banco MIDI instalado en el equipo del jugador.

`00_audio.rpy` declara las 32 rutas en `AUDIO_MUSIC` y los 32 nombres explícitos `audio.NOMBRE`. Ejemplo: `play music audio.guild_irene fadein 0.8`. Los alias antiguos (`main`, `forest`, `battle`, `victory`, etc.) siguen funcionando. Todas las rutas son relativas a `game`, en minúsculas y sin espacios. El arranque informa de archivos ausentes en lugar de ignorarlos.

`AUDIO_MIDI_PDF.csv` relaciona cada tema, nombre Ren’Py, tempo, duración y uso. Se sincroniza música en ambos bucles de navegación. Los diálogos de compañeros reciben su tema; las escenas narrativas tienen contexto anidado y restauran el tema anterior al terminar. Tras batalla o Don se recupera la escena, diálogo o nodo correspondiente.

Combate: Coliseo/no letal tiene prioridad; después jefes; después desconocidos (según el conocimiento de HP/MP del bestiario); finalmente combate folk normal. La selección usa el mismo estado de conocimiento que el HUD. Victoria, derrota, descanso y Dones se reproducen una sola vez. Lugares, diálogos y escenas se repiten.

El balance se aplica como volumen de canal una sola vez, evitando multiplicarlo de nuevo cada vez que se cambia de tema; conserva los ajustes del mezclador del usuario. Los ambientes y SFX existentes siguen conectados.

Para regenerar el audio: `python3 tools/renderizar_midi_pdf.py`. Requiere mido, libfluidsynth, ffmpeg y el banco FluidR3 GM indicado en el script. Ese banco solo se utiliza al renderizar; sus créditos y licencia se conservan en `FLUIDR3_GM_CREDITOS_LICENCIA.txt`. La composición parte de la guía de Braviestale y el PDF de DeepSeek; el arreglo y las correcciones constan en el generador.

Respaldo: `btm/backups/audio-midi-pdf-20261001` conserva los OGG reemplazados y el código previo. Los temas antiguos de batalla con otros nombres se conservan como material histórico, aunque los combates actuales usan los nuevos temas.

Prueba específica: `game/95_qa_audio_pdf.rpy`, etiqueta `qa_audio_pdf`: carga y reproducción de 32 temas, nombres explícitos, rutas de nodos, cuatro variantes de combate y restauración de contextos. Reporte: `qa-audio-pdf.txt` en la raíz del proyecto.

Validación realizada: los 32 OGG se decodificaron completos con FFmpeg, duraciones verificadas contra los MIDI y prueba nativa de Ren’Py aprobada. El destino de cada transición se registra en `audio_requested`, porque durante un fundido `get_playing` todavía puede devolver la canción anterior.
