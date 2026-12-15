"""Roy Tv 26 mix: VO on top, ambient pad at about -26 dB ducked under the voice, soft SFX only."""
import subprocess, sys

ROOT = "/home/user/hyperframes/roy-planets"
A = ROOT + "/work/audio/"
TOTAL = 109.4
OUT = sys.argv[1] if len(sys.argv) > 1 else A + "mix.wav"

whoosh = [14.08, 22.8, 36.3, 40.95, 44.4, 57.78, 66.4, 69.0, 77.5, 84.5, 87.5, 93.4, 97.3, 101.1, 103.3]
shimmer = [24.96, 28.26, 31.32, 39.66, 43.64, 46.9, 50.54, 86.9]
counters = [(4.6, 1.1), (20.82, 1.0), (55.34, 1.0), (75.56, 1.0), (79.44, 1.1), (91.56, 0.8), (94.94, 0.6), (98.32, 0.8)]
click = 107.58

inputs = ["-i", ROOT + "/assets/audio/vo.mp3", "-i", A + "music.wav"]
flt, mix, n = [], [], 2
flt.append(f"[1:a]atrim=0:{TOTAL},volume=-12dB,afade=t=in:d=2,afade=t=out:st={TOTAL-2.5}:d=2.5,aformat=channel_layouts=stereo[mus]")
flt.append("[0:a]aformat=channel_layouts=stereo,asplit=2[vo][vosc]")
flt.append("[mus][vosc]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=500:makeup=1[musd]")
mix += ["[vo]", "[musd]"]

def add(f, t, vol):
    global n
    inputs.extend(["-i", A + f])
    d = int(max(0, t) * 1000)
    flt.append(f"[{n}:a]volume={vol}dB,aformat=channel_layouts=stereo,adelay={d}|{d}[s{n}]")
    mix.append(f"[s{n}]"); n += 1

for t in whoosh: add("whoosh.wav", t - 0.3, -20)
for t in shimmer: add("shimmer.wav", t - 0.05, -18)
for t0, d in counters:
    k = 0
    while k * 0.09 < d * 0.8:
        add("tick.wav", t0 + k * 0.09 * (1 + k * 0.06), -26 - k * 0.6); k += 1
add("click.wav", click, -14)

flt.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,apad=whole_dur={TOTAL},atrim=0:{TOTAL},alimiter=limit=0.88:level=false[out]")
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + ["-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "48000", OUT]
subprocess.run(cmd, check=True)
print("wrote", OUT, "inputs", n)
