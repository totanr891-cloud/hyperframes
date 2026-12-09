import json, numpy as np, wave
from faster_whisper import WhisperModel
wf=wave.open('analysis/vo16k.wav');A=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
dur=len(A)/16000
S=[]
for l in open('analysis/silences.txt'):
    e,d=map(float,l.split()); S.append(e-d/2)
cuts=[0.0]
for m in S:
    if m-cuts[-1]>=3.0: cuts.append(m)
cuts.append(dur)
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
out=[]
for i in range(len(cuts)-1):
    s0,s1=cuts[i],cuts[i+1]
    segs,_=m.transcribe(A[int(s0*16000):int(s1*16000)],language='hi',word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
    for s in segs:
        ws=[{'w':w.word.strip(),'s':round(w.start+s0,3),'e':round(w.end+s0,3)} for w in s.words]
        out.append({'start':s.start+s0,'end':s.end+s0,'text':s.text,'words':ws})
        print(f"{s.start+s0:6.2f} "+' '.join(f"{w['w']}@{w['s']:.2f}" for w in ws),flush=True)
json.dump(out,open('analysis/whisper_words.json','w'),ensure_ascii=False,indent=1)
