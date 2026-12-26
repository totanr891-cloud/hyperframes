import json,sys,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(open("assets/v16.wav","rb").read()[44:],dtype=np.int16).astype(np.float32)/32768
m=WhisperModel("medium",device="cpu",compute_type="int8",cpu_threads=4)
cuts=[81.8,88.0,95.7,103.25]
out=[]
for s,e in zip(cuts,cuts[1:]):
    seg,_=m.transcribe(np.concatenate([a[int(s*16000):int(e*16000)],np.zeros(8000,np.float32)]),language="hi",word_timestamps=True,beam_size=1,condition_on_previous_text=False)
    w=[(x.word.strip(),round(x.start+s,2),round(x.end+s,2)) for g in seg for x in g.words]
    print(f"{s}:"," ".join(f"{t}@{b}" for t,b,_ in w),flush=True); out+=w
json.dump(out,open("assets/words_tail.json","w"),ensure_ascii=False)
