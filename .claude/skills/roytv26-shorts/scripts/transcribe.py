"""Hindi word timestamps for the voiceover (faster-whisper medium, CPU int8).
Pass a decoded float32 array, not the path (PyAV in this env fails on paths).

Usage: python3 transcribe.py voiceover.mp3 OUT.json [START END ...]
With START END pairs it re-transcribes only those windows (use for garbled / missing spans,
add an initial_prompt with the expected numbers & names via PROMPT env var).
"""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

src, outp = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
m = WhisperModel("medium", device="cpu", compute_type="int8")
wins = [(0.0, len(a) / 16000)]
rest = [float(x) for x in sys.argv[3:]]
if rest:
    wins = list(zip(rest[0::2], rest[1::2]))
out = []
for st, en in wins:
    segs, _ = m.transcribe(a[int(st * 16000) : int(en * 16000)], language="hi", word_timestamps=True,
                           condition_on_previous_text=False, beam_size=5, initial_prompt=os.environ.get("PROMPT"))
    for s in segs:
        out.append({"s": s.start + st, "e": s.end + st, "t": s.text, "w": [(w.start + st, w.end + st, w.word) for w in s.words]})
        print(f"{s.start + st:7.2f}-{s.end + st:7.2f} {s.text}")
json.dump(out, open(outp, "w"), ensure_ascii=False, indent=1)
