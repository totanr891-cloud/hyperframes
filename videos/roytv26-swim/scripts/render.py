"""render.py SHOT [--stills u,u] [--pct 67] [--spp 14] : EXR -> graded 8-bit PNG"""
import sys, os, time, argparse, importlib
os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np, cv2, OpenEXR
import post
ap = argparse.ArgumentParser()
ap.add_argument("shot"); ap.add_argument("--stills"); ap.add_argument("--pct", type=int, default=60); ap.add_argument("--spp", type=int, default=9)
ap.add_argument("--step", type=int); ap.add_argument("--thr", type=int, default=4)
a = ap.parse_args()
S = {}
for m in ("shots1", "shots2", "shots3"):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + ".py")):
        S.update(importlib.import_module(m).SHOTS)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = S[a.shot]
t0 = time.time()
up = s["fn"]()
sc = bpy.context.scene
sc.render.resolution_percentage = a.pct
sc.cycles.samples = a.spp if a.stills or a.shot in ('H1', 'H2', 'H3') else min(a.spp, 6)
sc.render.threads_mode = "FIXED"; sc.render.threads = a.thr
im = sc.render.image_settings
im.media_type = "MULTI_LAYER_IMAGE"; im.file_format = "OPEN_EXR_MULTILAYER"; im.color_depth = "16"; im.exr_codec = "ZIPS"
f0, f1 = round(s["t0"] * 24), round(s["t1"] * 24)
n = f1 - f0
if a.stills:
    fr = [min(n - 1, int(float(u) * n)) for u in a.stills.split(",")]
    out = os.path.join(root, "stills")
else:
    st = a.step or (2 if a.shot in "ALONE FEET EYE CAPSIZE SWIM HULL SINK GAUGE BOAT2 FLOAT GULL2 LAVA TUB1 BODY LAB LAYER SEAL DAWN".split() else 1)
    df = {"GULL2": 50}.get(a.shot, 10**6)
    en = {'CAPSIZE': 30}.get(a.shot, 0)
    fr = sorted(set(i for i in list(range(0, en)) + list(range(0, n, st)) + list(range(min(df, n), n)) + [n - 1]))
    if a.shot == "ROLL":  # the beam crosses the lens here; edit.py fills the gap
        fr = [i for i in fr if i not in (109, 110, 111)]
    out = os.path.join(root, "renders", "frames", a.shot)
os.makedirs(out, exist_ok=True)
for i in fr:
    p = f"{out}/{a.shot}_{i:04d}.png"
    if not a.stills and os.path.exists(p):
        continue
    t1 = time.time()
    up((f0 + i) / 24, i / max(1, n - 1))
    bpy.context.view_layer.update()
    tmp = f"/tmp/claude-0/s/086708952894/scratchpad/{a.shot}.exr"
    sc.render.filepath = tmp
    bpy.ops.render.render(write_still=True)
    ch = {k: v for q in OpenEXR.File(tmp, separate_channels=True).parts for k, v in q.channels.items()}
    g = lambda e: next(np.asarray(v.pixels, np.float32) for k, v in ch.items() if k.endswith(e))
    img = np.stack([g("Combined.R"), g("Combined.G"), g("Combined.B")], -1)
    z = next(np.asarray(v.pixels, np.float32) for k, v in ch.items() if k.endswith((".Z","Depth.V")) or "Depth" in k)
    if not a.stills:
        rd = os.path.join(root, 'renders', 'raw', a.shot); os.makedirs(rd, exist_ok=True)
        np.save(f'{rd}/{i:04d}.npy', np.dstack([img, np.minimum(z, 6e4)]).astype(np.float16))
    o = post.finish(img, z, i, **s["post"])
    cv2.imwrite(p + ".tmp.png", o, [cv2.IMWRITE_PNG_COMPRESSION, 2]); os.replace(p + ".tmp.png", p)
    print(f"{a.shot} {i}/{n} {time.time()-t1:.1f}s", flush=True)
print("DONE", a.shot, round(time.time() - t0, 1), flush=True)
