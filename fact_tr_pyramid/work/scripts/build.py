import shutil
# shotlist -> HyperFrames root compositions (index.html = whole film, pN.html = one Part each for rendering)
import json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
import resolve
ROOT = "/home/user/hyperframes/fact_tr_pyramid/"
FILM = ROOT + "film/"
FPS = 30
snap = lambda t: round(round(t * FPS) / FPS, 4)
SPAN = {"mg08", "mgp22", "mgcompass", "mgboat"}
# word cues each graphic needs (word index -> local time inside the graphic)
COMPCUES = json.load(open(ROOT + "work/scripts/compcues.json")) if os.path.exists(ROOT + "work/scripts/compcues.json") else {}
T = json.load(open(ROOT + "timing.json")); W = T["words"]

def shots():
    sh = resolve.resolve()
    for s in sh:
        s["t0"] = snap(s["t0"]); s["t1"] = snap(s["t1"]); s["dur"] = round(s["t1"] - s["t0"], 4)
        for l in s["labels"]: l["t"] = snap(l["t"])
    return sh

def hosts(sh):
    """MG compositions: one host per comp (spanning comps cover from first to last use)."""
    H = {}
    for s in sh:
        if s["k"] != "mg": continue
        c = s["comp"]
        if c in H: H[c]["t1"] = s["t1"]; H[c]["segs"].append((s["t0"], s["t1"]))
        else: H[c] = dict(comp=c, t0=s["t0"], t1=s["t1"], segs=[(s["t0"], s["t1"])], first=s)
    for c, h in H.items(): h["dur"] = round(h["t1"] - h["t0"], 4)
    return H

def cues_js(H):
    out = {}
    for c, h in H.items():
        d = {"_start": h["t0"], "_dur": h["dur"], "_segs": [[round(a - h["t0"], 4), round(b - h["t0"], 4)] for a, b in h["segs"]]}
        for name, wi in COMPCUES.get(c, {}).items():
            t = W[wi]["s"] if isinstance(wi, int) else float(wi)
            d[name] = round(t - h["t0"], 4)
        out[c] = d
    return "window.__CUES=" + json.dumps(out) + ";"

LBL_DUR = 1.7
def label_html(l, s, idx):
    t0 = l["t"]; d = l["dur"] or LBL_DUR
    d = min(d, max(0.9, s["t1"] - t0 - 0.04))
    if l["st"] == "place": d = min(s["t1"] - t0 - 0.04, 2.0)
    lid = f"L{idx}"
    txt = html.escape(l["text"])
    sub = f'<span class="sub">{html.escape(l["sub"])}</span>' if l.get("sub") else ""
    if l["st"] == "num":
        inner = f'<span class="n">{txt}</span>{sub}'
    else:
        inner = f'<span class="m">{txt}</span>{sub}'
    el = (f'<div id="{lid}" class="clip lbl st-{l["st"]} pos-{l["pos"]}" data-start="{t0}" data-duration="{round(d,4)}" '
          f'data-track-index="40"><div class="li">{inner}</div></div>')
    return el, dict(id=lid, t0=t0, d=round(d, 4))

def shot_html(s, z):
    sid = s["id"]; t0, d = s["t0"], s["dur"]
    a = f'data-start="{t0}" data-duration="{d}"'
    if s["k"] in ("ai", "real"):
        src = f"assets/shots/{sid}.mp4"
        if s["k"] == "real" and s.get("frame"):
            return (f'<div id="{sid}" class="shot framed shw" style="z-index:{z};visibility:hidden">'
                    f'<video id="{sid}-bg" class="clip bgv" {a} src="assets/shots/{sid}_bg.mp4" muted playsinline></video>'
                    f'<div class="bgshade"></div>'
                    f'<div class="persp"><div class="frm vfrm" id="{sid}-f"><video id="{sid}-v" class="clip" {a} src="{src}" muted playsinline></video>'
                    f'<div class="sweep" id="{sid}-sw"></div></div></div></div>')
        fx = fx_html(s)
        return (f'<div id="{sid}" class="shot shw" style="z-index:{z};visibility:hidden">'
                f'<div class="mv" id="{sid}-mv"><video id="{sid}-v" class="clip" {a} src="{src}" muted playsinline></video></div>{fx}</div>')
    if s["k"] == "photo":
        meta = PHOTOS[sid]; ph = meta["ph"]; ext = "png" if s.get("fx") == "key" else "jpg"
        bg = bg_html(s, ph)
        if s["mode"] == "full":
            return (f'<div id="{sid}" class="clip shot photo full" {a} data-track-index="2" style="z-index:{z}">'
                    f'<div class="mv" id="{sid}-mv"><img src="assets/ph/{ph}.{ext}" class="cover" alt=""></div>'
                    f'<div class="vig"></div>{fx_html(s)}</div>')
        w, h = meta["w"], meta["h"]
        maxw, maxh = (1180, 820) if s.get("fx") != "key" else (900, 900)
        sc = min(maxw / w, maxh / h); fw, fh = int(w * sc), int(h * sc)
        cls = "frm" if s.get("fx") != "key" else "cut"
        return (f'<div id="{sid}" class="clip shot photo" {a} data-track-index="2" style="z-index:{z}">{bg}'
                f'<div class="persp"><div class="{cls}" id="{sid}-f" style="width:{fw}px;height:{fh}px">'
                f'<img id="{sid}-i" src="assets/ph/{ph}.{ext}" alt="">'
                f'<div class="sweep" id="{sid}-sw"></div>{fx_html(s)}</div></div></div>')
    raise ValueError(s)

def bg_html(s, ph):
    b = s["bg"]
    if b == "F": return f'<div class="bgimg" id="{s["id"]}-bg" style="background-image:url(assets/ph/{ph}_bg.jpg)"></div><div class="bgshade"></div>'
    return f'<div class="bgd bg-{b}" id="{s["id"]}-bg"></div><div class="bgfx bgfx-{b}"></div>'

def fx_html(s):
    fx = s.get("fx") or ""
    sid = s["id"]
    if fx.startswith("glint"): return f'<div class="glint" id="{sid}-gl"></div>'
    if fx == "ring": return f'<div class="ring" id="{sid}-rg"></div>'
    if fx == "six": return "".join(f'<div class="spark" id="{sid}-sp{k}"></div>' for k in range(6))
    if fx == "trail": return f'<svg class="trail" viewBox="0 0 1920 1080"><path id="{sid}-tr" d="M 1820 900 C 1500 760 1200 700 900 640 S 420 560 120 520" /></svg>'
    if fx == "lights": return f'<div class="lwave" id="{sid}-lw"></div>'
    if fx == "blackspot": return f'<div class="bspot" id="{sid}-bs"></div>'
    if fx == "flood": return f'<div class="flood" id="{sid}-fl"></div>'
    return ""

def anim_js(s):
    sid = s["id"]; t0, d = s["t0"], s["dur"]
    J = []
    mv = s.get("mv", "in")
    M = {"in": ("{scale:1.0}", "{scale:1.075}"), "out": ("{scale:1.08}", "{scale:1.0}"),
         "left": ("{scale:1.07,x:30}", "{scale:1.07,x:-30}"), "right": ("{scale:1.07,x:-30}", "{scale:1.07,x:30}"),
         "up": ("{scale:1.07,y:24}", "{scale:1.07,y:-24}"), "down": ("{scale:1.07,y:-24}", "{scale:1.07,y:24}"),
         "push": ("{scale:1.0}", "{scale:1.07}")}
    f, t = M.get(mv, M["in"])
    if s["k"] in ("ai", "real"):
        J.append(f'tl.set("#{sid}",{{visibility:"visible"}},{t0});tl.set("#{sid}",{{visibility:"hidden"}},{round(t0+d,4)});')
    if s["k"] in ("ai", "real") and not s.get("frame"):
        J.append(f'tl.fromTo("#{sid}-mv",{f},Object.assign({t},{{duration:{d},ease:"sine.inOut"}}),{t0});')
    if s["k"] == "real" and s.get("frame"):
        J.append(f'tl.fromTo("#{sid}-f",{{rotationY:-6,rotationX:3,scale:0.97}},{{rotationY:4,rotationX:1,scale:1.02,duration:{d},ease:"sine.inOut"}},{t0});')
        J.append(f'tl.fromTo("#{sid}-bg",{{scale:1.2}},{{scale:1.32,duration:{d},ease:"none"}},{t0});')
        J.append(f'tl.fromTo("#{sid}-sw",{{xPercent:-120}},{{xPercent:140,duration:1.1,ease:"power2.inOut"}},{t0 + 0.2});')
    if s["k"] == "photo":
        if s["mode"] == "full":
            J.append(f'tl.fromTo("#{sid}-mv",{f},Object.assign({t},{{duration:{d},ease:"sine.inOut"}}),{t0});')
        else:
            tilt = 1 if s["n"] % 2 else -1
            J.append(f'tl.fromTo("#{sid}-f",{{rotationY:{-6*tilt},rotationX:3,scale:0.95,y:10}},{{rotationY:{4*tilt},rotationX:1,scale:1.0,y:-6,duration:{d},ease:"sine.inOut"}},{t0});')
            J.append(f'tl.fromTo("#{sid}-i",{f},Object.assign({t},{{duration:{d},ease:"sine.inOut"}}),{t0});')
            J.append(f'tl.fromTo("#{sid}-bg",{{scale:1.12,x:-20}},{{scale:1.22,x:20,duration:{d},ease:"none"}},{t0});')
            J.append(f'tl.fromTo("#{sid}-sw",{{xPercent:-120}},{{xPercent:140,duration:1.2,ease:"power2.inOut"}},{t0 + 0.25});')
    fx = s.get("fx") or ""
    if fx.startswith("glint"):
        wt = snap(W[int(fx.split(":")[1])]["s"])
        J.append(f'tl.fromTo("#{sid}-gl",{{xPercent:-100,opacity:0}},{{xPercent:100,opacity:1,duration:1.0,ease:"power2.inOut"}},{wt - 0.1});')
        J.append(f'tl.to("#{sid}-gl",{{opacity:0,duration:0.3}},{wt + 0.9});')
    if fx == "ring":
        lt = s["labels"][0]["t"] if s["labels"] else t0 + 0.4
        J.append(f'tl.fromTo("#{sid}-rg",{{scale:1.9,opacity:0}},{{scale:1,opacity:1,duration:0.9,ease:"power3.out"}},{lt});')
        J.append(f'tl.to("#{sid}-rg",{{opacity:0,scale:0.96,duration:0.5}},{min(t0 + d - 0.5, lt + 1.6)});')
    if fx == "six":
        for k in range(6):
            J.append(f'tl.fromTo("#{sid}-sp{k}",{{scale:0.2,opacity:0}},{{scale:1,opacity:1,duration:0.25,ease:"power2.out"}},{round(t0 + 0.55 + k * 0.22, 3)});')
            J.append(f'tl.to("#{sid}-sp{k}",{{opacity:0.25,scale:0.7,duration:0.5}},{round(t0 + 0.85 + k * 0.22, 3)});')
    if fx == "trail":
        J.append(f'tl.fromTo("#{sid}-tr",{{strokeDashoffset:2400}},{{strokeDashoffset:0,duration:{d - 0.1},ease:"power1.inOut"}},{t0});')
    if fx == "lights":
        J.append(f'tl.fromTo("#{sid}-lw",{{opacity:0,backgroundPosition:"0% 0%"}},{{opacity:1,backgroundPosition:"100% 0%",duration:{d},ease:"none"}},{t0});')
    if fx == "blackspot":
        J.append(f'tl.fromTo("#{sid}-bs",{{opacity:0,scale:0.8}},{{opacity:0.92,scale:1,duration:1.4,ease:"power2.out"}},{t0 + 0.8});')
    if fx == "flood":
        J.append(f'tl.fromTo("#{sid}-fl",{{yPercent:30,opacity:0.2}},{{yPercent:0,opacity:0.85,duration:{d},ease:"sine.out"}},{t0});')
    return J

def label_js(L):
    i, t0, d = L["id"], L["t0"], L["d"]
    return [f'tl.fromTo("#{i} .li",{{clipPath:"inset(0% 100% 0% 0%)",x:-14,opacity:0}},{{clipPath:"inset(0% 0% 0% 0%)",x:0,opacity:1,duration:0.55,ease:"power3.out"}},{t0});',
            f'tl.fromTo("#{i} .sub",{{opacity:0,y:6}},{{opacity:1,y:0,duration:0.5,ease:"power2.out"}},{round(t0 + 0.18, 3)});',
            f'tl.to("#{i} .li",{{opacity:0,y:-6,duration:0.32,ease:"power1.in"}},{round(t0 + d - 0.34, 3)});']

CSS = open(ROOT + "work/scripts/film.css").read()

def page(sh, H, t_start, t_end, comp_id, audio):
    els, js, z = [], [], 10
    dur = round(t_end - t_start, 4)
    off = lambda t: round(t - t_start, 4)
    lab = 0
    for c, h in H.items():
        if h["t1"] <= t_start + 1e-6 or h["t0"] >= t_end - 1e-6: continue
        zz = 1 if c in SPAN else None
        h["_z"] = zz
    for s in sh:
        if s["t1"] <= t_start + 1e-6 or s["t0"] >= t_end - 1e-6: continue
        z += 1
        s2 = dict(s); s2["t0"] = off(s["t0"]); s2["t1"] = off(s["t1"])
        for l in s2["labels"]: l["t"] = off(l["t"])
        if s["k"] == "mg":
            h = H[s["comp"]]
            if s["comp"] in SPAN:
                if h["t0"] != s["t0"]:
                    pass
                else:
                    els.append(f'<div id="{h["comp"]}" data-composition-id="{h["comp"]}" data-composition-src="compositions/{h["comp"]}.html" '
                               f'data-start="{off(h["t0"])}" data-duration="{h["dur"]}" data-track-index="1" data-width="1920" data-height="1080" style="z-index:1"></div>')
            else:
                els.append(f'<div id="{h["comp"]}" data-composition-id="{h["comp"]}" data-composition-src="compositions/{h["comp"]}.html" '
                           f'data-start="{off(h["t0"])}" data-duration="{h["dur"]}" data-track-index="1" data-width="1920" data-height="1080" style="z-index:{z}"></div>')
        else:
            els.append(shot_html(s2, z)); js += anim_js(s2)
        for l in s2["labels"]:
            lab += 1
            e, L = label_html(l, s2, f"{comp_id}{lab}"); els.append(e); js += label_js(L)
    au = (f'<audio id="vo" class="clip" data-start="0" data-duration="{dur}" data-media-start="{t_start}" src="assets/vo.mp3"></audio>' if audio else "")
    return f'''<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/lib/fx.js"></script>
<script src="assets/lib/cues.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="{comp_id}" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{au}
{chr(10).join(els)}
<canvas id="grain" width="960" height="540"></canvas>
<div id="wm">Fact TR</div>
</div>
<script>
(function(){{
  const tl = gsap.timeline({{ paused: true }});
  {chr(10).join("  " + j for j in js)}
  const gc = document.getElementById("grain").getContext("2d"); const st = {{ t: 0 }};
  tl.to(st, {{ t: {dur}, duration: {dur}, ease: "none", onUpdate: () => {{ gc.clearRect(0,0,960,540); FX.grain(gc, 960, 540, st.t, 1.0); }} }}, 0);
  window.__timelines = window.__timelines || {{}};
  window.__timelines["{comp_id}"] = tl;
}})();
</script>
</body>
</html>
'''

FONTS = """@font-face { font-family: "Barlow Condensed"; font-weight: 300; src: url("assets/fonts/barlow-condensed-latin-300-normal.woff2"); }
@font-face { font-family: "Barlow Condensed"; font-weight: 500; src: url("assets/fonts/barlow-condensed-latin-500-normal.woff2"); }
@font-face { font-family: "Barlow Condensed"; font-weight: 600; src: url("assets/fonts/barlow-condensed-latin-600-normal.woff2"); }
@font-face { font-family: "Cormorant Garamond"; font-weight: 500; font-style: italic; src: url("assets/fonts/cormorant-garamond-latin-500-italic.woff2"); }"""

def write_comp(cid, dur):
    src = ROOT + f"work/comps/{cid}.js"
    if not os.path.exists(src):
        body = "Scene.run({ id: ID, dur: DUR, draw(ctx, t) { const g = ctx.createLinearGradient(0,0,1920,1080); g.addColorStop(0,'#3a2414'); g.addColorStop(1,'#0c0806'); ctx.fillStyle = g; ctx.fillRect(0,0,1920,1080); ctx.fillStyle='rgba(244,238,226,0.25)'; ctx.font='500 40px \"Barlow Condensed\"'; ctx.fillText('[' + ID + ']', 80, 120); } });"
        kind = "canvas"
    else:
        body = open(src).read()
        kind = "map" if body.startswith("// kind: map") else "canvas"
        import subprocess, tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tf:
            tf.write("(function(){const ID='x',DUR=1,C={};\n" + body + "\n})();")
        chk = subprocess.run(["node", "--check", tf.name], capture_output=True, text=True)
        if chk.returncode: print("SYNTAX ERROR in", cid, chk.stderr.strip().splitlines()[-1] if chk.stderr else "")
    if kind == "map":
        canv = f'<canvas id="{cid}-gl" width="1920" height="1080"></canvas><canvas id="{cid}-ov" width="1920" height="1080"></canvas>'
        libs = '<script src="assets/lib/fx.js"></script><script src="assets/lib/cues.js"></script><script src="assets/lib/scene.js"></script><script src="assets/maps/meta.js"></script><script src="assets/lib/mapgl.js"></script><script src="assets/lib/mapscene.js"></script>'
    else:
        canv = f'<canvas id="{cid}-c" width="1920" height="1080"></canvas>'
        libs = '<script src="assets/lib/fx.js"></script><script src="assets/lib/cues.js"></script><script src="assets/lib/scene.js"></script>'
    html_ = f"""<template>
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #0b0805; }}
    #root canvas {{ position: absolute; inset: 0; width: 1920px; height: 1080px; }}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080" data-duration="{dur}">
    {canv}
  </div>
  {libs}
  <script>
    (function () {{
      const ID = "{cid}", DUR = {dur};
      const C = (window.__CUES && window.__CUES[ID]) || {{}};
{body}
    }})();
  </script>
</template>
"""
    open(FILM + f"compositions/{cid}.html", "w").write(html_)

if __name__ == "__main__":
    PHOTOS = json.load(open(FILM + "assets/ph/photos.json"))
    sh = shots(); H = hosts(sh)
    open(FILM + "assets/lib/cues.js", "w").write(cues_js(H))
    for c, h in H.items(): write_comp(c, h["dur"])
    end = sh[-1]["t1"]
    # parts: split at the first shot boundary at/after each Part start, never inside a spanning graphic
    pstarts = [p["s"] for p in T["parts"]]
    bounds = [0.0]
    for ps in pstarts[1:]:
        cand = [s["t0"] for s in sh if s["t0"] >= ps - 0.25 and not any(h["t0"] < s["t0"] < h["t1"] for c, h in H.items() if c in SPAN)]
        bounds.append(cand[0])
    bounds.append(end)
    os.makedirs(FILM, exist_ok=True)
    open(FILM + "index.html", "w").write(page(sh, H, 0.0, end, "main", True))
    parts = []
    for k in range(6):
        a, b = bounds[k], bounds[k + 1]
        parts.append(dict(part=k + 1, start=a, end=b, dur=round(b - a, 4)))
        if os.environ.get("PARTS") and str(k + 1) not in os.environ["PARTS"].split(","): continue
        rd = ROOT + f"render/p{k+1}/"; os.makedirs(rd, exist_ok=True)
        if not os.path.islink(rd + "assets"): os.symlink(FILM + "assets", rd + "assets")
        if os.path.islink(rd + "compositions"): os.unlink(rd + "compositions")
        shutil.rmtree(rd + "compositions", ignore_errors=True); shutil.copytree(FILM + "compositions", rd + "compositions")
        if os.path.exists(FILM + "meta.json") and not os.path.exists(rd + "meta.json"): shutil.copy(FILM + "meta.json", rd + "meta.json")
        open(rd + "index.html", "w").write(page(sh, H, a, b, f"p{k+1}", False))
    json.dump(parts, open(ROOT + "work/parts.json", "w"), indent=1)
    # shotlist.json deliverable
    out = []
    for s in sh:
        o = dict(id=s["id"], start=s["t0"], end=s["t1"], type=s["k"], cue_word=s.get("cue_word"),
                 source=s.get("src") or s.get("comp"), in_point=s.get("i"), speed=s.get("sp"),
                 layers=(["video", "grade", "grain", "vignette"] if s["k"] in ("ai", "real") else
                         ["background " + s.get("bg", ""), "framed photo", "parallax", "light sweep"] if s["k"] == "photo" else ["2.5D graphic"]),
                 text=[dict(text=l["text"], sub=l.get("sub"), at=l["t"], word=l["word"]) for l in s["labels"]])
        out.append(o)
    json.dump(dict(fps=FPS, duration=end, shots=out), open(ROOT + "shotlist.json", "w"), indent=1, ensure_ascii=False)
    print("parts", parts); print("hosts", len(H), "shots", len(sh))
