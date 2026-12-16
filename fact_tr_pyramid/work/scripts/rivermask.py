import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
M = "/home/user/hyperframes/fact_tr_pyramid/film/assets/maps/"
S = "/home/user/hyperframes/fact_tr_pyramid/dl/s2/"
def mask(name, demname, min_area, out):
    a = np.array(Image.open(M + name + ".jpg").convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = a.mean(2)
    d = np.load(S + f"dem_{demname}.npy"); d = np.where(d < -100, 0, d)
    d = cv2.resize(d, (a.shape[1], a.shape[0]))
    w = (lum < (34 if name == "giza" else 38)) & (r < g * 1.5 + 4)
    if name == "egypt":
        w &= d > 3   # exclude sea
    w = w.astype(np.uint8)
    w = cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(w, 8)
    keep = np.zeros_like(w)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= min_area: keep[lab == i] = 1
    core = keep.astype(np.float32)
    glow = cv2.GaussianBlur(cv2.dilate(keep, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 2.0)
    m = np.clip(np.maximum(core, glow * 1.2), 0, 1)
    Image.fromarray((m * 255).astype(np.uint8)).save(M + out + ".png")
    print(out, keep.sum())
mask("egypt", "egypt", 400, "egypt_water")
mask("giza", "giza", 3000, "giza_water")
