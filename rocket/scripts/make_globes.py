import sys,json; sys.path.insert(0,'scripts')
from globe import *
O='film/assets/globe/'
meta={}
# 1) Earth limb for Part 2 / Part 1 strip: 1080 x 900 canvas, huge radius
R=2600; cx=540; cy=760+R  # top of earth at y=760 in strip
img=render(1080,1100,R,cx,cy,lon0=82,lat0=-66,sun=(0.3,0.75,0.6),atmos=1.4)
save(img,O+'limb.png'); meta['limb']=dict(R=R,cx=cx,cy=cy,W=1080,H=1100)
# 2) Newton globe: India-centred, full disk, 1200 canvas
img=render(1200,1200,520,600,600,lon0=80,lat0=18,sun=(-0.6,0.45,0.66))
save(img,O+'newton.png'); meta['newton']=dict(R=520,c=600)
json.dump(meta,open(O+'meta.json','w'))
print('ok')
# 1b) full-frame limb for Part 2 (earth top at y=1150)
R=2600
img=render(1080,1920,R,540,1150+R,lon0=82,lat0=-66,sun=(0.3,0.75,0.6),atmos=1.4)
save(img,O+'limb_full.png')
