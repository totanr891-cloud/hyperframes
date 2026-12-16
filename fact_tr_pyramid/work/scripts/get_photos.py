import json, urllib.request, urllib.parse, re, os, sys, time
UA={"User-Agent":"DocumentaryEditBot/1.0 (video research)"}
files = {
"P1":"File:ISS-32_Pyramids_at_Giza,_Egypt.jpg",
"P2":"File:The_Great_Pyramid_of_Giza_(Pyramid_of_Cheops_or_Khufu)_(14793442184).jpg",
"P3":"File:The_Great_Pyramid_of_Giza_(Pyramid_of_Cheops_or_Khufu)_(14823042753).jpg",
"P4":"File:Great_Pyramid_of_Giza_2010_from_south.jpg",
"P5":"File:Giza_Great_Pyramid_of_Khufu_(9793885004).jpg",
"P7":"File:A_view_of_Tura_on_the_Nile_River.jpg",
"P8":"File:Quarry_chambers_of_Masara_whence_came_the_blocks_for_the_Great_Pyramid,_Egypt._(30)_(1904)_-_front_-_TIMEA.jpg",
"P9":"File:Egypt,_Mokattam_Hills,_A_Quarry,_Cairo.jpg",
"P10":"File:Lepsius-Projekt_tw_1-1-52_Tourah.jpg",
"P11":"File:ISS067-E-153828_-_View_of_Egypt.jpg",
"P12":"File:Egypt._Village_and_pyramids_during_the_flood-time._ca._189-_LCCN2001705532.jpg",
"P13":"File:WEBSTER(1830)_2.011_OVERFLOW_OF_THE_NILE._VIEWFROM_THE_PYRAMIDS,_LOOKING_TOWARDS_CAIRO.jpg",
"P14":"File:EGYPT._-_Pyramids_during_the_inundation_(n.d.)_-_front_-_TIMEA.jpg",
"P15":"File:Pyramids_of_Gizeh,_The_Great_Pyramid_03839u.jpg",
"P17":"File:Bust_of_Prince_Ankhhaf_Boston.jpg",
"E1":"File:African_Bush_Elephant.jpg",
"P18":"File:Ankhaef_Boston_04.jpg",
"P19":"File:Giza_pyramids_and_Khufu_boat_pit.jpg",
"P20":"File:Cheops-Pyramide_Schiffsmuseum.JPG",
"P21":"File:Khufu_Pyramid_-_King's_Chamber.jpg",
"P22":"File:Colosse-djéhoutihétep2.jpg",
"P23":"File:GraniteSlabWithNameOfKhufu-BritishMuseum-August19-08.jpg",
"P24":"File:View_from_tomb_Giza_1881.jpg",
"P25":"File:Giza_Pyramid_Complex_(31956428707).jpg",
"P26":"File:Great_Pyramid_of_Giza_Grand_Gallery.jpg",
"P27":"File:Pyramid_of_Khufu_-_Entrance.jpg",
"P28":"File:The_Entrance_to_Great_Pyramid_by_Boston_Public_Library.jpg",
"P29":"File:Khufu.JPG",
"P30":"File:Ivory_statuette_of_Khufu_from_Abydos,_2551-2528_BCE;_Egyptian_Museum,_Cairo_(1).jpg",
}
def api(params):
    q="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({**params,"format":"json"})
    return json.load(urllib.request.urlopen(urllib.request.Request(q,headers=UA),timeout=60))
def strip(h): return re.sub("<[^>]+>","",h or "").strip()
out=sys.argv[1]; meta={}
for k,t in files.items():
    try:
        r=api({"action":"query","titles":t.replace("_"," "),"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"3200"})
        pg=list(r["query"]["pages"].values())[0]
        if "imageinfo" not in pg: print(k,"MISSING",t); continue
        ii=pg["imageinfo"][0]; em=ii.get("extmetadata",{})
        url=ii.get("thumburl") if ii["width"]>3200 else ii["url"]
        ext=os.path.splitext(url.split("?")[0])[1].lower() or ".jpg"
        fn=f"{out}/{k}{ext}"
        if not os.path.exists(fn):
            for a in range(4):
                try:
                    open(fn,"wb").write(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=120).read()); break
                except Exception as e: print("retry",k,e); time.sleep(3*(a+1))
        meta[k]={"title":t,"file":os.path.basename(fn),"w":ii["width"],"h":ii["height"],"author":strip(em.get("Artist",{}).get("value")),"license":strip(em.get("LicenseShortName",{}).get("value")),"desc":strip(em.get("ImageDescription",{}).get("value"))[:200],"page":ii.get("descriptionurl")}
        print(k,ii["width"],ii["height"],meta[k]["license"],"|",meta[k]["author"][:50])
        time.sleep(0.5)
    except Exception as e: print(k,"ERR",e)
json.dump(meta,open(f"{out}/photos_meta.json","w"),indent=1,ensure_ascii=False)
