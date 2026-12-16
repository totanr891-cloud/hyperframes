# MG-01 v2: one papyrus sheet torn into interlocking shards (so they really fit together)
import numpy as np, cv2, os, json
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
ROOT = "/home/user/hyperframes/fact_tr_pyramid/"
OUT = ROOT + "film/assets/p1/"

def field(h, w, sy, sx, seed):
    r = np.random.default_rng(seed).normal(0, 1, (h, w))
    f = gaussian_filter(r, (sy, sx))
    return (f - f.mean()) / (f.std() + 1e-9)

def streaks(h, w, n, horiz, seed, lmin, lmax):
    r = np.random.default_rng(seed); f = np.zeros((h, w), np.float32)
    for _ in range(n):
        if horiz:
            y = int(r.integers(0, h)); x0 = int(r.integers(-200, w)); L = int(r.integers(lmin, lmax))
            f[y, max(0, x0):min(w, x0 + L)] += r.normal(0, 1)
        else:
            x = int(r.integers(0, w)); y0 = int(r.integers(-200, h)); L = int(r.integers(lmin, lmax))
            f[max(0, y0):min(h, y0 + L), x] += r.normal(0, 1)
    return f

H, W = int(os.environ.get('PAPH', 760)), int(os.environ.get('PAPW', 1180))
r = np.random.default_rng(11)
# top layer: horizontal strips; under layer: vertical strips showing through (cross-laid papyrus)
lum = np.zeros((H, W), np.float32); y = 0
while y < H:
    sw = int(r.integers(34, 70)); lum[y:y + sw] += r.normal(0, 0.03); lum[y:y + 2] -= 0.045; y += sw
x = 0; vl = np.zeros((H, W), np.float32)
while x < W:
    sw = int(r.integers(40, 80)); vl[:, x:x + sw] += r.normal(0, 0.022); vl[:, x:x + 2] -= 0.03; x += sw
fh = gaussian_filter(streaks(H, W, 9000, True, 3, 40, 420), (0.5, 2.5)); fh /= fh.std() + 1e-9
fv = gaussian_filter(streaks(H, W, 3000, False, 4, 40, 300), (2.5, 0.6)); fv /= fv.std() + 1e-9
low = field(H, W, 90, 120, 5)
stain = np.clip(field(H, W, 40, 55, 6) - 1.3, 0, None)
L = 1 + lum + 0.6 * vl + 0.03 * fh + 0.012 * fv + 0.045 * low - 0.10 * stain
base = np.array([206, 170, 112], np.float32)
col = base * L[..., None]
col *= (1 + 0.03 * field(H, W, 200, 260, 9))[..., None]
# faded ink: columns of abstract strokes (no real script is implied)
ink = np.zeros((H, W), np.float32); ri = np.random.default_rng(21)
for ly in range(120, H - 110, 46):          # horizontal lines of small cursive strokes
    xx_ = 140 + int(ri.integers(0, 30))
    while xx_ < W - 140:
        if ri.random() < 0.12: xx_ += int(ri.integers(20, 60)); continue
        x0 = xx_; y0 = ly + int(ri.normal(0, 2)); kind = ri.integers(0, 4); t_ = int(ri.integers(2, 4))
        if kind == 0: cv2.line(ink, (x0, y0), (x0 + int(ri.integers(6, 16)), y0 - int(ri.integers(4, 14))), 1.0, t_)
        elif kind == 1: cv2.ellipse(ink, (x0 + 5, y0 - 4), (int(ri.integers(4, 8)), int(ri.integers(3, 6))), 0, 30, int(ri.integers(220, 320)), 1.0, t_)
        elif kind == 2: cv2.line(ink, (x0, y0 - int(ri.integers(8, 18))), (x0 + int(ri.integers(-3, 4)), y0), 1.0, t_)
        else: cv2.line(ink, (x0, y0), (x0 + int(ri.integers(10, 22)), y0 + int(ri.integers(-2, 3))), 1.0, t_)
        xx_ += int(ri.integers(10, 20))
ink = gaussian_filter(ink, 0.9) * np.clip(0.45 + 0.35 * field(H, W, 40, 40, 22), 0.0, 0.8)
INK = 0.0  # no invented script on the real diary (spec)
col = col * (1 - INK * 0.6 * np.clip(ink, 0, 1)[..., None]) + np.array([46, 28, 16]) * INK * 0.6 * np.clip(ink, 0, 1)[..., None]
col = np.clip(col, 0, 255)
if os.environ.get('PAPOUT'):
    cv2.imwrite(OUT + os.environ['PAPOUT'], col[..., ::-1].astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92]); raise SystemExit

# outer torn outline (whole sheet)
rr = np.random.default_rng(31)
def ragged_poly(pts, amp, seed):
    rg = np.random.default_rng(seed); out = []
    for i in range(len(pts)):
        a = np.array(pts[i], float); b = np.array(pts[(i + 1) % len(pts)], float)
        n = int(np.linalg.norm(b - a) / 9) + 1
        nrm = np.array([-(b - a)[1], (b - a)[0]]) / (np.linalg.norm(b - a) + 1e-9)
        walk = np.cumsum(rg.normal(0, amp, n)); walk -= np.linspace(0, walk[-1], n)
        for k in range(n):
            out.append(a + (b - a) * k / n + nrm * walk[k])
    return np.array(out, np.int32)

sheet = np.zeros((H, W), np.uint8)
cv2.fillPoly(sheet, [ragged_poly([(40, 50), (W - 60, 34), (W - 36, H - 70), (70, H - 40)], 3.2, 5)], 255)
# missing bites (real papyri have losses)
for (bx, by, br) in [(W - 120, 90, 70), (110, H - 110, 60), (640, H - 40, 46)]:
    m2 = np.zeros_like(sheet); cv2.fillPoly(m2, [ragged_poly([(bx - br, by - br), (bx + br, by - br * 0.6), (bx + br * 0.8, by + br), (bx - br * 0.7, by + br * 0.8)], 4, bx)], 255)
    sheet[m2 > 0] = 0

# Voronoi split with ragged seams
seeds = np.array([(230, 200), (560, 170), (900, 210), (1040, 470), (760, 470), (430, 450), (170, 560), (600, 650), (960, 660)], float)
seeds += rr.normal(0, 22, seeds.shape)
yy, xx = np.mgrid[0:H, 0:W]
warpx = field(H, W, 5, 5, 41) * 9 + field(H, W, 1.2, 1.2, 42) * 2.5
warpy = field(H, W, 5, 5, 43) * 9 + field(H, W, 1.2, 1.2, 44) * 2.5
d = np.stack([np.hypot(xx + warpx - sx, yy + warpy - sy) for sx, sy in seeds])
lab = d.argmin(0)
pieces = []
for k in range(len(seeds)):
    m = ((lab == k) & (sheet > 0)).astype(np.uint8)
    # shards keep their full area: the seam is only the ragged alpha
    if m.sum() < 500: continue
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min() - 14, ys.max() + 15, xs.min() - 14, xs.max() + 15
    y0, x0 = max(0, y0), max(0, x0); y1, x1 = min(H, y1), min(W, x1)
    mm = m[y0:y1, x0:x1].astype(np.float32)
    # fibrous ragged alpha at the seam
    fz = gaussian_filter(np.random.default_rng(k).random(mm.shape), (0.5, 1.6))
    dist = cv2.distanceTransform((mm > 0).astype(np.uint8), cv2.DIST_L2, 5)
    a = np.clip(dist / 1.0 + (fz - 0.5) * 0.7, 0, 1) * (mm > 0)
    tex = col[y0:y1, x0:x1].copy()
    edge = np.clip(1 - dist / 7, 0, 1)
    tex *= (1 - 0.22 * edge[..., None])                   # darker, aged edge
    gy, gx = np.gradient(gaussian_filter(mm, 1.6))
    tex += np.clip(-(gx + gy) * 5, 0, 1)[..., None] * np.array([48, 38, 22])   # lit rim (lamp upper-left)
    rgba = np.dstack([np.clip(tex, 0, 255), a * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    im.save(OUT + f"pc{k}.png")
    im.filter(ImageFilter.GaussianBlur(9)).save(OUT + f"pc{k}_b.png")
    pieces.append(dict(k=k, x=int(x0), y=int(y0), w=int(x1 - x0), h=int(y1 - y0), cx=float(seeds[k][0]), cy=float(seeds[k][1])))
json.dump(dict(W=W, H=H, pieces=pieces), open(OUT + "pieces.json", "w"))
sh = np.dstack([np.zeros((H, W, 3)), (sheet > 0) * 255]).astype(np.uint8)
Image.fromarray(sh, "RGBA").filter(ImageFilter.GaussianBlur(16)).save(OUT + "sheet_shadow.png")
Image.fromarray(np.dstack([col, sheet]).astype(np.uint8), "RGBA").save(ROOT + "work/sheet_preview.png")
print(len(pieces), "pieces")
