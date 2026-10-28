"""Una gota original, pequeña y amortiguada; sin trueno ni música."""
from pathlib import Path
import json
import subprocess
import wave
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/dialogos_grandes_20261010"
DOC.mkdir(parents=True, exist_ok=True)
RATE = 48000
rng = np.random.default_rng(20261011)
t = np.arange(int(RATE * 1.05)) / RATE
gota = np.zeros_like(t)
u = t - .035
idx = u >= 0
v = u[idx]
# Impacto pequeño de agua y resonancia corta de una gota en un recipiente.
impacto = rng.normal(size=v.size) * np.exp(-v / .006)
impacto = np.convolve(impacto, [.25, .5, .25], mode="same")
resonancia = (np.sin(2*np.pi*(780*v + 190*v*v)) * np.exp(-v/.055)
              + .35*np.sin(2*np.pi*1320*v) * np.exp(-v/.030))
gota[idx] = .32 * impacto + resonancia * (1-np.exp(-v/.0015))
gota *= .16 / max(np.max(np.abs(gota)), 1e-9)
# Eco muy bajo: la gota está dentro de la casa, lejos del interlocutor.
eco = np.zeros_like(gota)
delay = int(.073 * RATE)
eco[delay:] = gota[:-delay] * .13
canales = np.stack([gota + eco, .88*gota + .9*eco], axis=1)
wav = DOC / "gotera-fuente.wav"
with wave.open(str(wav), "wb") as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(RATE)
    f.writeframes((canales * 32767).astype("<i2").tobytes())
out = ROOT / "game/audio/ambience/gotera_karmilla-v1.ogg"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav),
                "-c:a", "libvorbis", "-q:a", "5", str(out)], check=True)
datos = {"archivo":str(out.relative_to(ROOT)), "duracion_segundos":1.05,
         "origen":"Síntesis propia, semilla 20261011", "intervalo_en_juego":90,
         "volumen_en_juego":.18, "pico_dbfs":round(20*np.log10(np.max(np.abs(canales))),2)}
(DOC / "gotera.json").write_text(json.dumps(datos,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(datos,ensure_ascii=False))
