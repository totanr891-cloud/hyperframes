import json, re, difflib
segs=json.load(open('analysis/whisper_words.json'))
W=[w for s in segs for w in s['words']]
def norm(t):
    t=t.replace(',','').replace('़','')
    return re.sub(r'[^\w]','',t)
# whisper char stream
wc=[];wi=[]
for i,w in enumerate(W):
    n=norm(w['w'])
    for ch in n: wc.append(ch); wi.append(i)
# script
lines=open('analysis/script.txt').read().split('\n')
units=[];part=0
for L in lines:
    L=L.strip()
    m=re.match(r'### PART (\d)',L)
    if m: part=int(m.group(1)); continue
    if not L: continue
    for sent in re.split(r'(?<=[।?.])\s+',L):
        if sent.strip(): units.append({'part':part,'text':sent.strip()})
sc=[];si=[];sw=[]  # script char stream -> (unit, word)
for u_i,u in enumerate(units):
    for w_i,w in enumerate(u['text'].split()):
        n=norm(w)
        for ch in n: sc.append(ch); si.append((u_i,w_i))
sm=difflib.SequenceMatcher(None,sc,wc,autojunk=False)
cmap={}
for a,b,n in sm.get_matching_blocks():
    for k in range(n): cmap[a+k]=b+k
# per script word: matched whisper word indices
from collections import defaultdict
ww=defaultdict(list)
for a,(u,w) in enumerate(si):
    if a in cmap: ww[(u,w)].append(wi[cmap[a]])
words_out=[]
for u_i,u in enumerate(units):
    toks=u['text'].split(); res=[]
    for w_i,t in enumerate(toks):
        idx=ww.get((u_i,w_i))
        if idx:
            res.append({'w':t,'s':W[min(idx)]['s'],'e':W[max(idx)]['e']})
        else: res.append({'w':t,'s':None,'e':None})
    # interpolate missing
    for k,r in enumerate(res):
        if r['s'] is None:
            prev=next((res[j]['e'] for j in range(k-1,-1,-1) if res[j]['e'] is not None),None)
            nxt=next((res[j]['s'] for j in range(k+1,len(res)) if res[j]['s'] is not None),None)
            r['s']=prev if prev is not None else nxt; r['e']=nxt if nxt is not None else prev; r['interp']=True
    u['words']=res
# fix units fully missing using neighbors
for k,u in enumerate(units):
    u['start']=u['words'][0]['s']; u['end']=u['words'][-1]['e']
print('ratio',round(sm.ratio(),3),'chars',len(sc),len(wc))
miss=sum(1 for u in units for r in u['words'] if r.get('interp'))
print('units',len(units),'interp words',miss)
parts={}
for u in units:
    p=parts.setdefault(u['part'],[u['start'],u['end']]); p[1]=u['end']
json.dump({'duration':655.778,'parts':{f'PART {k}':{'start':v[0],'end':v[1]} for k,v in parts.items()},'lines':units},open('timeline.json','w'),ensure_ascii=False,indent=1)
for u in units: print(f"P" if u["start"] is None else f"P{u['part']} {u['start']:7.2f}-{u['end']:7.2f} {u['text'][:70]}")
