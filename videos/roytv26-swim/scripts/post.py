import numpy as np, cv2


def aces(x):
    return np.clip(x * (2.51 * x + 0.03) / (x * (2.43 * x + 0.59) + 0.14), 0, 1)


def guided(I, p, r=5, eps=2e-4):
    b = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1))
    mi, mp = b(I), b(p)
    a = (b(I * p) - mi * mp) / (b(I * I) - mi * mi + eps)
    c = mp - a * mi
    return b(a) * I + b(c)


def finish(img, z, i, fog=0.0, fogcol=(0.010, 0.045, 0.058), fogsky=False, exp=1.0, bloom=0.10, vig=0.32, sat=1.08, W=1080, H=1920):
    """linear RGB + depth -> BGR uint8 at full size (no grain; grain goes on in the edit)."""
    img = np.clip(np.nan_to_num(img, posinf=16), 0, 16)
    if fog:
        f = 1 - np.exp(-np.where(z > 4000, 1e4 if fogsky else 0, z) * fog)
        f = cv2.medianBlur(cv2.medianBlur(f.astype(np.float32), 5), 5)  # depth is noisy where lens blur mixes near and far
        f = np.clip(guided(np.sqrt(np.clip(img.mean(-1), 0, 1)).astype(np.float32), f), 0, 1)
        img = img * (1 - f[..., None]) + np.array(fogcol, np.float32) * f[..., None]
    h, w = img.shape[:2]
    b = np.minimum(img, 30)
    br = np.maximum(b - 0.55, 0)
    acc = np.zeros_like(img)
    for sc, wt in ((4, 0.9), (8, 0.8), (16, 0.7), (32, 0.55)):
        s = cv2.resize(br, (max(2, w // sc), max(2, h // sc)), interpolation=cv2.INTER_AREA)
        s = cv2.GaussianBlur(s, (0, 0), 2.2)
        acc += cv2.resize(s, (w, h), interpolation=cv2.INTER_CUBIC) * wt
    img = img + np.maximum(acc, 0) * bloom
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_LANCZOS4) if (w, h) != (W, H) else img
    img = aces(np.maximum(img, 0) * exp * 1.25)
    g = img ** (1 / 2.2)
    l = g @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    g = l[..., None] + (g - l[..., None]) * sat
    # teal shadows, warm highlights
    k = np.clip(l, 0, 1)[..., None]
    g = g + (1 - k) ** 3 * np.array([-0.004, 0.006, 0.010], np.float32) + k**2 * np.array([0.012, 0.0, -0.012], np.float32)
    if w < W:
        g = g + (g - cv2.GaussianBlur(g, (0, 0), 1.3)) * 0.55
    y, x = np.mgrid[-1:1:H * 1j, -1:1:W * 1j].astype(np.float32)
    g = g * (1 - vig * np.clip((x * x * 0.55 + y * y * 0.75), 0, 1.3)[..., None] ** 1.5)
    return (np.clip(g, 0, 1)[..., ::-1] * 255 + 0.5).astype(np.uint8)
