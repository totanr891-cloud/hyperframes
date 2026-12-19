#!/usr/bin/env python3
"""Make an AI voice-over sound like ONE consistent voice from start to end.

Used for the Fact TR and Roy TV channels. AI voices generated in chunks often
drift: some sentences come out deeper, thinner or quieter. This script:

1. splits the voice at natural pauses (never cuts words, never changes timing),
2. measures each sentence's pitch (pYIN), tone (long-term spectrum) and level,
3. takes the opening third of the voice as the reference voice,
4. only with --pitch: for sentences whose pitch (clearly voiced frames only) drifted more than
   4 semitones (normal intonation already swings ~3.5), shifts the pitch part of the way back toward the reference
   with formant preservation (rubberband, tempo 1.0); a rough or creaky
   sentence at the same pitch is NOT shifted, only its tone is matched,
5. matches tone with a smooth 1/3-octave EQ (max +/-4 dB) and level,
6. compresses gently and normalises to -14 LUFS, true peak -1.5 dBFS.

Duration and word timing stay sample-identical to the input.

Usage:
    python3 voice_fix.py input.mp3 output.wav [--report report.txt]

Needs: ffmpeg with librubberband, numpy, scipy, soundfile, librosa.
"""
import argparse
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
import librosa
from scipy.signal import fftconvolve

SR = 48000


def load(path):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR),
                    "-c:a", "pcm_f32le", tmp], check=True)
    x, _ = sf.read(tmp, dtype="float32")
    os.remove(tmp)
    return x


def pauses(x, min_len=0.30):
    hop = 960
    rms = librosa.feature.rms(y=x, frame_length=2048, hop_length=hop)[0]
    db = 20 * np.log10(rms + 1e-9)
    sil = db < db.max() - 40
    cuts, run = [], 0
    for i, s in enumerate(sil):
        if s:
            run += 1
        else:
            if run * hop / SR >= min_len:
                cuts.append((i - run / 2) * hop / SR)  # middle of the pause
            run = 0
    return cuts


def median_f0(seg):
    """Median pitch of clearly voiced frames only.

    Creaky or breathy frames (low voicing probability) read as a much lower
    pitch than the voice really has; counting them made a rough-sounding
    sentence look 3+ semitones deeper and got it shifted up into a squeaky,
    wrong-sounding voice. Only frames pYIN is sure about are used.
    """
    z = librosa.resample(seg, orig_sr=SR, target_sr=16000)
    f0, _, vp = librosa.pyin(z, fmin=60, fmax=400, sr=16000, frame_length=1024, hop_length=320)
    f0 = f0[(vp > 0.6) & ~np.isnan(f0)]
    return (np.median(f0), np.percentile(f0, 75), len(f0)) if len(f0) > 20 else (np.nan, np.nan, 0)


N = 4096
FREQ = np.fft.rfftfreq(N, 1 / SR)


def ltas(z):
    fr = z[: len(z) // N * N].reshape(-1, N)
    if len(fr) == 0:
        return None
    e = (fr ** 2).mean(1)
    fr = fr[e > e.max() * 0.02]
    return (np.abs(np.fft.rfft(fr * np.hanning(N), axis=1)) ** 2).mean(0)


def active_level(z):
    fr = z[: len(z) // 480 * 480].reshape(-1, 480)
    e = np.sqrt((fr ** 2).mean(1))
    return 20 * np.log10(np.sqrt((fr[e > e.max() * 0.2] ** 2).mean()) + 1e-9)


def smooth_third_octave(g):
    out = np.zeros_like(g)
    for i, fc in enumerate(FREQ):
        if fc < 20:
            continue
        m = (FREQ >= fc / 2 ** (1 / 6)) & (FREQ <= fc * 2 ** (1 / 6))
        out[i] = g[m].mean()
    return out


def pitch_shift(seg, semitones):
    if abs(semitones) < 0.05:
        return seg
    a, b = tempfile.mktemp(suffix=".wav"), tempfile.mktemp(suffix=".wav")
    sf.write(a, seg, SR, subtype="FLOAT")
    r = 2 ** (semitones / 12)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af",
                    f"rubberband=pitch={r}:tempo=1:formant=preserved:pitchq=quality:transients=smooth:detector=soft",
                    "-c:a", "pcm_f32le", b], check=True)
    y, _ = sf.read(b, dtype="float32")
    os.remove(a); os.remove(b)
    if y.ndim > 1:
        y = y[:, 0]
    n = len(seg)
    return y[:n] if len(y) >= n else np.pad(y, (0, n - len(y)))


def stitch(x, regions, fn):
    """Process each region with fn(padded_segment, region) and crossfade 40 ms at cuts (cuts sit in pauses)."""
    out = np.zeros_like(x); wsum = np.zeros_like(x)
    pad, xf = int(0.3 * SR), int(0.04 * SR)
    for reg in regions:
        a, b = reg["a"], reg["b"]
        i0, i1 = max(0, int(a * SR) - pad), min(len(x), int(b * SR) + pad)
        y = fn(x[i0:i1], reg, int(a * SR) - i0, int(b * SR) - i0)
        win = np.zeros(i1 - i0, np.float32)
        s, e = int(a * SR) - i0, int(b * SR) - i0
        win[s:e] = 1
        if a > 0:
            win[max(0, s - xf): s + xf] = np.linspace(0, 1, s + xf - max(0, s - xf))
        if b < len(x) / SR - 0.01:
            win[e - xf: min(len(win), e + xf)] = np.linspace(1, 0, min(len(win), e + xf) - (e - xf))
        out[i0:i1] += y * win; wsum[i0:i1] += win
    return out / np.maximum(wsum, 1e-6)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--report", default=None)
    ap.add_argument("--ref-fraction", type=float, default=0.35, help="opening share used as reference voice")
    ap.add_argument("--threshold", type=float, default=4.0, help="semitones of drift before pitch is corrected (natural intonation swings ~3.5 st)")
    ap.add_argument("--strength", type=float, default=0.6, help="share of the drift that is corrected")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--pitch", action="store_true", help="also pitch-correct big drifts (off by default: natural intonation and creak fool the pitch tracker)")
    a = ap.parse_args()

    x = load(a.inp)
    dur = len(x) / SR
    cuts = [0.0] + [c for c in pauses(x) if 0.5 < c < dur - 0.5] + [dur]
    # sentences -> groups of >= 3 s so pitch medians are stable
    regions, start = [], 0.0
    for c in cuts[1:]:
        if c - start >= 7.0 or c == dur:
            regions.append({"a": start, "b": c}); start = c
    ref_end = dur * a.ref_fraction
    ref_f0 = median_f0(x[: int(ref_end * SR)])[0]
    ref_spec = ltas(x[: int(ref_end * SR)])
    log = [f"duration {dur:.2f}s, reference 0-{ref_end:.1f}s, reference pitch {ref_f0:.0f} Hz"]
    for r in regions:
        f0, _, n = median_f0(x[int(r["a"] * SR): int(r["b"] * SR)])
        drift = 12 * np.log2(f0 / ref_f0) if n else 0.0
        r["drift"] = drift
        r["shift"] = float(np.clip(-drift * a.strength, -2, 2)) if a.pitch and abs(drift) > a.threshold and r["a"] >= ref_end else 0.0

    # smooth: a lone short region between two shifted ones gets the mean shift
    for i in range(1, len(regions) - 1):
        if regions[i]["shift"] == 0 and regions[i - 1]["shift"] and regions[i + 1]["shift"]:
            regions[i]["shift"] = (regions[i - 1]["shift"] + regions[i + 1]["shift"]) / 2

    y = stitch(x, regions, lambda seg, r, s, e: pitch_shift(seg, r["shift"]))

    ref_lvl = active_level(y[: int(ref_end * SR)])

    def eq_level(seg, r, s, e):
        if r["b"] <= ref_end:
            r["eq"] = 0.0; r["gain"] = 0.0
            return seg
        S = ltas(seg[s:e])
        if S is None:
            r["eq"] = 0.0; r["gain"] = 0.0
            return seg
        d = 10 * np.log10(ref_spec / ref_spec.sum()) - 10 * np.log10(S / S.sum())
        g = np.clip(smooth_third_octave(d), -4, 4)
        g[(FREQ < 70) | (FREQ > 9000)] = 0
        H = 10 ** (g / 20)
        h = np.roll(np.fft.irfft(H), N // 2) * np.hanning(N)
        z = fftconvolve(seg, h, mode="full")[N // 2: N // 2 + len(seg)]
        gain = float(np.clip(ref_lvl - active_level(z[s:e]), -3, 4))
        r["eq"] = float(np.abs(g[(FREQ > 80) & (FREQ < 8000)]).mean()); r["gain"] = gain
        return z * 10 ** (gain / 20)

    y = stitch(y, regions, eq_level)
    tmp = tempfile.mktemp(suffix=".wav")
    sf.write(tmp, y, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af",
                    f"acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,"
                    f"loudnorm=I={a.lufs}:TP=-1.5:LRA=7", "-ar", str(SR), "-c:a", "pcm_s24le", a.out], check=True)
    os.remove(tmp)
    for r in regions:
        log.append(f"{r['a']:7.2f}-{r['b']:7.2f}  drift {r['drift']:+5.1f} st  shift {r['shift']:+4.1f} st  "
                   f"eq {r.get('eq', 0):.1f} dB  gain {r.get('gain', 0):+4.1f} dB")
    text = "\n".join(log)
    print(text)
    if a.report:
        open(a.report, "w").write(text + "\n")


if __name__ == "__main__":
    sys.exit(main())
