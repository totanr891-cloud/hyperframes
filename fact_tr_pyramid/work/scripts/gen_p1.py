# Assets for Part 1 graphics: papyrus + fragments, P3 layers, limestone, dune plate
import numpy as np, cv2, os
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
ROOT = "/home/user/hyperframes/fact_tr_pyramid/"
OUT = ROOT + "film/assets/p1/"; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)

def field(h, w, sy, sx, seed):
    r = np.random.default_rng(seed).normal(0, 1, (h, w))
    f = gaussian_filter(r, (sy, sx), mode="wrap")
    return (f - f.mean()) / (f.std() + 1e-9)

def papyrus(h=1100, w=1700):
    r = np.random.default_rng(1)
    base = np.array([214, 182, 126], np.float32)
    # horizontal strips of varying width, each with its own tone, joined by faint darker overlaps
    lum = np.zeros((h, w), np.float32); y = 0
    while y < h:
        sw = int(r.integers(26, 64)); tone = r.normal(0, 0.035)
        lum[y:y + sw] += tone
        lum[y:y + 3] -= 0.05; lum[min(h - 1, y + sw - 2):y + sw] -= 0.03
        y += sw
    # long fibres: thin streaks of random length
    fib = np.zeros((h, w), np.float32)
    for _ in range(5200):
        yy = int(r.integers(0, h)); x0 = int(r.integers(-200, w)); L = int(r.integers(60, 520))
        fib[yy, max(0, x0):min(w, x0 + L)] += r.normal(0, 1)
    fib = gaussian_filter(fib, (0.6, 2.0))
    fib = fib / (fib.std() + 1e-9)
    vf = field(h, w, 60, 9, 3)                   # the vertical layer shows through as broad soft bands
    lowf = field(h, w, 120, 160, 6)
    stains = np.clip(field(h, w, 50, 60, 8) - 1.5, 0, None)
    lum = 1 + lum + 0.026 * fib + 0.03 * vf + 0.05 * lowf - 0.16 * stains
    col = base[None, None, :] * lum[..., None]
    col[..., 2] -= 12 * lowf
    pores = gaussian_filter((r.random((h, w)) > 0.9985).astype(np.float32), 0.9) * 3
    col -= pores[..., None] * 45
    return np.clip(col, 0, 255).astype(np.uint8)

def torn_mask(h, w, seed):
    r = np.random.default_rng(seed)
    n = 90; ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rad = 1 + np.cumsum(r.normal(0, 0.035, n)); rad -= np.linspace(0, rad[-1] - rad[0], n); rad = rad / rad.mean()
    # squarish fragment: superellipse
    ex = 3.2
    cx, cy = w / 2, h / 2
    pts = []
    for a, rr in zip(ang, rad):
        c, s = np.cos(a), np.sin(a)
        k = 1 / (abs(c) ** ex + abs(s) ** ex) ** (1 / ex)
        pts.append((cx + c * k * rr * w * 0.44, cy + s * k * rr * h * 0.44))
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
    # fibrous ragged edge
    edge = field(h, w, 0.8, 6, seed + 50) * 0.5 + field(h, w, 3, 3, seed + 51)
    d = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    keep = ((d > 6 + edge * 5) & (m > 0)).astype(np.float32)
    keep = gaussian_filter(keep, 0.7)
    return keep

if __name__ == "__main__":
    pap = papyrus()
    Image.fromarray(pap).save(OUT + "papyrus.jpg", quality=92)
    H, Wd = pap.shape[:2]
    sizes = [(300, 380), (260, 330), (320, 300), (240, 280), (280, 360), (230, 300), (300, 260), (260, 250)]
    for k, (fh, fw) in enumerate(sizes):
        y0 = int(rng.integers(0, H - fh)); x0 = int(rng.integers(0, Wd - fw))
        tex = pap[y0:y0 + fh, x0:x0 + fw].astype(np.float32)
        m = torn_mask(fh, fw, 100 + k)
        # darker, slightly brown edge + bright rim (lamp from top-left)
        d = cv2.distanceTransform((m > 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        edge = np.clip(1 - d / 10, 0, 1)
        tex *= (1 - 0.28 * edge[..., None])
        gy, gx = np.gradient(gaussian_filter(m, 2))
        rim = np.clip(-(gx + gy) * 6, 0, 1)
        tex += rim[..., None] * np.array([60, 45, 25])
        rgba = np.dstack([np.clip(tex, 0, 255), m * 255]).astype(np.uint8)
        im = Image.fromarray(rgba, "RGBA")
        im.save(OUT + f"frag{k}.png")
        im.filter(ImageFilter.GaussianBlur(7)).save(OUT + f"frag{k}_b.png")
    # P3 layers (pyramid + ground cut out, sky plate)
    p3 = np.asarray(Image.open(ROOT + "photos/P3.jpg").convert("RGB")).astype(np.float32)
    h, w = p3.shape[:2]
    apex, lb, rb = (2034, 492), (150, 1840), (3700, 1850)
    yy, xx = np.mgrid[0:h, 0:w]
    def below(p, q):  # pixel is below line p-q
        return (yy - p[1]) * (q[0] - p[0]) - (xx - p[0]) * (q[1] - p[1]) > 0
    inside = below(apex, lb) == False
    left_ok = ((yy - apex[1]) * (lb[0] - apex[0]) - (xx - apex[0]) * (lb[1] - apex[1])) <= 0
    right_ok = ((yy - apex[1]) * (rb[0] - apex[0]) - (xx - apex[0]) * (rb[1] - apex[1])) >= 0
    mask = ((left_ok & right_ok) | (yy > 1835)).astype(np.float32)
    # refine against sky colour (blue, bright) near the edges
    sky = (p3[..., 2] > p3[..., 0] + 18) & (p3[..., 2] > 150)
    mask[sky & (yy < 1835)] = 0
    mask = gaussian_filter(mask, 1.2)
    # grade photo: warm highlights / teal-brown shadows
    f = p3 / 255
    lum = f.mean(2, keepdims=True)
    f = f + np.clip((lum - 0.5) * 2, 0, 1) * np.array([0.05, 0.02, -0.04]) + np.clip((0.5 - lum) * 2, 0, 1) * np.array([-0.02, 0.005, 0.02])
    f = np.clip(f, 0, 1) ** 1.08
    g = (f * 255).astype(np.uint8)
    sc = 2400 / w
    pyr = np.dstack([g, (mask * 255).astype(np.uint8)])
    Image.fromarray(pyr, "RGBA").resize((2400, int(h * sc)), Image.LANCZOS).save(OUT + "p3_pyr.png")
    # sky plate: per-row median of sky pixels, smooth, + slight haze
    skyc = np.zeros((h, 3), np.float32)
    for y in range(0, h):
        row = g[y][sky[y]]
        skyc[y] = row.mean(0) if len(row) > 20 else skyc[y - 1]
    skyc = gaussian_filter(skyc, (25, 0))
    plate = np.repeat(skyc[:, None, :], w, 1)
    plate += field(h, w, 60, 200, 11)[..., None] * 3
    Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).resize((2400, int(h * sc)), Image.LANCZOS).save(OUT + "p3_sky.jpg", quality=90)
    # tileable limestone (1024)
    n = 1024
    lime = np.array([198, 178, 142], np.float32)[None, None] * (1 + 0.06 * field(n, n, 30, 30, 20)[..., None] + 0.05 * field(n, n, 4, 4, 21)[..., None] + 0.03 * field(n, n, 1, 1, 22)[..., None])
    pits = np.clip(field(n, n, 2, 2, 23) - 2.2, 0, None)
    lime -= pits[..., None] * 70
    Image.fromarray(np.clip(lime, 0, 255).astype(np.uint8)).save(OUT + "lime.jpg", quality=90)
    # dune plate from a real aerial still (watermark-free crop, graded)
    fr = np.asarray(Image.open("/tmp/claude-0/s/700043209360/scratchpad/r4_89.png").convert("RGB"))
    fr = fr[0:600, 0:1060]
    im = Image.fromarray(fr).resize((1920, int(600 * 1920 / 1060)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    a = np.asarray(im).astype(np.float32) / 255
    lum = a.mean(2, keepdims=True)
    a = a + np.clip((lum - 0.5) * 2, 0, 1) * np.array([0.06, 0.025, -0.05]) + np.clip((0.5 - lum) * 2, 0, 1) * np.array([-0.02, 0.005, 0.025])
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(OUT + "dunes.jpg", quality=90)
    print("ok")
