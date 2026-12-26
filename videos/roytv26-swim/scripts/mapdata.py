import json, numpy as np, cv2, glob, re
from scipy.ndimage import map_coordinates
def merc(lo,la,z): n=2**z*256; return (lo+180)/360*n,(1-np.arcsinh(np.tan(np.radians(la)))/np.pi)/2*n
def mosaic(z):
    T={tuple(map(int,re.findall(r'(\d+)_(\d+)\.png',f)[0])):f for f in glob.glob(f'assets/map/t/{z}_*.png')}
    x0,y0=min(k[0] for k in T),min(k[1] for k in T); nx,ny=max(k[0] for k in T)-x0+1,max(k[1] for k in T)-y0+1
    M=np.zeros((ny*256,nx*256),np.float32)
    for (x,y),f in T.items():
        a=cv2.imread(f)[...,::-1].astype(np.float32); M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    return M,x0*256,y0*256
LO,LA=-18.6,64.95; KX=np.cos(np.radians(LA))*1.1132
def xy(lo,la): return (lo-LO)*KX,(la-LA)*1.1132
def ll(x,y): return x/KX+LO,y/1.1132+LA
g=json.load(open('assets/map/c.geojson')); polys=[]
for f in g['features']:
    if f['properties'].get('ADM0_A3')=='ISL' or f['properties'].get('ADMIN')=='Iceland':
        c=f['geometry']['coordinates']; polys+= [q[0] for q in (c if f['geometry']['type']=='MultiPolygon' else [c])]
polys=[np.array(p) for p in polys]; print(len(polys),max(len(p) for p in polys))
nx,ny=1100,900; X=np.linspace(-3.3,3.3,nx); Y=np.linspace(-2.7,2.7,ny)
S=4; im=np.zeros((ny*S,nx*S),np.uint8)
for p in [max(polys,key=len)]:
    x,y=xy(p[:,0],p[:,1]); q=np.stack([(x-X[0])/(X[-1]-X[0])*(nx*S-1),(y-Y[0])/(Y[-1]-Y[0])*(ny*S-1)],1); cv2.fillPoly(im,[q.astype(np.int32)],255)
D=cv2.distanceTransform(im,cv2.DIST_L2,5)-cv2.distanceTransform(255-im,cv2.DIST_L2,5)
D=cv2.resize(D,(nx,ny),interpolation=cv2.INTER_AREA)/S*(X[1]-X[0])
M,mx,my=mosaic(7); XX,YY=np.meshgrid(X,Y); lo,la=ll(XX,YY); u,v=merc(lo,la,7)
Z=map_coordinates(M,[v-my,u-mx],order=1,mode='nearest')
hx=np.linspace(-0.075,0.075,420); hy=np.linspace(-0.075,0.075,420); cx,cy=xy(-20.275,63.43)
M,mx,my=mosaic(12); XX,YY=np.meshgrid(hx+cx,hy+cy); lo,la=ll(XX,YY); u,v=merc(lo,la,12)
H=map_coordinates(M,[v-my,u-mx],order=1,mode='nearest')
print(Z.min(),Z.max(),H.min(),H.max(),cx,cy)
np.savez('assets/map/map.npz',X=X,Y=Y,D=D,Z=Z,hx=hx,hy=hy,H=H,c=(cx,cy))
