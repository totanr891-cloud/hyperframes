import numpy as np, json
from PIL import Image, ImageFilter
from scipy import ndimage
A="/home/user/hyperframes/roy-planets/assets/"
def disk(name, thr=30, out=None, size=640):
    im=Image.open(A+"img/"+name+".jpg").convert("RGB"); a=np.asarray(im).astype(float)
    lum=a.max(2); m=lum>thr
    lab,n=ndimage.label(m); big=np.argmax(np.bincount(lab.ravel())[1:])+1; m=lab==big
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    r=max(y1-y0,x1-x0)/2; cy=(y0+y1)/2; cx=(x0+x1)/2
    return im,cx,cy,r
def save(im,cx,cy,r,name,size=640):
    pad=r*1.04
    c=im.crop((int(cx-pad),int(cy-pad),int(cx+pad),int(cy+pad))).resize((size,size),Image.LANCZOS)
    yy,xx=np.mgrid[0:size,0:size]; d=np.hypot(xx-size/2+0.5,yy-size/2+0.5)/(size/2/1.04)
    alpha=np.clip((1.0-d)*size/4+1,0,1)  # ~2px feather at the edge
    rgba=np.dstack([np.asarray(c),(alpha*255).astype(np.uint8)])
    Image.fromarray(rgba,"RGBA").save(A+"cut/"+name+".png"); print(name, round(r))
info={}
for n,t in [("mercury",30),("venus",30),("mars",30),("uranus",30),("neptune",30),("pluto",30)]:
    im,cx,cy,r=disk(n,t); save(im,cx,cy,r,n)
# Earth: full disk from DSCOVR still 1 is partly covered by the Moon -> use dscovr2? both show moon. Use Galileo E&M? cut off. Use dscovr1 anyway at the cap (moon at lower-left is hidden below frame).
im,cx,cy,r=disk("dscovr1",30); save(im,cx,cy,r,"earth_disk")
# Moon from galileo_em: right-hand blob
im=Image.open(A+"img/galileo_em.jpg").convert("RGB"); a=np.asarray(im).astype(float).max(2)
m=a>22; m[:, :int(im.size[0]*0.62)]=False
lab,n=ndimage.label(m); big=np.argmax(np.bincount(lab.ravel())[1:])+1; ys,xs=np.where(lab==big)
r=max(ys.max()-ys.min(),xs.max()-xs.min())/2; save(im,(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,r,"moon")
# Earth (Galileo, big disk, left part cut by frame) -> a cap texture: take the visible right half as texture

# Jupiter: full disk built from the Juno cloud texture (real photo) + limb darkening
tex=Image.open(A+"img/jupiter.jpg").convert("RGB"); W,H=tex.size
side=min(int(W*0.86),int(H*0.8)); x0=(W-side)//2; sq=tex.crop((x0,H-side,x0+side,H)).resize((640,640),Image.LANCZOS)
a=np.asarray(sq).astype(float)
yy,xx=np.mgrid[0:640,0:640]; d=np.hypot(xx-319.5,yy-319.5)/307.7
mu=np.sqrt(np.clip(1-d**2,0,1)); shade=(0.35+0.65*mu**0.6)[...,None]
a=np.clip(a*1.15*shade,0,255)
alpha=np.clip((1.0-d)*160+1,0,1)
Image.fromarray(np.dstack([a.astype(np.uint8),(alpha*255).astype(np.uint8)]),"RGBA").save(A+"cut/jupiter.png")
# Saturn with rings (top view): luminance key, body centre ~ image centre
im=Image.open(A+"img/saturn.jpg").convert("RGB"); a=np.asarray(im).astype(float); lum=a.max(2)
alpha=np.clip((lum-14)/30,0,1)
ys,xs=np.where(alpha>0.5); cx=(xs.min()+xs.max())/2; cy=(ys.min()+ys.max())/2; rw=(xs.max()-xs.min())/2
h,w=alpha.shape; YY,XX=np.mgrid[0:h,0:w]; mx=np.clip((2*cx-XX).round().astype(int),0,w-1)
body=np.hypot(XX-cx,YY-cy)<rw*0.47
fill=(alpha<0.5)&(alpha[YY,mx]>0.5)&(~body)&(XX<cx)
a[fill]=a[YY[fill],mx[fill]]; alpha[fill]=alpha[YY[fill],mx[fill]]
print("saturn ring half-width",rw,"centre",cx,cy)
Image.fromarray(np.dstack([a.astype(np.uint8),(alpha*255).astype(np.uint8)]),"RGBA").save(A+"cut/saturn.png")
print("saturn size", im.size)
