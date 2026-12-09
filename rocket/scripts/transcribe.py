import json
from faster_whisper import WhisperModel
import wave,numpy as np
wf=wave.open('analysis/vo16k.wav');A=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
segs,_=m.transcribe(A,language='hi',word_timestamps=True,beam_size=5,
  initial_prompt="रॉकेट, Kármán line, orbit, pitch kick, gravity turn, श्रीहरिकोटा, ISRO, Bay of Bengal, 28,000 km/h, 1,670 km/h")
out=[]
for s in segs:
    out.append({'start':s.start,'end':s.end,'text':s.text,'words':[{'w':w.word,'s':round(w.start,3),'e':round(w.end,3)} for w in s.words]})
    print(f"{s.start:7.2f}-{s.end:6.2f} {s.text}",flush=True)
json.dump(out,open('analysis/whisper_words.json','w'),ensure_ascii=False,indent=1)
