import json,sys,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device="cpu",compute_type="int8",cpu_threads=4)
seg,_=m.transcribe(np.frombuffer(open("assets/v16.wav","rb").read()[44:],dtype=np.int16).astype(np.float32)/32768,language="hi",word_timestamps=True,beam_size=2,condition_on_previous_text=False)
out=[]
for s in seg:
    print(f"[{s.start:.2f}-{s.end:.2f}]"," ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words),flush=True)
    out+=[{"w":w.word.strip(),"s":w.start,"e":w.end} for w in s.words]
json.dump(out,open("assets/words.json","w"),ensure_ascii=False,indent=0)
