# Cut, de-watermark (by framing), clean, upscale and grade every footage shot; prepare photos.
import json, os, subprocess, sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
import resolve
ROOT = "/home/user/hyperframes/fact_tr_pyramid/"
OUT = ROOT + "film/assets/shots/"; PH = ROOT + "film/assets/ph/"
os.makedirs(OUT, exist_ok=True); os.makedirs(PH, exist_ok=True)
SRC = {"R1": ("real/R1.mp4", 854, 480, 30), "R3": ("real/R3.mp4", 1920, 1080, 30), "R4": ("real/R4.mp4", 1280, 720, 30)}
for i in range(1, 43): SRC[f"AI{i:02d}"] = (f"ai/AI{i:02d}.mp4", 1280, 720, 24)
# watermark keep-out: window must not reach (x > bx AND y > by); R3: y must stay < by
AVOID = {"AI": (0.872, 0.770), "R1": (0.825, 0.850), "R4": (0.825, 0.850), "R3": (0.0, 0.855)}

def window(src, fr):
    cx, cy, z = fr
    w, h = 1 / z, 1 / z
    x0 = min(max(cx - w / 2, 0), 1 - w); y0 = min(max(cy - h / 2, 0), 1 - h)
    bx, by = AVOID["AI" if src.startswith("AI") else src]
    if x0 + w > bx and y0 + h > by:
        dx = (x0 + w) - bx + 0.004; dy = (y0 + h) - by + 0.004
        if bx == 0.0 or dy <= dx: y0 -= dy
        else: x0 -= dx
    assert x0 >= -1e-6 and y0 >= -1e-6, (src, fr)
    return max(0, x0), max(0, y0), w, h

GRADE = {
    None: "colorbalance=rs=-0.025:gs=0.004:bs=0.03:rm=0.01:bm=-0.008:rh=0.045:gh=0.018:bh=-0.035,eq=contrast=1.05:saturation=1.05",
    "dusk": "colorbalance=rs=-0.02:bs=0.04:rh=0.07:gh=0.02:bh=-0.06,eq=contrast=1.06:saturation=1.0:brightness=-0.03",
    "dark": "colorbalance=rs=-0.02:bs=0.035:rh=0.03:bh=-0.02,eq=contrast=1.08:saturation=0.82:brightness=-0.06",
}

def luma(path, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1", "-vf", "scale=160:-1", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    a = np.frombuffer(b, np.uint8)
    return a.mean() / 255 if a.size else 0.42

def prep(s):
    src = s["src"]; path, W, H, fps = SRC[src]
    path = ROOT + path
    frame = s.get("frame")
    out = OUT + s["id"] + ".mp4"
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(ROOT + "work/scripts/plan.py") - 1e9 and "--force" not in sys.argv:
        pass
    fr = s.get("fr") or (0.42, 0.42, 1.2)
    x0, y0, w, h = window(src, fr)
    cw, ch = int(W * w) // 2 * 2, int(H * h) // 2 * 2
    cx, cy = int(W * x0), int(H * y0)
    sp = s["sp"]; dur = s["dur"] + 0.25
    need = dur * sp
    m = luma(path, s["i"] + need / 2)
    gam = float(np.clip(np.log(max(m, 0.05)) / np.log(0.40), 0.86, 1.18)); gam = 1 + (gam - 1) * 0.5
    ow, oh = (1280, 720) if frame else (1920, 1080)
    den = "hqdn3d=1.2:1.2:3:3" if src.startswith("AI") else "hqdn3d=2:2:4:4"
    sharp = "unsharp=5:5:0.6:5:5:0" if not frame else "unsharp=5:5:0.75:5:5:0"
    timef = f"setpts=(PTS-STARTPTS)/{sp}"
    if sp < 0.9:
        timef += ",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
    else:
        timef += ",fps=30"
    vf = f"crop={cw}:{ch}:{cx}:{cy},{den},scale={ow}:{oh}:flags=lanczos,{sharp},{timef},eq=gamma={gam:.3f},{GRADE[s.get('grade')]},format=yuv420p"
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{s['i']:.3f}", "-t", f"{need + 0.1:.3f}", "-i", path, "-an", "-vf", vf,
           "-t", f"{dur:.3f}", "-r", "30", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-g", "15", "-pix_fmt", "yuv420p", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print("FAIL", s["id"], r.stderr[-400:]); return
    # blurred living background for framed shots
    if frame:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "scale=480:270,gblur=sigma=14,eq=brightness=-0.12:saturation=0.8,format=yuv420p",
                        "-c:v", "libx264", "-crf", "24", "-g", "15", OUT + s["id"] + "_bg.mp4"])
    print("ok", s["id"], src, f"sp={sp} m={m:.2f} gam={gam:.2f}", flush=True)

def tone_old(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    sat = (a.max(2) - a.min(2)).mean()
    if sat < 18:  # monochrome / sepia print: give it a warm print tone that sits in the film grade
        g = a.mean(2) / 255
        g = np.clip((g - 0.04) / 0.94, 0, 1) ** 1.05
        lo = np.array([38, 30, 26]); hi = np.array([246, 232, 205])
        a = lo + (hi - lo) * g[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def grade_img(im):
    a = np.asarray(im).astype(np.float32) / 255
    lum = a.mean(2, keepdims=True)
    hi = np.clip((lum - 0.5) * 2, 0, 1); lo = np.clip((0.5 - lum) * 2, 0, 1)
    a = a + hi * np.array([0.035, 0.014, -0.03]) + lo * np.array([-0.015, 0.004, 0.018])
    a = lum + (a - lum) * 1.04
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def prep_photo(s):
    name = s["src"]
    f = ROOT + ("photos/user/" + name + ".jpg" if name.startswith("U_") else "photos/" + name + ".jpg")
    im = Image.open(f).convert("RGB")
    if s.get("crop"):
        x0, y0, x1, y1 = s["crop"]; W, H = im.size
        im = im.crop((int(W * x0), int(H * y0), int(W * x1), int(H * y1)))
    key = f"{name}_{s['id']}"
    im = tone_old(im)
    W, H = im.size
    sc = 2200 / max(W, H)
    if sc > 1:
        im = im.resize((int(W * sc), int(H * sc)), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    elif sc < 1:
        im = im.resize((int(W * sc), int(H * sc)), Image.LANCZOS)
    im = grade_img(im)
    if s.get("fx") == "key":
        a = np.asarray(im).astype(np.float32)
        wht = np.clip((a.min(2) - 225) / 25, 0, 1)
        alpha = Image.fromarray(((1 - wht) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
        im.putalpha(alpha); im.save(PH + key + ".png")
    else:
        im.save(PH + key + ".jpg", quality=92)
    bg = im.convert("RGB").resize((480, int(480 * im.size[1] / im.size[0]))).filter(ImageFilter.GaussianBlur(16))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    bg.save(PH + key + "_bg.jpg", quality=85)
    s["ph"] = key; s["phw"], s["phh"] = im.size
    print("photo", key, im.size, flush=True)

if __name__ == "__main__":
    sh = resolve.resolve()
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    foot = [s for s in sh if s["k"] in ("ai", "real") and (not only or s["id"] in only)]
    phs = [s for s in sh if s["k"] == "photo" and (not only or s["id"] in only)]
    for s in phs: prep_photo(s)
    meta = {s["id"]: dict(ph=s["ph"], w=s["phw"], h=s["phh"]) for s in phs}
    old = json.load(open(PH + "photos.json")) if os.path.exists(PH + "photos.json") else {}
    old.update(meta); json.dump(old, open(PH + "photos.json", "w"), indent=1)
    if "--photos" in sys.argv: sys.exit()
    with ThreadPoolExecutor(3) as ex: list(ex.map(prep, foot))
