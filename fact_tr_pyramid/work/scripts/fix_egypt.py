import json, numpy as np, cv2
D = "/home/user/hyperframes/fact_tr_pyramid/film/assets/maps/"
R=json.load(open(D+"region.json")); E=json.load(open(D+"egypt.json"))
reg=cv2.imread(D+"region.jpg").astype(np.float32); eg=cv2.imread(D+"egypt_orig.jpg").astype(np.float32)
# 1) replace the hazy tile strip with a clean Jan-Feb 2023 Sentinel-2 pass (same grid: 200 m, EPSG:3857)
fb=cv2.imread("/home/user/hyperframes/fact_tr_pyramid/dl/s2/fayB.png").astype(np.float32)
FJ=json.load(open("/home/user/hyperframes/fact_tr_pyramid/dl/s2/fay.json"))
ox=int(round((FJ["bounds_3857"][0]-E["bounds_3857"][0])/200)); oy=int(round((E["bounds_3857"][3]-FJ["bounds_3857"][3])/200))
fx0,fx1,fy0,fy1=140,356,40,660
pa=fb[fy0:fy1,fx0:fx1]; ta=eg[oy+fy0:oy+fy1,ox+fx0:ox+fx1]
valid=(pa.sum(2)>20).astype(np.float32)
# match colour of the patch to the surrounding mosaic (low frequency only)
bp=cv2.GaussianBlur(pa,(0,0),25)+4; bt=cv2.GaussianBlur(ta,(0,0),25)+4
k=np.clip(bt/bp,0.6,1.6); k=cv2.GaussianBlur(k,(0,0),25)
pm=pa*k
ramp=lambda n,q: np.clip(np.minimum(np.arange(n)+1,n-np.arange(n))/q,0,1)
w=ramp(fx1-fx0,22)[None,:]*ramp(fy1-fy0,30)[:,None]*cv2.erode(valid,np.ones((9,9),np.uint8))
w=cv2.GaussianBlur(w,(0,0),3)[...,None]
eg[oy+fy0:oy+fy1,ox+fx0:ox+fx1]=ta*(1-w)+pm*w
# 2) low-frequency colour match to the region layer (no seam where layers meet)
rb=R["bounds_3857"]; eb=E["bounds_3857"]
x0=(eb[0]-rb[0])/R["res"]; x1=(eb[2]-rb[0])/R["res"]; y0=(rb[3]-eb[3])/R["res"]; y1=(rb[3]-eb[1])/R["res"]
h,wd=eg.shape[:2]; sw,sh=wd//4,h//4
M=np.float32([[(x1-x0)/sw,0,x0],[0,(y1-y0)/sh,y0]])
rc=cv2.warpAffine(reg,M,(sw,sh),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP)
ed=cv2.resize(eg,(sw,sh),interpolation=cv2.INTER_AREA)
ratio=np.clip((cv2.GaussianBlur(rc,(0,0),40)+4)/(cv2.GaussianBlur(ed,(0,0),40)+4),0.55,1.8)
out=np.clip(eg*cv2.resize(ratio,(wd,h),interpolation=cv2.INTER_CUBIC),0,255).astype(np.uint8)
cv2.imwrite(D+"egypt.jpg",out,[cv2.IMWRITE_JPEG_QUALITY,92])
cv2.imwrite("/tmp/claude-0/s/700043209360/scratchpad/grid3.jpg",out[1780:2440,3380:3700])
