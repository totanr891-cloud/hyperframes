"""soft score in D minor + one quiet marimba note per text; ducked and mixed under the voice"""
import numpy as np, subprocess, re, wave, ast
from scipy.signal import butter, sosfilt, fftconvolve
SR=48000; D=103.25; n=int(SR*D); t=np.arange(n)/SR
g=np.random.default_rng(3); L=np.zeros(n); Rr=np.zeros(n)
f=lambda m:440*2**((m-69)/12)
def env(a,b,at,rl):
    return np.clip((t-a)/at,0,1)**1.5*np.clip((b-t)/rl,0,1)**1.5
# pads: chord, start, end
CH=[((38,50,57,62,65),-1,8),((34,46,53,58,62),7.5,15),((36,48,55,60,64),14.5,21.6),((38,50,53,57,64),21.4,30.8),((31,43,50,55,58),30.5,38.3),((34,46,53,57,62),38.1,46.5),((29,41,53,57,60),46,53.8),((36,48,55,60,67),53.6,58.0),((38,50,57,62,65),57.7,65.9),((31,43,50,58,62),65.7,71.9),((41,48,53,57,65),71.7,79.9),((34,46,53,58,65),79.7,87.0),((38,50,57,62,65),88.2,93.0),((29,41,53,57,60),92.8,98),((34,46,53,58,62),97.8,100.9),((38,50,57,62,65),100.6,104.5)]
for notes,a,b in CH:
    a0=max(a,0); i0,i1=int(a0*SR),min(n,int(b*SR)); T=t[i0:i1]; e=env(a,b,1.6,1.8)[i0:i1]
    for k,m in enumerate(notes):
        for dt,pan in ((-0.07,0.25),(0.0,0.5),(0.08,0.75)):
            fr=f(m+dt); ph=g.uniform(0,6.28); s=sum(np.sin(2*np.pi*fr*h*T+ph*h)/h**2.1 for h in range(1,6))
            s*=e*(0.8+0.2*np.sin(2*np.pi*(0.07+0.02*k)*T+ph))*(0.20 if m<45 else 0.13)
            L[i0:i1]+=s*(1-pan); Rr[i0:i1]+=s*pan
lp=butter(3,1500,"low",fs=SR,output="sos"); L,Rr=sosfilt(lp,L),sosfilt(lp,Rr)
def pluck(at,m,v,pan=0.5,dec=1.1,mar=False):
    i=int(at*SR); 
    if i<0 or i>=n: return
    T=np.arange(min(n-i,int(3.5*SR)))/SR; fr=f(m)
    if mar: s=np.sin(2*np.pi*fr*T)*np.exp(-T/0.42)+0.22*np.sin(2*np.pi*fr*3.93*T)*np.exp(-T/0.10)+0.05*np.sin(2*np.pi*fr*9.2*T)*np.exp(-T/0.04)
    else: s=sum(np.sin(2*np.pi*fr*h*(1+0.0004*h*h)*T)*np.exp(-T*(0.7+0.5*h)/dec)/h**1.7 for h in range(1,7))
    s*=np.minimum(T/0.006,1)*v; L[i:i+len(T)]+=s*(1-pan)*1.4; Rr[i:i+len(T)]+=s*pan*1.4
# sparse felt-piano motif following the chords
for notes,a,b in CH:
    q=max(a,0)+0.5; j=0; up=[m+12 for m in notes[2:]]
    while q<b-1.2:
        if not(3.6<q<5.2 or 36.3<q<38.4 or 86.6<q<88.6): pluck(q,up[[0,2,1,2][j%4]],0.16+0.05*g.random(),0.35+0.3*g.random(),1.5)
        q+=1.15 if 57<a<72 else 1.45; j+=1
src=open("scripts/edit.py").read(); tx=re.search(r"TXT = \[.*?\n(.*?)\n\]",src,re.S).group(1)
starts=[float(x) for x in re.findall(r"\((\d+\.\d+), \d+\.\d+, \"",tx)]; print(len(starts),"text notes")
sc=[74,77,81,79,74,77]
for i,s in enumerate(starts):
    if not 86<s<88.5: pluck(s,sc[i%6],0.17,0.5,mar=True)
# room
ir=g.normal(0,1,(int(2.6*SR),2))*np.exp(-np.arange(int(2.6*SR))/SR/0.62)[:,None]; ir=sosfilt(butter(2,3200,"low",fs=SR,output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
M=np.stack([L,Rr],1); W=np.stack([fftconvolve(M[:,c],ir[:,c])[:n] for c in (0,1)],1); M=M*0.75+W*0.40
# near silence where the story needs it
A=np.ones(n)
for a,b,lv in ((3.77,5.6,0.18),(21.35,22.3,0.25),(28.6,30.6,0.5),(36.4,38.3,0.12),(86.85,88.35,0.10)):
    d=np.clip((t-a+0.25)/0.5,0,1)*np.clip((b+0.45-t)/0.9,0,1); A*=1-(1-lv)*d
A*=np.clip(t/0.05,0,1)*np.clip((D-t)/0.35,0,1); M*=A[:,None]
M*=0.5/np.abs(M).max()
w=wave.open("assets/music.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M*32767).astype("<i2").tobytes()); w.close()
def lufs(p,flt="anull"):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af",flt+",ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",o)[-1]),float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",o)[-1])
v,vp=lufs("assets/voice.mp3"); m,_=lufs("assets/music.wav"); print("voice",v,vp,"music",m)
gv=-14.2-v-2.8; gm=-14.2-22.5-m
fc=f"[0:a]aresample=48000,highpass=f=60,volume={gv}dB,alimiter=limit=0.84:attack=3:release=60:level=false,pan=stereo|c0=c0|c1=c0,apad[v];[1:a]volume={gm}dB[m];[v][m]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.86:level=false,atrim=0:{D}[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","assets/voice.mp3","-i","assets/music.wav","-filter_complex",fc,"-map","[o]","-ar","48000","-c:a","pcm_s16le","assets/mix.wav"],check=True)
print("mix",lufs("assets/mix.wav"))
