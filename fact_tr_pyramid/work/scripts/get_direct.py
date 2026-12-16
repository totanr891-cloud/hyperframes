import hashlib, subprocess, sys, os, time, urllib.parse
src=open(os.path.join(os.path.dirname(__file__),"get_photos.py")).read()
files=eval(src[src.index("files = ")+8:src.index("}\n",src.index("files = "))+1])
out=sys.argv[1]; only=sys.argv[2:] 
for k,t in files.items():
    if only and k not in only: continue
    name=t[5:].replace(" ","_"); h=hashlib.md5(name.encode()).hexdigest()
    q=urllib.parse.quote(name)
    ext=os.path.splitext(name)[1].lower()
    for url in [f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/2560px-{q}", f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"]:
        fn=f"{out}/{k}{ext}"
        r=subprocess.run(["curl","-sS","-L","-A","DocumentaryEditBot/1.0 (video research)","-o",fn,"-w","%{http_code} %{content_type}",url],capture_output=True,text=True)
        ok=r.stdout.startswith("200") and "image" in r.stdout
        if ok: print(k,"OK",os.path.getsize(fn),url.split('/')[-1][:50]); break
        else:
            if os.path.exists(fn): os.remove(fn)
    else: print(k,"FAIL",r.stdout)
    time.sleep(1.5)
