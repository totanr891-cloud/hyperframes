import json, sys
from faster_whisper import WhisperModel
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
prompt = "सेमाकाउ, सिंगापुर, लोरोंग हलुस, पुलाउ साकेंग, मैंग्रोव, कोरल रीफ, बार्ज, तुआस, Fact TR"
import numpy as np, wave
wf=wave.open(sys.argv[1]); a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
segs, info = m.transcribe(a, language='hi', word_timestamps=True, vad_filter=False, beam_size=5, initial_prompt=prompt)
out = []
for s in segs:
    out.append({'start': s.start, 'end': s.end, 'text': s.text,
                'words': [{'w': w.word, 's': round(w.start,3), 'e': round(w.end,3), 'p': round(w.probability,3)} for w in s.words]})
    print(f"{s.start:7.2f}-{s.end:7.2f} {s.text}", flush=True)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print("DONE")
