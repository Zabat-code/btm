"""Ambiente original y reproducible: lluvia suave sin truenos, bucle estéreo de 16 s."""
from pathlib import Path
import json
import subprocess
import wave

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "game/audio/ambience/amb_lluvia_suave-v1.ogg"
DOC = ROOT / "docs/puente_emocional_20261010"
RATE, SECONDS = 48000, 16
rng = np.random.default_rng(20261010)
n = RATE * SECONDS
freq = np.fft.rfftfreq(n, 1 / RATE)
# Ruido periódico filtrado: las muestras contiguas en el extremo mantienen continuidad.
filtro = (np.maximum(freq, 120) / 120) ** -.55
filtro *= (1 - np.exp(-(freq / 180) ** 2)) * np.exp(-(freq / 5500) ** 2)


def base():
    ruido = rng.normal(size=len(freq)) + 1j * rng.normal(size=len(freq))
    ruido[0] = 0
    lluvia = np.fft.irfft(ruido * filtro, n=n)
    return lluvia / np.std(lluvia)


comun = base()
canales = np.stack([.78 * comun + .38 * base(), .78 * comun + .38 * base()], axis=1) * .042
# Gotas cortas sobre hojas/tierra; sin golpes, melodía, pájaros ni voces.
for _ in range(125):
    duracion = int(rng.uniform(.018, .065) * RATE)
    t = np.arange(duracion) / RATE
    gota = rng.normal(size=duracion)
    gota = np.convolve(gota, [.22, .56, .22], mode="same")
    gota *= (1 - np.exp(-t / .0018)) * np.exp(-t / rng.uniform(.008, .019))
    indices = (rng.integers(n) + np.arange(duracion)) % n
    balance = rng.uniform(.25, .75)
    amplitud = rng.uniform(.025, .08)
    canales[indices, 0] += gota * amplitud * balance
    canales[indices, 1] += gota * amplitud * (1 - balance)
canales = np.clip(canales, -.95, .95)
DOC.mkdir(parents=True, exist_ok=True)
wav = DOC / "lluvia-fuente.wav"
with wave.open(str(wav), "wb") as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(RATE)
    f.writeframes((canales * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav),
                "-c:a", "libvorbis", "-q:a", "5", "-metadata",
                "comment=Braviestale: lluvia original generada, semilla 20261010", str(OUT)], check=True)
datos = {"archivo": str(OUT.relative_to(ROOT)), "duracion_segundos": SECONDS,
         "frecuencia": RATE, "canales": 2, "semilla": 20261010,
         "rms_dbfs": round(20 * np.log10(np.sqrt(np.mean(canales ** 2))), 2),
         "pico_dbfs": round(20 * np.log10(np.max(np.abs(canales))), 2),
         "origen": "Síntesis propia; ruido filtrado periódico y gotas discretas; sin recursos externos."}
(DOC / "lluvia.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(datos, ensure_ascii=False))
