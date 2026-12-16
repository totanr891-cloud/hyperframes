# Terrarium DEM tiles -> hillshade in WebMercator for a bbox at zoom z
import math, sys, subprocess, io, numpy as np
from PIL import Image
def deg2num(lat, lon, z):
    n = 2 ** z; x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y
def fetch(z, x, y):
    u = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
    b = subprocess.run(["curl", "-sS", "--max-time", "60", u], capture_output=True).stdout
    a = np.array(Image.open(io.BytesIO(b)).convert("RGB")).astype(np.float32)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
def dem(lon0, lat0, lon1, lat1, z):
    x0, y0 = deg2num(lat1, lon0, z); x1, y1 = deg2num(lat0, lon1, z)
    tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
    from concurrent.futures import ThreadPoolExecutor
    jobs = [(x, y) for y in range(ty0, ty1 + 1) for x in range(tx0, tx1 + 1)]
    with ThreadPoolExecutor(12) as ex: tiles = list(ex.map(lambda j: fetch(z, *j), jobs))
    H = (ty1 - ty0 + 1) * 256; W = (tx1 - tx0 + 1) * 256
    big = np.zeros((H, W), np.float32)
    for (x, y), t in zip(jobs, tiles): big[(y - ty0) * 256:(y - ty0 + 1) * 256, (x - tx0) * 256:(x - tx0 + 1) * 256] = t
    c = big[int((y0 - ty0) * 256):int((y1 - ty0) * 256), int((x0 - tx0) * 256):int((x1 - tx0) * 256)]
    return c
if __name__ == "__main__":
    name, lon0, lat0, lon1, lat1, z = sys.argv[1], *map(float, sys.argv[2:6]), int(sys.argv[6])
    d = dem(lon0, lat0, lon1, lat1, z)
    np.save(f"/home/user/hyperframes/fact_tr_pyramid/dl/s2/dem_{name}.npy", d)
    print(d.shape, d.min(), d.max())
