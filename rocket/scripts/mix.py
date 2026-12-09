"""Roy Tv 26 rockets: synth SFX + dark drone pad under processed VO; 2-pass loudnorm -14 LUFS / TP<=-1.5."""
import json, subprocess, numpy as np, wave
SR = 48000
ROOT = '/home/user/hyperframes/rocket'
meta = json.load(open(f'{ROOT}/film/build_meta.json'))
TOTAL = 109.9
N = int(round(TOTAL * SR))
rng = np.random.default_rng(26)

def fftfilt(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))

def lp(x, cut):
    a = np.exp(-2 * np.pi * np.asarray(cut) / SR) * np.ones(len(x))
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc; y[i] = acc
    return y

def whoosh(d=0.6):
    n = int(d * SR); t = np.linspace(0, 1, n); nz = rng.standard_normal(n)
    cut = 300 + 5200 * np.sin(np.pi * t) ** 2
    return (lp(nz, cut) - lp(nz, cut * 0.25)) * np.sin(np.pi * t) ** 1.5 * 0.9

def swish(d=0.32):
    n = int(d * SR); t = np.linspace(0, 1, n); nz = rng.standard_normal(n)
    cut = 1500 + 7000 * t
    return (lp(nz, cut) - lp(nz, cut * 0.4)) * np.sin(np.pi * t) ** 2 * 0.7

def hit(d=0.6):
    n = int(d * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 9) + 46
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = lp(rng.standard_normal(n), 2500) * np.exp(-t * 60) * 0.8
    return (body + click) * 0.9

def sub(d=2.0):
    n = int(d * SR); t = np.arange(n) / SR
    f = 62 * np.exp(-t * 1.6) + 30
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.9)
    y += 0.3 * lp(rng.standard_normal(n), 300) * np.exp(-t * 9)
    return np.tanh(y * 1.8) * 0.95

def tick(d=0.08):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2600 * t) * 0.5 + lp(rng.standard_normal(n), 6000) * 0.4) * np.exp(-t * 80) * 0.7

def pop(d=0.18):
    n = int(d * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 26) * 0.7

def thud(d=0.4):
    n = int(d * SR); t = np.arange(n) / SR
    f = 90 * np.exp(-t * 12) + 40
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) + 0.4 * lp(rng.standard_normal(n), 900) * np.exp(-t * 25)) * 0.8

def rumble(d=2.4):
    n = int(d * SR); t = np.arange(n) / SR
    y = fftfilt(rng.standard_normal(n), 25, 220) * 3.2 + fftfilt(rng.standard_normal(n), 220, 1800) * 0.5
    e = np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.8)
    return np.tanh(y * e * 1.4) * 0.8

def riser(d=1.1):
    n = int(d * SR); t = np.linspace(0, 1, n); nz = rng.standard_normal(n)
    y = lp(nz, 400 + 6000 * t ** 2) * t ** 2 + 0.3 * np.sin(2 * np.pi * np.cumsum(180 + 500 * t ** 2) / SR) * t ** 2
    return y * 0.8

def freeze(d=0.9):
    n = int(d * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 880 * t) * 0.3 + np.sin(2 * np.pi * 1320 * t) * 0.15 + lp(rng.standard_normal(n), 3000) * 0.3
    return y * np.exp(-t * 5) * 0.8

def fall(d=2.2):
    n = int(d * SR); t = np.arange(n) / SR
    f = 1400 * np.exp(-t * 1.3) + 180
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.1) * np.exp(-t * 0.9) * 0.35

def throw(d=0.45):
    n = int(d * SR); t = np.linspace(0, 1, n); nz = rng.standard_normal(n)
    return (lp(nz, 2500 + 3000 * t) - lp(nz, 600)) * np.sin(np.pi * t) ** 2 * 0.8

def chime(d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in ((1318.5, .5, 2.5), (1975.5, .35, 3), (2637, .2, 4), (987.8, .3, 2)))
    y[int(0.09 * SR):] += 0.6 * y[:n - int(0.09 * SR)] * 0.6
    return y * np.minimum(1, t / 0.004) * 0.6

def drop(d=0.5):
    n = int(d * SR); t = np.arange(n) / SR
    f = 700 * np.exp(-t * 14) + 140
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.7

GEN = dict(whoosh=whoosh, swish=swish, hit=hit, sub=sub, tick=tick, pop=pop, thud=thud, rumble=rumble, riser=riser, freeze=freeze, fall=fall, throw=throw, chime=chime, drop=drop)
LEVEL = dict(whoosh=0.17, swish=0.10, hit=0.21, sub=0.42, tick=0.07, pop=0.10, thud=0.18, rumble=0.22, riser=0.12, freeze=0.12, fall=0.11, throw=0.12, chime=0.16, drop=0.16)
cache = {}
sfx = np.zeros((N, 2))
for k, (t, kind, gain) in enumerate(sorted(meta['sfx'])):
    if kind not in cache:
        cache[kind] = [GEN[kind]() for _ in range(3)]
    s = cache[kind][k % 3] * LEVEL[kind] * gain
    i0 = int(t * SR) - (int(0.6 * SR) if kind == 'riser' else 0)
    i0 = max(0, i0); i1 = min(N, i0 + len(s))
    if i1 <= i0: continue
    pan = 0.5 + 0.16 * np.sin(k * 1.7)
    sfx[i0:i1, 0] += s[:i1 - i0] * (1 - pan) * 1.4
    sfx[i0:i1, 1] += s[:i1 - i0] * pan * 1.4

# dark cinematic pad (A minor), slow swells, rise in the last 6 s
t = np.arange(N) / SR
pad = np.zeros(N)
for f, a in ((55, .5), (82.41, .35), (110, .3), (130.81, .18), (164.81, .12), (220, .06)):
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (0.05 + f / 5000) * t + f)
    pad += a * lfo * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 1.003 * t))
air = fftfilt(rng.standard_normal(N), 300, 2400)
air /= np.abs(air).max()
pad += 0.25 * air * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t) ** 2)
pad /= np.sqrt(np.mean(pad ** 2))
g = 10 ** (-30 / 20) * np.ones(N)
g *= np.minimum(1, t / 0.4)
rise = np.clip((t - (TOTAL - 6.5)) / 6.0, 0, 1)
g *= 10 ** (8 * rise / 20)
g *= np.clip((TOTAL - t) / 0.25, 0, 1)  # tiny tail fade into the loop
pad *= g
padst = np.stack([pad, np.roll(pad, int(0.012 * SR))], axis=1)

# voice: compression + de-ess
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{ROOT}/assets/raw/vo.mp3', '-af',
                      'highpass=f=70,deesser=i=0.4:m=0.5:f=0.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2',
                      '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
voice = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
out = np.zeros((N, 2)); out[:min(N, len(voice))] = voice[:N]
venv = np.abs(out).mean(axis=1); win = int(0.08 * SR)
venv = np.convolve(venv, np.ones(win) / win, mode='same')
vn = np.clip(venv / (np.percentile(venv, 95) * 0.6), 0, 1)
out += sfx * (1 - 0.4 * vn)[:, None] + padst * (1 - 0.35 * vn)[:, None]
peak = np.abs(out).max()
if peak > 0.98: out *= 0.98 / peak
with wave.open(f'{ROOT}/audio/mix_raw.wav', 'wb') as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{ROOT}/audio/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{ROOT}/audio/mix_raw.wav', '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', f'{ROOT}/audio/final_mix.wav'], check=True)
print('sfx', len(meta['sfx']), 'peak', round(peak, 3), 'in', m['input_i'], m['input_tp'])
