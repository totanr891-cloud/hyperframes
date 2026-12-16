# procedural Aswan rose granite (seeded): angular crystal mosaic (Voronoi) of pink feldspar,
# grey glassy quartz and small black biotite, plus a soft large-scale tone variation
import numpy as np
from PIL import Image, ImageFilter
from scipy.spatial import cKDTree
rng = np.random.default_rng(80)
W, H = 1400, 800
P = np.c_[rng.random(16000) * W, rng.random(16000) * H]
kinds = rng.choice(4, len(P), p=[0.50, 0.30, 0.07, 0.13])
pal = {0: (184, 118, 102), 1: (150, 138, 136), 2: (46, 38, 38), 3: (146, 90, 80)}
cols = np.array([pal[k] for k in kinds], float) * rng.uniform(0.88, 1.1, (len(P), 1))
yy, xx = np.mgrid[0:H, 0:W]
tree = cKDTree(P)
d, idx = tree.query(np.c_[xx.ravel(), yy.ravel()], k=2)
img = cols[idx[:, 0]].reshape(H, W, 3)
edge = (d[:, 1] - d[:, 0]).reshape(H, W)
img *= (0.9 + 0.1 * np.clip(edge / 3, 0, 1))[..., None]  # grain boundaries
# large pink feldspar phenocrysts
Q = np.c_[rng.random(900) * W, rng.random(900) * H]; keep = rng.random(len(Q)) < 0.38
dq, iq = cKDTree(Q).query(np.c_[xx.ravel(), yy.ravel()], k=2)
inner = ((dq[:, 1] - dq[:, 0]) > 9).reshape(H, W) & keep[iq[:, 0]].reshape(H, W)
fc = np.array([198, 126, 108], float) * rng.uniform(0.9, 1.08, (len(Q), 1))
img = np.where(inner[..., None], 0.75 * fc[iq[:, 0]].reshape(H, W, 3) + 0.25 * img, img)
# large-scale tone
low = rng.random((H // 100 + 2, W // 100 + 2))
low = np.asarray(Image.fromarray((low * 255).astype(np.uint8)).resize((W + 200, H + 200), Image.BICUBIC), float)[:H, :W] / 255
img *= (0.88 + 0.22 * low)[..., None]
img += rng.normal(0, 6, (H, W, 1))
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
im.save("/home/user/hyperframes/fact_tr_pyramid/film/assets/tex/granite_proc.jpg", quality=92)
im.crop((0, 0, 700, 400)).save("/tmp/claude-0/s/700043209360/scratchpad/gp.png")
