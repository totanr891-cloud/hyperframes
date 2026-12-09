"""Realistic orthographic Earth renderer from NASA Blue Marble textures (numpy)."""
import numpy as np
from PIL import Image, ImageFilter
T='assets/tex/'
DAY=np.asarray(Image.open(T+'bluemarble_4k.jpg').convert('RGB')).astype(np.float32)/255
NIGHT=np.asarray(Image.open(T+'night.jpg').convert('RGB')).astype(np.float32)/255
CL=np.asarray(Image.open(T+'clouds.png').convert('RGBA'))[...,3].astype(np.float32)/255
TH,TW=DAY.shape[:2]

def sample(tex,lon,lat):
    h,w=tex.shape[:2]
    u=((lon+180)/360*w)%w; v=np.clip((90-lat)/180*h,0,h-1.001)
    x0=np.floor(u).astype(int); y0=np.floor(v).astype(int); fx=u-x0; fy=v-y0
    x1=(x0+1)%w; y1=np.minimum(y0+1,h-1)
    if tex.ndim==3: fx=fx[...,None]; fy=fy[...,None]
    return (tex[y0,x0]*(1-fx)*(1-fy)+tex[y0,x1]*fx*(1-fy)+tex[y1,x0]*(1-fx)*fy+tex[y1,x1]*fx*fy)

def proj(lon,lat,lon0,lat0,R,cx,cy):
    """geo -> screen (x,y,visible)"""
    lo=np.radians(np.asarray(lon)-lon0); la=np.radians(lat); p0=np.radians(lat0)
    x=np.cos(la)*np.sin(lo)
    y=np.cos(p0)*np.sin(la)-np.sin(p0)*np.cos(la)*np.cos(lo)
    z=np.sin(p0)*np.sin(la)+np.cos(p0)*np.cos(la)*np.cos(lo)
    return cx+R*x, cy-R*y, z>0

def render(W,H,R,cx,cy,lon0,lat0,sun=(-0.55,0.35,0.76),cloud_shift=0.0,bg=None,atmos=1.0,night=True,cloud_a=0.85):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    nx=(xx+0.5-cx)/R; ny=-(yy+0.5-cy)/R
    r2=nx*nx+ny*ny; inside=r2<1
    nz=np.sqrt(np.clip(1-r2,0,1))
    p0=np.radians(lat0)
    # rotate view->world
    la=np.arcsin(np.clip(ny*np.cos(p0)+nz*np.sin(p0),-1,1))
    lo=np.degrees(np.arctan2(nx,nz*np.cos(p0)-ny*np.sin(p0)))+lon0
    la=np.degrees(la)
    lo=(lo+180)%360-180
    day=sample(DAY,lo,la)
    cl=sample(CL,lo-cloud_shift,la)[...,None]*cloud_a
    s=np.array(sun,np.float32); s/=np.linalg.norm(s)
    lam=(nx*s[0]+ny*s[1]+nz*s[2])
    light=np.clip(lam*1.25+0.12,0,1)[...,None]
    surf=day*(1-cl)+cl*np.array([0.96,0.97,1.0])
    # gentle contrast / saturation
    g=surf.mean(axis=2,keepdims=True); surf=np.clip(g+(surf-g)*1.15,0,1)
    col=surf*light
    if night:
        nl=sample(NIGHT,lo,la)*(1-cl)
        nt=np.clip(-lam*3,0,1)[...,None]
        col=col+nl*np.array([1.0,0.75,0.45])*nt*0.9
    # specular glint on ocean
    rim=np.clip(1-nz,0,1)[...,None]
    col=col*(1-0.35*rim**3)+np.array([0.35,0.6,1.0])*rim**2.2*0.55*np.clip(lam+0.3,0,1)[...,None]*atmos
    img=np.zeros((H,W,4),np.float32)
    if bg is not None: img[...,:3]=bg; img[...,3]=1
    a=np.clip((1-np.sqrt(r2))*R/1.5,0,1)*inside
    img[...,:3]=img[...,:3]*(1-a[...,None])+col*a[...,None]
    img[...,3]=np.maximum(img[...,3],a)
    # atmosphere halo outside
    d=np.sqrt(r2)-1
    halo=np.exp(-np.clip(d,0,None)*R/ (R*0.035+6))*(~inside)*atmos
    lit=np.clip((nx*s[0]+ny*s[1])/np.maximum(np.sqrt(r2),1e-6)*0.8+0.45,0.15,1)
    hcol=np.array([0.35,0.62,1.0])
    ha=(halo*lit*0.9)[...,None]
    img[...,:3]=img[...,:3]*(1-ha)+hcol*ha
    img[...,3]=np.maximum(img[...,3],ha[...,0])
    return img

def starbg(W,H,base0,base1,seed=3,n=900):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    d=np.sqrt(((xx-W*0.5)/W)**2+((yy-H*0.42)/H)**2)/0.75
    t=np.clip(d,0,1)[...,None]
    bg=np.array(base1)*(1-t)+np.array(base0)*t
    for _ in range(n):
        x,y=rng.integers(0,W),rng.integers(0,H); b=rng.uniform(0.15,0.8)
        bg[y,x]=np.clip(bg[y,x]+b,0,1)
    return bg.astype(np.float32)

def save(img,path):
    a=(np.clip(img,0,1)*255).astype(np.uint8)
    Image.fromarray(a,'RGBA' if a.shape[2]==4 else 'RGB').save(path)
