# Part 2 plates: perspective sand ground for MG-06 (procedural ripples + grain, real-photo tint)
import numpy as np, cv2
from scipy.ndimage import gaussian_filter
ROOT = "/home/user/hyperframes/fact_tr_pyramid/"; OUT = ROOT + "film/assets/p2/"
def field(h, w, s, seed):
    f = gaussian_filter(np.random.default_rng(seed).normal(0, 1, (h, w)), s, mode="wrap"); return (f - f.mean()) / f.std()
N = 3072
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
warp = field(N, N, 90, 1) * 60 + field(N, N, 25, 2) * 12
rip = np.sin((yy + warp + xx * 0.18) / 15.0 * 2 * np.pi * 0.5)
rip = np.sign(rip) * np.abs(rip) ** 0.6           # sharper crests
rip *= np.clip(0.55 + 0.45 * field(N, N, 140, 3), 0, 1)
low = field(N, N, 220, 4)
grain = np.random.default_rng(5).normal(0, 1, (N, N)).astype(np.float32)
grain = gaussian_filter(grain, 0.6)
L = 1 + 0.09 * rip + 0.07 * low + 0.06 * grain
pebbles = gaussian_filter((np.random.default_rng(6).random((N, N)) > 0.99985).astype(np.float32), 1.5) * 8
L -= np.clip(pebbles, 0, 0.5) * 0.12
# colour from the real dry-sand plate
ref = cv2.imread(ROOT + "film/assets/tex/sand_dry_top.jpg").astype(np.float32)
base = ref.reshape(-1, 3).mean(0) * 0 + np.array([96, 150, 204], np.float32)  # BGR warm golden sand
tex = np.clip(base[None, None, :] * L[..., None], 0, 255).astype(np.uint8)
# perspective: ground plane seen from a low camera; horizon at y=300
W, H, HZ = 1920, 1080, 300
src = np.float32([[0, 0], [N, 0], [N, N], [0, N]])
dst = np.float32([[960 - 5200, HZ + 6], [960 + 5200, HZ + 6], [960 + 1500, H + 520], [960 - 1500, H + 520]])
M = cv2.getPerspectiveTransform(src, dst)
g = cv2.warpPerspective(tex, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
# depth-of-field: sharp band around y~620, soft far and near
b1 = cv2.GaussianBlur(g, (0, 0), 2.2); b2 = cv2.GaussianBlur(g, (0, 0), 5)
y = np.arange(H)[:, None, None].astype(np.float32)
far = np.clip((560 - y) / 220, 0, 1); near = np.clip((y - 860) / 220, 0, 1)
g = g * (1 - np.maximum(far, near)) + b1 * np.maximum(far, near) * 0.5 + b2 * np.maximum(far, near) * 0.5
# aerial haze toward the horizon + sky above
haze = np.clip(1 - (y - HZ) / 260, 0, 1) ** 1.6
g = g * (1 - haze * 0.65) + np.array([150, 186, 222])[None, None, :] * haze * 0.65   # BGR warm haze
ys = np.clip(y / HZ, 0, 1)
sky = np.array([70, 92, 120], np.float32)[None, None, :] * (1 - ys) + np.array([150, 186, 222], np.float32)[None, None, :] * ys
sky = np.broadcast_to(sky, (H, W, 3))
sk = np.clip((HZ + 30 - y) / 60, 0, 1)
g = g * (1 - sk) + sky * sk
cv2.imwrite(OUT + "ground.jpg", np.clip(g, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
print("ok")

# ---- top-down dig plate (camera pitched down, horizon above frame) ----
dst2 = np.float32([[960 - 2700, -80], [960 + 2700, -80], [960 + 1250, H + 120], [960 - 1250, H + 120]])
M2 = cv2.getPerspectiveTransform(src, dst2)
g2 = cv2.warpPerspective(tex, M2, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
bb = cv2.GaussianBlur(g2, (0, 0), 4.5)
far2 = np.clip((380 - y) / 380, 0, 1) ** 1.3
g2 = g2 * (1 - far2) + bb * far2
cv2.imwrite(OUT + "dig.jpg", np.clip(g2, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
