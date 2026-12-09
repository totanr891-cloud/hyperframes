"""Synthesize light SFX at the edit's cue points and mix them under the voiceover.
Output: audio/mix_raw.wav (48k stereo float) -> loudnorm to -14 LUFS / -1 dBTP -> audio/final_mix.wav"""
import json, subprocess, numpy as np, wave, sys

SR = 48000
ROOT = '/home/user/hyperframes/semakau'
meta = json.load(open(f'{ROOT}/film/build_meta.json'))
TOTAL = max(b[1] for b in meta['bounds'].values())
N = int(round(TOTAL * SR))
rng = np.random.default_rng(42)


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def lp(x, cut):
    # one-pole low-pass, cut may be array
    a = np.exp(-2 * np.pi * np.asarray(cut) / SR) * np.ones(len(x))
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def whoosh(d=0.6):
    n = int(d * SR); t = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    cut = 300 + 5200 * np.sin(np.pi * t) ** 2
    y = lp(noise, cut) - lp(noise, cut * 0.25)
    return y * np.sin(np.pi * t) ** 1.5 * 0.9


def hit(d=0.55):
    n = int(d * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 9) + 48
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = lp(rng.standard_normal(n), 2500) * np.exp(-t * 60) * 0.8
    return (body + click) * 0.9


def bass(d=1.3):
    n = int(d * SR); t = np.arange(n) / SR
    f = 70 * np.exp(-t * 2.2) + 32
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    y += 0.25 * lp(rng.standard_normal(n), 400) * np.exp(-t * 14)
    return np.tanh(y * 1.6) * 0.9


def tick(d=0.09):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2400 * t) * 0.5 + lp(rng.standard_normal(n), 6000) * 0.5) * np.exp(-t * 70) * 0.7


def riser(d=1.1):
    n = int(d * SR); t = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    y = lp(noise, 400 + 6000 * t ** 2) * t ** 2
    y += 0.3 * np.sin(2 * np.pi * np.cumsum(180 + 500 * t ** 2) / SR) * t ** 2
    return y * env(n, 0, 0.05) * 0.8


def freeze(d=0.9):
    n = int(d * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 880 * t) * 0.3 + np.sin(2 * np.pi * 1320 * t) * 0.15
    y += lp(rng.standard_normal(n), 3000) * 0.3
    return y * np.exp(-t * 5) * 0.8


GEN = {'whoosh': whoosh, 'hit': hit, 'bass': bass, 'tick': tick, 'riser': riser, 'freeze': freeze}
LEVEL = {'whoosh': 0.16, 'hit': 0.20, 'bass': 0.30, 'tick': 0.09, 'riser': 0.13, 'freeze': 0.12}
cache = {}
sfx = np.zeros((N, 2))
for k, (t, kind, gain) in enumerate(sorted(meta['sfx'])):
    if kind not in cache:
        cache[kind] = [GEN[kind]() for _ in range(3)]  # 3 variants
    s = cache[kind][k % 3] * LEVEL[kind] * gain
    i0 = int(t * SR)
    if kind == 'riser':
        i0 = max(0, i0 - int(0.6 * SR))
    i1 = min(N, i0 + len(s))
    if i1 <= i0: continue
    pan = 0.5 + 0.18 * np.sin(k * 1.7)
    sfx[i0:i1, 0] += s[:i1 - i0] * (1 - pan) * 1.4
    sfx[i0:i1, 1] += s[:i1 - i0] * pan * 1.4

# voice
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{ROOT}/audio/voiceover.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
voice = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
out = np.zeros((N, 2))
out[:min(N, len(voice))] = voice[:N]
# gentle sidechain: duck SFX under voice energy
venv = np.abs(out).mean(axis=1)
win = int(0.05 * SR)
venv = np.convolve(venv, np.ones(win) / win, mode='same')
duck = 1.0 - 0.45 * np.clip(venv / (venv.max() * 0.35), 0, 1)
out += sfx * duck[:, None]
peak = np.abs(out).max()
if peak > 0.98:
    out *= 0.98 / peak
print('sfx events', len(meta['sfx']), 'total', TOTAL, 'peak', peak)
with wave.open(f'{ROOT}/audio/mix_raw.wav', 'wb') as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((out * 32767).astype('<i2').tobytes())
# two-pass loudnorm
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{ROOT}/audio/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
js = r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1]
m = json.loads(js)
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{ROOT}/audio/mix_raw.wav', '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', f'{ROOT}/audio/final_mix.wav'], check=True)
print('loudnorm in', m['input_i'], m['input_tp'])
