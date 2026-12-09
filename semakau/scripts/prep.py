import subprocess, os, json
os.chdir('/home/user/hyperframes/semakau')
OUT='film/assets/clips'; os.makedirs(OUT,exist_ok=True)
GRADE="eq=contrast=1.07:saturation=1.08:gamma=0.98,colorbalance=rs=-0.03:gs=0.0:bs=0.04:rh=0.04:gh=0.01:bh=-0.03,noise=alls=2:allf=t"
AI={ # id: file
'drone':'5b9f981a-402937655_1796740450763957.mp4','drone2':'f9a616eb-380281904_1796739935020687.mp4',
'timelapse':'0030a7b1-798641608_1796740215988825.mp4','pump':'06faf530-988602820_1796740075363686.mp4',
'coral':'1cb62e6d-811768064_1796740071590157.mp4','port':'218cffd7-160419413_1796740449975924.mp4',
'ashcell':'296a1699-610860125_1796740431215932.mp4','heron':'47fe6b7a-1006458109_1796740332115901.mp4',
'barge':'4f688fdb-1055235619_1796740150024679.mp4','barge2':'a3900164-1055235619_1796740210102536.mp4',
'turtle':'51dd2230-895938493_1796740421816110.mp4','tidal':'6ba1aa6b-1003955725_1796740213590092.mp4',
'furnace':'77720740-369196651_1796740081990157.mp4','membrane':'7abbe8c2-354268473_1796740073388973.mp4',
'landfill':'988a5f3d-206280031_1796739976287884.mp4','dump':'a257b69e-15816066_1796739955909245.mp4',
'rocks':'b87be3ba-580884271_1796739958457743.mp4'}
jobs=[]
for k,f in AI.items():
    z=1.12 if k=='dump' else 1.06
    flip=',hflip' if k=='barge2' else ''
    vf=f"delogo=x=1128:y=568:w=66:h=66,crop=iw/{z}:ih/{z},scale=1920:1080:flags=lanczos{flip},{GRADE},fps=30,format=yuv420p"
    jobs.append((f'assets/ai/{f}',None,None,vf,f'{OUT}/ai_{k}.mp4'))
CR={'r4':'crop=480:270:80:40','r3':'crop=512:288:40:16','r2':'crop=533:300:53:0'}
SRC={'r4':'assets/real/r4_semakau_landfill_video1.mp4','r3':'assets/real/r3_phase2_biodiversity.mp4','r2':'assets/real/r2_pulau_semakau.mp4'}
REAL=[('r4','city_towers',32.0),('r4','city_skyline',64.5),('r4','city_river',57.6),('r4','city_hdb',44.5),
('r4','truck_gate',96.5),('r4','truck_road',100.5),('r4','barge_tip',104.5),('r4','barge_tip2',160.5),
('r4','tug',176.5),('r4','grab',180.5),('r4','ash_tip',204.5),('r4','dozer',212.5),
('r4','ash_sand',312.5),('r4','pavilion',402.5),('r4','bund3d',120.5),
('r3','ph2_aerial',0.5),('r3','ph2_gap',28.5),('r3','ph2_fill',61.0),('r3','platform',68.5),('r3','wwtp',76.5),('r3','discharge',80.5),
('r3','coral2',94.2),('r3','coral_real',92.0),('r3','visitors',108.0),
('r2','mangrove_road',96.5),('r2','bldg_sea',20.5),('r2','path',133.0),('r2','jetty',32.5)]
for s,k,t in REAL:
    vf=f"{CR[s]},scale=1920:1080:flags=lanczos,unsharp=5:5:0.6,{GRADE},fps=30,format=yuv420p"
    jobs.append((SRC[s],t,2.6,vf,f'{OUT}/re_{k}.mp4'))
from concurrent.futures import ThreadPoolExecutor
def run(j):
    src,ss,d,vf,o=j
    if os.path.exists(o): return o
    cmd=['ffmpeg','-v','error','-y']+(['-ss',str(ss)] if ss is not None else [])+['-i',src]+(['-t',str(d)] if d else [])+['-vf',vf,'-an','-c:v','libx264','-crf','15','-preset','medium','-g','15',o]
    subprocess.run(cmd,check=True); return o
with ThreadPoolExecutor(2) as ex:
    for o in ex.map(run,jobs): print(o,flush=True)
