import numpy as np, json, subprocess, scipy.signal as ss
from scipy.ndimage import minimum_filter1d, uniform_filter1d
SR=48000; DUR=98.728; N=int(DUR*SR)
C={k:v['t'] for k,v in json.load(open('../timing.json'))['cues'].items()}
T=json.load(open('sceneT.json'))
raw=subprocess.run(['ffmpeg','-v','error','-i','../audio/voiceover.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(np.float64); vo=np.zeros(N); vo[:len(v)]=v[:N]
rng=np.random.default_rng(26); t=np.arange(N)/SR
def env_a(n,a,r):
    e=np.ones(n); a=int(a*SR); r=int(r*SR); e[:a]=np.linspace(0,1,a)**2 if a else 1
    if r: e[-r:]*=np.linspace(1,0,r)**2
    return e
# ---- pad: soft A-minor-ish drone, detuned sines + filtered noise, slow chord drift
pad=np.zeros(N)
chords=[[110,164.8,220,261.6],[98,146.8,196,246.9],[87.3,130.8,174.6,220],[110,164.8,220,329.6]]
seg=12.0
for i,ch in enumerate(chords*3):
    s=int(max(0,i*seg-3)*SR); e=min(N,int((i*seg+seg+3)*SR))
    if s>=N: break
    tt=t[s:e]; x=np.zeros(e-s)
    for k,f in enumerate(ch):
        for d in (-0.6,0.6):
            x+=np.sin(2*np.pi*(f+d)*tt+k)*(0.5 if k<2 else 0.3)*(1+0.3*np.sin(2*np.pi*0.07*tt+k))
    x*=np.hanning(e-s)**0.5; pad[s:e]+=x
nz=rng.standard_normal(N); b,a=ss.butter(2,[200/(SR/2),1200/(SR/2)],'band'); pad+=ss.lfilter(b,a,nz)*3*(0.6+0.4*np.sin(2*np.pi*0.05*t))
b,a=ss.butter(2,1800/(SR/2)); pad=ss.lfilter(b,a,pad)
pad/=np.sqrt(np.mean(pad**2))
# ---- voice envelope for ducking
ve=np.sqrt(uniform_filter1d(vo**2,int(0.05*SR))); ve=ve/np.percentile(ve,95)
act=np.clip((ve-0.08)/0.25,0,1); act=uniform_filter1d(minimum_filter1d(-act,1)*-1,int(0.3*SR))
duck=1-0.55*act      # ~ -7 dB while speaking
g=np.ones(N)
def dip(t0,t1,depth=0.12,f=0.4):
    i0,i1=int(t0*SR),int(t1*SR); m=np.ones(N); m[i0:i1]=depth
    fr=int(f*SR); m[max(0,i0-fr):i0]=np.linspace(1,depth,i0-max(0,i0-fr)); m[i1:i1+fr]=np.linspace(depth,1,len(m[i1:i1+fr])); return m
g*=dip(C['lagbhag20']+0.2,C['milta']-0.1,0.18,0.6); g*=dip(C['chhota']-0.05,C['earth_hai']+0.2,0.15,0.3)
g*=dip(C['nahi_pata']+0.3,C['aap']+0.1,0.1,0.3)
g*=env_a(N,2.0,2.5)
pad*=duck*g
# ---- sfx
sfx=np.zeros(N)
def put(x,t0,gain):
    i=int(t0*SR); x=x[:max(0,N-i)]; sfx[i:i+len(x)]+=x*gain
def whoosh(d=0.6,up=True,lo=300,hi=3000):
    n=int(d*SR); x=rng.standard_normal(n); out=np.zeros(n); blk=512
    zi=None
    for j in range(0,n,blk):
        p=j/n; fc=lo*(hi/lo)**(p if up else 1-p)
        b,a=ss.butter(2,[fc*0.6/(SR/2),min(0.95,fc*1.6/(SR/2))],'band')
        if zi is None: zi=ss.lfilter_zi(b,a)*0
        out[j:j+blk],zi=ss.lfilter(b,a,x[j:j+blk],zi=zi)
    e=np.sin(np.pi*np.linspace(0,1,n))**2; return out*e/np.max(np.abs(out*e))
def chime(f=880,d=2.5):
    tt=np.arange(int(d*SR))/SR; x=sum(np.sin(2*np.pi*f*m*tt)*np.exp(-tt*(2.2+m))*w for m,w in ((1,1),(2.01,.35),(3.0,.15),(4.2,.08)))
    x*=np.minimum(1,tt/0.005); return x/np.max(np.abs(x))
def shimmer(d=1.4):
    tt=np.arange(int(d*SR))/SR; x=sum(np.sin(2*np.pi*f*tt+f) for f in (1760,2217,2637,3520))*(0.5+0.5*np.sin(2*np.pi*11*tt))
    x*=np.sin(np.pi*tt/d)**2; return x/np.max(np.abs(x))
def tick():
    n=int(0.03*SR); x=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*250); b,a=ss.butter(2,2500/(SR/2),'high'); x=ss.lfilter(b,a,x); return x/np.max(np.abs(x))
def lift(d=1.6):
    tt=np.arange(int(d*SR))/SR; f=220*2**(tt/d*1.0); x=np.sin(2*np.pi*np.cumsum(f)/SR)+0.5*np.sin(2*np.pi*np.cumsum(f*1.5)/SR)
    x*=(tt/d)**1.5*np.exp(-np.maximum(0,tt-d*0.8)*8); return x/np.max(np.abs(x))
W=0.05  # whoosh gain (soft)
for k in range(5): put(tick(),C['hello']-0.05+k*0.07,0.05)
put(whoosh(0.7,True),C['two_days']-0.95,W); put(whoosh(0.7,False),C['two_days']-0.25,W)
put(chime(880),C['two_days']+0.05,0.06); put(chime(1320),C['two_days']+0.08,0.025)
put(shimmer(1.6),C['light_speed']-0.1,0.035); put(whoosh(1.0,True,500,6000),T['streak']-0.1,0.05)
for k in ('p01','s2','s3','gB','ai3','ai4','s5','f1','io','sat','gC','s6','map','s7','gE','p13','s8','reset','days','s9','s10','p14','p15','s11','s12'):
    put(whoosh(0.5,True,400,4000),T[k]-0.3,0.03)
put(chime(660),C['voyager_found']+0.05,0.04)
put(chime(990,1.8),C['chhota']+0.05,0.03)
put(lift(1.6),T['alive']-0.3,0.04); put(chime(880),T['alive']+1.2,0.04)
put(chime(523,3),C['golden'],0.035); put(shimmer(2.0),T['disc'],0.02)
for k in range(10): put(tick(),C['comment']+0.1+k*0.07,0.04)
put(shimmer(1.2),T['end']-2.6,0.025)
# ---- mix: pad ~22 dB under voice rms
vr=np.sqrt(np.mean(vo[np.abs(vo)>0.02]**2)); pr=np.sqrt(np.mean(pad[pad!=0]**2))
mix=vo+pad*(vr/pr)*10**(-22/20)+sfx
np.save('mix_pre.npy',mix.astype(np.float32))
# ---- loudness: limiter (4x oversampled peak detect, 5 ms lookahead) + gain to -14 LUFS
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    I=float(p.split('I:')[-1].split('LUFS')[0]); P=float(p.split('Peak:')[-1].split('dBFS')[0]); return I,P
def limit(x,ceil):
    up=ss.resample_poly(x,4,1); pk=np.abs(up).reshape(-1,4).max(1)[:len(x)]
    gr=np.minimum(1,ceil/np.maximum(pk,1e-9)); la=int(0.005*SR)
    gr=minimum_filter1d(gr,2*la+1); gr=np.convolve(gr,np.hanning(2*la+1)/np.hanning(2*la+1).sum(),'same')
    return x*np.minimum(gr,1)
gain=1.0
for it in range(10):
    y=limit(mix*gain,10**(-1.8/20)); I,P=lufs(y); print(it,I,P)
    if abs(I+14)<0.1 and P<-1: break
    gain*=10**((-14-I)/20*1.6)
y=y.astype(np.float32); y.tofile('mix.f32')
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','mix.f32','-ac','2','-c:a','pcm_s16le','../out/mix.wav'])
