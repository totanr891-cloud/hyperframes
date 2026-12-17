import numpy as np
from PIL import Image
tex=np.asarray(Image.open('/home/user/hyperframes/fact_tr_pyramid/dl/bluemarble_4k.jpg').convert('RGB')).astype(np.float32)/255
TH,TW=tex.shape[:2]
def render(N,lon0,lat0=18,light=(-0.75,0.35,0.55),out=None):
    pad=int(N*0.08); S=N+2*pad
    y,x=np.mgrid[0:S,0:S].astype(np.float32); x=(x-S/2)/(N/2); y=(S/2-y)/(N/2)
    r2=x*x+y*y; inside=r2<=1; z=np.sqrt(np.clip(1-r2,0,1))
    # rotate by lat0 tilt
    la=np.radians(lat0); yy=y*np.cos(la)+z*np.sin(la); zz=-y*np.sin(la)+z*np.cos(la)
    lat=np.arcsin(np.clip(yy,-1,1)); lon=np.arctan2(x,zz)+np.radians(lon0)
    u=((lon/(2*np.pi)+0.5)%1)*(TW-1); v=(0.5-lat/np.pi)*(TH-1)
    col=tex[v.astype(int),u.astype(int)]
    L=np.array(light,np.float32); L/=np.linalg.norm(L)
    d=np.clip(x*L[0]+y*L[1]+z*L[2],-1,1)
    shade=np.clip(d*1.15+0.08,0,1)**0.8
    rgb=col*shade[...,None]*1.1
    # atmosphere: limb glow on lit side + thin rim
    rim=np.clip(1-z,0,1)**3
    atm=np.array([0.35,0.6,1.0])*(rim*np.clip(d+0.35,0,1))[...,None]*0.9
    rgb=np.clip(rgb+atm,0,1)
    a=inside.astype(np.float32)
    # outer halo
    rr=np.sqrt(r2); halo=np.clip(1-(rr-1)/0.07,0,1)*(rr>1)
    hl=np.clip((x*L[0]+y*L[1])/np.maximum(rr,1e-3)+0.4,0,1)
    a2=np.maximum(a,halo**2*hl*0.6)
    rgb=np.where(inside[...,None],rgb,np.array([0.45,0.7,1.0]))
    img=np.dstack([rgb*255,a2*255]).astype(np.uint8)
    # antialias edge: supersampled by caller via resize
    return Image.fromarray(img,'RGBA')
import os
os.makedirs('work/assets/sprites/earth',exist_ok=True)
for k in range(24):
    im=render(1400,-70+k*0.5); im=im.resize((700,700),Image.LANCZOS); im.save(f'work/assets/sprites/earth/e{k:02d}.png')
print('ok')
