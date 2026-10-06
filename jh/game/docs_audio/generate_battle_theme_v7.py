#!/usr/bin/env python3
"""Battle Theme v7 - Recetas aplicadas (Battle Early v2). Sistema eventos absolutos tipo v6."""

import mido
from mido import Message, MetaMessage, MidiFile, MidiTrack

BPM = 160
TICKS_PER_BEAT = 480
BEATS_PER_BAR = 4
TOTAL_BARS = 73  # 110s = 1:50 min

mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)
tracks = [MidiTrack() for _ in range(5)]
mid.tracks = tracks

# Receta Victoria/Fanfarria: Metales(61), Timbal(47), Cuerdas(48), Bajo(33), Flauta(73)
programs = [61, 47, 48, 33, 73]
channels = [0, 9, 0, 0, 2]

tempo = mido.bpm2tempo(BPM)
for i, track in enumerate(tracks):
    track.append(MetaMessage('set_tempo', tempo=tempo, time=0))
    track.append(MetaMessage('time_signature', numerator=4, denominator=4, time=0))
    track.append(Message('program_change', channel=channels[i], program=programs[i], time=0))

def ev(tick, track_idx, note, velocity=66):
    """Añade evento absoluto (note_on) como tupla (tick, track_idx, msg)."""
    tracks[track_idx].append((tick, track_idx, Message('note_on', note=note, velocity=velocity, channel=channels[track_idx])))

def ev_off(tick, track_idx, note):
    """Añade evento absoluto (note_off) como tupla (tick, track_idx, msg)."""
    tracks[track_idx].append((tick, track_idx, Message('note_off', note=note, velocity=0, channel=channels[track_idx])))

# Progresión heroica: A - F#m - D - E (4 compases ciclo)
CHORD_NOTES = {0: [69, 73, 76], 1: [66, 71, 74], 2: [57, 61, 64], 3: [64, 67, 71]}
bass_roots = [57, 62, 55, 64]

bar_ticks = BEATS_PER_BAR * TICKS_PER_BEAT  # 1920

for bar in range(TOTAL_BARS):
    chord = CHORD_NOTES[(bar // 4) % 4]
    bass_root = bass_roots[bar % 4]
    bass_fifth = chord[2] - 12
    bt = bar * bar_ticks  # bar_start_tick
    
    # Beat 0: Metales tónica + Timbal + Bajo raíz + Flauta
    ev(bt, 0, chord[0], 90)     # Tonic nota, whole bar (960 ticks)
    ev_off(bt + 960, 0, chord[0])
    ev(bt, 1, 47, 95)           # Timpani whole bar
    ev_off(bt + 960, 1, 47)
    ev(bt, 3, bass_root, 95)    # Bajo raíz
    ev_off(bt + 960, 3, bass_root)
    if bar % 4 == 0:
        ev(bt, 4, 76 + (bar // 4) % 4, 80)  # Flauta aguda, half bar
        ev_off(bt + 480, 4, 76 + (bar // 4) % 4)
    
    # Beat 1: Cuerdas + Timbal sostenido
    ev(bt + 480, 2, chord[1], 55)
    ev_off(bt + 960, 2, chord[1])
    ev(bt + 480, 1, 47, 60)     # Timpani half bar
    ev_off(bt + 960, 1, 47)
    
    # Beat 2: Metales segunda nota + Bajo quinta + Timbal
    ev(bt + 960, 0, chord[1], 80)
    ev_off(bt + 1440, 0, chord[1])
    ev(bt + 960, 3, bass_fifth, 80)
    ev_off(bt + 1920, 3, bass_fifth)
    ev(bt + 960, 1, 47, 70)     # Timbal whole bar
    ev_off(bt + 1920, 1, 47)
    
    # Beat 3: Cuerdas cambio + Metales quinta + Timbal
    ev(bt + 1440, 2, chord[2], 55)
    ev_off(bt + 1920, 2, chord[2])
    ev(bt + 1440, 0, chord[2], 75)
    ev_off(bt + 1920, 0, chord[2])
    ev(bt + 1440, 1, 47, 60)    # Timbal half bar
    ev_off(bt + 1920, 1, 47)
    
    # Flauta segunda nota (primeros 16 compases)
    if bar % 4 == 0 and (bar // 4) < 4:
        ev(bt + 960, 4, 78 + (bar // 4) % 3, 75)
        ev_off(bt + 1200, 4, 78 + (bar // 4) % 3)
    
    # Crash en cambio de acorde (cada 4 compases)
    if bar % 4 == 0 and bar > 0:
        ev(bt, 4, 49, 100)      # Crash on
        ev_off(bt + 120, 4, 49)
        ev(bt + 120, 4, 36, 90) # Crash off
        ev_off(bt + 600, 4, 36)

# Convertir eventos absolutos a delta times y guardar
all_events = []
for track_idx, track in enumerate(tracks):
    for item in track:
        if isinstance(item, tuple):
            all_events.append(item)
all_events.sort(key=lambda x: (x[0], x[1]))

# Limpiar tracks y reconstruir con delta times
prev_ticks = [0] * 5
for track_idx, track in enumerate(tracks):
    track.clear()
    track.append(MetaMessage('set_tempo', tempo=tempo, time=0))
    track.append(MetaMessage('time_signature', numerator=4, denominator=4, time=0))
    track.append(Message('program_change', channel=channels[track_idx], program=programs[track_idx], time=0))

for tick, track_idx, msg in all_events:
    msg.time = tick - prev_ticks[track_idx]
    tracks[track_idx].append(msg)
    prev_ticks[track_idx] = tick

# Añadir note_off final
for track_idx, track in enumerate(tracks):
    last_tick = max([m.time for m in track], default=0)
    track.append(Message('note_off', note=0, velocity=0, time=1, channel=channels[track_idx]))

output_path = '/home/gerardo/Desktop/btm/jh/game/docs_audio/sources/midi/battle_theme_generated.mid'
mid.save(output_path)
total_notes = sum(len([m for m in t if m.type == 'note_on']) for t in tracks)
print(f"✅ MIDI generado (recetas): {output_path}")
print(f"BPM: {BPM} | Bars: {TOTAL_BARS} | Duracion: {TOTAL_BARS * BEATS_PER_BAR * TICKS_PER_BEAT / (BPM * TICKS_PER_BEAT / 60):.1f}s")
print(f"Tracks: {len(tracks)} | Notas: {total_notes}")
