from shots1 import *
from shots1 import _sun
import os
SHOTS = {}
import shots1
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def shot(name, t0, t1, step=1, **post):
    def d(fn):
        SHOTS[name] = dict(fn=fn, t0=t0, t1=t1, step=step, post=post)
        return fn
    return d


# ---------------------------------------------------------------- full figure
def figure(M, J=None, h=0.013, barefoot=False, top=None, legs=None, face=False, headR=None, hood=None, seed=1, hh=None, hands=True, curl=0.25):
    d = dict(pel=(0, 0, 0.93), che=(0, 0.0, 1.24), hd=(0, 0.02, 1.62), shL=(-0.19, 0, 1.38), shR=(0.19, 0, 1.38), elL=(-0.27, -0.02, 1.10), elR=(0.27, -0.02, 1.10),
             wrL=(-0.28, 0.06, 0.86), wrR=(0.28, 0.06, 0.86), hiL=(-0.095, 0, 0.90), hiR=(0.095, 0, 0.90), knL=(-0.10, 0.03, 0.49), knR=(0.10, 0.03, 0.49), anL=(-0.10, 0, 0.08), anR=(0.10, 0, 0.08),
             toL=(0, 1, -0.15), toR=(0, 1, -0.15))
    d.update(J or {})
    p = {k: V(*v) for k, v in d.items()}
    R = empty("fig")
    T = [("s", p["che"] * 0.5 + p["pel"] * 0.5, V(0.165, 0.12, 0.24)), ("c", p["shL"] * 0.88 + p["che"] * 0.12, p["shR"] * 0.88 + p["che"] * 0.12, 0.078, 0.078), ("s", p["che"], V(0.185, 0.125, 0.19)), ("s", p["pel"] + V(0, 0, 0.03), V(0.165, 0.125, 0.11)),
         ("c", (p["shL"] + p["shR"]) / 2, (p["shL"] + p["shR"]) / 2 * 0.55 + p["hd"] * 0.45, 0.085, 0.068)]
    out = [sobj("tor", T, top or M.sweater, h, 0.07)]
    A = []
    for s in "LR":
        A += [("c", p["sh" + s], p["el" + s], 0.075, 0.058), ("c", p["el" + s], p["wr" + s], 0.058, 0.046)]
    out.append(sobj("arm", A, top or M.sweater, h, 0.03))
    G = [("s", p["pel"] - V(0, 0, 0.03), V(0.165, 0.125, 0.12))]
    F = []
    for s in "LR":
        kn, an = p["kn" + s], p["an" + s]
        G += [("c", p["hi" + s], kn, 0.102, 0.078), ("c", kn, kn + (an - kn) * 0.72, 0.076, 0.068)]
        F.append(("c", kn + (an - kn) * 0.6, an, 0.054, 0.044))
        to = p["to" + s] / np.linalg.norm(p["to" + s])
        F += [("s", an - to * 0.03, V(0.043, 0.043, 0.045)), ("c", an + to * 0.01, an + to * 0.12, 0.043, 0.036), ("c", an + to * 0.12, an + to * 0.165, 0.040, 0.028)]
    out.append(sobj("leg", G, legs or M.jeans, h, 0.045))
    out.append(sobj("foot", F, M.skin if barefoot else M.sock, h * 0.75, 0.03))
    R3 = headR if headR is not None else np.eye(3)
    sk, hr = head_parts(p["hd"], R3, 1.15, face, seed)
    hh = hh or h * 0.6
    if hands:
        for s, sg in (("L", -1), ("R", 1)):
            dd = p["wr" + s] - p["el" + s]
            sk = sk + hand_prims(p["wr" + s], dd, V(0.01, 1, 0.1), 1.15, thumb=sg, curl=curl)
    out.append(sobj("skin", sk, M.skin, hh, 0.022))
    if hood:
        c = p["hd"]
        out.append(sobj("hood", [("s", c + V(0, -0.02, 0.03), V(0.135, 0.145, 0.15)), ("c", c, (p["shL"] + p["shR"]) / 2, 0.11, 0.10)], hood, h, 0.05))
    else:
        out.append(sobj("hair", hr, M.hair, hh, 0.01))
    for o in out:
        o.parent = R
    return R


def puff_mat():
    m = bpy.data.materials.new("puff"); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear()
    e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = (0.6, 0.8, 0.9, 1)
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.5
    p = N.new("ShaderNodeMath"); p.operation = "SUBTRACT"; p.inputs[0].default_value = 1; L.new(lw.outputs["Facing"], p.inputs[1])
    q = N.new("ShaderNodeMath"); q.operation = "POWER"; q.inputs[1].default_value = 2.2; L.new(p.outputs[0], q.inputs[0])
    v = N.new("ShaderNodeValue"); v.name = "S"; v.outputs[0].default_value = 0.1
    r = N.new("ShaderNodeMath"); r.operation = "MULTIPLY"; L.new(q.outputs[0], r.inputs[0]); L.new(v.outputs[0], r.inputs[1]); L.new(r.outputs[0], e.inputs[1])
    t = N.new("ShaderNodeBsdfTransparent"); a = N.new("ShaderNodeAddShader"); L.new(e.outputs[0], a.inputs[0]); L.new(t.outputs[0], a.inputs[1])
    o = N.new("ShaderNodeOutputMaterial"); L.new(a.outputs[0], o.inputs[0])
    return m


class Breath:
    """soft puffs rising from a mouth"""
    def __init__(s, n=9, period=1.5, size=0.10, amt=0.16):
        n, amt = 16, amt * 0.5
        s.o = []
        s.p, s.sz, s.a = period, size, amt
        g = np.random.default_rng(1)
        s.r = g.normal(0, 1, (n, 3)); s.q = g.uniform(0, 1, n)
        for i in range(n):
            o = glow_ball((0, 0, 0), 1, (1, 1, 1), 1); o.data.materials.clear(); o.data.materials.append(puff_mat()); hide_shadow(o); s.o.append(o)
    def update(s, t, src, wind=(0.25, 0.1, 0.32)):
        for o, r, q in zip(s.o, s.r, s.q):
            a = ((t / s.p) - q * 0.42) % 1.0
            o.location = np.array(src) + np.array(wind) * a * s.p * 0.7 + r * 0.055 * (0.15 + 1.5 * a)
            o.scale = (s.sz * (0.25 + 1.3 * a),) * 3
            o.data.materials[0].node_tree.nodes["S"].outputs[0].default_value = s.a * ss(0, 0.12, a) * (1 - ss(0.3, 1.0, a))


# ---------------------------------------------------------------- MAP
@shot("MAP", 14.82, 18.60, fog=0, exp=1.15, bloom=0.07, vig=0.45)
def MAP():
    reset()
    d = np.load(ROOT + "/assets/map/map.npz")
    sky(horizon=(0.02, 0.06, 0.075), zenith=(0.03, 0.07, 0.085), moon=0, stars=0)
    X, Y, D, Z = d["X"], d["Y"], d["D"].T, d["Z"].T
    in_ = np.clip(D / 0.012 * 0.5 + 0.5, 0, 1); in_ = in_ * in_ * (3 - 2 * in_)
    elev = np.maximum(Z, 0) / 1000 * 0.12
    bath = np.clip(Z, -2500, 0) / 1000 * 0.22
    H = lerp(bath - 0.02, 0.24 + elev, in_)
    m = bpy.data.materials.new("map"); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.55
    o = grid_mesh("map", X, Y, H, m)
    XX, YY = np.meshgrid(X, Y, indexing="ij")
    ins = D > 0
    x0, x1, y0, y1 = XX[ins].min(), XX[ins].max(), YY[ins].min(), YY[ins].max()
    fx, fy = (XX - x0) / (x1 - x0) * 25, (YY - y0) / (y1 - y0) * 18
    blue, white, red = map(np.array, (hexc("0A4FA8"), hexc("F2F2F2"), hexc("D81E34")))
    def band(w):
        return np.clip((w - np.minimum(abs(fx - 9), abs(fy - 9))) / 0.10 + 0.5, 0, 1)[..., None]
    fl = blue * (1 - band(2)) + white * band(2); fl = fl * (1 - band(1)) + red * band(1)
    e = np.clip(Z / 1400, 0, 1)[..., None]
    nat = lerp(np.array(hexc("3E5A3C")), np.array(hexc("6E6A5A")), np.clip(e * 2, 0, 1)); nat = lerp(nat, np.array(hexc("E6EEF0")), np.clip((e - 0.55) * 4, 0, 1))
    sea = lerp(np.array((0.020, 0.15, 0.18)), np.array((0.003, 0.022, 0.036)), np.clip(-Z / 1800, 0, 1)[..., None])
    i3 = in_[..., None]
    A = lambda n, c: (o.data.attributes.new(n, "FLOAT_COLOR", "POINT").data.foreach_set("color", np.concatenate([c, np.ones(c.shape[:2] + (1,))], -1).astype(np.float32).ravel()))
    A("base", lerp(sea, nat, i3)); A("flag", lerp(sea, fl * (0.72 + 0.5 * e), i3))
    F = lambda n, c: o.data.attributes.new(n, "FLOAT", "POINT").data.foreach_set("value", c.astype(np.float32).ravel())
    F("fx", (XX - x0) / (x1 - x0) + 0.05 * np.sin(YY * 5)); F("land", in_); F("rim", np.exp(-((D + 0.004) / 0.018) ** 2) + 0.35 * np.exp(-(np.minimum(D, 0) / 0.10) ** 2) * (D < 0))
    def at(n):
        q = N.new("ShaderNodeAttribute"); q.attribute_name = n; return q
    sw = N.new("ShaderNodeValue"); sw.name = "SW"
    sb = N.new("ShaderNodeMath"); sb.operation = "SUBTRACT"; L.new(sw.outputs[0], sb.inputs[0]); L.new(at("fx").outputs["Fac"], sb.inputs[1])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0; mr.inputs["From Max"].default_value = 0.03; L.new(sb.outputs[0], mr.inputs["Value"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(mr.outputs[0], mx.inputs["Factor"]); L.new(at("base").outputs["Color"], mx.inputs[6]); L.new(at("flag").outputs["Color"], mx.inputs[7]); L.new(mx.outputs[2], b.inputs["Base Color"])
    # warm sweep edge + orange border
    ed = N.new("ShaderNodeMath"); ed.operation = "MULTIPLY"; L.new(sb.outputs[0], ed.inputs[0]); L.new(sb.outputs[0], ed.inputs[1])
    ex = N.new("ShaderNodeMath"); ex.operation = "MULTIPLY"; ex.inputs[1].default_value = -900; L.new(ed.outputs[0], ex.inputs[0])
    ee = N.new("ShaderNodeMath"); ee.operation = "EXPONENT"; L.new(ex.outputs[0], ee.inputs[0])
    el = N.new("ShaderNodeMath"); el.operation = "MULTIPLY"; L.new(ee.outputs[0], el.inputs[0]); L.new(at("land").outputs["Fac"], el.inputs[1])
    rm = N.new("ShaderNodeMath"); rm.operation = "MULTIPLY_ADD"; rm.name = "RIM"; rm.inputs[1].default_value = 2.0; L.new(at("rim").outputs["Fac"], rm.inputs[0])
    e2 = N.new("ShaderNodeMath"); e2.operation = "MULTIPLY"; e2.inputs[1].default_value = 4; L.new(el.outputs[0], e2.inputs[0]); L.new(e2.outputs[0], rm.inputs[2])
    b.inputs["Emission Color"].default_value = (*hexc("FF6A1E"), 1); L.new(rm.outputs[0], b.inputs["Emission Strength"])
    # Heimaey at true place and size
    hx, hy, HH = d["hx"], d["hy"], d["H"].T; cx, cy = d["c"]
    hm = mat("hei", hexc("6E7A48"), 0.7, noise_col=(hexc("4A4038"), 60))
    zz = np.where(HH > 1, HH / 1000 * 0.026 + 0.0012, -0.004); 
    X2, Y2 = np.meshgrid(hx + cx, hy + cy, indexing="ij"); n2, k2 = X2.shape
    i2 = (np.arange(n2 - 1)[:, None] * k2 + np.arange(k2 - 1)).ravel(); f2 = np.stack([i2, i2 + k2, i2 + k2 + 1, i2 + 1], 1)
    f2 = f2[(HH.ravel()[f2] > 0.5).any(1)]
    mesh_obj("hei", np.stack([X2, Y2, zz], -1).reshape(-1, 3), f2, hm)
    wt = mat("wtr", (0.004, 0.030, 0.040), 0.12, bump=(70, 0.25)); wt.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.42; 
    gx = np.linspace(-14, 14, 281); GX, GY = np.meshgrid(gx, gx, indexing="ij"); wo = grid_mesh("w", gx, gx, GX * 0, wt)
    ed_ = np.maximum(np.abs(GX) / 3.25, np.abs(GY) / 2.65); al = 0.42 + 0.58 * np.clip((ed_ - 0.62) / 0.34, 0, 1)
    wo.data.attributes.new("al", "FLOAT", "POINT").data.foreach_set("value", al.astype(np.float32).ravel())
    wa = wt.node_tree.nodes.new("ShaderNodeAttribute"); wa.attribute_name = "al"; wt.node_tree.links.new(wa.outputs["Fac"], wt.node_tree.nodes["Principled BSDF"].inputs["Alpha"])
    _sun((-0.7, 0.5, 0.75), 3.2, (1, 0.93, 0.85), 0.06)
    light("AREA", (3.5, 3.5, 2.0), (0.35, 0.75, 1), 120, 3, target=(0, 0, 0)).visible_glossy = False
    f = ROOT + "/assets/fonts/M800.ttf"
    w_ = mat("tw", (0.95, 0.95, 0.95), 0.35, emit=(1, 1, 1), es=0.35); og = mat("to", hexc("E8560F"), 0.4, emit=hexc("E8560F"), es=0.25)
    T = empty("T"); a_ = text3d("ICELAND", w_, 0.62, 0.012, 0.008, f); q_ = text3d("ICELAND", og, 0.62, 0.075, 0.006, f); q_.location = (0, 0, -0.086); a_.parent = q_.parent = T
    pin = empty("pin"); om = emat("pin", hexc("FF6A1E"), 3.0)
    PS = lathe([(0.0001, 0), (0.10, 0.34), (0.17, 0.50), (0.19, 0.62), (0.16, 0.76), (0.09, 0.85), (0.0001, 0.88)], om, 40); PS.parent = pin
    pw = lathe([(0.0001, 0.0), (0.075, 0.02), (0.0001, 0.05)], emat("pw", (1, 1, 1), 2), 32); pw.parent = pin; pw.location = (0, -0.165, 0.62); pw.rotation_euler = (pi / 2, 0, 0)
    rg = tube([(cos(a), sin(a), 0) for a in np.linspace(0, 2 * pi, 80)], 0.035, emat("rg", hexc("FF7A2F"), 2.0), 8)
    lab = text3d("HEIMAEY", emat("lb", (1, 1, 1), 1.6), 0.0125, 0.0004, 0.0, ROOT + "/assets/fonts/M600.ttf")

    def up(t, u):
        T_ = t - 14.82
        sw.outputs[0].default_value = lerp(-0.12, 1.2, ss(0.15, 1.55, T_))
        rm.inputs[1].default_value = (1.3 + 0.3 * sin(t * 4)) * (1 - 0.9 * ss(2.3, 3.1, T_))
        k = ss(1.95, 3.35, T_)
        kk = k
        dist = math.exp(lerp(math.log(lerp(13.6, 12.4, ss(0, 2, T_))), math.log(0.265), kk)) * (1 - 0.06 * ss(3.2, 3.8, T_))
        q = 1 - (1 - k) ** 1.0
        w = 1 - (dist / 12.4 if k > 0 else 1)
        tx, ty = lerp(0.0, cx, ss(0, 0.92, w) if k > 0 else 0), lerp(0.05, cy, ss(0, 0.92, w) if k > 0 else 0)
        az = lerp(-0.22, 0.10, ss(0, 3.8, T_)); pit = lerp(0.95, 0.72, k)
        dv = V(sin(az) * cos(pit), -cos(az) * cos(pit), sin(pit)) * dist
        tz = lerp(0.1, 0.004, k)
        c = V(tx, ty, tz) + dv
        cam_set(c, (tx, ty, tz), 46); bpy.context.scene.camera.data.clip_start = 0.002
        rot = Matrix(bpy.context.scene.camera.matrix_world).to_3x3()
        en = ss(0.35, 1.15, T_)
        T.matrix_world = Matrix.Translation((0.0, 2.55, lerp(-0.9, 0.55, en))) @ rot.to_4x4()
        T.scale = (1.35,) * 3
        s = dist * 0.028 * ss(2.5, 3.2, T_) + 1e-6
        by = 0.012 * abs(sin(max(0, T_ - 3.1) * 5)) * math.exp(-max(0, T_ - 3.1) * 3)
        pin.matrix_world = Matrix.Translation((cx, cy - 0.002, 0.0045 + by)) @ Matrix.Rotation(az, 4, "Z") @ Matrix.Scale(s * 2.6, 4)
        r = 0.034 + 0.010 * ((T_ * 1.1) % 1); rg.matrix_world = Matrix.Translation((cx, cy, 0.0015)) @ Matrix.Scale(r * ss(2.6, 3.2, T_) + 1e-6, 4)
        lab.matrix_world = Matrix.Translation((cx, cy - 0.060, 0.008)) @ rot.to_4x4() @ Matrix.Scale(ss(2.9, 3.3, T_) + 1e-6, 4)
    return up


def foam_ring(x0, y0, rx, ry, amt):
    """extra() for the sea: foam patch around something; amt(t)"""
    def f(X, t):
        q = np.sqrt(((X[:, 0] - x0) / rx) ** 2 + ((X[:, 1] - y0) / ry) ** 2)
        return np.zeros(len(X)), amt(t) * np.exp(-((q - 0.8) / 0.45) ** 2)
    return f


@shot("CAPSIZE", 21.40, 23.70, fog=0.010, exp=1.55)
def CAPSIZE():
    reset()
    sky(moon_dir=(-0.35, 1, 0.42), moon=1.2)
    sea = Sea(amp=0.42, seed=21)
    _sun((-0.5, 0.9, 0.6), 1.4, (0.5, 0.8, 1.0))
    light("AREA", (12, -6, 9), (0.4, 0.75, 0.9), 1500, 5, target=(0, 0, 0))
    R, Ls, gl, lamps = trawler()
    sea.extra = foam_ring(0, 0, 5.0, 5.0, lambda t: 0.95 * ss(21.6, 22.2, t))
    five = [glow_ball((0, 0, 0), 0.10, (1, 0.62, 0.28), 0) for _ in range(5)]
    fl = [light("POINT", (0, 0, 0), (1, 0.55, 0.22), 0, 0.1) for _ in range(5)]
    P = [(-1.5, -2.1), (0.0, 0.0), (1.3, 1.9), (-3.6, -5.6), (2.6, -5.0)]
    dr = Specks(260, (5, 3, 1.6), 0.035, mat("sp", (0.7, 0.85, 0.9), 0.1, spec=1), (0, 0, -1.2), 3)

    def up(t, u):
        T = t - 21.40
        sea.update(t)
        float_boat(R, sea, 0, 0, 0.95, t)
        ro = lerp(0.5, pi, ss(-0.15, 1.05, T)) + 0.06 * sin(T * 3)
        R.matrix_world = R.matrix_world @ Matrix.Translation((0, 0, -0.25 * ss(0.4, 1.1, T))) @ Matrix.Rotation(ro, 4, "X")
        on = 1 - ss(0.35, 0.85, T)
        for l, e in zip(Ls, (420, 420, 300)): l.data.energy = e * on
        for l in lamps: set_e(l.data.materials[0], 60 * on)
        set_e(gl, 9 * on + 0.02)
        for i, (x, y) in enumerate(P):
            a = ss(0.80 + i * 0.07, 1.05 + i * 0.07, T)
            if i > 2: a *= 1 - ss(1.72 + 0.12 * (i - 3), 2.05 + 0.12 * (i - 3), T)
            z = sea.h(x, y, t) + (1.75 if i < 3 else 0.16)
            five[i].location = fl[i].location = (x, y, z); fl[i].location.z += 0.25
            set_e(five[i].data.materials[0], 45 * a); fl[i].data.energy = 45 * a
            five[i].scale = (max(a, 1e-3),) * 3
        dr.update(t, (0, 0, 1.2)); dr.o.scale = (1, 1, 1) if 0.15 < T < 1.2 else (0, 0, 0)
        cam_set((lerp(5.5, 3.2, u), lerp(-21, -18, u), lerp(5.0, 5.8, u)), (0, 0, lerp(2.2, 1.2, u)), 50)
    return up


def crew(M):
    yel = mat("yel", hexc("C79A1E"), 0.4, coat=0.4); mar = mat("mar", hexc("5A1C22"), 0.5, coat=0.2)
    sit = dict(pel=(0, 0, 0.12), che=(0, 0.06, 0.42), hd=(0, 0.16, 0.80), shL=(-0.18, 0.07, 0.56), shR=(0.18, 0.07, 0.56), elL=(-0.24, 0.28, 0.40), elR=(0.24, 0.28, 0.40), wrL=(-0.07, 0.42, 0.42), wrR=(0.07, 0.42, 0.44),
               hiL=(-0.1, 0.05, 0.10), hiR=(0.1, 0.05, 0.10), knL=(-0.14, 0.42, 0.34), knR=(0.14, 0.42, 0.34), anL=(-0.12, 0.60, 0.0), anR=(0.12, 0.60, 0.0))
    hR = rot_basis(0, -0.25)
    a = figure(M, sit, headR=hR, hh=0.006, h=0.011)
    b = figure(M, sit, top=yel, legs=yel, hood=yel, headR=hR, h=0.018, seed=2)
    c = figure(M, sit, top=mar, hood=mar, headR=hR, h=0.018, seed=3)
    return a, b, c


@shot("HULL", 25.40, 28.60, fog=0.010, exp=1.6)
def HULL():
    reset()
    sky(moon_dir=(0.30, 1, 0.36), moon=1.2, mrad=0.03)
    sea = Sea(amp=0.36, seed=31)
    _sun((0.30, 1, 0.5), 1.5, (0.5, 0.8, 1.0))
    R, *_ = trawler(False)
    M = HeroMats()
    a, b, c = crew(M)
    k = light("AREA", (-2.0, -2.2, 3.6), (0.55, 0.8, 0.95), 60, 1.2, target=(0, 0, 1.8))
    sea.extra = foam_ring(0, 0, 6.3, 2.6, lambda t: 0.75)
    br = Breath(7, 1.6, 0.13, 0.12)

    def up(t, u):
        sea.update(t)
        float_boat(R, sea, 0.4, 0, 0.12, t, k=0.35)
        B = R.matrix_world.copy()
        R.matrix_world = B @ Matrix.Rotation(pi, 4, "X")
        for o, x, yw, s in ((a, -0.1, 0.05, 1), (b, -1.05, -0.45, 0.98), (c, 0.98, 0.45, 1.0)):
            o.matrix_world = B @ Matrix.Translation((x, 0.0, 1.10)) @ Matrix.Rotation(yw + 0.03 * sin(t * 1.4 + x), 4, "Z") @ Matrix.Rotation(0.03 * sin(t * 2.2 + x), 4, "X") @ Matrix.Scale(s, 4)
        hd = a.matrix_world @ Vector((0, 0.32, 0.78))
        br.update(t, hd, (0.3, 0.2, 0.3))
        e = ss(-0.1, 1.1, u)
        cam_set((lerp(-1.3, -0.45, e), lerp(-5.6, -3.1, e), lerp(2.3, 2.05, e)), (lerp(0.0, 0.02, e), 0.3, lerp(1.75, 1.80, e)), 44, focus=lerp(5.6, 3.1, e), fstop=1.4)
    return up


@shot("SINK", 28.60, 30.65, fog=0.010, exp=1.6)
def SINK():
    reset()
    sky(moon_dir=(0.15, 1, 0.36), moon=1.3, mrad=0.03)
    sea = Sea(amp=0.34, seed=41)
    _sun((0.15, 1, 0.45), 1.6, (0.5, 0.8, 1.0))
    light("AREA", (-8, -8, 8), (0.4, 0.75, 0.9), 900, 5, target=(0, 0, 0))
    R, *_ = trawler(False)
    sea.extra = foam_ring(0, 0, 6.0, 2.8, lambda t: 1.0 - 0.85 * ss(29.6, 30.7, t))
    bub = Specks(160, (4, 1.6, 0.5), 0.05, mat("bb", (0.7, 0.85, 0.9), 0.1, spec=1), (0, 0, 0.5), 3)

    def up(t, u):
        T = t - 28.6
        sea.update(t)
        float_boat(R, sea, 0, 0, 0.8, t, sink=3.1 * ss(-0.1, 2.0, T) ** 1.25)
        R.matrix_world = R.matrix_world @ Matrix.Rotation(0.42 * ss(0, 1.5, T), 4, "Y") @ Matrix.Rotation(pi, 4, "X")
        bub.update(t, (0, 0, sea.h(0, 0, t))); q = ss(0.5, 0.9, T) * (1 - ss(1.3, 1.9, T)); bub.o.scale = (1, 1, q)
        cam_set((lerp(-2.5, -1.2, u), lerp(-14.5, -13, u), lerp(3.1, 2.7, u)), (0, 0, lerp(1.0, 0.8, u)), 46)
    return up


@shot("GAUGE", 30.65, 32.62, fog=0, exp=1.6)
def GAUGE():
    """a block cut out of the sea, one gauge in the water, one in the air"""
    reset()
    sky(horizon=(0.012, 0.05, 0.062), zenith=(0.002, 0.010, 0.016), moon=0, stars=0, neb=0.6)
    wm = mat("wat", (0.50, 0.90, 0.96), 0.04, spec=0.6)
    b = wm.node_tree.nodes["Principled BSDF"]; b.inputs["Transmission Weight"].default_value = 0.93; b.inputs["IOR"].default_value = 1.12
    bpy.context.scene.cycles.max_bounces = bpy.context.scene.cycles.transmission_bounces = 8
    n = 150; q = 1.55
    ax = np.linspace(-q, q, n)
    sea = Sea(amp=0.10, seed=3, lmin=0.4, lmax=6, rmax=5, foam=False); sea.o.hide_render = True
    XX, YY = np.meshgrid(ax, ax, indexing="ij")
    top = grid_mesh("top", ax, ax, XX * 0, wm)
    N_ = n * n
    ed = [(np.arange(n) * n), (np.arange(n) * n + n - 1), np.arange(n), np.arange(n) + (n - 1) * n]
    def block(Z):
        v = [np.stack([XX, YY, Z], -1).reshape(-1, 3)]; f = [np.stack([(i := (np.arange(n - 1)[:, None] * n + np.arange(n - 1)).ravel()), i + n, i + n + 1, i + 1], 1)]
        o = N_
        for e, fl in zip(ed, (1, 0, 0, 1)):
            t_ = v[0][e]; bt = t_ * V(1, 1, 0) + V(0, 0, -3.0)
            v += [t_, bt]; j = np.arange(n - 1) + o
            g = np.stack([j, j + n, j + n + 1, j + 1], 1); f.append(g if fl else g[:, ::-1]); o += 2 * n
        v.append(np.array([(-q, -q, -3), (q, -q, -3), (q, q, -3), (-q, q, -3)], float)); f.append(np.array([[o, o + 3, o + 2, o + 1]]))
        return np.concatenate(v), np.concatenate(f)
    box((0, 0, -3.35), (1.7, 1.7, 0.3), mat("rock", hexc("1C2A2E"), 0.8, bump=(3, 0.8)), 0.12)
    glass = mat("gl", (0.9, 0.97, 1), 0.03, spec=0.8); g_ = glass.node_tree.nodes["Principled BSDF"]; g_.inputs["Transmission Weight"].default_value = 1; g_.inputs["IOR"].default_value = 1.12
    white = mat("wh", (0.85, 0.88, 0.88), 0.35)
    def gauge(pos, col, s):
        R = empty("g"); R.location = pos; R.scale = (s,) * 3
        c = emat("fl", col, 1.1)
        lathe([(0.0001, -0.30)] + [(0.24 * cos(a), 0.24 * sin(a) - 0.06) for a in np.linspace(-1.4, 1.05, 16)] + [(0.10, 0.2), (0.10, 1.75), (0.07, 1.83), (0.0001, 1.86)], glass, 48).parent = R
        lathe([(0.0001, -0.23)] + [(0.17 * cos(a), 0.17 * sin(a) - 0.06) for a in np.linspace(-1.4, 1.2, 14)] + [(0.0001, 0.11)], c, 40).parent = R
        col_ = lathe([(0.0001, 0), (0.052, 0.0), (0.052, 1), (0.0001, 1)], c, 24); col_.parent = R; col_.location = (0, 0, 0.0)
        for i in range(9):
            box((0.17, 0, 0.35 + i * 0.15), (0.05 if i % 2 else 0.085, 0.008, 0.008), white, 0.004, parent=R)
        return R, col_
    A, ac = gauge((-0.55, -0.35, -1.95), (0.10, 0.75, 0.95), 0.92)
    B, bc = gauge((0.55, -0.35, 0.62), (0.16, 0.36, 1.0), 0.92)
    light("AREA", (-3, -4, 4), (0.6, 0.9, 1.0), 260, 2.5, target=(0, 0, 0)); light("AREA", (3.4, 3, 2.5), (1, 0.55, 0.25), 260, 1.6, target=(0, 0, 0)); ll_ = light("AREA", (0, 0.8, -2.9), (0.15, 0.8, 0.9), 60, 2.2, target=(0, 0, 0)); ll_.visible_transmission = ll_.visible_glossy = ll_.visible_camera = False
    for a_ in (0.9, 3.0, 5.1):
        q_ = light("POINT", (1.1 * cos(a_), 1.1 * sin(a_), -1.7), (0.15, 0.75, 0.95), 55, 0.15); q_.visible_transmission = q_.visible_glossy = False
    sn = Specks(170, (2.2, 1.6, 2.6), 0.013, emat("sn", (0.8, 0.92, 1), 0.9), (0.35, 0, -0.5), 4)

    def up(t, u):
        T = t - 30.65
        P, _ = sea.eval(np.stack([XX, YY], -1).reshape(-1, 2), t * 1.2)
        swap_mesh(top, *split(*block(P[:, 2].reshape(n, n))))
        ac.scale = (1, 1, lerp(1.55, 0.62, ss(0.1, 0.9, T))); bc.scale = (1, 1, lerp(1.55, 0.30, ss(1.0, 1.7, T)))
        B.location.z = 0.62 + 0.03 * sin(t * 2)
        sn.update(t, (0, 0, 2.6))
        a = lerp(-0.42, 0.16, ss(-0.1, 1.1, u))
        cam_set((9.4 * sin(a), -9.4 * cos(a), 1.5), (0, 0, lerp(-0.55, 0.0, ss(0.8, 1.6, T))), 42)
    return up


def split(v, f):
    return v, f


def far_shore(m=None):
    m = m or mat("isl", hexc("16211F"), 0.9, noise_col=(hexc("26302C"), 0.08))
    return m


@shot("THREE", 34.12, 38.25, fog=0.0048, exp=1.75)
def THREE():
    reset()
    sky(moon_dir=(0.5, 1, 0.5), moon=0.55, moon_disc=False)
    sea = Sea(amp=0.30, seed=51, r0=0.2)
    _sun((0.4, 1, 0.6), 0.55, (0.5, 0.8, 1.0))
    m = far_shore()
    island(8, 215, 95, 34, 17, m, 7)
    LH, g = lighthouse((-4, 188, 6.5), 1.5)
    M = HeroMats()
    B = []
    P = [(0.1, 0.0), (-1.45, 1.6), (1.35, 2.5)]
    for i, (x, y) in enumerate(P):
        b = Bust(M, h=0.013, hh=0.008, seed=i + 1)
        if i: b.torso.data.materials[0] = mat("o%d" % i, hexc(("", "8A6A18", "4A1A20")[i]), 0.5)
        l = light("POINT", (0, 0, 0), (1, 0.62, 0.3), 9, 0.05)
        gb = glow_ball((0, 0, 0), 0.034, (1, 0.66, 0.34), 30)
        B.append((b, l, gb, x, y))
    bm = beam(260, 0.8, 13, (1, 0.78, 0.45), 5.0, 1.2)
    bm2 = beam(260, 0.8, 13, (1, 0.78, 0.45), 5.0, 1.2)
    key = light("AREA", (-3, 9, 5), (1, 0.72, 0.4), 0, 2.0, target=(0, 1, 0))
    off = (1e9, 36.95 - 0.1, 37.72 - 0.1)

    def up(t, u):
        T = t - 34.12
        sea.update(t)
        src = (-4, 188, 6.5 + 9.85 * 1.5)
        th = pi + 1.05 - T * 1.15
        for b_, a in ((bm, th), (bm2, th + pi)):
            aim_beam(b_, src, (src[0] + 100 * sin(a), src[1] + 100 * cos(a), src[2] - 7.2))
        c = math.cos(th - pi); key.data.energy = 420 * max(0, c) ** 60 if c > 0 else 0
        for i, (b, l, gb, x, y) in enumerate(B):
            y2 = y + T * 0.28
            f = 1 - ss(off[i] - 0.08, off[i] + 0.42, t)
            z = place_bust(b, sea, t, x, y2, yaw=(-0.02, -0.12, 0.10)[i], sub=0.13 + 0.62 * ss(off[i] + 0.3, off[i] + 1.3, t))
            for sd in (1, -1):
                a = T * 3.0 + i * 1.7 + (pi if sd > 0 else 0)
                b.arm(sd, (sd * 0.36, 0.16 + 0.05 * sin(a), 0.03 + 0.05 * cos(a)), (sd * (0.36 + 0.08 * cos(a)), 0.42 + 0.08 * sin(a), 0.02 + 0.07 * cos(a)), up=(0, 0, 1), spread=0.15)
            p = b.root.matrix_world @ Vector((0.17, -0.10, 0.20))
            l.location = p + Vector((0.02, -0.12, 0.10)); gb.location = p
            l.data.energy = 7 * f; set_e(gb.data.materials[0], 34 * f + 0.0); gb.scale = (max(f, 0.02),) * 3
        cam_set((lerp(0.35, 0.05, u), lerp(-5.4, -4.2, u), lerp(2.0, 1.75, u) + 0.5 * sea.h(0, -4, t)), (-0.15, 6, lerp(1.35, 1.25, u)), 50)
    return up


@shot("BOAT2", 38.25, 40.12, fog=0.010, exp=1.45)
def BOAT2():
    reset()
    sky(moon_dir=(-0.4, 1, 0.45), moon=1.3)
    sea = Sea(amp=0.30, seed=61)
    _sun((-0.35, 1, 0.5), 1.3, (0.5, 0.8, 1.0))
    R, Ls, gl, lp = trawler()
    b = Bust(h=0.012, hh=0.008)
    light("AREA", (-4.5, 9.5, 2.0), (0.6, 0.85, 1), 170, 1.0, target=(-2.9, 12.5, 0.3))
    bm, sp = lamp_beam(R, 60, 4.2, 2.6, 60000, 9)

    def up(t, u):
        sea.update(t)
        place_bust(b, sea, t, -2.9, 12.5)
        b.root.matrix_world = b.root.matrix_world @ Matrix.Rotation(pi - 0.3, 4, "Z")
        wave_arm(b, t, sp=8.5)
        float_boat(R, sea, lerp(0.9, 3.4, u), lerp(10.5, 9.0, u), -0.55, t)
        aim_beam(bm, boat_lamp(R), (18, -30, 0.5))
        c = (lerp(-2.6, -2.2, u), lerp(-3.6, -2.0, u), 1.5 + 0.5 * sea.h(-2, -3, t))
        cam_set(c, (lerp(-0.6, -1.2, u), 12, lerp(1.6, 1.0, u)), 50)
    return up


@shot("ROLL", 40.12, 44.85, fog=0.004, exp=1.7)
def ROLL():
    """sea with the lighthouse turns over into sky with one bright star"""
    reset()
    sky(moon_dir=(0.9, 0.1, 0.3), moon=0.6, moon_disc=False, stars=3.5, dense=3.0, neb=4.0, horizon=(0.012, 0.055, 0.07), zenith=(0.0015, 0.008, 0.014), clouds=0.5)
    sea = Sea(amp=0.26, seed=71)
    _sun((0.7, 0.6, 0.6), 0.6, (0.5, 0.8, 1.0))
    island(10, 215, 95, 34, 17, far_shore(), 7)
    lighthouse((0, 188, 6.5), 1.5)
    b = Bust()
    bm, bm2 = beam(260, 0.8, 13, (1, 0.78, 0.45), 5.0, 1.2), beam(260, 0.8, 13, (1, 0.78, 0.45), 5.0, 1.2)
    glow = light("AREA", (-0.5, 5, 2.6), (1, 0.7, 0.4), 80, 1.2, target=(0, 0, 0.3))
    el = radians(66)
    sd = V(0, -cos(el), sin(el))
    star = glow_ball(tuple(sd * 900), 3.6, (0.85, 0.95, 1.0), 90)
    sm = star.data.materials[0]
    fl = [tube([-V(*d) * l, V(0, 0, 0), V(*d) * l], [0.01, 0.42, 0.01], emat("f", (0.7, 0.9, 1), 3), 8) for d, l in (((1, 0, 0), 34), ((0, sin(el), cos(el)), 48))]
    for f in fl: f.location = tuple(sd * 890)

    def up(t, u):
        T = t - 40.12
        sea.update(t)
        k = ss(1.75, 3.55, T)
        place_bust(b, sea, t, 0, T * 0.22)
        for s_ in (1, -1):
            a = T * 3.0 + (pi if s_ > 0 else 0)
            b.arm(s_, (s_ * 0.36, 0.16 + 0.05 * sin(a), 0.03 + 0.05 * cos(a)), (s_ * (0.36 + 0.08 * cos(a)), 0.42 + 0.08 * sin(a), 0.02 + 0.07 * cos(a)), up=(0, 0, 1), spread=0.15)
        src = (0, 188, 6.5 + 9.85 * 1.5)
        th = pi + 1.2 - T * 0.95
        for b_, a in ((bm, th), (bm2, th + pi)):
            aim_beam(b_, src, (src[0] + 100 * sin(a), src[1] + 100 * cos(a), src[2] - 7.0))
        c = math.cos(th - pi); glow.data.energy = 30 + 300 * max(0, c) ** 40
        tw = 1 + 0.22 * sin(t * 7) + 0.12 * sin(t * 17)
        g = ss(2.7, 3.7, T)
        set_e(sm, (30 + 90 * g) * tw)
        for f in fl: set_e(f.data.materials[0], 3.0 * g * tw); f.scale = (0.4 + 0.6 * g,) * 3
        # one continuous pitch over the top + 180 deg roll
        pos = Vector((lerp(0.25, 0.0, k), T * 0.22 - lerp(2.6, 1.9, ss(0, 2.5, T)), 0.75 + 0.6 * sea.h(0, -2, t)))
        ang = lerp(0.055, pi - el + 0.03 * (1 - ss(3.4, 4.7, T)), k)
        d = Vector((0.0, cos(ang), sin(ang)))
        upv = Vector((0, -sin(ang), cos(ang)))
        rt = d.cross(upv)
        Rm = Matrix((rt, upv, -d)).transposed().to_4x4()
        cam = bpy.context.scene.camera
        cam.matrix_world = Matrix.Translation(pos) @ Rm @ Matrix.Rotation(pi * ss(1.75, 3.7, T) + 0.10 * ss(3.4, 5.2, T), 4, "Z")
        cam.data.angle = radians(lerp(46, 52, k)); cam.data.dof.use_dof = False
    return up


# ---------------------------------------------------------------- floating on his back
LIE = dict(shL=(-0.19, 0.03, 1.38), shR=(0.19, 0.03, 1.38), elL=(-0.42, 0.0, 1.22), elR=(0.42, 0.0, 1.22), wrL=(-0.62, 0.05, 1.06), wrR=(0.62, 0.05, 1.06),
           knL=(-0.10, 0.10, 0.50), knR=(0.10, 0.07, 0.49), anL=(-0.12, 0.0, 0.10), anR=(0.13, 0.0, 0.09), toL=(-0.2, 1, 0.1), toR=(0.25, 1, 0.1), hd=(0, 0.055, 1.60))


def lying(M, hh=0.0055, h=0.012):
    R = figure(M, LIE, h=h, face=True, headR=rot_basis(0, 0.10), hh=hh)
    return R


def lie_at(R, sea, x, y, yaw, t, sub=0.03):
    z = sea.h(x, y, t)
    n = sea.normal(x, y, t, 1.2)
    q = Vector((0, 0, 1)).lerp(n, 0.6).normalized()
    M = Vector((0, 0, 1)).rotation_difference(q).to_matrix().to_4x4()
    # standing figure (+Y front) laid down: front -> up, head -> -Y
    R.matrix_world = Matrix.Translation((x, y, z - sub)) @ M @ Matrix.Rotation(yaw, 4, "Z") @ Matrix.Rotation(pi / 2 - 0.10, 4, "X") @ Matrix.Translation((0, 0, -1.15))


def night_front(amp=0.2, seed=81, moon_dir=(0.2, 1, 0.34), **kw):
    sky(moon_dir=moon_dir, moon=1.2, mrad=0.03, stars=1.2, dense=9, neb=0.8, clouds=0.7)
    sea = Sea(amp=amp, seed=seed, **kw)
    _sun((moon_dir[0], 1, 0.5), 1.5, (0.5, 0.8, 1.0))
    return sea


@shot("FLOAT", 44.85, 47.92, fog=0.006, exp=1.6)
def FLOAT():
    reset()
    sea = night_front(0.22, 81)
    island(-60, 260, 95, 34, 15, far_shore(), 7)
    lighthouse((-52, 236, 6), 1.5)
    R = lying(HeroMats(), 0.007)
    light("AREA", (-2.5, -2.0, 2.4), (0.7, 0.88, 1.0), 38, 1.0, target=(0, 0, 0.1))
    br = Breath(10, 1.5, 0.11, 0.20)

    def up(t, u):
        sea.update(t)
        lie_at(R, sea, 0, 0, pi / 2 + 0.25, t)
        h = R.matrix_world @ Vector((0, 0.24, 1.55))
        br.update(t, h, (0.25, 0.0, 0.42))
        a = lerp(-0.16, 0.12, ss(-0.1, 1.1, u)); r = lerp(5.6, 4.5, u)
        cam_set((r * sin(a) + 0.1, -r * cos(a), lerp(0.95, 0.75, u) + 0.5 * sea.h(0, -4, t)), (0.0, 0, lerp(0.95, 0.85, u)), 44)
    return up


class Gull:
    def __init__(s):
        w = mat("gw", (0.82, 0.86, 0.88), 0.5, bump=(30, 0.2)); g = mat("gg", hexc("8896A0"), 0.5, bump=(40, 0.3)); k = mat("gk", (0.02, 0.02, 0.025), 0.4); o = mat("go", hexc("F2A31B"), 0.35)
        s.R = empty("gull"); s.H = empty("gh", s.R); s.H.location = (0, 0.125, 0.135)
        b = sobj("gb", [("s", V(0, 0, 0.03), V(0.078, 0.165, 0.072)), ("s", V(0, 0.08, 0.055), V(0.062, 0.075, 0.066)), ("c", V(0, 0.09, 0.07), V(0, 0.125, 0.125), 0.052, 0.040), ("c", V(0, -0.12, 0.045), V(0, -0.225, 0.062), 0.042, 0.016)], w, 0.006, 0.05)
        b.parent = s.R
        hd = sobj("gd", [("s", V(0, 0.012, 0.03), V(0.040, 0.050, 0.040)), ("c", V(0, 0, 0.02), V(0, -0.006, -0.03), 0.034, 0.040)], w, 0.004, 0.02); hd.parent = s.H
        bk = sobj("bk", [("c", V(0, 0.05, 0.026), V(0, 0.103, 0.020), 0.013, 0.0085), ("c", V(0, 0.103, 0.020), V(0, 0.112, 0.008), 0.0085, 0.004)], o, 0.0022, 0.004); bk.parent = s.H
        for sg in (1, -1):
            e = glow_ball((sg * 0.0355, 0.030, 0.040), 0.0068, (0, 0, 0), 0); e.data.materials.clear(); e.data.materials.append(mat("ge", (0.01, 0.01, 0.01), 0.05, coat=1)); e.parent = s.H
        s.w, s.g, s.k = w, g, k
        s.fold = []
        for sg in (1, -1):
            f = sobj("fw", [("s", V(sg * 0.066, -0.03, 0.052), V(0.022, 0.150, 0.050)), ("c", V(sg * 0.060, -0.13, 0.062), V(sg * 0.022, -0.255, 0.075), 0.020, 0.006)], g, 0.005, 0.03); f.parent = s.R
            t = sobj("ft", [("c", V(sg * 0.036, -0.215, 0.076), V(sg * 0.012, -0.29, 0.084), 0.012, 0.004)], k, 0.003, 0.01); t.parent = s.R
            s.fold += [f, t]
        s.wing = []

    def wings(s, op, fl):
        """op 0..1 open, fl flap angle"""
        vis = op > 0.02
        for f in s.fold: f.hide_render = vis
        for o in s.wing: bpy.data.objects.remove(o)
        s.wing = []
        if not vis: return
        for sg in (1, -1):
            n, m = 26, 9
            sp = np.linspace(0, 1, n); L = 0.62 * (0.25 + 0.75 * op)
            a1, a2 = fl, fl * 0.35 - 0.25
            x = np.where(sp < 0.45, sp * L * cos(a1), 0.45 * L * cos(a1) + (sp - 0.45) * L * cos(a2)); z = np.where(sp < 0.45, sp * L * sin(a1), 0.45 * L * sin(a1) + (sp - 0.45) * L * sin(a2))
            sw = 0.05 * np.sin(np.minimum(sp / 0.45, 1) * pi / 2) - 0.20 * np.maximum(sp - 0.45, 0) ** 1.4
            ch = 0.135 * (1 - sp**3.0 * 0.92) * (1 - 0.15 * sp)
            Vt = []
            for i in range(n):
                q = np.linspace(0, 1, m)
                th_ = 0.016 * np.sin(np.sqrt(q) * pi) * (1 - 0.8 * sp[i])
                Vt.append(np.stack([np.full(m, sg * (0.045 + x[i])), 0.075 + sw[i] - q * ch[i] * 1.25, 0.085 + z[i] + th_], 1))
            Vt = np.array(Vt)
            i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel()
            f = np.stack([i, i + m, i + m + 1, i + 1], 1)
            cut = (n - 6) * (m - 1)
            for ff, mt in ((f[:cut], s.g), (f[cut:], s.k)):
                o = mesh_obj("wing", Vt.reshape(-1, 3), ff, mt); o.parent = s.R; s.wing.append(o)


def gull_scene(seed):
    sea = night_front(0.15, seed, lmin=0.6, n=(640, 460))
    M = HeroMats()
    R = lying(M, 0.0042, 0.010)
    G = Gull()
    return sea, R, G


@shot("GULL1", 47.92, 50.10, fog=0.006, exp=1.6)
def GULL1():
    reset()
    sea, R, G = gull_scene(91)
    light("AREA", (-2.0, -1.6, 2.2), (0.7, 0.88, 1.0), 26, 0.9, target=(0, 0, 0.1))
    br = Breath(10, 1.5, 0.09, 0.18)

    def up(t, u):
        T = t - 47.92
        sea.update(t)
        lie_at(R, sea, 0, 0, -pi / 2 - 0.35, t)
        br.update(t, R.matrix_world @ Vector((0, 0.24, 1.55)), (0.2, 0.0, 0.42))
        k = ss(0.15, 1.95, T)
        x, y = lerp(3.6, -0.72, k), lerp(3.4, -0.50, k)
        z = lerp(1.9, sea.h(-0.72, -0.5, t) + 0.0, k ** 1.3)
        G.R.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(lerp(2.2, 1.75, k), 4, "Z") @ Matrix.Rotation(0.25 * k * (1 - ss(1.8, 2.1, T)), 4, "X")
        G.wings(1 - ss(1.85, 2.15, T), 0.45 * sin(t * 13) + 0.18)
        a = lerp(0.10, -0.12, ss(-0.1, 1.1, u))
        cam_set((3.6 * sin(a) - 0.2, -3.6 * cos(a), 1.05 + 0.5 * sea.h(0, -3, t)), (-0.12, 0, 0.55), 46)
    return up


@shot("GULL2", 50.10, 53.62, fog=0.006, exp=1.6)
def GULL2():
    reset()
    sea, R, G = gull_scene(91)
    light("AREA", (-1.6, -1.8, 1.7), (0.72, 0.9, 1.0), 17, 0.7, target=(-0.4, -0.2, 0.1))
    light("AREA", (1.6, 2.6, 0.9), (1, 0.62, 0.32), 55, 0.7, target=(-0.4, -0.1, 0.1))
    br = Breath(10, 1.5, 0.06, 0.20)

    def up(t, u):
        T = t - 50.10
        sea.update(t)
        lie_at(R, sea, 0, 0, -pi / 2 - 0.35, t)
        br.update(t, R.matrix_world @ Vector((0, 0.24, 1.55)), (0.12, 0.05, 0.34))
        k = ss(2.45, 3.6, T)
        gx, gy = -0.86, -0.50
        z0 = sea.h(gx, gy, t)
        G.R.matrix_world = Matrix.Translation((gx + 0.5 * k, gy + 1.9 * k, z0 + 0.0 + 1.25 * k**1.2)) @ Matrix.Rotation(lerp(-0.55, -0.25, k), 4, "Z") @ Matrix.Rotation(0.35 * ss(2.4, 2.8, T) * (1 - k), 4, "X")
        G.wings(ss(2.25, 2.6, T), 0.75 * sin((T - 2.3) * 15) + 0.2)
        G.H.rotation_euler = (0.10 * sin(T * 2.0) - 0.05, 0.30 * ss(0.5, 0.9, T) * (1 - ss(1.6, 2.0, T)), -0.35 * ss(0.4, 0.8, T) + 0.35 * ss(1.7, 2.1, T))
        c = R.matrix_world @ Vector((0, 0.05, 1.6))
        a = lerp(-0.10, 0.10, ss(-0.1, 1.1, u)); r = lerp(2.05, 1.75, u)
        tx = (c.x + gx) / 2 + 0.02
        cam_set((tx + r * sin(a), -0.35 - r * cos(a), 0.42 + 0.7 * sea.h(tx, -2, t)), (tx, -0.2, 0.26 + 0.12 * k), 44, focus=r + 0.1, fstop=2.0)
    return up


# ---------------------------------------------------------------- the coast
def lava_mat():
    m = mat("lava", hexc("15171A"), 0.72, noise_col=(hexc("2C2523"), 0.8), bump=(5.5, 1.0))
    for n in m.node_tree.nodes:
        if n.type == "BUMP": n.inputs["Distance"].default_value = 0.10
    return m


def lava_h(X, Y, seed=5):
    base = 1.0 * fbm(X, Y, seed, 3, 0.05) + 0.55 * fbm(X, Y, seed + 1, 6, 0.32, ridged=True) + 0.10 * fbm(X, Y, seed + 2, 4, 2.2, ridged=True)
    return base


@shot("WAVE", 55.02, 57.0, fog=0.010, exp=1.65)
def WAVE():
    """a swell lifts him over the rock and on to the shore"""
    reset()
    sky(moon_dir=(-0.5, 1, 0.5), moon=1.2, mrad=0.03, stars=1, dense=9)
    sea = Sea(amp=0.26, seed=101, center=(0, 2), n=(640, 460))
    _sun((-0.5, 0.8, 0.6), 1.7, (0.5, 0.8, 1.0))
    light("AREA", (-7, -5, 7), (0.5, 0.8, 1), 500, 3, target=(1, 0, 1))
    x = np.linspace(0, 60, 260); y = np.linspace(-30, 60, 340)
    X, Y = np.meshgrid(x, y, indexing="ij")
    sh = 3.0 + 1.2 * np.sin(Y * 0.18) + 0.9 * fbm(X, Y, 3, 4, 0.25)
    k = np.clip((X - sh) / 4.5, 0, 1)
    Z = -1.6 + k * 2.6 + np.clip(X - 7, 0, 60) * 0.16 + k * 0.75 * (lava_h(X, Y) + 0.1)
    grid_mesh("shore", x, y, Z, lava_mat())
    rock = sobj("rock", [("s", V(2.4, 1.0, -0.25), V(1.3, 1.6, 1.05)), ("s", V(3.2, 2.2, -0.3), V(1.3, 1.2, 0.85)), ("s", V(1.9, -0.5, -0.5), V(0.9, 0.9, 0.8))], lava_mat(), 0.05, 0.4, disp=lambda P: 0.16 * fbm(P[..., 0] + P[..., 2], P[..., 1] + 0.5 * P[..., 2], 4, 5, 1.2, ridged=True))
    b = Bust(h=0.012, hh=0.007)
    cx = lambda t: lerp(-5.6, 5.4, ss(-0.35, 1.02, (t - 55.02) / 1.98) )

    def extra(P, t):
        c = cx(t)
        d = P[:, 0] - c - 0.10 * np.abs(P[:, 1] - 1) + 0.25 * np.sin(P[:, 1] * 0.6)
        w = np.where(d > 0, 1.15, 3.2)
        A = 1.75 * np.exp(-(((P[:, 1] - 1) / 13) ** 2))
        z = A * np.exp(-((d / w) ** 2))
        fo = 1.1 * np.exp(-(((d - 0.35) / 0.75) ** 2)) + 0.75 * ss(55.6, 56.5, t) * np.exp(-(((P[:, 0] - 3) / 2.8) ** 2)) + 0.5 * np.exp(-(((P[:, 0] - 4) / 1.8) ** 2))
        return z, fo
    sea.extra = extra
    g = np.random.default_rng(5); n = 2600
    p0 = np.c_[g.normal(2.0, 0.7, n), g.normal(0.8, 1.5, n), g.uniform(0.2, 0.9, n)]
    v0 = np.c_[g.normal(1.4, 1.1, n), g.normal(0, 1.0, n), g.gamma(4, 0.8, n)]
    dl = g.uniform(0, 0.5, n)
    sp = points_obj(np.zeros((n, 3)), 0.009 + 0.022 * g.uniform(0, 1, n) ** 3, mat("sp", (0.75, 0.88, 0.92), 0.15, spec=1))
    base = np.empty(n * 36, np.float32); sp.data.vertices.foreach_get("co", base); base = base.reshape(n, 12, 3)

    def up(t, u):
        T = t - 55.02
        sea.update(t)
        x_ = min(cx(t) - 0.55, 4.4)
        y_ = 0.6
        place_bust(b, sea, t, x_, y_, sub=0.02, k=0.35)
        b.root.matrix_world = b.root.matrix_world @ Matrix.Rotation(-pi / 2 + 0.3, 4, "Z") @ Matrix.Rotation(-0.55 + 0.4 * sin(T * 2), 4, "X")
        for s_ in (1, -1):
            a = T * 5 + (0 if s_ > 0 else 2)
            b.arm(s_, (s_ * 0.36, 0.12, 0.14 + 0.1 * sin(a)), (s_ * 0.5, 0.36, 0.22 + 0.14 * sin(a)), up=(0, 0, 1), spread=0.3)
        q = np.maximum(T - 0.62 - dl, 0)[:, None]
        P = p0 + v0 * q + V(0, 0, -4.9) * q * q
        P[:, 2] = np.where((q[:, 0] > 0) & (P[:, 2] > -0.6), P[:, 2], -50)
        sp.data.vertices.foreach_set("co", (base + P[:, None]).astype(np.float32).ravel()); sp.data.update()
        c = (lerp(-4.6, -1.6, u), lerp(-7.4, -6.6, u), lerp(4.3, 3.9, u))
        cam_set(c, (lerp(-1.6, 3.6, ss(0, 0.8, u)), 0.8, lerp(1.0, 1.1, u)), 50)
    return up


@shot("LAVA", 57.75, 60.42, fog=0.010, exp=1.75)
def LAVA():
    reset()
    sky(moon_dir=(0.45, 1, 0.33), moon=1.1, mrad=0.03, stars=1.2, dense=9, neb=0.6)
    sea = Sea(amp=0.18, seed=111, center=(0, -8), n=(420, 300), rmax=200)
    _sun((0.55, 0.9, 0.5), 1.9, (0.5, 0.8, 1.0))
    x = np.concatenate([np.linspace(-60, -14, 90)[:-1], np.linspace(-14, 14, 330), np.linspace(14, 60, 90)[1:]]); y = np.concatenate([np.linspace(-6, 34, 460), np.geomspace(34.3, 260, 200)])
    X, Y = np.meshgrid(x, y, indexing="ij")
    hf = lambda X, Y: -1.2 + 1.5 * np.clip((Y + 3.2 + 0.5 * np.sin(X * 0.6)) / 3.2, 0, 1) + np.clip(Y, 0, 300) * 0.028 + np.clip((Y + 1.5) / 3, 0, 1) * (0.95 * lava_h(X, Y, 8) + 0.55 * np.clip(fbm(X, Y, 21, 5, 0.16, ridged=True) - 0.9, 0, 2) * 1.8)
    Z = hf(X, Y)
    grid_mesh("lava", x, y, Z, lava_mat())
    kneel = dict(pel=(0, -0.02, 0.33), che=(0, 0.22, 0.60), hd=(0, 0.42, 0.90), shL=(-0.19, 0.27, 0.72), shR=(0.19, 0.27, 0.72), elL=(-0.27, 0.42, 0.46), elR=(0.27, 0.44, 0.46), wrL=(-0.24, 0.56, 0.20), wrR=(0.25, 0.60, 0.20),
                 hiL=(-0.1, 0, 0.30), hiR=(0.1, 0, 0.30), knL=(-0.13, 0.26, 0.07), knR=(0.13, 0.26, 0.07), anL=(-0.13, -0.14, 0.05), anR=(0.13, -0.14, 0.05), toL=(0, -1, 0.0), toR=(0, -1, 0.0))
    M = HeroMats()
    R = figure(M, kneel, barefoot=True, headR=rot_basis(0, 0.15), hh=0.007, h=0.012)
    z0 = float(hf(np.array([[0.0]]), np.array([[-0.6]]))[0, 0])
    R.location = (0, -0.8, z0 + 0.10)
    light("AREA", (-1.6, -2.6, z0 + 2.4), (0.65, 0.88, 1.0), 40, 0.9, target=(0, -0.7, z0 + 0.4))
    g = np.random.default_rng(6)
    for i in range(26):
        px, py = g.normal(3, 9), g.uniform(205, 225)
        glow_ball((px, py, float(hf(np.array([[px]]), np.array([[py]]))[0, 0]) + 1.0), g.uniform(0.20, 0.42), (1, 0.62, 0.28), 14)
    yy = np.geomspace(1.5, 205, 400); xx = 1.6 * np.sin(yy * 0.12) * np.clip(yy / 10, 0, 1) + 0.015 * yy
    zz = np.array([hf(np.array([[a]]), np.array([[b]]))[0, 0] for a, b in zip(xx, yy)])
    from scipy.ndimage import maximum_filter1d, gaussian_filter1d
    zz = gaussian_filter1d(maximum_filter1d(zz, 9), 3) + 0.12
    om = emat("route", hexc("FF7A2F"), 3.2)
    line = tube(np.c_[xx, yy, zz], 0.03 + 0.0011 * yy, om, 8)
    nf = len(line.data.polygons); lv = line.data.vertices; co = np.empty(len(lv) * 3, np.float32); lv.foreach_get("co", co); co = co.reshape(-1, 12 if False else 8, 3)
    line.visible_shadow = False

    def up(t, u):
        T = t - 57.75
        sea.update(t)
        k = ss(1.15, 2.5, T)
        n_ = int(k * 399)
        c2 = co.copy(); c2[n_ + 1:] = c2[n_].mean(0)
        lv.foreach_set("co", c2.ravel()); line.data.update(); line.hide_render = n_ < 2
        e = ss(-0.12, 1.08, u)
        cam_set((lerp(-0.9, -0.2, e), lerp(-4.6, -6.6, e), z0 + lerp(0.9, 5.2, e)), (lerp(0.0, 0.3, e), lerp(3, 12, e), z0 + lerp(0.75, 0.9, e)), 50)
    return up
