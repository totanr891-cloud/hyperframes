"""Final audio mix: VO on top, music very low (~-28 dB) and ducked under the voice, soft SFX only (no booms)."""
import subprocess, sys

ROOT = "/home/user/hyperframes/kola-video"
A = ROOT + "/work/audio/"
VO = ROOT + "/assets/audio/vo.mp3"
TOTAL = 414.6
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT + "/work/audio/mix.wav"

whoosh = [4.4, 17.74, 44.52, 55.54, 70.36, 81.18, 100.48, 116.72, 129.62, 159.2, 175.72, 196.24, 225.32,
          252.9, 282.74, 310.44, 327.56, 346.04, 361.2, 382.0, 393.52, 402.96, 408.48]
riser_end = [12.9, 170.66, 296.6, 314.18, 410.38]

inputs = ["-i", VO, "-i", A + "music.wav"]
flt = []
mix = []
n = 2
# music: -14 dB, faded in/out, ducked by the VO
flt.append(f"[1:a]atrim=0:{TOTAL},volume=-14dB,afade=t=in:d=3,afade=t=out:st={TOTAL-3}:d=3,aformat=channel_layouts=stereo[mus]")
flt.append("[0:a]aformat=channel_layouts=stereo,asplit=2[vo][vosc]")
flt.append("[mus][vosc]sidechaincompress=threshold=0.03:ratio=4:attack=80:release=600:makeup=1[musd]")
mix += ["[vo]", "[musd]"]
for t in whoosh:
    inputs += ["-i", A + "whoosh.wav"]
    d = int(max(0, t - 0.35) * 1000)
    flt.append(f"[{n}:a]volume=-15dB,aformat=channel_layouts=stereo,adelay={d}|{d}[s{n}]"); mix.append(f"[s{n}]"); n += 1
for t in riser_end:
    inputs += ["-i", A + "riser.wav"]
    d = int(max(0, t - 2.5) * 1000)
    flt.append(f"[{n}:a]volume=-11dB,afade=t=in:d=0.8,aformat=channel_layouts=stereo,adelay={d}|{d}[s{n}]"); mix.append(f"[s{n}]"); n += 1
# wind under the cold open (0–22 s)
inputs += ["-stream_loop", "1", "-i", A + "wind.wav"]
flt.append(f"[{n}:a]atrim=0:22,volume=-13dB,afade=t=in:d=1.5,afade=t=out:st=18:d=4,aformat=channel_layouts=stereo[s{n}]"); mix.append(f"[s{n}]"); n += 1
# wind under the abandoned-site / arctic beats
for st, ln in [(44.5, 11.0), (334.9, 11.0)]:
    inputs += ["-i", A + "wind.wav"]
    d = int(st * 1000)
    flt.append(f"[{n}:a]atrim=0:{ln},volume=-15dB,afade=t=in:d=1.5,afade=t=out:st={ln-3}:d=3,aformat=channel_layouts=stereo,adelay={d}|{d}[s{n}]"); mix.append(f"[s{n}]"); n += 1
# low drone under the 1984 accident and the heat section
for st, ln in [(175.7, 14.0), (298.3, 12.0)]:
    inputs += ["-stream_loop", "1", "-i", A + "drone.wav"]
    d = int(st * 1000)
    flt.append(f"[{n}:a]atrim=0:{ln},volume=-16dB,afade=t=in:d=2,afade=t=out:st={ln-3}:d=3,aformat=channel_layouts=stereo,adelay={d}|{d}[s{n}]"); mix.append(f"[s{n}]"); n += 1

flt.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,apad=whole_dur={TOTAL},atrim=0:{TOTAL},alimiter=limit=0.93:level=false[out]")
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + ["-filter_complex", ";".join(flt), "-map", "[out]", "-ar", "48000", OUT]
subprocess.run(cmd, check=True)
print("wrote", OUT)
