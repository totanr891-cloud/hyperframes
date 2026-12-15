"""Soft ambient space pad + gentle UI sounds. Deterministic (seeded). No booms."""
import numpy as np, wave
SR=48000; rng=np.random.default_rng(26)
def save(name,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16)
    if y.ndim==1: y=np.stack([y,y],1)
    w=wave.open(f"/home/user/hyperframes/roy-planets/work/audio/{name}.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); s=0.0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
# ---- pad: slow evolving chords (Am9 / Fmaj7 / Cmaj7 / Em7), detuned sines, 110 s
T=112; t=np.arange(int(T*SR))/SR
chords=[[57,64,67,71,76],[53,60,64,69,72],[48,55,64,67,71],[52,59,62,67,74]]
L=np.zeros_like(t); R=np.zeros_like(t); seg=14.0
for k in range(int(T/seg)+2):
    ch=chords[k%4]; t0=k*seg-3
    env=np.clip((t-t0)/5,0,1)*np.clip((t0+seg+6-t)/5,0,1); env=np.sin(env*np.pi/2)**2
    if env.max()==0: continue
    for j,n in enumerate(ch):
        f=440*2**((n-69)/12)
        for d,pan in ((-0.07,0.3),(0.07,0.7)):
            ph=rng.uniform(0,6.28); sig=np.sin(2*np.pi*(f*(1+d/100))*t+ph+0.3*np.sin(2*np.pi*0.07*t+j))
            a=env*(0.09 if j<2 else 0.06)
            L+=sig*a*(1-pan); R+=sig*a*pan
# sub drone + airy noise
sub=0.08*np.sin(2*np.pi*55*t)*(0.6+0.4*np.sin(2*np.pi*0.05*t))
air=lp(rng.normal(0,1,len(t)).astype(np.float64),0.02)*0.05
L+=sub+air; R+=sub+np.roll(air,4000)
# soft fade in/out
fade=np.clip(t/3,0,1)*np.clip((T-t)/4,0,1); L*=fade; R*=fade
m=max(abs(L).max(),abs(R).max()); save("music",np.stack([L/m*0.8,R/m*0.8],1))
# ---- shimmer (lock-in): bell partials, soft attack
d=1.6; t=np.arange(int(d*SR))/SR; x=np.zeros_like(t)
for f,a in ((1760,0.5),(2637,0.35),(3520,0.25),(5274,0.15)):
    x+=a*np.sin(2*np.pi*f*t)*np.exp(-t*3.2)
x*=np.clip(t/0.015,0,1); save("shimmer",x/abs(x).max()*0.6)
# ---- tick (counter UI): tiny filtered click
d=0.06; t=np.arange(int(d*SR))/SR; x=np.sin(2*np.pi*2400*t)*np.exp(-t*90); save("tick",x*0.5)
# ---- soft whoosh: band-passed noise swell
d=1.0; t=np.arange(int(d*SR))/SR; n=rng.normal(0,1,len(t)); env=np.sin(np.clip(t/d,0,1)*np.pi)**2
x=lp(n,0.08)-lp(n,0.01); x*=env; save("whoosh",x/abs(x).max()*0.7)
# ---- click (subscribe): soft UI click
d=0.12; t=np.arange(int(d*SR))/SR; x=(np.sin(2*np.pi*1200*t)+0.5*np.sin(2*np.pi*3000*t))*np.exp(-t*60); save("click",x/abs(x).max()*0.5)
print("ok")
