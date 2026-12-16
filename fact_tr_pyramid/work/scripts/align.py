"""Align the section-9 script to whisper word timings -> timing.json"""
import json, re, sys
from rapidfuzz.distance import Levenshtein

ROOT = "/home/user/hyperframes/fact_tr_pyramid/"
txt = open(ROOT + "BUILD_PROMPT.md", encoding="utf-8").read()
sec = txt[txt.index("## 9. FULL VOICEOVER SCRIPT"):txt.index("## 10. REAL PHOTOS")]
parts = re.findall(r"### Part (\d)\n```\n(.*?)```", sec, re.S)

CONS = {"क": "k", "ख": "k", "ग": "g", "घ": "g", "ङ": "n", "च": "k", "छ": "k", "ज": "j", "झ": "j", "ञ": "n", "ट": "t", "ठ": "t", "ड": "d", "ढ": "d", "ण": "n",
        "त": "t", "थ": "t", "द": "d", "ध": "d", "न": "n", "प": "p", "फ": "f", "ब": "b", "भ": "b", "म": "m", "य": "i", "र": "r", "ल": "l", "व": "v", "श": "s",
        "ष": "s", "स": "s", "ह": "", "क़": "k", "ख़": "k", "ग़": "g", "ज़": "j", "ड़": "r", "ढ़": "r", "फ़": "f", "य़": "i"}
VOW = {"अ": "a", "आ": "a", "इ": "i", "ई": "i", "उ": "u", "ऊ": "u", "ए": "e", "ऐ": "e", "ओ": "o", "औ": "o", "ऋ": "ri", "ऑ": "o"}
MAT = {"ा": "a", "ि": "i", "ी": "i", "ु": "u", "ू": "u", "े": "e", "ै": "e", "ो": "o", "ौ": "o", "ृ": "ri", "ं": "n", "ँ": "n", "ः": "", "्": "", "़": "", "ॉ": "o", "ॅ": "e"}


def rom(w):
    w = w.lower()
    out = []
    for ch in w:
        if ch in CONS: out.append(CONS[ch])
        elif ch in VOW: out.append(VOW[ch])
        elif ch in MAT: out.append(MAT[ch])
        elif ch.isdigit(): out.append(ch)
        elif "a" <= ch <= "z": out.append(ch)
    s = "".join(out)
    for a, b in [("ph", "f"), ("th", "t"), ("sh", "s"), ("ch", "k"), ("ck", "k"), ("c", "k"), ("q", "k"), ("x", "ks"), ("w", "v"), ("z", "j"), ("y", "i"), ("ee", "i"), ("oo", "u"), ("h", "")]:
        s = s.replace(a, b)
    s = re.sub(r"(.)\1+", r"\1", s)
    return s


# script words with part / sentence ids
words = []
sid = 0
for pnum, body in parts:
    for para in body.strip().split("\n"):
        para = para.strip()
        if not para: continue
        for sent in re.split(r"(?<=[।?.!])\s+", para):
            sent = sent.strip()
            if not sent: continue
            for tok in sent.split():
                words.append({"w": tok, "part": int(pnum), "sent": sid})
            sid += 1

wh = json.load(open(ROOT + "work/whisper_chunks.json"))
ww = [x for s in wh for x in s["words"]]
# chunks that came out in Arabic script: take those spans from the VAD run instead
import unicodedata
def arabic(w): return any("\u0600" <= c <= "\u06ff" for c in w)
bad_spans = []
for s_ in wh:
    if sum(arabic(x["w"]) for x in s_["words"]) > len(s_["words"]) * 0.3:
        bad_spans.append((s_["start"] - 0.05, s_["end"] + 0.05))
alt = [x for s_ in json.load(open(ROOT + "work/whisper_turbo.json")) for x in s_["words"]]
def inbad(t): return any(a <= t <= b for a, b in bad_spans)
ww = sorted([x for x in ww if not inbad(x["s"])] + [x for x in alt if inbad(x["s"])], key=lambda x: x["s"])
print("patched spans", bad_spans)
# whisper char stream with times
Wc, Wt = [], []
for x in ww:
    r = rom(x["w"])
    n = max(1, len(r))
    for i, ch in enumerate(r):
        Wc.append(ch); Wt.append((x["s"] + (x["e"] - x["s"]) * i / n, x["s"] + (x["e"] - x["s"]) * (i + 1) / n))
    Wc.append(" "); Wt.append((x["e"], x["e"]))
Sc, Sidx = [], []
for k, x in enumerate(words):
    r = rom(x["w"])
    for ch in r:
        Sc.append(ch); Sidx.append(k)
    Sc.append(" "); Sidx.append(-1)
S, Wstr = "".join(Sc), "".join(Wc)
ops = Levenshtein.opcodes(S, Wstr)
hits = {}
for tag, i1, i2, j1, j2 in ops:
    if tag in ("equal", "replace"):
        for d in range(min(i2 - i1, j2 - j1)):
            k = Sidx[i1 + d]
            if k < 0 or Wc[j1 + d] == " ": continue
            hits.setdefault(k, []).append(Wt[j1 + d])
for k, x in enumerate(words):
    h = hits.get(k)
    if h and len(h) >= max(1, len(rom(x["w"])) // 3):
        x["s"] = round(min(a for a, b in h), 3); x["e"] = round(max(b for a, b in h), 3); x["ok"] = True
    else:
        x["ok"] = False
# interpolate unmatched
n = len(words)
for k in range(n):
    if words[k]["ok"]: continue
    a = k - 1
    while a >= 0 and not words[a]["ok"]: a -= 1
    b = k + 1
    while b < n and not words[b]["ok"]: b += 1
    t0 = words[a]["e"] if a >= 0 else 0.0
    t1 = words[b]["s"] if b < n else 412.6
    span = b - a - 1
    i = k - a - 1
    words[k]["s"] = round(t0 + (t1 - t0) * i / span, 3); words[k]["e"] = round(t0 + (t1 - t0) * (i + 1) / span, 3)
# monotonic fix
for k in range(1, n):
    if words[k]["s"] < words[k - 1]["s"]:
        words[k]["s"] = words[k - 1]["s"]
    if words[k]["e"] < words[k]["s"]: words[k]["e"] = words[k]["s"]

sents = {}
for x in words:
    s = sents.setdefault(x["sent"], {"id": x["sent"], "part": x["part"], "text": [], "s": x["s"], "e": x["e"]})
    s["text"].append(x["w"]); s["e"] = x["e"]
sents = [dict(v, text=" ".join(v["text"])) for v in sents.values()]
partsj = []
for p in range(1, 7):
    ws = [x for x in words if x["part"] == p]
    partsj.append({"part": p, "s": ws[0]["s"], "e": ws[-1]["e"]})
pauses = []
for a, b in zip(ww, ww[1:]):
    if b["s"] - a["e"] > 0.3:
        pauses.append({"s": a["e"], "e": b["s"], "dur": round(b["s"] - a["e"], 3)})
out = {"audio": "voiceover.mp3", "duration": 412.656, "words": [{k: v for k, v in x.items()} for x in words], "sentences": sents, "parts": partsj, "pauses": pauses}
json.dump(out, open(ROOT + "timing.json", "w"), ensure_ascii=False, indent=1)
bad = sum(1 for x in words if not x["ok"])
print(len(words), "words", bad, "interpolated")
for p in partsj: print(p)
