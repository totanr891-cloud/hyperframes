import numpy as np, json, math, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
M = "/home/user/hyperframes/fact_tr_pyramid/film/assets/maps/"
a = np.array(Image.open(M + "egypt.jpg").convert("L")).astype(np.float32)
a = cv2.GaussianBlur(a, (0, 0), 1.2)
m = json.load(open(M + "egypt.json")); l, b, r, t = m["bounds_3857"]; res = m["res"]
def px(lat, lon): return ((lon * 20037508.34 / 180 - l) / res, (t - math.log(math.tan((90 + lat) * math.pi / 360)) * 6378137) / res)
def ll(x, y):
    X = l + x * res; Y = t - y * res
    return (math.degrees(2 * math.atan(math.exp(Y / 6378137)) - math.pi / 2), X * 180 / 20037508.34)
main = [(24.03,32.88),(24.09,32.89),(24.47,32.94),(24.98,32.88),(25.29,32.55),(25.5,32.52),(25.69,32.64),(25.9,32.75),(26.17,32.72),(26.12,32.45),(26.05,32.24),(26.25,31.95),(26.56,31.70),(26.8,31.5),(27.0,31.3),(27.18,31.18),(27.6,30.85),(28.1,30.77),(28.5,30.85),(29.07,31.10),(29.5,31.2),(30.04,31.23),(30.2,31.12)]
ros = [(30.2,31.12),(30.6,30.85),(31.0,30.6),(31.45,30.37)]
dam = [(30.2,31.12),(30.6,31.2),(31.0,31.4),(31.45,31.85)]
from skimage.graph import route_through_array
def trace(anchors, win=14):
    P = [px(*p) for p in anchors]
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    x0, x1 = int(max(0, min(xs) - 120)), int(min(a.shape[1], max(xs) + 120)); y0, y1 = int(max(0, min(ys) - 120)), int(min(a.shape[0], max(ys) + 120))
    sub = a[y0:y1, x0:x1]
    corr = np.zeros(sub.shape, np.uint8)
    cv2.polylines(corr, [np.array([(p[0] - x0, p[1] - y0) for p in P], np.int32)], False, 1, 140)
    cost = (sub / 255.0) ** 3 + 0.003
    cost[corr == 0] = 50
    path, _ = route_through_array(cost, (int(P[0][1] - y0), int(P[0][0] - x0)), (int(P[-1][1] - y0), int(P[-1][0] - x0)), fully_connected=True, geometric=True)
    o = np.array([(c + x0, r + y0) for r, c in path], np.float32)[::4]
    k = 3
    sm = np.array([o[max(0, i - k):i + k + 1].mean(0) for i in range(len(o))])
    sm[0], sm[-1] = o[0], o[-1]
    return [ll(x, y) for x, y in sm], sm
def trace_old(anchors, win=14):
    P = [px(*p) for p in anchors]
    pts = []
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 6))
        for i in range(n): pts.append((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n))
    pts.append(P[-1])
    out = []
    for i, (x, y) in enumerate(pts):
        j0, j1 = max(0, i - 1), min(len(pts) - 1, i + 1)
        dx, dy = pts[j1][0] - pts[j0][0], pts[j1][1] - pts[j0][1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        best, bv = (x, y), 1e9
        for s in range(-win, win + 1):
            xx, yy = int(round(x + nx * s)), int(round(y + ny * s))
            if 0 <= xx < a.shape[1] and 0 <= yy < a.shape[0]:
                v = a[yy, xx] + abs(s) * 0.8
                if v < bv: bv, best = v, (x + nx * s, y + ny * s)
        out.append(best)
    o = np.array(out)
    k = 5
    sm = np.array([o[max(0, i - k):i + k + 1].mean(0) for i in range(len(o))])
    sm[0], sm[-1] = o[0], o[-1]
    return [ll(x, y) for x, y in sm], sm
res_ = {}
img = cv2.cvtColor(np.array(Image.open(M + "egypt.jpg")), cv2.COLOR_RGB2BGR)
for name, anc in [("main", main), ("rosetta", ros), ("damietta", dam)]:
    lls, sm = trace(anc)
    res_[name] = [[round(float(lat), 5), round(float(lon), 5)] for lat, lon in lls]
    cv2.polylines(img, [sm.astype(np.int32)], False, (255, 220, 100), 3)
json.dump(res_, open(M + "nile.json", "w"))
x0, y0 = px(30.3, 30.4); x1, y1 = px(23.9, 33.3)
crop = img[int(y0):int(y1), int(x0):int(x1)]
cv2.imwrite("/tmp/claude-0/s/700043209360/scratchpad/nile.jpg", cv2.resize(crop, (crop.shape[1] // 4, crop.shape[0] // 4)))
x0, y0 = px(27.4, 30.6); x1, y1 = px(26.8, 31.6)
cv2.imwrite("/tmp/claude-0/s/700043209360/scratchpad/nile_zoom.jpg", img[int(y0):int(y1), int(x0):int(x1)])
