#!/usr/bin/env python3
"""Braviestale Battle Theme - Sintetizador Directo (numpy, no FluidSynth)"""

import numpy as np
import os
import subprocess
import wave

# Configuracion
SR = 44100
BPM = 160
BEATS_PER_BAR = 4
TOTAL_BARS = 78
DURATION_SEC = TOTAL_BARS * BEATS_PER_BAR / BPM * 60
SAMPLES = int(DURATION_SEC * SR)

# Progresion de acordes (extraída de battle_early.mid)
# Raíces: G(55), C(36), D(50), E(53), F(52), A(42)
CHORDS = [
    [55, 60, 67],   # G Mayor
    [36, 43, 48],   # C Mayor
    [50, 55, 62],   # D Mayor
    [53, 57, 65],   # E Mayor
    [52, 55, 60],   # F Mayor
    [42, 48, 55],   # A Menor
]

def note_freq(n):
    return 440.0 * (2.0 ** ((n - 69) / 12.0))

def saw(freq, dur_sec):
    t = np.linspace(0, dur_sec, int(dur_sec * SR), False)
    wave = np.sin(2 * np.pi * freq * t)
    for h in [2, 3, 4]:
        wave += 0.3/h * np.sin(2 * np.pi * freq * h * t)
    return np.clip(wave, -1, 1)

def square(freq, dur_sec, duty=0.5):
    t = np.linspace(0, dur_sec, int(dur_sec * SR), False)
    return np.sign(np.sin(2 * np.pi * freq * t) - duty)

def sine(freq, dur_sec):
    t = np.linspace(0, dur_sec, int(dur_sec * SR), False)
    return np.sin(2 * np.pi * freq * t)

def add_note(buf, time, note, dur, vel):
    start_s = int(time * SR)
    end_s = int((time + dur) * SR)
    if start_s >= len(buf):
        return
    end_s = min(end_s, len(buf))
    freq = note_freq(note)
    t = np.linspace(0, dur, end_s - start_s, False)
    wave = np.sin(2 * np.pi * freq * t) * (vel / 100.0)
    # Fade de ataque (10ms)
    fade = min(int(0.01 * SR), len(wave))
    if fade > 0:
        wave[:fade] *= np.linspace(0, 1, fade)
    buf[start_s:end_s] += wave

def add_saw(buf, time, note, dur, vel):
    start_s = int(time * SR)
    end_s = int((time + dur) * SR)
    if start_s >= len(buf):
        return
    end_s = min(end_s, len(buf))
    freq = note_freq(note)
    t = np.linspace(0, dur, end_s - start_s, False)
    wave = np.sin(2 * np.pi * freq * t)
    for h in [2, 3, 4]:
        wave += 0.3/h * np.sin(2 * np.pi * freq * h * t)
    wave = (np.clip(wave, -1, 1)) * (vel / 100.0)
    fade = min(int(0.01 * SR), len(wave))
    if fade > 0:
        wave[:fade] *= np.linspace(0, 1, fade)
    buf[start_s:end_s] += wave

def add_square(buf, time, note, dur, vel, duty=0.5):
    start_s = int(time * SR)
    end_s = int((time + dur) * SR)
    if start_s >= len(buf):
        return
    end_s = min(end_s, len(buf))
    freq = note_freq(note)
    t = np.linspace(0, dur, end_s - start_s, False)
    wave = np.sign(np.sin(2 * np.pi * freq * t) - duty) * (vel / 100.0)
    fade = min(int(0.005 * SR), len(wave))
    if fade > 0:
        wave[:fade] *= np.linspace(0, 1, fade)
    buf[start_s:end_s] += wave

# Buffers
lead_buf = np.zeros(SAMPLES)     # Violín (sine)
pad_buf = np.zeros(SAMPLES)      # Strings (sine)
flute_buf = np.zeros(SAMPLES)   # Flauta (sine)
guitar_buf = np.zeros(SAMPLES)  # Guitarra (saw - agresiva)
bass_buf = np.zeros(SAMPLES)    # Bajo (sine)
drums_buf = np.zeros(SAMPLES)   # Batería (square)

bar_dur = BEATS_PER_BAR / BPM * 60

# === TRACK 1: VIOLÍN/LEAD (sine - patrón pentatónico) ===
pattern_1 = [50, 57, 53, 57]
note_dur = 1 / (4 * 4)
for bar in range(TOTAL_BARS):
    chord = CHORDS[bar % len(CHORDS)]
    for i in range(8):
        if i % 4 == 0:
            note = chord[0]
        else:
            note = chord[0] + pattern_1[i % 4] - 48
        t = bar * bar_dur + i * note_dur
        vel = 82 if i % 4 == 0 else 74
        add_note(lead_buf, t, note, note_dur - 0.005, vel)

# === TRACK 2: STRINGS (sine - pad de fondo) ===
track2_notes = [38, 38, 38, 38, 34, 34, 34, 34, 36, 36, 36, 36]
for bar in range(TOTAL_BARS):
    note = track2_notes[(bar * 2) % len(track2_notes)]
    t = bar * bar_dur
    add_note(pad_buf, t, note, bar_dur * 2, 76)

# === TRACK 3: FLAUTA (sine - melodía ascendente/descendente) ===
flute_melody = [74, 77, 81, 84, 81, 79, 77, 74]
note_dur_f = 1/32
for bar in range(TOTAL_BARS):
    for i in range(16):
        note = flute_melody[(i + bar) % 8]
        t = bar * bar_dur + i * note_dur_f
        add_note(flute_buf, t, note, note_dur_f - 0.005, 68)

# === TRACK 4: GUITARRA (saw - power chords agresiva) ===
for bar in range(TOTAL_BARS):
    chord = CHORDS[bar % len(CHORDS)]
    root = chord[0]
    fifth = root + 7
    t = bar * bar_dur
    add_saw(guitar_buf, t, root, bar_dur/4 - 0.01, 90)
    add_saw(guitar_buf, t + bar_dur/4, fifth, bar_dur/4 - 0.01, 75)
    add_saw(guitar_buf, t + bar_dur/2, root, bar_dur/4 - 0.01, 90)
    add_saw(guitar_buf, t + 3*bar_dur/4, fifth, bar_dur/4 - 0.01, 75)

# === TRACK 5: BAJO (sine - walking bass) ===
for bar in range(TOTAL_BARS):
    chord = CHORDS[bar % len(CHORDS)]
    root = chord[0] - 12
    fifth = root + 7
    t = bar * bar_dur
    add_note(bass_buf, t, root, bar_dur/4 - 0.01, 100)
    add_note(bass_buf, t + bar_dur/4, fifth, bar_dur/4 - 0.01, 90)
    add_note(bass_buf, t + bar_dur/2, root, bar_dur/4 - 0.01, 100)
    add_note(bass_buf, t + 3*bar_dur/4, fifth + 3, bar_dur/4 - 0.01, 85)

# === TRACK 6: BATERÍA (square - kick/snare/hat continuos) ===
tick = 1 / (4 * 4)
for bar in range(TOTAL_BARS):
    t_bar = bar * bar_dur
    for i in range(16):
        t = t_bar + i * tick
        # Hi-hat continuo (16avos)
        add_square(drums_buf, t, 42, 0.01, 54, 0.3)
        # Kick en 1 y 3
        if i % 4 == 0:
            add_square(drums_buf, t, 36, 0.05, 110, 0.1)
        # Snare en 2 y 4
        if i % 4 == 2:
            add_square(drums_buf, t, 38, 0.05, 100, 0.5)

# Mezclar
mix = (
    lead_buf * 0.3 +
    pad_buf * 0.2 +
    flute_buf * 0.25 +
    guitar_buf * 0.4 +
    bass_buf * 0.5 +
    drums_buf * 0.6
)

# Normalizar
max_amp = np.max(np.abs(mix))
if max_amp > 0:
    mix = mix / max_amp * 0.85

# Reverb simple para profundidad
def simple_reverb(audio, sr=44100, decay=0.35):
    delay_ms = [60, 75, 95, 110]
    del_amps = [0.3, 0.2, 0.15, 0.1]
    wet = audio.copy()
    dry = audio.copy()
    for d_ms, d_amp in zip(delay_ms, del_amps):
        delay_s = int(sr * d_ms / 1000)
        if delay_s < len(wet):
            wet[delay_s:] += dry[:-delay_s] * d_amp * decay
    return wet * 0.7 + dry * 0.3

mix = simple_reverb(mix)

# Guardar WAV
audio = (mix * 32767).astype(np.int16)
wav_path = '/home/gerardo/Desktop/btm/jh/game/docs_audio/sources/midi/battle_theme_generated.wav'

with wave.open(wav_path, 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(audio.tobytes())

sz_mb = os.path.getsize(wav_path) / (1024*1024)
print(f"✅ WAV generado: {sz_mb:.1f} MB")
print(f"Duración: {DURATION_SEC:.1f}s ({DURATION_SEC//60:.0f}:{int(DURATION_SEC%60):02d})")
print(f"BPM: {BPM} | Bars: {TOTAL_BARS}")

# Convertir a OGG
ogg_path = '/home/gerardo/Desktop/btm/jh/game/docs_audio/sources/midi/battle_theme_generated.ogg'
r = subprocess.run([
    '/home/gerardo/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg', '-y', '-i', wav_path,
    '-acodec', 'libvorbis', '-b:a', '128k', '-ac', '2', ogg_path
], capture_output=True, text=True, timeout=30)
print(f"OGG: codigo={r.returncode}, size={os.path.getsize(ogg_path)/1024:.0f} KB")
