import json, sys
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[3] if len(sys.argv)>3 else "large-v3", device="cpu", compute_type="int8", cpu_threads=4)
prompt = "Great Pyramid, Khufu, Merer, diary, Wadi al-Jarf, Tura, Akhet-Khufu, Giza, Cairo, Nile, Ankhhaf, Boston, Aswan, Amsterdam, sledge, Hatnub, ramp, Big Void, cosmic rays, Grand Gallery, Fact TR"
import numpy as np
audio=np.fromfile(sys.argv[1],dtype=np.float32)
segs, info = m.transcribe(audio, language="hi", word_timestamps=True, initial_prompt=prompt, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=250, speech_pad_ms=120), condition_on_previous_text=False, beam_size=2)
out=[]
for s in segs:
    out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":w.word,"s":w.start,"e":w.end,"p":w.probability} for w in s.words]})
    print(f"{s.start:7.2f} {s.end:7.2f} {s.text}", flush=True)
json.dump(out, open(sys.argv[2],"w"), ensure_ascii=False, indent=1)
