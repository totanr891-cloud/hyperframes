"""Place the house SFX on a timeline and mix them under the voiceover.

Usage: python3 -I sfx_mix.py events.json voiceover.mp3 DURATION OUT_DIR
events.json: {"whoosh":[2.82,...], "boom":[...], "hit":[...], "riser":[...  # riser END times],
              "glitch":[...], "pop":[...], "shutter":[...], "sparkle":[...], "tick":[...]}
Writes OUT_DIR/sfx_track.wav and OUT_DIR/mix.wav
(VO loudnorm -15 LUFS, SFX x0.56 ~18 dB under VO, final -14 LUFS / TP -1.5, 0.8 s fade out).
"""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf

ev = json.load(open(sys.argv[1]))
vo, D, outd = sys.argv[2], float(sys.argv[3]), sys.argv[4]
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx")
SR = 48000
gain = {"whoosh": 0.9, "boom": 1.0, "hit": 0.85, "riser": 0.7, "glitch": 0.8, "pop": 0.8, "shutter": 0.6, "sparkle": 0.7, "tick": 0.55}
out = np.zeros((int(D * SR) + SR, 2))
for name, times in ev.items():
    a = sf.read(os.path.join(here, f"{name}.wav"))[0]
    for t in times:
        if name == "riser":
            t -= len(a) / SR  # riser ends on the hit
        i = int(max(0.0, t) * SR)
        seg = a[: len(out) - i]
        out[i : i + len(seg)] += seg * gain.get(name, 0.8)
sfx = os.path.join(outd, "sfx_track.wav")
sf.write(sfx, out[: int(D * SR)], SR)
fc = (
    "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=11,"
    f"apad=whole_dur={D}[v];[1:a]volume=0.56[s];[v][s]amix=inputs=2:normalize=0:duration=longest,"
    f"loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{D},afade=t=out:st={D - 0.8}:d=0.8[a]"
)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vo, "-i", sfx, "-filter_complex", fc, "-map", "[a]", "-ar", "48000", os.path.join(outd, "mix.wav")], check=True)
print("wrote", sfx, "and mix.wav")
