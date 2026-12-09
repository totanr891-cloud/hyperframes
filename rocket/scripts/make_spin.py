import sys,os,json,math; sys.path.insert(0,'scripts')
from globe import *
O='film/assets/globe/spin/'; os.makedirs(O,exist_ok=True)
W,H=1080,1920; R=430; CX,CY=540,900; LAT0=12
bg=starbg(W,H,(0.05,0.025,0.012),(0.16,0.08,0.03),seed=11,n=700)
N=int(9.8*30)
def lon_at(f):
    t=f/30; u=min(1,t/5.0); e=u*u*(3-2*u)
    return 125+(82-125)*e
for f in range(N):
    lon0=lon_at(f)
    g=render(1000,1000,R,500,500,lon0,LAT0,sun=(-0.45,0.35,0.82),cloud_shift=f/30*1.2)
    fr=bg.copy()
    y0,x0=CY-500,CX-500
    a=g[...,3:4]; fr[y0:y0+1000,x0:x0+1000]=fr[y0:y0+1000,x0:x0+1000]*(1-a)+g[...,:3]*a
    Image.fromarray((np.clip(fr,0,1)*255).astype(np.uint8)).save(O+f'{f:04d}.jpg',quality=93)
# metadata: equator polyline (front half) + Sriharikota + east path at final lon0=82
lons=np.linspace(-180,180,721)
x,y,v=proj(lons,np.zeros_like(lons),82,LAT0,R,CX,CY)
eq=[(round(float(a),1),round(float(b),1)) for a,b,c in zip(x,y,v) if c]
eq.sort()
sx,sy,_=proj(80.23,13.72,82,LAT0,R,CX,CY)
path=[]
for k in range(40):
    u=k/39; lo=80.23+u*34; la=13.72-u*6
    hx,hy,_=proj(lo,la,82,LAT0,R,CX,CY)
    # lift radially
    dx,dy=hx-CX,hy-CY; n=math.hypot(dx,dy) or 1; h=R*0.32*(u**0.8)
    path.append((round(hx+dx/n*h,1),round(hy+dy/n*h,1)))
json.dump(dict(R=R,CX=CX,CY=CY,eq=eq,sriha=(float(sx),float(sy)),path=path),open('film/assets/globe/spin_meta.json','w'))
print('frames',N)
