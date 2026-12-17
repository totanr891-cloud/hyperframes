import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance
A='work/assets/'
CROP={'p14':(110,50,870,640),'p15':(575,20,1155,625)}
for i in range(1,16):
    n=f'p{i:02d}'; im=Image.open(f'photos/{n}.png').convert('RGB')
    if n in CROP: im=im.crop(CROP[n])
    if n=='p03':  # very dark, green cast: neutralise and lift gently
        a=np.asarray(im).astype(np.float32); a-=a.reshape(-1,3).mean(0)*0.6; a=np.clip(a*1.35,0,255); im=Image.fromarray(a.astype(np.uint8))
    # light clean-up: tiny denoise, mild unsharp, slight contrast
    a=cv2.fastNlMeansDenoisingColored(np.asarray(im),None,3,3,5,15); im=Image.fromarray(a)
    im=im.resize((im.width*2//1, im.height*2//1), Image.LANCZOS) if im.width<900 else im
    im=im.filter(ImageFilter.UnsharpMask(radius=1.6,percent=70,threshold=2))
    im=ImageEnhance.Contrast(im).enhance(1.04)
    im.save(A+f'ph/{n}.jpg',quality=94); print(n,im.size)
# Voyager cut-out from p01 (artist's concept)
im=np.asarray(Image.open('photos/p01.png').convert('RGB')).astype(np.int32)
r,g,b=im[...,0],im[...,1],im[...,2]; lum=(r*3+g*6+b)/10
m=((lum>95)&(b<r+25))|((lum>60)&(r>b+25))
m[:, :130]=0; m[:150]=0; m[750:]=0; m[:, 960:]=0
m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
b=m[160:520,240:470].copy(); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((23,23),np.uint8)); m[160:520,240:470]|=b
n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
keep=np.zeros_like(m)
for k in range(1,n):
    if st[k,cv2.CC_STAT_AREA]>400: keep[lab==k]=1
alpha=cv2.GaussianBlur(keep.astype(np.float32),(3,3),0)
rgba=np.dstack([im.astype(np.uint8),(alpha*255).astype(np.uint8)])
ys,xs=np.where(keep); y0,y1,x0,x1=ys.min()-6,ys.max()+6,xs.min()-6,xs.max()+6
cut=Image.fromarray(rgba[y0:y1,x0:x1],'RGBA'); cut=cut.resize((cut.width*2,cut.height*2),Image.LANCZOS)
cut.save(A+'sprites/voyager.png'); print('voyager',cut.size, n)
import json; json.dump({'x0':int(x0),'y0':int(y0),'x1':int(x1),'y1':int(y1),'W':1155,'H':768},open(A+'sprites/voyager.json','w'))
