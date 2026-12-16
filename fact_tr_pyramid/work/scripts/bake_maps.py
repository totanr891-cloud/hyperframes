import numpy as np, cv2, json
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S = "/home/user/hyperframes/fact_tr_pyramid/dl/s2/"
OUT = "/home/user/hyperframes/fact_tr_pyramid/film/assets/maps/"
import os; os.makedirs(OUT, exist_ok=True)

def hillshade(d, cell, az=315, alt=40, zf=1.0):
    gy, gx = np.gradient(d * zf, cell)
    slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    a, z = np.radians(360 - az + 90), np.radians(90 - alt)
    hs = np.cos(z) * np.cos(slope) + np.sin(z) * np.sin(slope) * np.cos(a - aspect)
    return np.clip(hs, 0, 1)

def grade(img, sat=1.08, gamma=1.12, lift=4, gain=0.97, shoulder=9.0):
    f = img.astype(np.float32) / 255
    f = np.clip(f, 0, 1)
    f = f / (f + shoulder) * (1 + shoulder)
    f = f ** gamma
    lum = f.mean(2, keepdims=True)
    f = lum + (f - lum) * sat
    f = f * gain + lift / 255
    # warm highlights, teal-brown shadows (the film grade)
    hi = np.clip((lum - 0.5) * 2, 0, 1); lo = np.clip((0.5 - lum) * 2, 0, 1)
    f += hi * np.array([0.03, 0.012, -0.02]) + lo * np.array([-0.012, 0.006, 0.012])
    return (np.clip(f, 0, 1) * 255).astype(np.uint8)

def bake(name, srcs, demname, cell, hs_amt, zf, sea=True):
    a = np.array(Image.open(S + srcs[0] + ".png").convert("RGB"))
    for s in srcs[1:]:
        b = np.array(Image.open(S + s + ".png").convert("RGB"))
        hole = a.sum(2) == 0
        a[hole] = b[hole]
    hole = (a.sum(2) == 0).astype(np.uint8)
    if hole.any():
        small = cv2.resize(a, (a.shape[1] // 4, a.shape[0] // 4), interpolation=cv2.INTER_AREA)
        hs_ = cv2.resize(hole, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
        hs_ = cv2.dilate(hs_, np.ones((3, 3), np.uint8))
        fill = cv2.inpaint(small, hs_, 9, cv2.INPAINT_TELEA)
        fill = cv2.resize(fill, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_CUBIC)
        m = cv2.GaussianBlur(cv2.dilate(hole, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]
        # add grain so the fill is not smeary
        noise = np.random.default_rng(1).normal(0, 6, a.shape)
        a = (a * (1 - m) + (fill + noise) * m).clip(0, 255).astype(np.uint8)
    d = np.load(S + f"dem_{demname}.npy")
    d = np.where(d < -100, 0, d)
    d = cv2.resize(d, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_CUBIC)
    if sea:
        lum = a.astype(np.float32).mean(2)
        water = ((d <= 2) & (lum < 70)).astype(np.float32)
        water = cv2.morphologyEx(water, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        wm = cv2.GaussianBlur(water, (0, 0), 4)[..., None]
        sm = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 40)
        tex = np.random.default_rng(2).normal(0, 2.5, a.shape)
        seacol = np.array([16, 38, 58], np.float32)
        smooth_sea = sm * 0.35 + seacol * 0.65 + tex
        a = (a * (1 - wm * 0.85) + smooth_sea * wm * 0.85).clip(0, 255).astype(np.uint8)
    hs = hillshade(d, cell, zf=zf)
    hs = cv2.GaussianBlur(hs, (0, 0), 1.0)
    mult = (1 - hs_amt) + hs_amt * (hs / max(1e-3, np.median(hs)))[..., None]
    a = np.clip(a.astype(np.float32) * mult, 0, 255).astype(np.uint8)
    a = grade(a, sat=0.78, gamma=1.55, gain=0.74) if name == "region" else grade(a, sat=1.05, gamma=1.3, gain=0.86) if name == "egypt" else grade(a, sat=1.05, gamma=1.2, gain=0.9)
    Image.fromarray(a).save(OUT + name + ".jpg", quality=90)
    meta = json.load(open(S + srcs[0] + ".json"))
    json.dump(meta, open(OUT + name + ".json", "w"))
    print(name, a.shape)

import sys
ONLY=sys.argv[1:] or ["egypt","giza","region","bm"]
if "egypt" in ONLY: bake("egypt", ["egypt", "egypt_b"], "egypt", 200, 0.38, 3.0)
if "giza" in ONLY: bake("giza", ["giza"], "giza", 12, 0.0, 2.0, sea=False)
if "region" in ONLY: bake("region", ["region"], "region", 600, 0.42, 4.0)
for nm, cell in (("wadi", 15), ("hatnub", 15), ("aswan", 15), ("nl", 200), ("boston", 60)):
    if nm in ONLY: bake(nm, [nm], nm, cell, 0.25, 2.0)
if "bm" not in ONLY: raise SystemExit
bm = np.array(Image.open("/home/user/hyperframes/fact_tr_pyramid/dl/bluemarble_4k.jpg").convert("RGB"))
Image.fromarray(grade(bm, sat=1.05, gamma=1.0)).save(OUT + "bluemarble.jpg", quality=92)
