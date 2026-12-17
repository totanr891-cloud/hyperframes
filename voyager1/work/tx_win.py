import json, sys, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
a = np.fromfile("work/vo16k.f32", dtype=np.float32)
out = {}
WINS=json.load(open(sys.argv[1]))
for a0, a1, prompt in WINS:
    seg = a[int(a0*16000):int(a1*16000)]
    segs, _ = m.transcribe(seg, language="hi", word_timestamps=True, initial_prompt=prompt, vad_filter=False, condition_on_previous_text=False, beam_size=5)
    ws = []
    for s in segs:
        for w in s.words: ws.append({"w": w.word, "s": round(w.start + a0, 2), "e": round(w.end + a0, 2)})
    out[f"{a0}-{a1}"] = ws
    print(" ".join(f"{w['w'].strip()}@{w['s']:.2f}" for w in ws), flush=True)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
