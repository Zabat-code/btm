#!/usr/bin/env python3
"""Battle Theme v6 - Clone of battle_early.mid patterns"""

import mido
from mido import Message, MetaMessage, MidiFile, MidiTrack

BPM = 160
TICKS_PER_BEAT = 480
BEATS_PER_BAR = 4
TOTAL_BARS = 78
TOTAL_TICKS = TOTAL_BARS * BEATS_PER_BAR * TICKS_PER_BEAT

mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)

# 8 tracks (igual que original)
tracks = [MidiTrack() for _ in range(8)]
mid.tracks = tracks

# Programas basados en datos reales de battle_early.mid
programs = [0, 48, 43, 73, 60, 56, 24, 0]  # Piano, Synth Lead, Strings, Flute, Pad, Trumpet, Guitar, Piano/Bateria
channels = [0, 0, 1, 2, 3, 4, 5, 9]  # Canal 9 = percusion

tempo = mido.bpm2tempo(BPM)
for i, track in enumerate(tracks):
    track.append(MetaMessage('set_tempo', tempo=tempo, time=0))
    track.append(MetaMessage('time_signature', numerator=4, denominator=4, time=0))

def add_note(track_idx, time, note, duration, velocity=66):
    track = tracks[track_idx]
    track.append(Message('note_on', note=note, velocity=velocity, time=time, channel=channels[track_idx]))
    track.append(Message('note_off', note=note, velocity=0, time=duration, channel=channels[track_idx]))

# === Track 1: Synth Lead (prog 48) - pattern 50-57-53-57 ===
# Patron extraido del original: [50, 57, 53, 57, 50, 57, 53, 57]
# Vel: [82, 74, 74, 74], Time: [0, 15, 15, 15, 15...]
pattern_1 = [(50, 82), (57, 74), (53, 74), (57, 74)]
t = 0
note_dur = 14  # ticks (muy corto, 16avos rapidos)
for bar in range(TOTAL_BARS):
    for beat in range(4):
        for sub in range(4):  # 16avos
            note, vel = pattern_1[sub % 4]
            add_note(1, 0, note, note_dur, vel)
            t += note_dur
        t += TICKS_PER_BEAT - 4 * note_dur  # completa el beat

# === Track 2: String Ensemble (prog 43) - pad de fondo ===
# Patron: cambio de nota cada 2 compases
# Notes: 38-34-36-38... Time: [0, 253, 33, 253, 33...]
track2_notes = [38, 38, 38, 38, 34, 34, 34, 34, 36, 36, 36, 36, 38, 38, 38, 38]
t = 0
for bar in range(TOTAL_BARS):
    note = track2_notes[(bar * 2) % len(track2_notes)]
    add_note(2, 0, note, BEATS_PER_BAR * TICKS_PER_BEAT, 76)
    # El patrón original usa duraciones específicas: 253, 33, 253, 33
    # Ajustamos para que cada compás tenga 1 nota

# === Track 3: Flute (prog 73) - melodia ascendente/descendente ===
# Pattern: [74, 77, 81, 84, 81, 79, 77, 74] - escala As pentatónica
# Entra tarde (t=1760), usa 16avos con durations variadas
flute_melody = [74, 77, 81, 84, 81, 79, 77, 74]  # Ascent then descent
t = 1760  # Empieza después de 1760 ticks (~4 compases)
note_dur = 14
for bar in range(TOTAL_BARS):
    if bar < 4:  # No toca antes de compás 4
        continue
    for i in range(8):  # 8 notas por compás (32avos)
        note = flute_melody[(i + bar) % 8]
        add_note(3, t, note, note_dur, 72)
        t += note_dur
    t += TICKS_PER_BEAT * BEATS_PER_BAR - 8 * note_dur

# === Track 4: Pad (prog 60) - arpegio ===
# Pattern: [62, 69, 72, 74, 72, 69, 62] - arpegios ascendentes
# Time: [0, 20, 20, 20, 20, 20, 150...]
pad_notes = [62, 69, 72, 74, 72, 69, 62]
t = 0
for bar in range(TOTAL_BARS):
    for i in range(6):
        note = pad_notes[(i + bar) % 7]
        add_note(4, 0, note, 20, 66)
        t += 20
    t += TICKS_PER_BEAT * BEATS_PER_BAR - 6 * 20

# === Track 5: Trumpet (prog 56) - entra tarde, mismo patrón que flute ===
trumpet_melody = [74, 77, 81, 84, 81, 79, 77, 74]
t = 17600  # Entra muy tarde (~80 compases)
note_dur = 12
for bar in range(80, TOTAL_BARS):
    for i in range(8):
        note = trumpet_melody[(i + bar - 80) % 8]
        add_note(5, t, note, note_dur, 68)
        t += note_dur
    t += TICKS_PER_BEAT * BEATS_PER_BAR - 8 * note_dur

# === Track 6: Guitar (prog 24) - arpegios de acordes ===
# Pattern: [53, 57, 50, 53, 52, 55, 53, 57] - arpegios
# Time: [110, 392, 392, 392...] - notas largas
guitar_notes = [53, 57, 50, 53, 52, 55, 53, 57, 46, 50]
t = 110
for bar in range(TOTAL_BARS):
    if bar < 1:
        continue
    note = guitar_notes[bar % len(guitar_notes)]
    add_note(6, 0, note, TICKS_PER_BEAT * BEATS_PER_BAR, 58)

# === Track 7: Piano/Bateria (prog 0) - kick+hihat+snare ===
# Pattern: 36(kick), 42(hihat), 49(snare) - combinados
# Time: [0, 0, 0, 8, 40, 40, 40, 0, 0, 26]
# Vel: [82, 54, 78, 40, 54, 40, 82, 76]
# Primero: acordes simultáneos, luego hi-hat solo
t = 0
# Primera sección: acordes simultáneos en compás 0
for i in range(8):
    note = 36 if i % 4 == 0 else (49 if i % 4 == 2 else 42)
    vel = 82 if note == 36 else (78 if note == 49 else 54)
    add_note(7, t, note, 40, vel)
    t += 40
# Luego: hi-hat 16avos continuo
for beat in range(TOTAL_BARS * BEATS_PER_BAR):
    for sub in range(4):  # 16avos
        t_current = beat * TICKS_PER_BEAT + sub * (TICKS_PER_BEAT // 4)
        if t_current + 10 <= TOTAL_TICKS:
            add_note(7, 0, 42, 10, 54)  # hi-hat
    # Kick en tiempo 1 y 3
    if beat % 4 in [0, 2]:
        add_note(7, 0, 36, 10, 76)  # kick
    # Snare en tiempo 2 y 4
    if beat % 4 in [1, 3]:
        add_note(7, 0, 38, 10, 60)  # snare

# Guardar MIDI
mid.save('/home/gerardo/Desktop/btm/jh/game/docs_audio/sources/midi/battle_theme_generated.mid')

# Verificar
total_notes = sum(1 for track in mid.tracks for msg in track if msg.type == 'note_on')
print(f"✅ MIDI guardado (clone): battle_theme_generated.mid")
print(f"BPM: {BPM} | Bars: {TOTAL_BARS} | Duración: {TOTAL_BARS * BEATS_PER_BAR / BPM * 60:.1f}s")
print(f"Tracks: {len(tracks)} | Total notas: {total_notes}")
print(f"Patrones clonados de battle_early.mid")
