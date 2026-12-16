import json, sys, numpy as np
from faster_whisper import WhisperModel
a = np.fromfile("vo16k.f32", dtype=np.float32)
sr = 16000
# frame energy (20 ms)
hop = 320
e = np.sqrt(np.convolve(a**2, np.ones(hop)/hop, 'same')[::hop])
db = 20*np.log10(e+1e-9)
thr = np.percentile(db, 20) + 6
sil = db < thr
# candidate cut points: centres of silent runs >= 0.25 s
cuts = []
i = 0
while i < len(sil):
    if sil[i]:
        j = i
        while j < len(sil) and sil[j]: j += 1
        if (j-i)*0.02 >= 0.25: cuts.append(((i+j)/2*0.02, (j-i)*0.02))
        i = j
    else: i += 1
dur = len(a)/sr
chunks = []; start = 0.0
while start < dur - 0.5:
    best = None
    for c, L in cuts:
        if start + 8 <= c <= start + 22:
            if best is None or L > best[1] or (L >= best[1]*0.8 and c > best[0]): best = (c, L)
    end = best[0] if best else min(dur, start+20)
    if dur - end < 4: end = dur
    chunks.append((start, end)); start = end
print(len(chunks), "chunks", file=sys.stderr)
m = WhisperModel(sys.argv[2] if len(sys.argv)>2 else "large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
prompt = "Great Pyramid, Khufu, Merer, diary, Wadi al-Jarf, Pierre Tallet, Tura, Akhet-Khufu, Giza, Cairo, Nile, Ankhhaf, Boston, Aswan, Amsterdam, sledge, Hatnub, ramp, Big Void, cosmic rays, Grand Gallery, Fact TR"
out = []
for s0, s1 in chunks:
    seg = a[int(s0*sr):int(s1*sr)]
    segs, _ = m.transcribe(seg, language="hi", word_timestamps=True, initial_prompt=prompt, vad_filter=False, condition_on_previous_text=False, beam_size=3)
    for s in segs:
        ws = [{"w": w.word, "s": round(w.start+s0, 3), "e": round(w.end+s0, 3), "p": w.probability} for w in s.words]
        out.append({"start": s.start+s0, "end": s.end+s0, "text": s.text, "words": ws})
        print(f"{s.start+s0:7.2f} {s.end+s0:7.2f} {s.text}", flush=True)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
