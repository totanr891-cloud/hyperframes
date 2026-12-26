"""Assemble the short: 3D shots + clips + photo cards + small white text -> H.265.
edit.py [--preview] [--range a,b] [--sheet]"""
import os, sys, glob, subprocess, argparse, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

cv2.setNumThreads(4)
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, DUR = 1080, 1920, 24, 103.25
N = round(103.248 * FPS)
ap = argparse.ArgumentParser()
ap.add_argument("--preview", action="store_true")
ap.add_argument("--range")
ap.add_argument("--sheet", type=float)
ap.add_argument("--out")
a = ap.parse_args()


def ss(x0, x1, x):
    x = min(1, max(0, (x - x0) / (x1 - x0)))
    return x * x * (3 - 2 * x)


def out5(x):
    x = min(1, max(0, x))
    return 1 - (1 - x) ** 4


# ------------------------------------------------------------ sources
def flow_mid(A, B, k):
    s = 0.5
    ga, gb = (cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), None, fx=s, fy=s, interpolation=cv2.INTER_AREA) for x in (A, B))
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    f, g = d.calc(ga, gb, None), d.calc(gb, ga, None)
    f, g = (cv2.resize(x, (A.shape[1], A.shape[0])) / s for x in (f, g))
    y, x = np.mgrid[0 : A.shape[0], 0 : A.shape[1]].astype(np.float32)
    wa = cv2.remap(A, x + g[..., 0] * k, y + g[..., 1] * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(B, x + f[..., 0] * (1 - k), y + f[..., 1] * (1 - k), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(wa, 1 - k, wb, k, 0)


class Shot:
    def __init__(s, name):
        s.f = {int(p[-8:-4]): p for p in glob.glob(f"{R}/renders/frames/{name}/{name}_????.png")}
        s.k = sorted(s.f)
        s.name = name
        s.c = {}

    def img(s, i):
        if i not in s.c:
            if len(s.c) > 3:
                s.c.pop(next(iter(s.c)))
            s.c[i] = cv2.imread(s.f[i])
        return s.c[i]

    def at(s, i, u):
        if not s.k:
            im = np.full((H, W, 3), 30, np.uint8)
            cv2.putText(im, s.name, (200, 960), 0, 4, (90, 90, 90), 6)
            return im
        i = min(i, s.k[-1])
        if i in s.f:
            return s.img(i)
        lo = max(k for k in s.k if k < i)
        hi = min(k for k in s.k if k > i)
        return flow_mid(s.img(lo), s.img(hi), (i - lo) / (hi - lo))


def grade(im, gain=0.8, sat=0.7, teal=0.35, gamma=1.15):
    x = (im.astype(np.float32) / 255) ** gamma * gain
    l = (x @ np.array([0.0722, 0.7152, 0.2126], np.float32))[..., None]
    x = l + (x - l) * sat
    t = l * np.array([1.16, 1.04, 0.62], np.float32)  # BGR
    x = x * (1 - teal) + t * teal
    return (np.clip(x, 0, 1) * 255).astype(np.uint8)


class Clip:
    """video part, cropped to 9:16. box = (cx, cy, height) as fractions of the source"""

    def __init__(s, fn, t0, speed, box, zoom=0.05, g=None, box2=None):
        s.a = (f"{R}/assets/{fn}", t0, speed, box, box2 or box, zoom, g)
        s.fr = None

    def load(s, n):
        fn, t0, sp, *_ = s.a
        c = cv2.VideoCapture(fn)
        s.fps = c.get(5) or 24
        i0 = int(t0 * s.fps)
        need = int(n / FPS * sp * s.fps) + 3
        s.fr = []
        i = 0
        while len(s.fr) < need:
            ok, f = c.read()
            if not ok:
                break
            if i >= i0:
                s.fr.append(f)
            i += 1
        c.release()

    def at(s, i, u, n=48):
        fn, t0, sp, b, b2, z, g = s.a
        if s.fr is None:
            s.load(n)
        p = i / FPS * sp * s.fps
        k = min(int(p), len(s.fr) - 1)
        q = p - k
        f = s.fr[k]
        if q > 0.08 and sp * s.fps < 23 and k + 1 < len(s.fr):
            f = flow_mid(s.fr[k], s.fr[k + 1], q)
        h, w = f.shape[:2]
        e = u * u * (3 - 2 * u)
        cx, cy, bh = (b[j] + (b2[j] - b[j]) * e for j in range(3))
        ch = bh * h * (1 - z * u)
        cw = ch * W / H
        x0, y0 = cx * w - cw / 2, cy * h - ch / 2
        M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]], np.float32)
        o = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        o = cv2.addWeighted(o, 1.35, cv2.GaussianBlur(o, (0, 0), 1.6), -0.35, 0)
        return grade(o, **g) if g else o


def card_rgba(fn, w, h, focus=(0.5, 0.5), r=34):
    im = cv2.imread(f"{R}/assets/{fn}")
    ih, iw = im.shape[:2]
    s = max(w / iw, h / ih) * 1.0
    cw, ch = w / s, h / s
    x0 = min(max(focus[0] * iw - cw / 2, 0), iw - cw)
    y0 = min(max(focus[1] * ih - ch / 2, 0), ih - ch)
    im = cv2.resize(im[int(y0) : int(y0 + ch), int(x0) : int(x0 + cw)], (w, h), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    im = grade(im, 0.88, 0.72, 0.36, 1.12)
    P = 60
    m = Image.new("L", ((w + 2 * P) * 2, (h + 2 * P) * 2), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([P * 2, P * 2, (P + w) * 2, (P + h) * 2], r * 2, fill=255)
    m = np.asarray(m.resize((w + 2 * P, h + 2 * P), Image.LANCZOS), np.float32) / 255
    b = Image.new("L", ((w + 2 * P) * 2, (h + 2 * P) * 2), 0)
    ImageDraw.Draw(b).rounded_rectangle([P * 2, P * 2, (P + w) * 2, (P + h) * 2], r * 2, outline=255, width=7)
    b = b.resize((w + 2 * P, h + 2 * P), Image.LANCZOS)
    gl = np.asarray(b.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255 * 1.9
    b = np.asarray(b, np.float32) / 255
    o = np.zeros((h + 2 * P, w + 2 * P, 3), np.float32)
    o[P : P + h, P : P + w] = im
    col = np.array([47, 122, 255], np.float32)
    o = o * m[..., None]
    al = m.copy()
    ln = np.clip(b, 0, 1)
    o = o * (1 - ln[..., None]) + np.array([90, 165, 255], np.float32) * ln[..., None]
    al = np.maximum(al, ln)
    g = np.clip(gl, 0, 1) * (1 - al)
    o = o + col * g[..., None]
    return np.dstack([o, np.maximum(al, g * 0.0)]), g  # premultiplied, glow is additive


def put_card(dst, card, cx, cy, sc=1.0, ry=0.2, rx=-0.05, rz=-0.03, al=1.0):
    c, _ = card
    h, w = c.shape[:2]
    f = 1900.0
    X = np.array([[-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2, 0], [-w / 2, h / 2, 0]]) * sc
    Ry = np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
    Rz = np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    Y = X @ (Rz @ Ry @ Rx).T
    p = Y[:, :2] * (f / (f + Y[:, 2:3])) + [cx, cy]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(p))
    o = cv2.warpPerspective(c, M, (W, H), flags=cv2.INTER_LINEAR)
    sh = cv2.warpAffine(o[..., 3], np.float32([[1, 0, 14], [0, 1, 30]]), (W, H))
    sh = cv2.resize(cv2.GaussianBlur(cv2.resize(sh, (W // 6, H // 6)), (0, 0), 6), (W, H))
    d = dst.astype(np.float32) * (1 - 0.55 * al * sh[..., None])
    return np.clip(d * (1 - o[..., 3:4] * al) + o[..., :3] * al, 0, 255).astype(np.uint8)


class Card:
    """photo card(s) floating over a dark blurred copy"""

    def __init__(s, items, bg):
        s.items, s.b = items, bg
        s.c = None

    def at(s, i, u):
        if s.c is None:
            s.c = [card_rgba(*it[:4]) for it in s.items]
            im = cv2.imread(f"{R}/assets/{s.b}")
            h, w = im.shape[:2]
            cw = int(h * W / H)
            im = cv2.resize(im[:, (w - cw) // 2 : (w - cw) // 2 + cw], (W // 4, H // 4))
            im = cv2.resize(cv2.GaussianBlur(im, (0, 0), 9), (int(W * 1.2), int(H * 1.2)), interpolation=cv2.INTER_CUBIC)
            s.bg = grade(im, 0.42, 0.7, 0.85, 1.2)
        dx, dy = int(W * 0.2 * (0.3 + 0.35 * u)), int(H * 0.2 * (0.7 - 0.35 * u))
        o = s.bg[dy : dy + H, dx : dx + W].copy()
        t = i / FPS
        for c, it in zip(s.c, s.items):
            x, y, ry, rz, dl = it[4:]
            e = out5((t - dl) / 0.55)
            if e <= 0:
                continue
            o = put_card(o, c, x + 26 * (u - 0.5), y + (1 - e) * 130 - 16 * u, 0.94 + 0.06 * e + 0.035 * u, ry + 0.16 * (0.5 - u), -0.05 + 0.03 * u, rz, e)
        return o


A_G = dict(gain=1.06, sat=0.98, teal=0.06, gamma=1.0)
F_G = dict(gain=0.82, sat=0.85, teal=0.55, gamma=1.3)
k = 0.868
top = (0.5, k / 2, k)  # top 86.8 % : the generator logo stays outside the frame
S = Shot
SEG = [
    (0.00, S("H1")), (2.35, S("H2")), (3.77, S("H3")), (6.25, S("EYE")), (7.80, S("ALONE")), (11.05, S("FEET")), (14.82, S("MAP")),
    (18.60, Clip("F01.webm", 5.2, 1.0, (0.50, 0.37, 0.72), 0.06, dict(gain=0.98, sat=0.75, teal=0.5, gamma=1.2))),
    (19.75, Clip("U3.mp4", 0.15, 1.68, top, 0.0, A_G)),
    (21.40, S("CAPSIZE")),
    (23.70, Clip("U4.mp4", 1.0, 1.0, top, 0.05, A_G)),
    (25.40, S("HULL")), (28.60, S("SINK")), (30.65, S("GAUGE")),
    (32.62, Clip("F02.webm", 6.0, 1.0, (0.60, 0.50, 1.0), 0.10, dict(gain=0.86, sat=0.95, teal=0.12, gamma=1.3))),
    (34.12, S("THREE")), (38.25, S("BOAT2")), (40.12, S("ROLL")), (44.85, S("FLOAT")), (47.92, S("GULL1")), (50.10, S("GULL2")),
    (53.62, Clip("F03.mp4", 3.1, 1.0, (0.5, 0.52, 0.86), 0.08, F_G)),
    (55.02, S("WAVE")),
    (57.00, Card([("I02.jpg", 860, 620, (0.62, 0.55), 540, 860, 0.20, -0.03, -0.25)], "I02.jpg")),
    (57.75, S("LAVA")),
    (60.42, Card([("I04.jpg", 760, 520, (0.40, 0.45), 455, 655, 0.22, -0.035, -0.12), ("I05.jpg", 760, 520, (0.55, 0.40), 600, 1175, -0.20, 0.03, 0.10)], "I05.jpg")),
    (61.60, S("FOOT1")), (63.52, S("FOOT2")), (65.85, S("TUB1")), (67.86, S("TUB2")),
    (70.92, Card([("I06.jpg", 860, 640, (0.55, 0.42), 540, 860, -0.20, 0.025, -0.12)], "I06.jpg")),
    (72.00, S("DOOR")), (73.86, S("BODY")), (77.22, S("BODY2")), (79.95, S("LAB")), (82.35, S("LAYER")), (85.02, S("SEAL")), (86.94, S("SHOES")),
    (88.42, Clip("U5.mp4", 0.0, 0.672, (0.5, k / 2 + 0.02, k - 0.04), 0.0, dict(gain=1.10, sat=1.0, teal=0.0, gamma=0.97), box2=top)),
    (92.85, S("DAWN")),
    (96.20, Card([("I03.jpg", 860, 660, (0.40, 0.52), 540, 860, 0.20, -0.028, -0.12)], "I03.jpg")),
    (98.00, S("SWIM")), (100.80, S("LAST")), (DUR + 0.1, None),
]
DISS = {25.40: 5, 28.60: 6, 38.25: 5, 44.85: 6, 50.10: 6, 88.42: 6, 92.85: 8, 100.80: 7}
STARTS = [round(t * FPS) for t, _ in SEG]

X0, Y0 = 72, 262
TXT = [  # start, end, text, size, (x, y), extra small label
    (0.35, 2.15, "100 METRES", 50), (8.10, 9.90, "ALONE", 50), (12.35, 14.40, "NO SHOES", 50), (15.00, 16.55, "11 MARCH 1984", 46),
    (22.45, 23.65, "5 MEN", 50), (25.70, 27.40, "GUDLAUGUR, 22", 46), (30.90, 31.78, "5\u20136\u00b0C", 72, "WATER"), (31.86, 32.60, "\u22122\u00b0C", 72, "AIR"),
    (53.80, 55.50, "5 HOURS", 50), (58.22, 59.25, "NOT YET", 50), (59.40, 61.45, "2\u20133 KM", 72), (68.00, 69.55, "1 INCH ICE", 50), (71.00, 72.40, "7 AM", 72),
    (75.55, 77.15, "BELOW 34\u00b0C", 60), (83.35, 85.00, "HIS BODY\u2019S SHIELD", 46), (87.10, 88.30, "THE SHOES?", 50), (93.80, 95.95, "4 NEVER CAME BACK", 46), (98.80, 100.65, "6 KM, EVERY MARCH", 46),
]
CRED = [
    (17.35, 18.60, "Photo: {I01}"), (18.60, 19.75, "Representative footage \u00b7 {F01}"), (32.62, 34.12, "Representative footage \u00b7 {F02}"), (53.62, 55.02, "Representative footage \u00b7 Mixkit"),
    (57.00, 57.75, "Photo: {I02}"), (60.42, 61.60, "Photos, 1980: {I04}"), (70.92, 72.00, "Photo: {I06}"), (96.20, 98.00, "Photo: {I03}"),
]
import json
CR = json.load(open(f"{R}/assets/credits.json"))
F6 = lambda s: ImageFont.truetype(f"{R}/assets/fonts/M600.ttf", s)


def text_layer(t, size, sub=None, track=0.06):
    f = F6(size)
    P = 40
    w = sum(f.getlength(c) + size * track for c in t)
    h = int(size * 1.3) + (46 if sub else 0)
    base = Image.new("L", (int(w) + 2 * P, h + 2 * P), 0)
    d = ImageDraw.Draw(base)
    x = P
    y = P + (42 if sub else 0)
    for c in t:
        d.text((x, y), c, font=f, fill=255)
        x += f.getlength(c) + size * track
    if sub:
        x = P + 2
        for c in sub:
            d.text((x, P), c, font=F6(26), fill=215)
            x += F6(26).getlength(c) + 4
    return np.asarray(base, np.float32) / 255


LAY = {}


def draw_text(im, t):
    for it in TXT:
        s, e, tx, sz = it[:4]
        if not (s <= t < e):
            continue
        if tx not in LAY:
            LAY[tx] = text_layer(tx, sz, it[4] if len(it) > 4 else None)
        m = LAY[tx]
        q = out5((t - s) / 0.42)
        o = 1 - ss(e - 0.22, e, t)
        h, w = m.shape
        dy = int(round((1 - q) * 46))
        if dy:
            m = np.vstack([np.zeros((dy, w), np.float32), m[:-dy]])
            m[h - 34 :] = 0
        if q < 0.97:
            m = cv2.GaussianBlur(m, (0, 0), 0.3 + 5 * (1 - q))
        m = m * min(1, q * 1.4) * o
        x, y = X0 - 40, Y0 - 40
        reg = im[y : y + h + 12, x : x + w + 12].astype(np.float32)
        pad = np.pad(m, ((0, 12), (0, 12)))
        sh = cv2.GaussianBlur(np.roll(pad, (4, 3), (0, 1)), (0, 0), 7)
        reg *= 1 - 0.62 * np.clip(sh * 1.5, 0, 1)[..., None]
        for k_, c in ((3, 0.30), (2, 0.36), (1, 0.42)):  # a thin 3D edge
            d = np.roll(pad, (k_, k_), (0, 1))[..., None]
            reg = reg * (1 - d) + np.array([150, 130, 105], np.float32) * (0.6 + c) * d * 0.8
        reg = reg * (1 - pad[..., None]) + 250 * pad[..., None]
        im[y : y + h + 12, x : x + w + 12] = np.clip(reg, 0, 255)
    return im


SM = {}


def small(im, tx, x, y, size, al, right=False):
    key = (tx, size)
    if key not in SM:
        f = F6(size)
        w = int(f.getlength(tx)) + 24
        b = Image.new("L", (w, size * 2), 0)
        ImageDraw.Draw(b).text((12, size // 3), tx, font=f, fill=255)
        SM[key] = np.asarray(b, np.float32) / 255
    m = SM[key]
    h, w = m.shape
    if right:
        x -= w
    r = im[y : y + h, x : x + w].astype(np.float32)
    s = cv2.GaussianBlur(m, (0, 0), 3) * 0.7 * al
    r = r * (1 - s[..., None])
    m = m * al
    im[y : y + h, x : x + w] = np.clip(r * (1 - m[..., None]) + 245 * m[..., None], 0, 255)
    return im


I01 = None


def frame(fi):
    global I01
    t = fi / FPS
    j = max(i for i, s in enumerate(STARTS[:-1]) if s <= fi)

    def get(j, fi):
        n = STARTS[j + 1] - STARTS[j]
        i = fi - STARTS[j]
        src = SEG[j][1]
        u = min(1, i / max(1, n - 1))
        return src.at(i, u, n) if isinstance(src, Clip) else src.at(i, u)

    im = get(j, fi)
    d = DISS.get(SEG[j][0])
    if d and fi - STARTS[j] < d and j:
        p = SEG[j - 1][1]
        n = STARTS[j] - STARTS[j - 1]
        prev = p.at(n - 1, 1.0, n) if isinstance(p, Clip) else p.at(n - 1, 1.0)
        q = (fi - STARTS[j] + 1) / (d + 1)
        im = cv2.addWeighted(prev, 1 - q, im, q, 0)
    im = im.copy()
    if 17.35 <= t < 18.60:
        if I01 is None:
            I01 = card_rgba("I01.jpg", 520, 360, (0.48, 0.52), 26)
        e = out5((t - 17.35) / 0.5)
        im = put_card(im, I01, 360 + 14 * (t - 17.35), 520 + 70 * (1 - e) - 8 * (t - 17.35), 0.93 + 0.07 * e, 0.24 - 0.08 * (t - 17.35), -0.05, -0.035, e)
    im = draw_text(im, t)
    for s, e, tx in CRED:
        if s <= t < e:
            im = small(im, tx.format(**CR), 60, 1478, 21, 0.72 * ss(s, s + 0.2, t))
    im = small(im, "Roy Tv 26", 950, 1470, 28, 0.55, True)
    g = np.random.default_rng(fi).normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR) * 3.0
    l = im.astype(np.float32)
    return np.clip(l + g[..., None] * (0.45 + 0.55 * (1 - l.mean(-1, keepdims=True) / 255)), 0, 255).astype(np.uint8)


if __name__ == "__main__":
    f0, f1 = 0, N
    if a.range:
        f0, f1 = (round(float(x) * FPS) for x in a.range.split(","))
    if a.sheet:
        ims = [cv2.resize(frame(i), (216, 384), interpolation=cv2.INTER_AREA) for i in range(f0, min(f1, N), round(a.sheet * FPS))]
        c = 9
        while len(ims) % c:
            ims.append(ims[0] * 0)
        cv2.imwrite(a.out or f"{R}/stills/edit.jpg", np.vstack([np.hstack(ims[i : i + c]) for i in range(0, len(ims), c)]))
        sys.exit()
    out = a.out or f"{R}/renders/" + ("preview.mp4" if a.preview else "video.mp4")
    v = ["-vf", "scale=540:960", "-c:v", "libx264", "-crf", "27", "-preset", "veryfast"] if a.preview else ["-c:v", "libx265", "-crf", "17", "-preset", "medium", "-tag:v", "hvc1", "-x265-params", "log-level=error"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *v, "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], stdin=subprocess.PIPE)
    for i in range(f0, f1):
        p.stdin.write(frame(i).tobytes())
        if i % 100 == 0:
            print(i, f1, flush=True)
    p.stdin.close()
    p.wait()
    print("done", out)
