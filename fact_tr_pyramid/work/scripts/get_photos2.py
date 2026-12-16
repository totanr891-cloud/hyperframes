import json, subprocess, urllib.parse, re, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
src=open(os.path.join(os.path.dirname(__file__),"get_photos.py")).read()
files=eval(src[src.index("files = ")+8:src.index("}\n",src.index("files = "))+1])
UA="DocumentaryEditBot/1.0 (video research)"
out=sys.argv[1]
def curl(url, dest=None):
    cmd=["curl","-sS","-L","--retry","4","--retry-delay","5","-A",UA,url]
    if dest: cmd+=["-o",dest]
    r=subprocess.run(cmd,capture_output=True); return r.stdout
titles="|".join(t.replace("_"," ") for t in files.values())
q="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","titles":titles,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"2560","format":"json"})
r=json.loads(curl(q))
norm={n["to"]:n["from"] for n in r["query"].get("normalized",[])}
bytitle={}
for pg in r["query"]["pages"].values(): bytitle[pg["title"]]=pg
strip=lambda h: re.sub("<[^>]+>","",h or "").strip()
meta={}
for k,t in files.items():
    tt=t.replace("_"," ")
    pg=bytitle.get(tt) or next((p for ti,p in bytitle.items() if norm.get(ti)==tt),None)
    if pg is None:
        for ti,p in bytitle.items():
            if norm.get(ti,ti)==tt or ti==tt: pg=p
    if not pg or "imageinfo" not in pg: print(k,"MISSING",t); continue
    ii=pg["imageinfo"][0]; em=ii.get("extmetadata",{})
    url=ii.get("thumburl") if ii["width"]>2560 else ii["url"]
    ext=os.path.splitext(url.split("?")[0])[1].lower()
    fn=f"{out}/{k}{ext}"
    if not os.path.exists(fn) or os.path.getsize(fn)<1000:
        curl(url,fn); time.sleep(2)
    meta[k]={"title":t,"file":os.path.basename(fn),"bytes":os.path.getsize(fn),"w":ii["width"],"h":ii["height"],"author":strip(em.get("Artist",{}).get("value")),"license":strip(em.get("LicenseShortName",{}).get("value")),"desc":strip(em.get("ImageDescription",{}).get("value"))[:200],"page":ii.get("descriptionurl")}
    print(k,ii["width"],ii["height"],os.path.getsize(fn),meta[k]["license"],"|",meta[k]["author"][:40])
json.dump(meta,open(f"{out}/photos_meta.json","w"),indent=1,ensure_ascii=False)
