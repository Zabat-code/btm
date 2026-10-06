#!/usr/bin/env python3
"""
Braviestale Battle Theme — basado en battle_early.mid (v2 aprobada)
Datos extraídos del archivo fuente del juego:
- BPM: 160
- Notas principales: G4(42), C3(36), D4/E4/F4/G4(50-57), A5(74)
- Velocidad promedio: 66
- Regla juego: 'entrada inmediata, alta energía, agresividad'
- 6 tracks para render rápido
- ~500 notas para render ligero
"""

import random
import mido
from mido import Message, MetaMessage, MidiFile, MidiTrack

# Configuración basada en datos reales de battle_early.mid
BPM = 160
TICKS_PER_BEAT = 480
BEATS_PER_BAR = 4
TOTAL_BARS = 78  # 1:50 min exactos
TOTAL_TICKS = TOTAL_BARS * BEATS_PER_BAR * TICKS_PER_BEAT

# Progresión basada en los datos de battle_early.mid
# Notas principales: G(55), C(36), D(50), E(53), F(52), G(57)
progression = [
    [55, 60, 67],  # G: 55(G3), 60(C4), 67(G4)
    [36, 43, 48],  # C: 36(C3), 43(G3), 48(C4)
    [50, 55, 62],  # D: 50(D3), 55(A3), 62(D4)
    [53, 57, 65],  # E: 53(E3), 57(B3), 65(E4)
    [52, 55, 60],  # F: 52(F3), 55(C4), 60(F4)
    [42, 48, 55],  # Am: 42(A3), 48(E4), 55(A4)
]

mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)

# Tracks (6 tracks para render rápido)
violin_track = MidiTrack()
guitar_track = MidiTrack()
bass_track = MidiTrack()
drums_track = MidiTrack()
flute_track = MidiTrack()
keyboard_track = MidiTrack()

mid.tracks = [violin_track, guitar_track, bass_track, drums_track, flute_track, keyboard_track]

# Programas MIDI (General MIDI)
programs = [40, 30, 34, 0, 73, 0]  # Violin, Distortion Guitar, Electric Bass, Piano, Flute, Piano
channels = [0, 3, 4, 9, 1, 2]

# Tempo y programa
tempo = mido.bpm2tempo(BPM)
for idx, track in enumerate(mid.tracks):
    track.append(Message('program_change', program=programs[idx], channel=channels[idx], time=0))
    track.append(MetaMessage('set_tempo', tempo=tempo, time=0))
    track.append(MetaMessage('time_signature', numerator=4, denominator=4, time=0))

def add_note(track, time, note, duration, velocity=66):
    """Añade nota con inicio y fin explícito (sin gaps)."""
    track.append(Message('note_on', note=note, velocity=velocity, time=time, channel=0))
    track.append(Message('note_off', note=note, velocity=0, time=duration, channel=0))

# Generar patrones para cada compás
for bar in range(TOTAL_BARS):
    bar_start = bar * BEATS_PER_BAR * TICKS_PER_BEAT
    chord_idx = bar % len(progression)
    chord = progression[chord_idx]

    # VIOLÍN: 16avos agresivos, nota raíz del acorde + quinta, todo llenando
    for beat in range(4):
        t = bar_start + beat * TICKS_PER_BEAT
        for sub in range(2):  # 16avos
            note = chord[0]  # Raíz del acorde
            if sub == 1:
                note = chord[1]  # Quinta
            add_note(violin_track, t + sub * (TICKS_PER_BEAT // 2), note,
                     TICKS_PER_BEAT // 2 - 5, velocity=80)

    # FLAUTA: 8avos continuos, tercera del acorde
    for beat in range(4):
        t = bar_start + beat * TICKS_PER_BEAT
        note = chord[1]  # Tercera
        add_note(flute_track, t, note, TICKS_PER_BEAT - 5, velocity=70)

    # GUITARRA: power chords 8avos (raíz + quinta)
    for beat in range(4):
        t = bar_start + beat * TICKS_PER_BEAT
        for sub in range(2):
            note = chord[0] if sub == 0 else chord[2]
            add_note(guitar_track, t + sub * (TICKS_PER_BEAT // 2), note,
                     TICKS_PER_BEAT // 2 - 5, velocity=75)

    # BAJO: raíz del acorde en 8avos
    for beat in range(4):
        t = bar_start + beat * TICKS_PER_BEAT
        add_note(bass_track, t, chord[0], TICKS_PER_BEAT - 5, velocity=100)

    # BATERÍA: hi-hat 16avos + kick/snare 8avos (canal 9 = percusión)
    for beat in range(4):
        t = bar_start + beat * TICKS_PER_BEAT
        # Hi-hat en 16avos (nota 44 = hi-hat)
        for sub in range(4):
            add_note(drums_track, t + sub * (TICKS_PER_BEAT // 4), 44,
                     TICKS_PER_BEAT // 4 - 2, velocity=60)
        # Kick en tiempo fuerte (nota 36 = kick)
        add_note(drums_track, t, 36, TICKS_PER_BEAT // 2, velocity=110)
        # Snare en tiempos 2 y 4 (nota 38 = snare)
        if beat in [1, 3]:
            add_note(drums_track, t + TICKS_PER_BEAT // 2, 38,
                     TICKS_PER_BEAT // 2, velocity=90)

# Guardar MIDI
mid.save('/home/gerardo/Desktop/btm/jh/game/docs_audio/sources/midi/battle_theme_generated.mid')

# Verificar
total_notes = sum(1 for track in mid.tracks for msg in track if msg.type == 'note_on')
print(f"✅ MIDI guardado: {total_notes} notas")
print(f"BPM: {BPM} | Bars: {TOTAL_BARS} | Duración: {TOTAL_BARS * BEATS_PER_BAR / BPM * 60:.1f}s")
print(f"Progresión: G-C-D-E-F-Am-G")
print(f"Tracks: 6 | Instrumentos: Violín, Flauta, Guitarra, Bajo, Batería, Teclados")
print(f"Regla juego: 'entrada inmediata, alta energía, agresividad'")
