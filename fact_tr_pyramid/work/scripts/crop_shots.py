import sys, glob, os, hashlib
from PIL import Image
import numpy as np
src, out = sys.argv[1], sys.argv[2]
seen = {}
for f in sorted(glob.glob(src+"/*-image.jpg"), key=os.path.getmtime):
    im = Image.open(f).convert("RGB"); a = np.asarray(im).astype(int)
    H, W, _ = a.shape
    # ignore status bar / close button (top 230px) and nav bar (bottom 110px)
    band = a[330:H-140]
    rowmax = np.percentile(band.max(axis=2),60,axis=1); rows = np.where(rowmax > 30)[0]
    if len(rows) == 0: continue
    y0, y1 = rows[0]+330, rows[-1]+330+1
    colmax = a[y0:y1].max(axis=(0,2)); cols = np.where(colmax > 30)[0]
    x0, x1 = cols[0], cols[-1]+1
    c = im.crop((x0, y0, x1, y1))
    small = np.asarray(c.convert("L").resize((24,24))).astype(int)
    key = tuple((small > small.mean()).flatten())
    dup = next((k for k,v in seen.items() if sum(p!=q for p,q in zip(k,key)) < 6), None)
    name = os.path.basename(f).split("-")[0]
    if dup: print("dup", name, "->", seen[dup]); continue
    seen[key] = name
    c.save(f"{out}/U_{name}.jpg", quality=95); print(name, c.size)
