import numpy as np
from PIL import Image, ImageFilter, ImageDraw
U="/root/.claude/uploads/fab603ca-8c39-5e4b-86ee-47f150bc1e97/"
O="/home/user/hyperframes/roy-planets/assets/"
M=dict(earthrise="6aa17bd4",galileo_em="fd1fb233",conjunction="5e70b14a",mercury="b3d1e765",venus="b45eaef4",
 mars="22fec224",mars2="a01fe2ac",jupiter="601f2554",jupiter_io="7bd9ba35",saturn="f8f8a3f8",saturn_back="d98c6835",
 uranus="c25aba15",neptune="f8bf9232",pluto="e6671c12",dscovr1="68ba85da",dscovr2="17189d4a",orion="7fb29404")
for name,k in M.items():
    im=Image.open(U+k+"-image.jpg").convert("RGB"); W,H=im.size; s=W/900
    top,bot=int(200*s),int(1910*s)
    im=im.crop((0,top,W,bot))
    a=np.asarray(im).astype(int).max(2)
    if name=="saturn": a[int(1280*s)-top:int(1360*s)-top, int(820*s):]=0   # watermark
    if name=="saturn_back": a[int(1300*s)-top:int(1340*s)-top, int(700*s):]=0
    rows=np.where((a>28).sum(1)>3)[0]; cols=np.where((a>28).sum(0)>3)[0]
    y0,y1,x0,x1=rows[0],rows[-1],cols[0],cols[-1]
    box=im.crop((x0,y0,x1+1,y1+1))
    if name in("saturn","saturn_back"):
        arr=np.asarray(box).copy()
        if name=="saturn":
            yy=int(1280*s)-top-y0; xx=int(820*s)-x0
            arr[max(0,yy):yy+int(80*s), max(0,xx):]=0
        else:
            yy=int(1300*s)-top-y0; xx=int(700*s)-x0
            arr[max(0,yy):yy+int(40*s), max(0,xx):]=0
        box=Image.fromarray(arr)
    box.save(O+"img/"+name+".jpg",quality=93)
    print(name,box.size)
