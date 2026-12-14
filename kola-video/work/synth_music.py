# Dark ambient documentary bed + soft whoosh/riser/wind SFX, synthesized (deterministic).
import numpy as np, wave, sys
SR=44100
def save(name,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16)
    if y.ndim==1: y=np.stack([y,y],1)
    w=wave.open(name,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
def lp(x,cut):
    return x
    a=np.exp(-2*np.pi*np.asarray(cut)/SR)*np.ones_like(x)
    y=np.empty_like(x); s=0.0
    # vectorised-ish via chunked loop
    for i in range(len(x)):
        s=a[i]*s+(1-a[i])*x[i]; y[i]=s
    return y
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 420
N=int(DUR*SR); t=np.arange(N)/SR
rng=np.random.default_rng(3)
def n2f(m): return 440*2**((m-69)/12)
# chords (midi) every 16 s : Dm, Bb, Gm, A(sus) ...
prog=[[38,50,53,57],[34,46,53,58],[31,43,50,55],[33,45,52,57],[38,50,53,60],[34,46,50,58],[36,48,55,60],[33,45,49,57]]
L=np.zeros(N); R=np.zeros(N)
seg=16.0
for k in range(int(DUR/seg)+2):
    t0=k*seg; ch=prog[k%len(prog)]
    i0=int(max(0,(t0-3))*SR); i1=int(min(DUR,t0+seg+3)*SR)
    if i0>=N: break
    tt=t[i0:i1]-(t0-3)
    env=np.clip(tt/5,0,1)*np.clip((seg+6-tt)/5,0,1); env=env**1.5
    for j,m in enumerate(ch):
        f=n2f(m)
        for det,pan in ((-0.07,0.3),(0.07,0.7)):
            ff=f*2**(det/12)
            ph=2*np.pi*ff*tt+j*1.3
            tone=np.sin(ph)+0.35*np.sin(2*ph+0.4)+0.15*np.sin(3*ph+1.1)
            amp=(0.16 if j==0 else 0.075)*env*(0.8+0.2*np.sin(2*np.pi*0.07*tt+j))
            L[i0:i1]+=tone*amp*(1-pan); R[i0:i1]+=tone*amp*pan
# sub drone
sub=0.10*np.sin(2*np.pi*n2f(26)*t)*(0.7+0.3*np.sin(2*np.pi*0.03*t))
L+=sub; R+=sub
# airy filtered noise texture
nz=rng.standard_normal(N)
from numpy.fft import rfft, irfft
def bandnoise(x,lo,hi):
    X=rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); X[(fr<lo)|(fr>hi)]=0; return irfft(X,len(x))
air=bandnoise(nz,300,1800); air/=np.abs(air).max()
L+=0.035*air*(0.6+0.4*np.sin(2*np.pi*0.05*t)); R+=0.035*np.roll(air,4410)*(0.6+0.4*np.cos(2*np.pi*0.05*t))
# gentle high shimmer bells (sparse, soft)
for k in range(int(DUR/8)):
    tb=k*8+3.0; m=[74,77,81,72,76][k%5]; f=n2f(m)
    i0=int(tb*SR); i1=min(N,i0+int(6*SR)); tt=t[i0:i1]-tb
    s=0.025*np.sin(2*np.pi*f*tt)*np.exp(-tt*0.8)*np.clip(tt/0.4,0,1)
    L[i0:i1]+=s*0.7; R[i0:i1]+=s*1.0
# fade in/out
fade=np.clip(t/4,0,1)*np.clip((DUR-t)/6,0,1)
L*=fade; R*=fade
mx=max(np.abs(L).max(),np.abs(R).max()); L/=mx*1.1; R/=mx*1.1
y=np.stack([L,R],1); y=(np.clip(y,-1,1)*32767).astype(np.int16)
w=wave.open('work/audio/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
# --- SFX ---
def env_ar(n,a,r):
    e=np.ones(n); ai=int(a*SR); ri=int(r*SR); e[:ai]=np.linspace(0,1,ai)**2; e[-ri:]=np.linspace(1,0,ri)**2; return e
# whoosh: noise band sweeping up then down, 1.2 s
n=int(1.2*SR); x=rng.standard_normal(n); tt=np.arange(n)/SR
lo=bandnoise(x,200,900); hi=bandnoise(x,900,4000)
mixr=np.sin(np.pi*tt/1.2)
wh=(lo*(1-mixr)+hi*mixr)*np.sin(np.pi*tt/1.2)**2
wh/=np.abs(wh).max(); save('work/audio/whoosh.wav',wh*0.8)
# riser: 2.5 s rising filtered noise + tone
n=int(2.5*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)
b=bandnoise(x,400,3000); ri=b*(tt/2.5)**2
tone=np.sin(2*np.pi*(220+180*tt/2.5)*tt)*0.15*(tt/2.5)**2
ri=(ri/np.abs(ri).max()+tone)*np.clip((2.5-tt)/0.15,0,1)
save('work/audio/riser.wav',ri*0.6)
# wind: 12 s slowly modulated low band noise
n=int(12*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)
wd=bandnoise(x,120,700)*(0.6+0.4*np.sin(2*np.pi*0.25*tt+1))+0.4*bandnoise(x,700,1600)*(0.5+0.5*np.sin(2*np.pi*0.17*tt))
wd/=np.abs(wd).max(); wd*=np.clip(tt/1.5,0,1)*np.clip((12-tt)/2,0,1); save('work/audio/wind.wav',wd*0.8)
# low drone (tension) 8 s
n=int(8*SR); tt=np.arange(n)/SR
dr=(np.sin(2*np.pi*55*tt)+0.5*np.sin(2*np.pi*55.4*tt)+0.25*np.sin(2*np.pi*82.5*tt))*np.clip(tt/2,0,1)*np.clip((8-tt)/2,0,1)
save('work/audio/drone.wav',dr/np.abs(dr).max()*0.7)
print('ok')
