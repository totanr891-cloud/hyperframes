import subprocess, json, numpy as np
from faster_whisper import WhisperModel
M="/root/.claude/uploads/fab603ca-8c39-5e4b-86ee-47f150bc1e97/d42ba086-Hvdh.mp3"
raw=subprocess.run(["ffmpeg","-v","error","-i",M,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
m=WhisperModel("medium",device="cpu",compute_type="int8")
segs,_=m.transcribe(a,language="hi",word_timestamps=True,vad_filter=False,
  initial_prompt="Habakkuk, Geoffrey Pyke, Pykrete, Patricia Lake, Mountbatten, Churchill, U-boats, Mid-Atlantic Gap, Max Perutz, Smithfield Market, Quebec.")
W=[]
for s in segs:
    for w in s.words: W.append([w.word.strip(), round(w.start,2), round(w.end,2)])
    print(round(s.start,2), s.text, flush=True)
json.dump(W, open("/home/user/hyperframes/ice-ship/work/words.json","w"), ensure_ascii=False)
print("DONE", len(W))
