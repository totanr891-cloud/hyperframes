import json, re, numpy as np, wave
from faster_whisper import WhisperModel
wf=wave.open('audio/vo16k.wav'); a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
dur=len(a)/16000
S=[];st=None
for l in open('analysis/silences.txt'):
    k,v=l.split(': '); v=float(v)
    if 'start' in k: st=v
    elif st is not None: S.append((st+v)/2); st=None
cuts=[0.0]
for m in S:
    if m-cuts[-1]>=6.0: cuts.append(m)
cuts.append(dur)
# split any chunk >14s at midpoint of nearest silence; else leave
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
out=[]
for i in range(len(cuts)-1):
    s0,s1=cuts[i],cuts[i+1]
    seg=a[int(s0*16000):int(s1*16000)]
    segs,_=m.transcribe(seg,language='hi',word_timestamps=True,beam_size=5,condition_on_previous_text=False,
        initial_prompt="सेमाकाउ, सिंगापुर, लोरोंग हलुस, मैंग्रोव, कोरल रीफ, बार्ज, तुआस")
    for s in segs:
        out.append({'start':s.start+s0,'end':s.end+s0,'text':s.text,'words':[{'w':w.word,'s':round(w.start+s0,3),'e':round(w.end+s0,3),'p':round(w.probability,3)} for w in s.words]})
        print(f"{s.start+s0:7.2f} {s.text}",flush=True)
json.dump(out,open('analysis/whisper_words.json','w'),ensure_ascii=False,indent=1)
print("DONE chunks",len(cuts)-1)
