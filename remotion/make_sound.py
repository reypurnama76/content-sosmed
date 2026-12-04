import json, sys, wave
import numpy as np
from scipy.signal import butter, lfilter

cfg = json.load(open(sys.argv[1]))
SR = 48000; FPS = 30; DUR = cfg["duration_s"]
N = int(SR * DUR); out = np.zeros((N, 2))
rng = np.random.default_rng(7)
t = lambda d: np.arange(int(SR * d)) / SR

def add(sig, at_frame, gain=1.0, pan=0.0):
    s = int(at_frame / FPS * SR)
    if s >= N: return
    e = min(N, s + len(sig)); sig = sig[:e - s] * gain
    out[s:e, 0] += sig * (1 - pan) * 0.53; out[s:e, 1] += sig * (1 + pan) * 0.53

def pop():
    d = t(0.16); f = np.where(d < 0.06, 880, 1320)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-d * 28)

def send():
    d = t(0.22); f = 500 + 2200 * d / 0.22
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-d * 14) * 0.6
    return s + rng.standard_normal(len(d)) * np.exp(-((d - 0.08) / 0.06) ** 2) * 0.15

def tick():
    d = t(0.03); return rng.standard_normal(len(d)) * np.exp(-d * 220) * 0.35

def chime():
    d = t(1.6)
    return sum(np.sin(2 * np.pi * f * d) * np.exp(-d * k) * a for f, k, a in [(1046.5, 2.5, .5), (1568, 3, .35), (2093, 4, .2), (1318.5, 2.8, .3)])

def whoosh():
    d = t(0.9); nz = rng.standard_normal(len(d)); o = np.zeros_like(nz)
    for i in range(0, len(d), 2400):
        fc = 300 + 3000 * (i / len(d))
        b, a = butter(2, [fc / (SR / 2), min(0.99, fc * 1.6 / (SR / 2))], 'band')
        o[i:i + 2400] = lfilter(b, a, nz[i:i + 2400])
    return o * np.sin(np.pi * d / 0.9) ** 2 * 1.2

# lo-fi bed
bpm = cfg.get("bpm", 84); beat = 60 / bpm
chords = cfg.get("chords", [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]])
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
music = np.zeros(N); bar = beat * 4
for b in range(int(DUR / bar) + 1):
    ch = chords[b % len(chords)]; s = int(b * bar * SR); L = int(bar * SR); d = np.arange(L) / SR
    pad = sum(np.sin(2 * np.pi * mf(m) * d + 0.3 * np.sin(2 * np.pi * 0.5 * d)) * 0.08 + np.sin(2 * np.pi * mf(m) * 2.003 * d) * 0.02 for m in ch)
    pad *= np.minimum(1, d / 0.4) * np.exp(-d * 0.35)
    bass = np.sin(2 * np.pi * mf(ch[0] - 12) * d) * 0.18 * np.exp(-(d % beat) * 3)
    e = min(N, s + L); music[s:e] += (pad + bass)[:e - s]
for k in range(int(DUR / beat) + 1):
    s = int(k * beat * SR)
    if s >= N: break
    if k % 4 in (0, 2):
        d = t(0.25); kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-d * 30)) * d) * np.exp(-d * 12) * 0.5
        e = min(N, s + len(d)); music[s:e] += kick[:e - s]
    if k % 4 in (1, 3):
        d = t(0.18); sn = rng.standard_normal(len(d)) * np.exp(-d * 25) * 0.12
        e = min(N, s + len(d)); music[s:e] += sn[:e - s]
    for h in (0, 0.5):
        hs = int((k + h) * beat * SR)
        if hs >= N: continue
        d = t(0.04); hh = rng.standard_normal(len(d)) * np.exp(-d * 120) * 0.05
        e = min(N, hs + len(d)); music[hs:e] += hh[:e - hs]
b, a = butter(2, 3500 / (SR / 2)); music = lfilter(b, a, music)
mt = np.arange(N) / SR
music *= np.clip(mt / 0.6, 0, 1) * np.clip((DUR - mt) / 1.5, 0, 1)
out[:, 0] += music * 0.55; out[:, 1] += music * 0.55

for f in cfg.get("recv", []): add(pop(), f, 0.5)
for f in cfg.get("sent", []): add(send(), f, 0.45)
for st, en in cfg.get("typing", []):
    for f in np.arange(st, en, 3.2): add(tick(), f, 0.5, pan=rng.uniform(-.3, .3))
for f in cfg.get("chime", []): add(chime(), f, 0.32)
for f in cfg.get("whoosh", []): add(whoosh(), f, 0.5)

out = out / np.max(np.abs(out)) * 0.89
w = wave.open(sys.argv[2], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
print("ok", DUR)
