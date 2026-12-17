import sys, math, numpy as np
sys.path.insert(0,'/home/user/hyperframes/fact_tr_pyramid/work/scripts')
from dem import dem, deg2num
from PIL import Image, ImageFilter
tex=np.asarray(Image.open('/home/user/hyperframes/fact_tr_pyramid/dl/bluemarble_4k.jpg').convert('RGB')).astype(np.float32)
TH,TW=tex.shape[:2]
def mkmap(name,lon0,lat0,lon1,lat1,z,W):
    d=dem(lon0,lat0,lon1,lat1,z); H0,W0=d.shape
    # hillshade
    px=156543.0*math.cos(math.radians((lat0+lat1)/2))/2**z
    ex=6.0 if z<8 else 2.5
    gy,gx=np.gradient(np.maximum(d,0)*ex,px)
    az,alt=np.radians(315),np.radians(45)
    sl=np.arctan(np.hypot(gx,gy)); asp=np.arctan2(gy,-gx)
    hs=np.sin(alt)*np.cos(sl)+np.cos(alt)*np.sin(sl)*np.cos(az-asp)
    hs=np.clip(0.45+hs*0.75,0.3,1.4)
    # bluemarble colour sampled per mercator pixel
    x0,y0=deg2num(lat1,lon0,z); x1,y1=deg2num(lat0,lon1,z)
    yy,xx=np.mgrid[0:H0,0:W0].astype(np.float64)
    n=2**z; lon=(x0+xx*(x1-x0)/W0)/n*360-180
    yt=y0+yy*(y1-y0)/H0; lat=np.degrees(np.arctan(np.sinh(math.pi*(1-2*yt/n))))
    u=(lon+180)/360*(TW-1); v=(90-lat)/180*(TH-1)
    # bilinear
    u0=np.floor(u).astype(int); v0=np.floor(v).astype(int); fu=(u-u0)[...,None]; fv=(v-v0)[...,None]
    c=(tex[v0,u0]*(1-fu)*(1-fv)+tex[v0,np.minimum(u0+1,TW-1)]*fu*(1-fv)+tex[np.minimum(v0+1,TH-1),u0]*(1-fu)*fv+tex[np.minimum(v0+1,TH-1),np.minimum(u0+1,TW-1)]*fu*fv)
    sea=d<=0
    c=c*hs[...,None]
    c[sea]=c[sea]*0.9
    img=Image.fromarray(np.clip(c,0,255).astype(np.uint8)).resize((W,int(W*H0/W0)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,50,2))
    img.save(f'work/assets/sprites/{name}.jpg',quality=92)
    print(name,img.size,(x0,y0,x1,y1))
    return (lon0,lat0,lon1,lat1,z)
mkmap('map_au',108,-47,160,-6,6,2200)
mkmap('map_cbr',146.0,-37.4,152.2,-32.6,9,2000)
