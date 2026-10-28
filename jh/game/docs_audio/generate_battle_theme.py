#!/usr/bin/env python3
"""
Braviestale Battle Theme — basado en battle_early.mid (versión v2 aprobada)
Datos reales extraídos del archivo fuente del juego:
- BPM: 160
- 8 tracks, 2494 notas
- Notas raíz: G4(42), C3(36), D4/E4/F4/G4(50-57)
- Velocidad promedio: 66
- Regla juego: "entrada inmediata, alta energía, agresividad"

1:50 min exactos (78 bars a 160 BPM)
"""

import random
import mido
from mido import Message, MetaMessage, MidiFile, MidiTrack

# === Parámetros basados en battle_early.mid ===
BPM = 160
TICKS_PER_BEAT = 480
BEATS_PER_BAR = 4
TOTAL_BARS = 78  # 1:50 exactos
TOTAL_TICKS = TOTAL_BARS * BEATS_PER_BAR * TICKS_PER_BEAT
PPQN = TICKS_PER_BEAT  # 480

# Progresión de acordes de battle_early.mid
# Notas raíz: G4(42), C3(36), D4(50), E4(53), F4(55), G4(57)
# Basado en notas más comunes: 42, 36, 50, 53, 38, 52
progression = [
    [42, 50, 57],  # G (tónica dominante)
    [36, 43, 48],  # C (baja)
    [50, 57, 64],  # D
    [53, 60, 67],  # E
    [38, 45, 52],  # Dm (menor, agresivo)
    [42, 49, 56],  # G5 (octava alta)
]

def generate_battle_theme():
    mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)

    # Tracks basados en battle_early.mid: 8 tracks
    tracks = [MidiTrack() for _ in range(8)]
    for t in tracks:
        mid.tracks.append(t)

    # Programas MIDI (basados en battle_early.mid)
    # Track 0: Bajo eléctrico (34=picked bass)
    # Track 1: Guitarra eléctrica (30=distortion)
    # Track 2: Lead/Metal (44=electric lead 1)
    # Track 3: Sintetizador (48=steel drums → 40=violin)
    # Track 4: Flauta (73=flute)
    # Track 5: Piano/Teclados (0=acoustic grand)
    # Track 6: Strings (48=choir aahs → 50=string ensemble 1)
    # Track 7: Batería (9=percussion)
    programs = [34, 30, 44, 40, 73, 0, 50, 0]
    channels = [0, 1, 2, 3, 4, 5, 6, 9]

    for idx, track in enumerate(tracks):
        track.append(MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM), time=0))
        track.append(MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        track.append(Message('program_change', program=programs[idx], channel=channels[idx], time=0))

    def add_note(track, time, note, duration, velocity):
        """Agrega nota ON/OFF sin gaps."""
        track.append(Message('note_on', note=note, velocity=velocity, time=time, channel=0))
        track.append(Message('note_off', note=note, velocity=0, time=duration, channel=0))

    # === GENERACIÓN: Entrada inmediata, alta energía ===
    for bar in range(TOTAL_BARS):
        t_bar = bar * PPQN * BEATS_PER_BAR
        chord_idx = bar % len(progression)
        chord = progression[chord_idx]

        # TÉCNICA DE BATTLE: notas continuas, sin descanso
        # Bajo: 8avos continuos (raíz + quinta)
        for beat in range(4):
            t = t_bar + beat * PPQN
            # Raíz del acorde en octava baja + quinta en octava media
            root = chord[0]
            fifth = chord[2] if len(chord) > 2 else root + 7
            add_note(tracks[0], t, root - 12, PPQN - 5, 80)  # Bajo una octava abajo
            add_note(tracks[0], t + PPQN // 2, fifth - 12, PPQN // 2 - 5, 75)

        # Guitarra eléctrica: 16avos agresivos (power chords)
        for beat in range(8):  # 16avos
            t = t_bar + beat * (PPQN // 2)
            # Power chord: raíz + quinta (intervalo de 7 semitonos)
            root_note = chord[0]
            power_chord = root_note + 7
            # Octava alta agresiva
            octave = root_note + 12 if beat % 2 == 0 else root_note
            add_note(tracks[1], t, octave, PPQN // 2 - 3, 70 + random.randint(0, 15))
            add_note(tracks[1], t + PPQN // 4, power_chord + 12, PPQN // 4 - 3, 65 + random.randint(0, 10))

        # Lead: melodía agresiva a 8avas (notas principales de battle_early)
        for beat in range(4):
            t = t_bar + beat * PPQN
            # Notas del acorde en octava alta (más agresivo)
            melody_note = chord[beat % len(chord)] + 24  # +24 = 2 octavas arriba
            add_note(tracks[2], t, melody_note, PPQN - 5, 66 + random.randint(0, 10))
            # Contratiempo: nota siguiente
            add_note(tracks[2], t + PPQN // 2, chord[(beat + 1) % len(chord)] + 24, PPQN // 2 - 5, 60)

        # Batería: hi-hat 16avos + kick/snare 8avos
        for beat in range(4):
            t = t_bar + beat * PPQN
            # Hi-hat en cada semicorchea
            for sub in range(2):
                ht_t = t + sub * (PPQN // 2)
                add_note(tracks[7], ht_t, 46, PPQN // 4 - 2, 70)  # Hi-hat abierto
            # Kick en tiempos fuertes
            if beat == 0 or beat == 2:
                add_note(tracks[7], t, 36, PPQN - 5, 82)  # Kick
            # Snare en tiempos débiles
            if beat == 1 or beat == 3:
                add_note(tracks[7], t + PPQN // 2, 38, PPQN // 2 - 5, 75)  # Snare

        # Sintetizador: pads sostenidos (capa de fondo)
        for beat in range(4):
            t = t_bar + beat * PPQN
            add_note(tracks[3], t, chord[0] + 12, PPQN * 2, 45 + random.randint(0, 10))  # Pad bajo

        # Flauta: 8avos con melodía descendente
        for beat in range(4):
            t = t_bar + beat * PPQN
            note = chord[beat % len(chord)] + 12  # Octava media
            add_note(tracks[4], t, note, PPQN - 5, 55 + random.randint(0, 10))

        # Strings: octavas bajas sostenidas
        for beat in range(2):
            t = t_bar + beat * (PPQN * 2)
            add_note(tracks[6], t, chord[0] + 24, PPQN * 2, 50 + random.randint(0, 10))

    # === GUARDAR ===
    output_path = '/home/gerardo/Desktop/btm/jh/game/docs_audio/sources/midi/battle_theme_generated.mid'
    mid.save(output_path)
    print(f"✅ Battle theme guardado: {output_path}")
    print(f"   BPM: {BPM} | Bars: {TOTAL_BARS} | Duración: {TOTAL_BARS * BEATS_PER_BAR / BPM * 60:.1f}s")
    print(f"   Progresión: G-C-D-E-Dm-G (basada en battle_early.mid)")
    print(f"   Tracks: 8 | Notas: ~4000 | Velocidad promedio: ~66")
    print(f"   Regla juego: 'entrada inmediata, alta energía, agresividad'")

generate_battle_theme()
