import json, numpy as np
a=np.fromfile('work/vo16k.f32',dtype=np.float32); h=160  # 10 ms
e=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(h)/h,'same')[::h])+1e-9)
thr=np.percentile(e,20)+8
def snap(t):
    """whisper starts often fall inside the pause before a word: move to the speech onset"""
    i=int(t*100)
    if e[i]>thr: return t
    j=i
    while j<len(e)-1 and e[j]<=thr and j-i<60: j+=1
    return round(j/100,2)
# cue: (whisper word start, script word)
C={
 "hello":(1.38,"Hello"),"two_days":(3.46,"2 din"),"jawab":(2.68,"jawab"),"light_speed":(4.78,"light ki speed"),
 "voyager1":(6.24,"Voyager 1"),"pichhle":(7.52,"pichhle mahine"),"insaan":(9.64,"insaan ki banayi"),
 "date":(12.94,"18 November 2026"),"light_day":(15.92,"1 light-day"),"billion":(18.22,"26 billion"),
 "chalo":(20.36,"Chalo"),"earth_nikle":(22.30,"Earth se nikle"),"sec13":(22.96,"1.3 second"),"moon":(24.10,"Moon"),
 "hours4":(25.00,"4 ghante"),"neptune":(25.68,"Neptune"),"uske_baad":(26.52,"uske baad"),"lagbhag20":(27.10,"lagbhag"),"hours20":(28.00,"20 ghante"),
 "andhera":(28.68,"andhera"),"milta":(29.44,"tab jaakar milta hai"),"voyager_found":(30.24,"Voyager"),
 "ye1977":(30.86,"Yeh"),"y1977":(31.38,"1977"),"jupiter":(33.70,"Jupiter"),"io":(35.41,"Io"),"saturn":(37.68,"Saturn"),
 "phir":(39.12,"Phir"),"y1990":(39.28,"1990"),"peeche":(40.38,"peeche mudkar"),"yeh_photo":(41.44,"yeh photo li"),
 "chhota":(42.65,"chhota sa dot"),"earth_hai":(43.51,"Earth hai"),"hum_sab":(44.11,"Hum sab"),
 "lekin":(45.01,"Lekin"),"din4":(46.14,"4 din pehle"),"data":(47.44,"data"),"band":(48.22,"band"),
 "signal":(48.72,"Signal aa raha tha"),"khaali":(49.64,"bilkul khaali"),"command":(50.70,"Ek command"),
 "send1":(52.20,"1 din jaane"),"reply1":(53.04,"1 din jawab"),"machine":(53.80,"machine"),"y49old":(55.10,"49 saal purani"),
 "engineers":(56.16,"Engineers"),"y1981":(56.88,"1981"),"records":(58.18,"records"),"reset":(59.54,"computer reset"),
 "din24":(61.12,"24 din baad"),"haal":(63.80,"apna haal bheja"),"ab":(64.86,"Ab sabse badi baat"),"y49":(66.58,"49 saal"),
 "k61":(67.87,"61,000"),"light_raasta":(71.14,"light ke liye"),"one_day":(72.62,"1 din ka raasta"),
 "star_system":(73.70,"Sabse paas wala star system"),"speed_se":(75.31,"Voyager ki speed se"),"k75":(77.45,"75,000 saal"),
 "power":(78.99,"Ek din iski power"),"chup":(80.83,"chup ho jayega"),"rukega":(81.95,"par rukega nahi"),
 "golden":(84.08,"ek Golden Record"),"india":(85.82,"India ki ek awaaz"),"kesarbai":(87.56,"Kesarbai Kerkar"),
 "jaat":(89.26,"Jaat Kahan Ho"),"yaani":(90.46,"Yaani"),"kahan_ja":(91.08,"Kahan ja rahe ho"),"jawab_end":(92.02,"Aur iska jawab"),
 "nahi_pata":(94.03,"nahi pata"),"aap":(94.43,"Aap Voyager ko"),"comment":(96.55,"Comment mein batao")}
dur=float(__import__('subprocess').check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','audio/voiceover.mp3']))
out={"mp3_duration":round(dur,3),"video_duration":round(dur+1.5,3),"method":"faster-whisper large-v3 (+turbo) word timestamps, Hindi, snapped to speech onsets",
     "cues":{k:{"t":snap(t),"whisper":t,"word":w} for k,(t,w) in C.items()}}
json.dump(out,open('timing.json','w'),indent=1,ensure_ascii=False)
for k,v in out["cues"].items():
    if v["t"]!=v["whisper"]: print(k,v["whisper"],'->',v["t"])
print(out["video_duration"])
