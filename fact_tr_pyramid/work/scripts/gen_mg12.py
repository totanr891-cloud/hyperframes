"""Generate photo-real 2.5D assets for MG-12 (wet sand) with heightfield lighting."""
import numpy as np, cv2
from PIL import Image
OUT = "/home/user/hyperframes/fact_tr_pyramid/film/assets/mg12/"
FR = "/home/user/hyperframes/fact_tr_pyramid/work/frames/"
import os
os.makedirs(OUT, exist_ok=True)
R = np.random.default_rng(12)


def noise(h, w, scale, wrap=True):
    """smooth value noise, seamless horizontally when wrap"""
    sh, sw = max(2, int(h / scale)), max(2, int(w / scale))
    a = R.random((sh, sw)).astype(np.float32)
    if wrap:
        a3 = np.concatenate([a, a, a], 1)
        big = cv2.resize(a3, (w * 3, h), interpolation=cv2.INTER_CUBIC)
        return big[:, w:2 * w]
    return cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC)


def fbm(h, w, scales, weights):
    o = np.zeros((h, w), np.float32)
    for s, wt in zip(scales, weights):
        o += noise(h, w, s) * wt
    return o / sum(weights)


def shade(hgt, L=(0.55, -0.55, 0.62), k=1.0):
    gy, gx = np.gradient(hgt * k)
    n = np.dstack([-gx, -gy, np.ones_like(hgt)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    L = np.array(L, np.float32); L /= np.linalg.norm(L)
    return np.clip((n * L).sum(2), 0, 1), n


def save(a, name, q=92):
    a = np.clip(a, 0, 255).astype(np.uint8)
    if a.shape[2] == 4:
        Image.fromarray(a, "RGBA").save(OUT + name + ".png")
    else:
        Image.fromarray(a).save(OUT + name + ".jpg", quality=q)


def sand_surface(w, h, wet):
    # heightfield: wind ripples + medium lumps + fine grains
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    warp = fbm(h, w, [220, 90], [1, 0.5]) * 60
    rip = np.sin((x + warp) / 26.0 + (y / 70.0)) * (0.0 if wet else 1.0)
    lumps = fbm(h, w, [160, 60, 24], [1, 0.6, 0.35])
    grains = R.random((h, w)).astype(np.float32)
    grains = cv2.GaussianBlur(grains, (0, 0), 0.7)
    hgt = rip * 2.2 + lumps * 9 + grains * (1.6 if not wet else 0.8)
    if wet:
        hgt = cv2.GaussianBlur(hgt, (0, 0), 2.0) * 0.6
    d, n = shade(hgt, k=1.4)
    tint = fbm(h, w, [300, 80], [1, 0.5])
    base = np.array([214, 178, 128], np.float32) if not wet else np.array([132, 98, 64], np.float32)
    alt = np.array([186, 146, 96], np.float32) if not wet else np.array([104, 74, 46], np.float32)
    alb = base[None, None] * (1 - tint[..., None]) + alt[None, None] * tint[..., None]
    # mineral speckles
    sp = R.random((h, w))
    alb[sp > 0.985] *= 0.55
    alb[sp < 0.012] = alb[sp < 0.012] * 0.6 + 255 * 0.4
    lit = alb * (0.38 + 0.85 * d[..., None])
    if wet:
        # specular sheen from a smooth film
        V = np.array([0, 0.2, 1.0]); Lv = np.array([0.55, -0.55, 0.62]); Hh = (Lv / np.linalg.norm(Lv) + V / np.linalg.norm(V)); Hh /= np.linalg.norm(Hh)
        spec = np.clip((n * Hh).sum(2), 0, 1) ** 140
        lit += spec[..., None] * np.array([210, 235, 245]) * 0.7
    return lit


def cut_face(w, h, wet):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    layers = np.zeros((h, w), np.float32)
    wav = fbm(h, w, [400, 120], [1, 0.4]) * 30
    band = np.sin((y + wav) / 18.0) * 0.5 + np.sin((y + wav * 1.7) / 7.0) * 0.25
    grains = R.random((h, w)).astype(np.float32)
    coarse = cv2.resize(R.random((h // 3, w // 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
    hgt = grains * 1.2 + coarse * 1.4 + fbm(h, w, [40, 12], [1, 0.5]) * 4
    d, _ = shade(hgt, L=(0.8, -0.35, 0.45), k=1.6)
    tone = 0.5 + band * 0.35 + (fbm(h, w, [200], [1]) - 0.5) * 0.4
    c1 = np.array([206, 168, 118]) if not wet else np.array([120, 86, 56])
    c2 = np.array([150, 108, 68]) if not wet else np.array([82, 56, 34])
    alb = c1[None, None] * tone[..., None] + c2[None, None] * (1 - tone[..., None])
    # pebbles
    for _ in range(int(w * h / 9000)):
        px, py, r = R.integers(0, w), R.integers(0, h), R.uniform(2, 7)
        cv2.ellipse(alb, (int(px), int(py)), (int(r * 1.3), int(r)), float(R.uniform(0, 180)), 0, 360, tuple(float(v) for v in (c2 * R.uniform(0.5, 1.2))), -1)
    lit = alb * (0.45 + 0.7 * d[..., None])
    depth = np.clip(y / h, 0, 1)[..., None]
    lit *= (1 - depth * 0.55)
    if wet:
        lit[..., 2] += 6 * (1 - depth[..., 0])  # faint cool cast of moisture
    return lit


def wood_tile(w, h):
    a = np.array(Image.open(FR + "AI27_15.png").convert("RGB"))[262:372, 0:700].astype(np.float32)
    a = cv2.resize(a, (700, h))
    t = np.concatenate([a, a[:, ::-1]], 1)
    reps = int(np.ceil(w / t.shape[1]))
    return np.concatenate([t] * reps, 1)[:, :w]


def runner(L=560, H=74):
    w = L + 60; h = H + 70
    tex = wood_tile(w, h)
    mask = np.zeros((h, w), np.uint8)
    pts = [(0, h - 2), (L - 70, h - 2)]
    for i in range(16):  # upturned curved prow
        a = i / 15
        pts.append((int(L - 70 + 115 * np.sin(a * 1.3)), int(h - 2 - (H + 62) * a ** 1.6)))
    pts += [(L + 20, 2), (L - 10, 2)]
    for i in range(16):
        a = 1 - i / 15
        pts.append((int(L - 110 + 115 * np.sin(a * 1.3) - 8), int(h - 2 - H - (60) * a ** 1.6)))
    pts += [(0, h - 2 - H)]
    cv2.fillPoly(mask, [np.array(pts, np.int32)], 255)
    yy = np.linspace(0, 1, h)[:, None]
    # cylindrical-ish shading: lit top edge, dark bottom
    sh = 0.55 + 0.65 * np.exp(-((yy - 0.42) ** 2) / 0.06) - 0.3 * yy
    col = tex * sh[..., None] * np.array([1.05, 0.95, 0.85])
    edge = cv2.Canny(mask, 50, 150)
    edge = cv2.GaussianBlur(edge.astype(np.float32), (0, 0), 1.0)
    col += edge[..., None] * np.array([0.6, 0.45, 0.25]) * 0.6 * (yy < 0.6)[..., None]
    a = cv2.GaussianBlur(mask, (0, 0), 0.8)
    save(np.dstack([col, a]), "runner")


def block(bw=320, bh=200, dx=34, dy=36):
    lime = np.array(Image.open(FR + "AI21_15.png").convert("RGB")).astype(np.float32)
    w, h = bw + dx + 4, bh + dy + 4
    out = np.zeros((h, w, 4), np.float32)
    def warp(src, quad):
        sh, sw = src.shape[:2]
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]]), np.float32(quad))
        rgb = cv2.warpPerspective(src, M, (w, h), flags=cv2.INTER_CUBIC)
        m = cv2.warpPerspective(np.ones((sh, sw), np.float32), M, (w, h))
        return rgb, m
    # warm limestone: tint AI21 (cool white) toward Tura limestone
    base = lime[60:690, 10:560] * np.array([1.0, 0.90, 0.74])
    # chipped edges via noise mask
    front, mf = warp(base, [[0, dy], [bw, dy], [bw, dy + bh], [0, dy + bh]])
    top, mt = warp(base[:200], [[dx, 0], [bw + dx, 0], [bw, dy], [0, dy]])
    side, ms = warp(base[:, :180], [[bw, dy], [bw + dx, 0], [bw + dx, bh], [bw, dy + bh]])
    for rgb, m, k in [(front, mf, 0.74), (top, mt, 1.10), (side, ms, 0.95)]:
        out[..., :3] = out[..., :3] * (1 - m[..., None]) + rgb * k * m[..., None]
        out[..., 3] = np.maximum(out[..., 3], m)
    # vertical gradient on front: AO near base, warm bounce
    yy = np.linspace(0, 1, h)[:, None, None]
    out[..., :3] *= (1.05 - 0.35 * yy ** 2)
    # rim light on top-right edges
    cv2.line(out, (dx, 0), (bw + dx, 0), (255, 225, 175, 1), 2)
    cv2.line(out, (bw + dx, 0), (bw + dx, bh), (255, 214, 150, 1), 2)
    cv2.line(out, (0, dy), (bw, dy), (255, 232, 190, 1), 2)
    cv2.line(out, (bw, dy), (bw + dx, 0), (255, 240, 205, 1), 2)
    # edge chips: erode alpha with noise at the boundary
    n = noise(h, w, 6, wrap=False)
    al = out[..., 3]
    er = cv2.erode((al > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8))
    border = (al > 0.5) & (er == 0)
    al[border & (n > 0.72)] = 0
    out[..., 3] = cv2.GaussianBlur(al, (0, 0), 0.6)
    out[..., 3] *= 255
    save(out, "block")


def rope_tile(w=512, h=26):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    v = (y - h / 2) / (h / 2)
    body = np.sqrt(np.clip(1 - v ** 2, 0, 1))
    strands = np.sin((x - v * 14) * (2 * np.pi / 16)) * 0.5 + 0.5
    fib = noise(h, w, 2) * 0.3
    lum = body * (0.45 + 0.45 * strands ** 1.5 + fib) * (1.0 - 0.35 * (v > 0.2) * v)
    col = np.dstack([lum * 205, lum * 160, lum * 108]) + np.dstack([body * 0] * 3)
    col += (np.exp(-((v + 0.45) ** 2) / 0.02))[..., None] * np.array([70, 55, 35]) * strands[..., None]
    a = np.clip(body * 4, 0, 1) * 255
    save(np.dstack([col, a]), "rope")


def pile(w=360, h=150):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    # asymmetric mound: steep face toward the sledge (left), long tail to the right
    xx = np.arange(w, dtype=np.float32) / w
    prof = np.where(xx < 0.25, (xx / 0.25) ** 0.6, np.clip(1 - (xx - 0.25) / 0.75, 0, 1) ** 1.4)
    prof *= (0.85 + 0.15 * noise(1, w, 30, wrap=False)[0])
    top = h - prof * (h - 6)
    mask = (y >= top[None, :]).astype(np.float32)
    hgt = (h - y) * 0.0 + prof[None, :] * 40 + R.random((h, w)) * 1.5 + fbm(h, w, [20, 8], [1, 0.5]) * 4
    d, _ = shade(hgt, k=1.2)
    alb = np.array([214, 176, 124], np.float32)
    lit = alb * (0.45 + 0.75 * d[..., None])
    # lumps & clods
    for _ in range(36):
        px = int(R.integers(0, w)); py = int(R.integers(int(top[px]) + 2, h)) if top[px] + 2 < h else h - 1
        r = int(R.integers(2, 6))
        cv2.circle(lit, (px, py), r, (230, 195, 140), -1)
    sh = np.clip((y - top[None, :]) / 60, 0, 1)
    lit *= (1 - 0.35 * sh[..., None])
    mask = cv2.GaussianBlur(mask, (0, 0), 1.2)
    save(np.dstack([lit, mask * 255]), "pile")


def grain_sprites(n=18, S=128):
    sheet = np.zeros((S, S * n, 4), np.float32)
    for i in range(n):
        r = R.uniform(0.34, 0.44) * S
        k = 11
        ang = np.linspace(0, 2 * np.pi, k, endpoint=False) + R.uniform(0, 1)
        rad = r * R.uniform(0.8, 1.08, k)
        pts = np.stack([S / 2 + np.cos(ang) * rad, S / 2 + np.sin(ang) * rad], 1)
        m = np.zeros((S * 4, S * 4), np.uint8)
        cv2.fillPoly(m, [np.int32(pts * 4)], 255)
        m = cv2.GaussianBlur(m, (0, 0), 10)
        m = cv2.resize(m, (S, S), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        m = np.clip((m - 0.5) * 6 + 0.5, 0, 1)
        dist = cv2.distanceTransform((m > 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        hgt = cv2.GaussianBlur(m, (0, 0), S * 0.09) * 26 + noise(S, S, 9, False) * 0.7 + R.random((S, S)) * 0.15
        d, nrm = shade(hgt, k=1.0)
        kind = R.random()
        if kind < 0.65:   # quartz: warm translucent amber
            alb = np.array([222, 186, 132]) * R.uniform(0.85, 1.05)
        elif kind < 0.85:  # feldspar pinkish
            alb = np.array([210, 160, 130]) * R.uniform(0.8, 1.0)
        else:             # dark lithic
            alb = np.array([110, 88, 70]) * R.uniform(0.8, 1.1)
        lit = alb * (0.25 + 0.9 * d[..., None])
        # subsurface glow (light from upper right passing through)
        yy, xx = np.mgrid[0:S, 0:S]
        sss = np.exp(-(((xx - S * 0.36) ** 2 + (yy - S * 0.64) ** 2) / (2 * (S * 0.16) ** 2)))
        lit += sss[..., None] * np.array([90, 60, 25]) * (kind < 0.85)
        Hh = np.array([0.4, -0.45, 0.8]); Hh /= np.linalg.norm(Hh)
        spec = np.clip((nrm * Hh).sum(2), 0, 1) ** 40
        lit += spec[..., None] * 220
        sheet[:, i * S:(i + 1) * S, :3] = lit
        sheet[:, i * S:(i + 1) * S, 3] = m * 255
    save(sheet, "grains")
    sh = np.zeros_like(sheet)
    for i in range(n):
        al = sheet[:, i * S:(i + 1) * S, 3]
        al = np.roll(np.roll(al, 10, 0), -8, 1)
        sh[:, i * S:(i + 1) * S, 3] = cv2.GaussianBlur(al, (0, 0), 7) * 0.6
    sh[..., :3] = 8
    save(sh, "grains_shadow")


def backplate():
    a = np.array(Image.open(FR + "AI33_05.png").convert("RGB")).astype(np.float32)
    crop = a[40:560, 400:700]
    crop = cv2.resize(crop, (int(crop.shape[1] * 2.2), int(crop.shape[0] * 2.2)), interpolation=cv2.INTER_CUBIC)
    crop = cv2.GaussianBlur(crop, (0, 0), 9)
    h = crop.shape[0]
    W = 2600
    out = np.zeros((h, W, 3), np.float32)
    # side fill: mirrored + blurred, blended
    side = cv2.GaussianBlur(cv2.resize(crop, (W, h)), (0, 0), 30)
    out[:] = side
    x0 = (W - crop.shape[1]) // 2
    ramp = np.clip(np.minimum(np.arange(crop.shape[1]), crop.shape[1] - 1 - np.arange(crop.shape[1])) / 140.0, 0, 1)[None, :, None]
    out[:, x0:x0 + crop.shape[1]] = out[:, x0:x0 + crop.shape[1]] * (1 - ramp) + crop * ramp
    save(out, "backplate", 90)


if __name__ == "__main__":
    save(sand_surface(2600, 520, False), "top_dry")
    save(sand_surface(2600, 520, True), "top_wet")
    save(cut_face(2600, 460, False), "face_dry")
    save(cut_face(2600, 460, True), "face_wet")
    runner(); block(); rope_tile(); pile(); grain_sprites(); backplate()
    print("ok")
