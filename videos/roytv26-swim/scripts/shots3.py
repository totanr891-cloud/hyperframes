from shots2 import *
from shots2 import _sun, shot as _s
import shots2
SHOTS = {}
from scipy.spatial import Voronoi


def shot(name, t0, t1, step=1, **post):
    def d(fn):
        SHOTS[name] = dict(fn=fn, t0=t0, t1=t1, step=step, post=post)
        return fn
    return d


# ---------------------------------------------------------------- bare feet on lava
def bare_foot(side, m):
    P = [("s", V(0, -0.045, -0.035), V(0.036, 0.045, 0.040)), ("c", V(0, 0, 0.06), V(0, 0.0, -0.005), 0.038, 0.044), ("c", V(0, 0.0, -0.01), V(0.004 * side, 0.115, -0.045), 0.043, 0.030),
         ("s", V(0.0, 0.135, -0.052), V(0.047, 0.042, 0.024)), ("s", V(side * 0.030, 0.0, 0.008), V(0.014, 0.018, 0.016))]
    for i, (x, y, r, l) in enumerate(((-0.031, 0.158, 0.0165, 0.040), (-0.009, 0.166, 0.0118, 0.036), (0.008, 0.161, 0.0110, 0.031), (0.023, 0.152, 0.0104, 0.026), (0.037, 0.138, 0.0100, 0.021))):
        a = V(side * x, y, -0.054); b = V(side * x * 1.12, y + l, -0.064 + 0.2 * r)
        P.append(("c", a, b, r * 0.92, r, {"k": 0.010}))
    return sobj("bf", P, m, 0.0032, 0.03)


def walker(gy=0.62, per=1.25):
    M = HeroMats()
    sk = mat("fsk", (0.56, 0.36, 0.31), 0.45, sss=0.12, noise_col=((0.46, 0.22, 0.24), 9))
    E = []
    for side in (-1, 1):
        ft = bare_foot(side, sk)
        sh = sobj("sh", [("c", V(0, 0, -0.42), V(0, 0, -0.24), 0.040, 0.056)], sk, 0.006, 0.02)
        je = sobj("je", [("c", V(0, 0, 0), V(0, 0, -0.20), 0.084, 0.064), ("c", V(0, 0, -0.205), V(0, 0, -0.245), 0.069, 0.071, {"k": 0.008})], M.jeans, 0.007, 0.02)
        th = sobj("th", [("c", V(0, 0, 0), V(0, 0, -0.43), 0.102, 0.084)], M.jeans, 0.011, 0.02)
        E.append((side, ft, sh, je, th))

    def pose(t, gh, x0=0.0, y0=0.0):
        """hip travels along +Y at gy*2/per; returns hip y"""
        v = 2 * gy / per * 0.5
        hy = y0 + v * t
        for side, ft, sh, je, th in E:
            ph = (t / per + (0.5 if side > 0 else 0)) % 1.0
            st = 0.62
            stride = v * per
            if ph < st:
                yy = hy + stride * st / 2 - v * per * ph; lift = 0; pit = -0.42 * ss(0.42, st, ph)
            else:
                q = (ph - st) / (1 - st); yy = hy - stride * st / 2 + (stride * st) * ss(0, 1, q); lift = 0.11 * sin(pi * q); pit = lerp(-0.42, 0.18, ss(0, 0.8, q)) * (1 - ss(0.85, 1, q))
            x = x0 + side * 0.10
            an = Vector((x, yy, gh(x, yy + 0.05) + 0.078 + lift + 0.10 * ss(0, -0.42, pit) if pit < 0 else gh(x, yy + 0.05) + 0.078 + lift))
            hp = Vector((x * 0.95, hy, gh(x0, hy) + 0.87 + 0.015 * sin(t / per * 4 * pi)))
            d = an - hp; L = min(d.length, 0.845); a = math.acos(max(-1, min(1, (0.43**2 + L * L - 0.42**2) / (2 * 0.43 * L))))
            dn = d.normalized(); fw = (Vector((0, 1, 0)) - dn * dn.y).normalized()
            kn = hp + (dn * cos(a) + fw * sin(a)) * 0.43
            def orient(o, A, B):
                z = (A - B).normalized(); x_ = Vector((1, 0, 0)); y = z.cross(x_).normalized(); x_ = y.cross(z)
                o.matrix_world = Matrix.Translation(A) @ Matrix((x_, y, z)).transposed().to_4x4()
            orient(th, hp, kn); orient(je, kn, an); orient(sh, kn, an)
            ft.matrix_world = Matrix.Translation(an) @ Matrix.Rotation(pit, 4, "X") @ Matrix.Rotation(-side * 0.10, 4, "Z")
        return hy
    return pose


def lava_floor(ext=(-7, 7, -4, 30), seed=8, path=0.0):
    x = np.concatenate([np.linspace(ext[0], -1.6, 110)[:-1], np.linspace(-1.6, 1.6, 260), np.linspace(1.6, ext[1], 110)[1:]]); y = np.concatenate([np.linspace(ext[2], 5, 620)[:-1], np.geomspace(5, ext[3], 160)])
    def hf(X, Y):
        w = np.clip((np.where(X > 0, X, -X - 1.5) - 0.28) / 1.2, 0, 1)
        return 0.05 * fbm(X, Y, seed, 5, 2.2, ridged=True) + 0.012 * fbm(X, Y, seed + 3, 3, 14) + w * (0.42 * np.clip(fbm(X, Y, seed + 1, 6, 0.9, ridged=True) - 0.5, 0, 2)) + np.clip(Y - 6, 0, 99) * 0.05 * w
    X, Y = np.meshgrid(x, y, indexing="ij")
    m = lava_mat()
    grid_mesh("lava", x, y, hf(X, Y), m)
    g = np.random.default_rng(seed)
    rk = [sobj("rk", [("s", V(0, 0, 0), V(1, 0.8, 0.62))], m, 0.07, 0.1, disp=lambda P, s=s: 0.30 * fbm(P[..., 0] + 9, P[..., 1] + P[..., 2] * 0.7, s, 5, 1.3, ridged=True) - 0.1) for s in range(4)]
    for r in rk: r.hide_render = True
    for i in range(150):
        o = link(bpy.data.objects.new("r", rk[i % 4].data)); a = g.uniform(0.02, 0.10) * (1 + 1.6 * (i % 7 == 0))
        px = g.uniform(0.24, 3.0) if g.uniform() < 0.6 else -g.uniform(1.9, 3.4); py = g.uniform(-3, 7)
        o.location = (px, py, float(hf(np.array(px), np.array(py))) + a * 0.25); o.scale = (a,) * 3; o.rotation_euler = tuple(g.uniform(0, 6, 3))
    return lambda a, b: float(hf(np.array(a, float), np.array(b, float)))


@shot("FOOT1", 61.60, 63.52, fog=0.03, exp=1.75)
def FOOT1():
    reset()
    sky(moon_dir=(0.9, 0.7, 0.45), moon=1.2, stars=1, dense=9, moon_disc=False)
    _sun((0.9, 0.55, 0.55), 2.6, (0.6, 0.85, 1.0))
    light("AREA", (-2.2, 0.2, 1.1), (1.0, 0.72, 0.5), 14, 0.8, target=(0, 0.8, 0.1))
    gh = lava_floor(); pose = walker()
    sn = Specks(260, (1.6, 1.6, 1.0), 0.004, emat("s", (0.8, 0.92, 1), 0.6), (0.5, 0.1, -0.25), 7)

    def up(t, u):
        T = t - 61.6
        hy = pose(T + 0.3, gh)
        sn.update(t, (-0.3, hy, 0.6))
        cam_set((lerp(-1.55, -1.35, u), hy - 0.55, lerp(0.34, 0.27, u)), (0.0, hy + 0.06, 0.20), 38, focus=1.58, fstop=1.6)
    return up


@shot("FOOT2", 63.52, 65.85, fog=0.03, exp=1.75)
def FOOT2():
    reset()
    sky(moon_dir=(-0.35, -1, 0.3), moon=1.2, stars=1, dense=9, moon_disc=False)
    _sun((-0.5, -0.9, 0.5), 3.0, (0.6, 0.85, 1.0))
    light("AREA", (0.9, 3.2, 0.9), (1.0, 0.74, 0.52), 13, 0.7, target=(0, 1.0, 0.1))
    gh = lava_floor(seed=18); pose = walker(per=1.45)

    def up(t, u):
        T = t - 63.52
        hy = pose(T * 0.9 + 0.2, gh)
        cam_set((lerp(0.42, 0.30, u), hy + lerp(1.30, 0.98, u), lerp(0.27, 0.25, u)), (0.0, hy + 0.05, lerp(0.13, 0.12, u)), 44, focus=lerp(1.05, 0.72, u), fstop=1.6)
    return up


# ---------------------------------------------------------------- tub
def tub_mesh(c, a=0.82, b=0.42, h=0.52, col="C9CFC9"):
    m = mat("tub", hexc(col), 0.4, coat=0.3, noise_col=(hexc("8D7A66"), 2.6))
    pr = [(0.0001, 0.04), (0.6, 0.04), (0.80, 0.10), (0.92, 0.30), (0.98, h), (1.04, h + 0.02), (1.07, h), (1.05, h - 0.03), (0.98, 0.28), (0.86, 0.03), (0.7, -0.02)]
    o = lathe(pr, m, 96); o.scale = (a, b, 1); o.location = c
    return o


def sheep(x, y, yaw, z=0.0, seed=1):
    R = empty("sheep")
    w = mat("wool", hexc("C9C2B2"), 0.95, bump=(26, 0.8)); d = mat("sd", hexc("1B1817"), 0.7)
    g = np.random.default_rng(seed)
    P = [("s", V(0, 0, 0.62), V(0.24, 0.42, 0.25))] + [("s", V(*(q * V(0.21, 0.38, 0.21) + V(0, 0, 0.63))), V(0.085, 0.085, 0.085)) for q in (lambda a: a / np.linalg.norm(a, axis=1)[:, None])(g.normal(0, 1, (60, 3)))]
    sobj("w", P, w, 0.02, 0.05).parent = R
    H = [("c", V(0, 0.44, 0.80), V(0, 0.60, 0.68), 0.085, 0.055)] + [("s", V(s_ * 0.10, 0.44, 0.83), V(0.055, 0.02, 0.022)) for s_ in (1, -1)] + [("c", V(sx * 0.11, sy * 0.24, 0.45), V(sx * 0.11, sy * 0.24, 0.03), 0.045, 0.030) for sx in (1, -1) for sy in (1, -1)]
    sobj("h", H, d, 0.013, 0.02).parent = R
    R.location = (x, y, z); R.rotation_euler = (0, 0, yaw)
    return R


@shot("TUB1", 65.85, 67.86, fog=0.018, exp=1.75)
def TUB1():
    reset()
    sky(moon_dir=(-0.25, 1, 0.30), moon=1.2, mrad=0.03, stars=1.2, dense=9, neb=0.6)
    _sun((-0.3, 1, 0.5), 2.2, (0.55, 0.82, 1.0))
    gh = lava_floor((-14, 14, -5, 60), 28)
    tub_mesh((0.1, 0.9, 0.05))
    ice = mat("ice", (0.55, 0.78, 0.85), 0.12, bump=(9, 0.25), noise_col=((0.80, 0.92, 0.95), 5))
    o = lathe([(0.0001, 0.44), (0.94, 0.44), (0.95, 0.40)], ice, 80); o.scale = (0.82, 0.42, 1); o.location = (0.1, 0.9, 0.05)
    for x, y, a, s in ((-1.75, 3.1, -1.2, 1), (1.95, 3.6, 1.0, 2), (0.75, 5.0, 2.6, 3), (-3.0, 5.2, 0.3, 4)): sheep(x, y, a, gh(x, y) - 0.03, s)
    M = HeroMats()
    H = figure(M, dict(knL=(-0.10, 0.12, 0.48), anL=(-0.1, 0.10, 0.08), anR=(0.1, -0.16, 0.10), knR=(0.10, 0.02, 0.5), che=(0, 0.05, 1.23), hd=(0, 0.10, 1.60), elL=(-0.25, 0.12, 1.13), elR=(0.25, 0.10, 1.13), wrL=(-0.12, 0.30, 1.05), wrR=(0.12, 0.28, 1.02)), barefoot=True, headR=rot_basis(0.05, -0.25), hh=0.0065, h=0.012)
    light("AREA", (-2.2, -2.6, 2.6), (0.7, 0.9, 1.0), 45, 1.0, target=(0, 0, 0.8))
    br = Breath(9, 1.5, 0.12, 0.2)

    def up(t, u):
        T = t - 65.85
        y = lerp(-0.95, -0.25, ss(-0.2, 1.1, u))
        H.matrix_world = Matrix.Translation((-0.42, y, gh(0, y) + 0.02 + 0.02 * abs(sin(T * 4)))) @ Matrix.Rotation(-0.15, 4, "Z") @ Matrix.Rotation(0.03 * sin(T * 4), 4, "Y")
        br.update(t, H.matrix_world @ Vector((0, 0.30, 1.55)))
        cam_set((lerp(1.35, 0.85, u), lerp(-3.9, -3.3, u), lerp(1.65, 1.55, u)), (lerp(0.0, 0.05, u), 1.0, lerp(0.95, 0.85, u)), 46)
    return up


@shot("TUB2", 67.86, 70.92, fog=0, exp=1.45)
def TUB2():
    reset()
    sky(moon_dir=(-0.3, 1, 0.45), moon=1.0, stars=0, moon_disc=False)
    _sun((-0.5, 0.8, 0.6), 2.2, (0.6, 0.85, 1.0))
    lava_floor((-7, 7, -4, 20), 38)
    a, b = 0.82, 0.46
    tub_mesh((0, 0, 0.05), a, b)
    water = mat("w", (0.004, 0.035, 0.045), 0.03, bump=(7, 0.35))
    wo = lathe([(0.0001, 0.0), (0.95, 0.0)], water, 80); wo.scale = (a, b, 1); wo.location = (0, 0, 0.45)
    im = mat("ice", (0.50, 0.74, 0.82), 0.10, bump=(8, 0.22), noise_col=((0.82, 0.94, 0.97), 6))
    im.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.35
    g = np.random.default_rng(12); hit = V(0.05, 0.02)
    ra = np.sqrt(g.uniform(0, 1, 30)); an = g.uniform(0, 2 * pi, 30)
    pts = np.r_[np.c_[ra * cos_(an) * a, ra * np.sin(an) * b], hit + g.normal(0, 0.10, (26, 2))]
    far = np.array([(9, 0), (-9, 0), (0, 9), (0, -9)]); vo = Voronoi(np.r_[pts, far])
    pcs = []
    TH = 0.0254
    import cv2
    ell = np.array([(0.945 * a * cos(q), 0.945 * b * sin(q)) for q in np.linspace(0, 2 * pi, 90, endpoint=False)], np.float32)
    for i, p in enumerate(pts):
        rg = vo.regions[vo.point_region[i]]
        if -1 in rg or not rg: continue
        poly = vo.vertices[rg].astype(np.float32); poly = cv2.convexHull(np.clip(poly, -5, 5).astype(np.float32))[:, 0]
        ok, q = cv2.intersectConvexConvex(poly, ell)
        if q is None or len(q) < 3: continue
        q = q[:, 0]; q = cv2.convexHull(q)[:, 0]; c = q.mean(0); q = c + (q - c) * 0.992; n = len(q)
        v = np.r_[np.c_[q - c, np.full(n, 0.0)], np.c_[q - c, np.full(n, -TH)]]
        me = bpy.data.meshes.new("pc"); f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(j, j + n, (j + 1) % n + n, (j + 1) % n) for j in range(n)]
        me.from_pydata([tuple(map(float, x)) for x in v], [], [tuple(reversed(x)) for x in f]); me.materials.append(im); o = link(bpy.data.objects.new("pc", me)); me.validate()
        bpy.context.view_layer.update()
        pcs.append((o, c, float(np.linalg.norm(c - hit)), g.normal(0, 1, 3)))
    whole = lathe([(0.0001, 0.0), (0.945, 0.0), (0.95, -TH)], im, 90); whole.scale = (a, b, 1); whole.location = (0, 0, 0.482)
    M = HeroMats()
    light("AREA", (1.0, -1.2, 1.7), (1.0, 0.76, 0.52), 13, 0.5, target=(0, 0, 0.45)); light("AREA", (-1.6, 0.6, 1.5), (0.5, 0.85, 1), 22, 0.6, target=(0, 0, 0.45))
    ob = {}
    tH = 69.30
    chips = points_obj(np.zeros((160, 3)), g.uniform(0.002, 0.008, 160), im); base = np.empty(160 * 36, np.float32); chips.data.vertices.foreach_get("co", base); base = base.reshape(160, 12, 3)
    cv = np.c_[g.normal(0, 0.55, 160), g.normal(0, 0.45, 160), g.uniform(0.6, 2.2, 160)]

    def up(t, u):
        T = t - tH
        # hand: raise, strike, rest, scoop
        z = 0.80 + 0.16 * ss(-0.75, -0.30, T) - 0.44 * ss(-0.20, 0.0, T) ** 2 + 0.03 * ss(0.0, 0.3, T) + 0.17 * ss(0.75, 1.45, T)
        w = V(hit[0] + 0.13 + 0.05 * ss(0.6, 1.4, T), hit[1] - 0.12, z + 0.06)
        cup = T > 0.42
        d = V(-0.55, 0.45, -0.62) if not cup else V(-0.80, 0.50, 0.02)
        e = w - (V(-0.42, 0.42, -0.62) if not cup else V(-0.35, 0.55, -0.42)) * 0.40
        v1 = sdf([("c", w - (w - e) * 0.12, e, 0.047, 0.066), ("c", e, e + V(0.10, -0.32, 0.22), 0.066, 0.085)], 0.0075, 0.02)
        v2 = sdf(hand_prims(w, d, V(0.2, 0.1, 1) if not cup else V(0.1, 0.1, -1), 1.05, thumb=1 if not cup else -1, curl=0.62 if cup else 0.2, spread=0.05, fist=not cup), 0.0042, 0.018)
        if not ob:
            ob["a"] = mesh_obj("a", *v1, M.sweater); ob["h"] = mesh_obj("h", *v2, M.skin)
        else:
            swap_mesh(ob["a"], *v1); swap_mesh(ob["h"], *v2)
        br = T >= 0
        whole.hide_render = br
        for o, c, r, n in pcs:
            o.hide_render = not br
            q = max(0, T - r * 0.12)
            am = math.exp(-(r / 0.20) ** 2)
            dip = -0.055 * am * ss(0, 0.12, q) + 0.010 * am * sin(q * 9) * math.exp(-q * 1.3) + 0.003 * sin(q * 5 + r * 9)
            ps = 0.09 * am * ss(0, 0.5, q)
            dr = (c - hit) / (r + 1e-3)
            o.location = (c[0] + dr[0] * ps, c[1] + dr[1] * ps * 0.7, 0.482 + dip)
            o.rotation_euler = (0.42 * n[0] * am * ss(0, 0.16, q) * (0.7 + 0.3 * cos(q * 7) * math.exp(-q)), 0.42 * n[1] * am * ss(0, 0.16, q), 0.15 * n[2] * am * ss(0, 0.4, q))
        q = max(T, 0)
        P = np.c_[hit[0] + cv[:, 0] * q, hit[1] + cv[:, 1] * q, 0.50 + cv[:, 2] * q - 4.9 * q * q]
        P[(P[:, 2] < 0.47) | (T <= 0)] = -50
        chips.data.vertices.foreach_set("co", (base + P[:, None]).astype(np.float32).ravel()); chips.data.update()
        k = ss(-0.05, 1.1, u)
        cam_set((lerp(-0.50, -0.28, k), lerp(-1.42, -1.12, k), lerp(1.72, 1.55, k)), (0.05, 0.04, 0.50), lerp(42, 40, k), focus=lerp(1.75, 1.45, k), fstop=2.4)
    return up


def cos_(x):
    return np.cos(x)


# ---------------------------------------------------------------- the door
@shot("DOOR", 72.0, 73.86, fog=0, exp=1.4)
def DOOR():
    reset()
    sky(horizon=(0.03, 0.07, 0.09), zenith=(0.004, 0.02, 0.035), moon=0, stars=0.6)
    wall = mat("wl", hexc("3C6470"), 0.6, noise_col=(hexc("2F5560"), 1.5)); trim = mat("tr", hexc("D9DAD2"), 0.5); dm = mat("dr", hexc("7E3324"), 0.45, coat=0.2); br_ = mat("br", hexc("C79B4B"), 0.25, metal=1)
    for i in range(23):
        z = 0.08 + i * 0.19
        for x0, x1 in ((-3.4, -0.62), (0.62, 3.4)):
            box(((x0 + x1) / 2, 0.02, z), ((x1 - x0) / 2, 0.035, 0.092), wall, 0.014, rot=(0.10, 0, 0))
        if z > 2.35: box((0, 0.02, z), (0.62, 0.035, 0.092), wall, 0.014, rot=(0.10, 0, 0))
    for x in (-0.60, 0.60): box((x, -0.03, 1.12), (0.07, 0.07, 1.14), trim, 0.015)
    box((0, -0.03, 2.28), (0.72, 0.085, 0.08), trim, 0.015)
    box((0, -0.55, -0.10), (1.1, 0.6, 0.09), mat("st", hexc("4A5153"), 0.8, bump=(20, 0.4)), 0.03); box((0, -3, -0.22), (9, 3.2, 0.05), mat("gr", hexc("2B3234"), 0.85, bump=(6, 0.8)), 0)
    H = empty("hinge"); H.location = (-0.53, 0.05, 0)
    box((0.53, 0, 1.09), (0.525, 0.03, 1.09), dm, 0.012, parent=H)
    for z, h_ in ((0.55, 0.36), (1.55, 0.44)):
        for x in (0.28, 0.78): box((x, -0.032, z), (0.17, 0.012, h_), dm, 0.012, parent=H)
    k_ = glow_ball((0.98, -0.075, 1.02), 0.035, (1, 1, 1), 1, H); k_.data.materials.clear(); k_.data.materials.append(br_)
    # warm room
    rm = mat("room", hexc("D9A56A"), 0.8)
    for c, h_ in (((0, 2.6, 1.3), (1.8, 0.05, 1.5)), ((-1.6, 1.3, 1.3), (0.05, 1.4, 1.5)), ((1.6, 1.3, 1.3), (0.05, 1.4, 1.5)), ((0, 1.3, 2.7), (1.8, 1.4, 0.05)), ((0, 1.3, -0.03), (1.8, 1.4, 0.05))): box(c, h_, rm, 0)
    glow_ball((0.35, 1.6, 2.05), 0.13, (1, 0.62, 0.28), 26); box((-0.7, 2.5, 1.45), (0.35, 0.04, 0.45), mat("pic", hexc("7A4A2A"), 0.6), 0.02)
    inn = light("POINT", (0.2, 1.3, 1.9), (1, 0.6, 0.28), 170, 0.25); sp = light("AREA", (0.1, 0.9, 1.5), (1, 0.58, 0.25), 90, 1.0, target=(0, -2.5, 0.9))
    light("AREA", (-3.2, -4.0, 3.4), (0.5, 0.8, 1.0), 95, 1.5, target=(0, -0.8, 1.2))
    M = HeroMats()
    F = figure(M, dict(shR=(0.19, 0.02, 1.38), elR=(0.27, 0.02, 1.12), wrR=(0.25, 0.02, 0.88)), barefoot=True, headR=rot_basis(0, 0.05), hh=0.0065, h=0.011, hands=False)
    # replace the arms so the right one can knock
    for o in list(F.children):
        if o.name.startswith("arm"): bpy.data.objects.remove(o)
    A = {}
    F.location = (0.04, -0.72, -0.01)
    sn = Specks(240, (1.6, 1.6, 1.6), 0.006, emat("s", (0.85, 0.95, 1), 0.7), (0.4, 0.1, -0.5), 7)
    br = Breath(9, 1.5, 0.11, 0.16)

    def up(t, u):
        T = t - 72.0
        kn = 0
        for a in (0.42, 0.70, 0.98): kn = max(kn, math.exp(-(((T - a) / 0.062) ** 2)))
        dn = ss(1.15, 1.5, T)
        w = V(0.17, lerp(0.38, 0.535, kn), 1.50); w = lerp(w, V(0.26, 0.10, 0.98), dn)
        e = lerp(V(0.27, 0.16, 1.22), V(0.29, -0.02, 1.13), dn)
        arms = [("c", V(0.19, 0.0, 1.38), e, 0.075, 0.058), ("c", e, w, 0.058, 0.046), ("c", V(-0.19, 0, 1.38), V(-0.27, -0.01, 1.11), 0.075, 0.058), ("c", V(-0.27, -0.01, 1.11), V(-0.25, 0.08, 0.87), 0.058, 0.046)]
        v1 = sdf(arms, 0.011, 0.025)
        v2 = sdf(hand_prims(w, w - e + V(0, 0.05, 0), V(0, -1, 0.3), 1.15, thumb=-1, fist=dn < 0.4, curl=0.3) + hand_prims(V(-0.25, 0.08, 0.87), V(0.02, 0.09, -0.24), V(0, 1, 0.3), 1.15, thumb=-1, curl=0.3), 0.0065, 0.018)
        if not A:
            A["a"] = mesh_obj("a", *v1, M.sweater); A["h"] = mesh_obj("h", *v2, M.skin); A["a"].parent = A["h"].parent = F
        else:
            swap_mesh(A["a"], *v1); swap_mesh(A["h"], *v2)
        op = ss(1.22, 1.95, T)
        H.rotation_euler = (0, 0, 1.75 * op)
        inn.data.energy = 170; sp.data.energy = 200 * op
        br.update(t, (0.10, -0.42, 1.55), (0.2, -0.1, 0.3)); sn.update(t, (0, -1.8, 1.6))
        k = ss(-0.1, 1.1, u)
        cam_set((lerp(1.25, 0.75, k), lerp(-3.5, -3.05, k), lerp(1.65, 1.60, k)), (lerp(0.05, 0.0, k), 0, lerp(1.28, 1.30, k)), 44)
    return up


# ---------------------------------------------------------------- body model
def ghost(col, s=1.0, body=0.10, p=2.2):
    """see-through shell with a bright rim"""
    m = bpy.data.materials.new("ghost"); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear()
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.5
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = p; L.new(lw.outputs["Facing"], pw.inputs[0])
    ma = N.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = s; ma.inputs[2].default_value = body * s; L.new(pw.outputs[0], ma.inputs[0])
    e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = (*col, 1); L.new(ma.outputs[0], e.inputs[1])
    t = N.new("ShaderNodeBsdfTransparent"); t.inputs[0].default_value = (0.72, 0.86, 0.88, 1)
    g = N.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value = 0.2
    mg = N.new("ShaderNodeMixShader"); mg.inputs[0].default_value = 0.10; L.new(t.outputs[0], mg.inputs[1]); L.new(g.outputs[0], mg.inputs[2])
    a = N.new("ShaderNodeAddShader"); L.new(e.outputs[0], a.inputs[0]); L.new(mg.outputs[0], a.inputs[1])
    o = N.new("ShaderNodeOutputMaterial"); L.new(a.outputs[0], o.inputs[0])
    return m


def body_scene():
    sky(horizon=(0.006, 0.030, 0.040), zenith=(0.002, 0.010, 0.016), moon=0, stars=0, neb=0.5)
    g = ghost((0.10, 0.62, 0.72), 1.5, 0.05)
    P = [("s", V(0, 0, 1.14), V(0.165, 0.115, 0.25)), ("c", V(-0.165, 0, 1.38), V(0.165, 0, 1.38), 0.075, 0.075), ("s", V(0, 0.005, 1.26), V(0.18, 0.12, 0.17)), ("s", V(0, 0, 0.94), V(0.155, 0.115, 0.12)), ("c", V(0, 0, 1.4), V(0, 0.01, 1.52), 0.062, 0.056),
         ("s", V(0, 0.01, 1.665), V(0.098, 0.115, 0.128)), ("s", V(0, 0.035, 1.585), V(0.072, 0.078, 0.070))]
    for s_ in (1, -1):
        P += [("c", V(s_ * 0.20, 0, 1.36), V(s_ * 0.31, -0.01, 1.10), 0.066, 0.048), ("c", V(s_ * 0.31, -0.01, 1.10), V(s_ * 0.38, 0.05, 0.87), 0.048, 0.034), ("s", V(s_ * 0.405, 0.07, 0.79), V(0.032, 0.045, 0.075)),
              ("c", V(s_ * 0.09, 0, 0.88), V(s_ * 0.115, 0.01, 0.49), 0.092, 0.062), ("c", V(s_ * 0.115, 0.01, 0.49), V(s_ * 0.13, -0.01, 0.09), 0.062, 0.038), ("c", V(s_ * 0.13, -0.02, 0.05), V(s_ * 0.145, 0.15, 0.03), 0.042, 0.032)]
    b = sobj("body", P, g, 0.010, 0.05)
    cm = puff_mat(); cm.node_tree.nodes["S"].outputs[0].default_value = 1.1
    for n_ in cm.node_tree.nodes:
        if n_.type == "EMISSION": n_.inputs[0].default_value = (1.0, 0.33, 0.07, 1)
    core = sobj("core", [("s", V(0, 0.01, 1.20), V(0.115, 0.075, 0.20)), ("c", V(0, 0, 1.3), V(0, 0.01, 1.55), 0.05, 0.035), ("s", V(0, 0.01, 1.68), V(0.062, 0.075, 0.075))], cm, 0.010, 0.07)
    heart = sobj("heart", [("s", V(0.028, 0.035, 1.285), V(0.040, 0.034, 0.045)), ("s", V(0.052, 0.040, 1.300), V(0.028, 0.026, 0.030)), ("c", V(0.035, 0.04, 1.27), V(0.052, 0.045, 1.225), 0.034, 0.012)], emat("ht", (1.0, 0.20, 0.07), 5), 0.004, 0.02)
    dk = mat("plat", hexc("0C2027"), 0.25, coat=0.5)
    lathe([(0.62, -0.10), (0.62, -0.02), (0.60, 0.0), (0.0001, 0.0)][::1], dk, 96)
    tube([(0.61 * cos(a), 0.61 * sin(a), 0.0) for a in np.linspace(0, 2 * pi, 120)], 0.007, emat("rg", (0.1, 0.7, 0.8), 3), 8)
    fl = box((0, 0, -0.16), (8, 8, 0.05), mat("fl", (0.006, 0.022, 0.028), 0.22), 0)
    light("AREA", (-2, -2.5, 3), (0.5, 0.9, 1), 60, 1.4, target=(0, 0, 1)); light("AREA", (2, 2.4, 2.4), (1, 0.55, 0.25), 70, 1.2, target=(0, 0, 1))
    return b, core, heart


@shot("BODY", 73.86, 77.22, fog=0, exp=1.35, bloom=0.13)
def BODY():
    reset()
    b, core, heart = body_scene()
    # thermometer
    R = empty("th"); R.scale = (0.72,) * 3
    glass = mat("gl", (0.9, 0.97, 1), 0.03, spec=0.8); g_ = glass.node_tree.nodes["Principled BSDF"]; g_.inputs["Transmission Weight"].default_value = 1; g_.inputs["IOR"].default_value = 1.12
    c = emat("fl", (1, 0.3, 0.08), 1.6); wh = mat("wh", (0.85, 0.9, 0.9), 0.4, emit=(0.6, 0.8, 0.85), es=0.3)
    lathe([(0.0001, -0.20)] + [(0.15 * cos(a), 0.15 * sin(a) - 0.05) for a in np.linspace(-1.4, 1.0, 14)] + [(0.065, 0.12), (0.065, 1.45), (0.0001, 1.52)], glass, 48).parent = R
    lathe([(0.0001, -0.155)] + [(0.105 * cos(a), 0.105 * sin(a) - 0.05) for a in np.linspace(-1.4, 1.2, 14)] + [(0.0001, 0.06)], c, 40).parent = R
    col = lathe([(0.0001, 0), (0.034, 0), (0.034, 1), (0.0001, 1)], c, 24); col.parent = R
    for i in range(12): box((0.115, 0, 0.25 + i * 0.105), (0.05 if i % 3 == 0 else 0.028, 0.005, 0.005), wh, 0.002, parent=R)
    mk = box((0, 0, 0.62), (0.20, 0.006, 0.006), emat("mk", GOLD, 3), 0.003, parent=R)
    sc = tube([(0.0, 0, 0)] * 2 + [(0.01, 0, 0)], 0.001, wh, 4)

    def up(t, u):
        T = t - 73.86
        k = ss(1.1, 2.9, T)
        col.scale = (1, 1, lerp(1.22, 0.52, k))
        cc = lerp(np.array((1, 0.30, 0.08)), np.array((0.10, 0.55, 1.0)), k)
        c.node_tree.nodes["E"].inputs[0].default_value = (*cc, 1)
        be = 1 + 0.06 * max(0, sin(t * 7)) ** 3
        heart.location = (0.035 * (1 - be), 0.035 * (1 - be), 1.28 * (1 - be)); heart.scale = (be,) * 3
        a = lerp(-0.55, 0.0, ss(-0.05, 1.1, u)); r = lerp(4.6, 4.0, u)
        cam = V(r * sin(a), -r * cos(a), 1.35)
        cam_set(cam, (0.14, 0, lerp(0.98, 1.0, u)), 38)
        R.matrix_world = Matrix.Translation((0.62 * cos(a), 0.62 * sin(a) - 0.1, 0.72)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Scale(0.72 * ss(0.05, 0.6, T) + 1e-4, 4)
        # body is modelled facing +Y, turn it to camera
        for o in (b, core): o.matrix_world = Matrix.Rotation(pi, 4, "Z")
        heart.matrix_world = Matrix.Rotation(pi, 4, "Z") @ Matrix.Translation(heart.location) @ Matrix.Scale(be, 4)
    return up


@shot("BODY2", 77.22, 79.95, fog=0, exp=1.35, bloom=0.14)
def BODY2():
    reset()
    b, core, heart = body_scene()
    cold = Specks(420, (0.8, 0.8, 0.8), 0.0035, emat("cd", (0.3, 0.8, 1.0), 1.6), (0.25, 0.1, -0.12), 5)
    rings = [tube([(cos(a), sin(a) * 0.72, 0) for a in np.linspace(0, 2 * pi, 100)], 0.006, ghost((1, 0.45, 0.14), 1.2, 0.6), 8) for _ in range(3)]

    def up(t, u):
        T = t - 77.22
        be = 1 + 0.09 * max(0, sin(t * 6.3)) ** 3
        for o in (b, core): o.matrix_world = Matrix.Rotation(pi, 4, "Z")
        heart.matrix_world = Matrix.Rotation(pi, 4, "Z") @ Matrix.Translation(Vector((0.035, 0.035, 1.28)) * (1 - be)) @ Matrix.Scale(be, 4)
        set_e(heart.data.materials[0], 4 + 5 * (be - 1) / 0.09)
        for i, r in enumerate(rings):
            q = (T * 0.55 + i / 3) % 1.0
            r.matrix_world = Matrix.Translation((0, 0, 0.95 + 0.62 * q)) @ Matrix.Diagonal((0.30 + 0.03 * sin(q * pi), 0.30, 1, 1))
        cold.update(t, (0, 0, 1.25))
        a = lerp(0.35, -0.25, ss(-0.1, 1.1, u)); r = lerp(2.5, 2.0, u)
        cam_set((r * sin(a), -r * cos(a), lerp(1.45, 1.36, u)), (0, 0, lerp(1.24, 1.28, u)), 40, focus=r - 0.1, fstop=2.8)
    return up


@shot("LAB", 79.95, 82.35, fog=0, exp=1.35)
def LAB():
    reset()
    sky(horizon=(0.020, 0.055, 0.065), zenith=(0.010, 0.030, 0.038), moon=0, stars=0)
    fl = mat("fl", hexc("24474F"), 0.18, coat=0.3); wl = mat("wl", hexc("2A5560"), 0.55); st = mat("st", hexc("9FB2B5"), 0.25, metal=0.9); wh = mat("wh", hexc("D7E0E0"), 0.4)
    for i in range(-5, 6):
        for j in range(-3, 6): box((i * 0.7, j * 0.7, -0.03), (0.345, 0.345, 0.03), fl, 0.01)
    box((0, 3.2, 2), (5, 0.05, 2.3), wl, 0)
    for i in range(-4, 5): box((i * 0.9, 3.13, 2), (0.42, 0.02, 2.2), wl, 0.015)
    gl = mat("gl", (0.9, 0.98, 1), 0.02, spec=0.6); g = gl.node_tree.nodes["Principled BSDF"]; g.inputs["Transmission Weight"].default_value = 1; g.inputs["IOR"].default_value = 1.05
    bpy.context.scene.cycles.max_bounces = 8; bpy.context.scene.cycles.transmission_bounces = 8
    lathe([(0.86, 0.0), (0.86, 0.10), (0.78, 0.12), (0.0001, 0.12)], st, 96)
    tube([(0.79 * cos(a), 0.79 * sin(a), 1.13) for a in np.linspace(0, 2 * pi, 120)], 0.022, st, 12)
    wm = mat("wm", (0.55, 0.93, 0.98), 0.02); w = wm.node_tree.nodes["Principled BSDF"]; w.inputs["Transmission Weight"].default_value = 0.9; w.inputs["IOR"].default_value = 1.12
    n = 60; rr = np.linspace(0.001, 0.77, n)
    wt = lathe([(0.0001, 0.13), (0.77, 0.13), (0.77, 0.98)] + [(r, 0.98) for r in rr[::-1][1:]], wm, 96)
    for a_ in (0.6, 2.6, 4.6):
        q_ = light("POINT", (0.55 * cos(a_), 0.55 * sin(a_), 0.45), (0.25, 0.85, 1.0), 16, 0.12); q_.visible_transmission = q_.visible_glossy = False
    b = Bust(h=0.010, hh=0.006); b.root.location = (0, 0, 0.98)
    b.arm(1, (0.36, 0.10, 0.0), (0.44, 0.34, 0.12), up=(0, 0, 1), spread=0.2); b.arm(-1, (-0.36, 0.10, 0.0), (-0.44, 0.34, 0.12), up=(0, 0, 1), spread=0.2)
    M = b.M
    sobj("lg", [("c", V(0, 0, 0.72), V(-0.10, 0.18, 0.40), 0.13, 0.085), ("c", V(0, 0, 0.72), V(0.10, 0.18, 0.40), 0.13, 0.085), ("c", V(-0.1, 0.18, 0.40), V(-0.1, 0.0, 0.18), 0.08, 0.05), ("c", V(0.1, 0.18, 0.40), V(0.1, 0.0, 0.18), 0.08, 0.05)], M.jeans, 0.012, 0.04)
    im = mat("ice", (0.75, 0.93, 1.0), 0.08, spec=0.8); im.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.6
    gg = np.random.default_rng(3); ices = []
    while len(ices) < 34:
        r, a = 0.70 * math.sqrt(gg.uniform()), gg.uniform(0, 6.28); p = (r * cos(a), r * sin(a))
        if abs(p[0]) < 0.30 and abs(p[1]) < 0.22: continue
        s = gg.uniform(0.028, 0.05); ices.append((box((*p, 0.985), (s, s * 0.9, s * 0.7), im, s * 0.3, rot=tuple(gg.uniform(-0.4, 0.4, 2)) + (gg.uniform(0, 6),)), gg.uniform(0, 6)))
    # monitor with a heartbeat trace
    box((1.18, 1.35, 1.62), (0.46, 0.05, 0.34), mat("mon", hexc("11181B"), 0.35), 0.04); box((1.18, 1.295, 1.62), (0.41, 0.004, 0.29), emat("scr", (0.01, 0.07, 0.085), 1), 0.01); tube([(1.18, 1.4, 0), (1.18, 1.4, 1.4)], 0.03, st)
    q = np.linspace(-0.38, 0.38, 240)
    tr = tube(np.c_[1.18 + q, np.full(240, 1.286), np.full(240, 1.62)], 0.006, emat("ecg", (1.0, 0.48, 0.16), 5), 6); co = np.empty(240 * 6 * 3, np.float32); tr.data.vertices.foreach_get("co", co); co = co.reshape(240, 6, 3)
    # overhead lamp
    lathe([(0.0001, 0.12), (0.30, 0.10), (0.42, 0.0), (0.40, -0.02), (0.0001, 0.0)], wh, 64).location = (-0.5, 0.7, 2.75); lathe([(0.36, -0.025), (0.0001, -0.024)], emat("lp", (0.9, 0.97, 1), 7), 48).location = (-0.5, 0.7, 2.75)
    light("AREA", (-0.5, 0.7, 2.7), (0.85, 0.96, 1.0), 95, 0.7, target=(0, 0, 0.9)); light("AREA", (2.6, -1.8, 2.0), (1, 0.62, 0.32), 40, 1.0, target=(0, 0, 0.9)); light("AREA", (-2.6, -2.2, 1.6), (0.3, 0.8, 0.95), 35, 1.2, target=(0, 0, 0.8))

    def up(t, u):
        T = t - 79.95
        for o, ph in ices: o.location.z = 0.985 + 0.007 * sin(t * 2 + ph)
        b.root.location.z = 0.96 + 0.006 * sin(t * 1.8)
        ph = (q * 2.2 - t * 1.1) % 1.0
        y = 0.16 * np.exp(-(((ph - 0.5) / 0.018) ** 2)) - 0.07 * np.exp(-(((ph - 0.545) / 0.02) ** 2)) + 0.025 * np.exp(-(((ph - 0.7) / 0.05) ** 2))
        c2 = co.copy(); c2[:, :, 2] += y[:, None]; tr.data.vertices.foreach_set("co", c2.astype(np.float32).ravel()); tr.data.update()
        a = lerp(-0.42, 0.02, ss(-0.1, 1.1, u)); r = lerp(4.1, 3.5, u)
        cam_set((r * sin(a), -r * cos(a), 1.85), (0.22, 0.2, lerp(1.10, 1.14, u)), 44)
    return up


# ---------------------------------------------------------------- insulation
@shot("LAYER", 82.35, 85.02, fog=0, exp=1.3, bloom=0.12)
def LAYER():
    reset()
    sky(horizon=(0.010, 0.045, 0.055), zenith=(0.003, 0.014, 0.020), moon=0, stars=0, neb=0.5)
    n = 170
    ax = np.linspace(-1.25, 1.25, n); XX, YY = np.meshgrid(ax, ax, indexing="ij")
    dome = -0.10 * (XX**2 + YY**2)
    w = lambda s, a, f=1.4: a * fbm(XX, YY, s, 4, f)
    skin = mat("sk", (0.62, 0.36, 0.26), 0.45, sss=0.1, bump=(26, 0.35)); derm = mat("dm", (0.62, 0.24, 0.18), 0.5, bump=(20, 0.4))
    fat = mat("fat", (0.90, 0.46, 0.07), 0.32, emit=(1.0, 0.38, 0.03), es=0.2, coat=0.35, noise_col=((1.0, 0.62, 0.14), 5)); mus = mat("mu", (0.42, 0.05, 0.04), 0.42, coat=0.3, bump=(9, 0.6)); core = mat("co", (1, 0.25, 0.06), 0.5, emit=(1, 0.22, 0.04), es=1.3)
    L0 = dome; L1 = dome - 0.07 + w(1, 0.006); L2 = dome - 0.15 + w(2, 0.02); L3 = dome - 0.92 + w(3, 0.05); L4 = dome - 1.32 + w(4, 0.03); L5 = dome * 0 - 1.75
    def slab(a, b, m):
        N_ = n * n
        v = [np.stack([XX, YY, a], -1).reshape(-1, 3), np.stack([XX, YY, b], -1).reshape(-1, 3)]
        i = (np.arange(n - 1)[:, None] * n + np.arange(n - 1)).ravel()
        f = [np.stack([i, i + n, i + n + 1, i + 1], 1), np.stack([i, i + 1, i + n + 1, i + n], 1) + N_]
        for e, fl in ((np.arange(n) * n, 1), (np.arange(n) * n + n - 1, 0), (np.arange(n), 0), (np.arange(n) + (n - 1) * n, 1)):
            q = np.stack([e[:-1], e[:-1] + N_, e[1:] + N_, e[1:]], 1); f.append(q if fl else q[:, ::-1])
        o = mesh_obj("slab", np.concatenate(v), np.concatenate(f), m, smooth=False)
        return o
    S = [slab(L0, L1, skin), slab(L1, L2, derm), slab(L2, L3, fat), slab(L3, L4, mus), slab(L4, np.full_like(L4, -1.75), core)]
    # fat cells
    g = np.random.default_rng(4); P = np.c_[g.uniform(-1.22, 1.22, 420), np.full(420, -1.25), g.uniform(-0.98, -0.26, 420)]; P[:, 2] -= 0.10 * (P[:, 0] ** 2 + 1.56) - 0.12
    P2 = np.c_[np.full(420, 1.25), g.uniform(-1.22, 1.22, 420), P[:, 2]]
    Q = np.r_[P, P2]
    cells = []
    for p in Q[::4]:
        r = g.uniform(0.045, 0.085); o = lathe([(0.0001, -1)] + [(cos(a), sin(a)) for a in np.linspace(-pi / 2, pi / 2, 12)[1:-1]] + [(0.0001, 1)], fat, 20); o.scale = (r, r, r); o.location = p; o.parent = S[2]; cells.append(o)
    cold = Specks(520, (1.6, 1.6, 0.9), 0.010, emat("cd", (0.25, 0.75, 1.0), 2.2), (0.1, 0.05, -0.55), 5)
    light("AREA", (-3, -3.5, 3), (0.5, 0.85, 1.0), 190, 1.6, target=(0, 0, -0.5)); light("AREA", (3.4, -2, 1.0), (1, 0.62, 0.3), 120, 1.4, target=(0, 0, -0.7))

    def up(t, u):
        T = t - 82.35
        e = ss(0.2, 1.5, T)
        for o, z in zip(S, (0.42, 0.34, 0.0, -0.10, -0.18)): o.location = (0, 0, z * e)
        set_e(fat, 0.10 + 0.30 * ss(0.8, 1.7, T) + 0.05 * sin(t * 4))
        cold.update(t, (0, 0, 1.15 + 0.42 * e))
        a = lerp(0.95, 0.42, ss(-0.1, 1.1, u)); r = lerp(7.2, 6.4, u)
        cam_set((r * sin(a), -r * cos(a), lerp(2.5, 1.9, u)), (0, 0, lerp(-0.55, -0.50, u)), 42)
    return up


@shot("SEAL", 85.02, 86.94, fog=0, exp=1.0, bloom=0.10)
def SEAL():
    reset()
    sky(horizon=(0.003, 0.018, 0.024), zenith=(0.008, 0.045, 0.056), moon=0, stars=0)
    P = [("s", V(0, 0, 0), V(0.34, 0.78, 0.33)), ("s", V(0, 0.42, 0.03), V(0.28, 0.50, 0.27)), ("c", V(0, 0.72, 0.08), V(0, 1.06, 0.16), 0.20, 0.165), ("s", V(0, 1.12, 0.18), V(0.165, 0.18, 0.155)), ("s", V(0, 1.27, 0.14), V(0.085, 0.085, 0.068)), ("c", V(0, -0.5, 0), V(0, -1.15, 0.0), 0.22, 0.08)]
    fl = lambda s_: [("c", V(s_ * 0.24, 0.42, -0.12), V(s_ * 0.52, 0.20, -0.26), 0.075, 0.035, {"k": 0.07}), ("c", V(s_ * 0.50, 0.22, -0.25), V(s_ * 0.58, 0.02, -0.28), 0.045, 0.02, {"k": 0.05}), ("c", V(s_ * 0.03, -1.12, 0), V(s_ * 0.20, -1.42, 0.0), 0.07, 0.03, {"k": 0.05})]
    skin = mat("ss", hexc("5C6A70"), 0.22, coat=0.6, noise_col=(hexc("2A3338"), 5))
    S = empty("seal")
    sh = sobj("shell", P + fl(1) + fl(-1), ghost((0.22, 0.70, 0.82), 0.75, 0.02, 2.0), 0.015, 0.12); sh.parent = S
    # solid head and tail, gold layer inside the see-through middle
    for s_ in (1, -1):
        for j in range(5):
            tube([(s_ * 0.045, 1.33, 0.12 - j * 0.006), (s_ * 0.13, 1.36, 0.10 - j * 0.022), (s_ * 0.21, 1.33, 0.06 - j * 0.035)], [0.0035, 0.0028, 0.001], mat("wk", (0.8, 0.9, 0.92), 0.3, emit=(0.6, 0.9, 1), es=0.5), 5).parent = S
    for s_ in (1, -1):
        e = glow_ball((s_ * 0.098, 1.215, 0.225), 0.030, (0, 0, 0), 0); e.data.materials.clear(); e.data.materials.append(mat("e", (0.004, 0.004, 0.005), 0.03, coat=1)); e.parent = S
    n_ = glow_ball((0, 1.345, 0.165), 0.026, (0, 0, 0), 0); n_.data.materials.clear(); n_.data.materials.append(mat("n", (0.01, 0.01, 0.012), 0.2)); n_.parent = S
    q = lambda k: [(p[0], p[1], p[2] * k) if p[0] == "s" else ("c", p[1], p[2], p[3] * k, p[4] * k) for p in P]
    cm = puff_mat(); cm.node_tree.nodes['S'].outputs[0].default_value = 0.16
    for n__ in cm.node_tree.nodes:
        if n__.type == 'EMISSION': n__.inputs[0].default_value = (1.0, 0.22, 0.05, 1)
    gold = sobj("fat", q(0.86), ghost((1.0, 0.33, 0.02), 0.42, 0.10, 1.3), 0.017, 0.12); gold.parent = S
    core = sobj("core", q(0.50), cm, 0.017, 0.12); core.parent = S
    pl = Specks(420, (2.4, 2.4, 2.4), 0.007, emat("pl", (0.5, 0.9, 1), 0.8), (0.1, -0.5, 0.05), 2)
    rays = [beam(6, 0.1, 0.7, (0.3, 0.8, 0.9), 0.16, 1.3) for _ in range(5)]
    light("AREA", (0.5, 0.5, 3.0), (0.6, 0.93, 1.0), 150, 1.0, target=(0, 0.3, 0)); light("AREA", (2.6, -0.5, -0.5), (1, 0.6, 0.3), 30, 1.0, target=(0, 0.3, 0))

    def up(t, u):
        T = t - 85.02
        S.matrix_world = Matrix.Translation((0, -0.35 + 0.35 * u, 0.05 * sin(t * 1.8))) @ Matrix.Rotation(0.10 * sin(t * 1.8 - 0.6), 4, "X") @ Matrix.Rotation(0.12 * sin(t * 1.3), 4, "Y")
        pl.update(t, (0, 0, 0))
        for i, r in enumerate(rays): aim_beam(r, (-1.6 + i * 0.8, 0.8 + 0.3 * i, 3.2), (-2.2 + i * 0.8 + 0.1 * sin(t + i), 0.3, -3))
        a = lerp(0.85, 0.42, ss(-0.1, 1.1, u)); r = lerp(4.7, 4.2, u)
        # look from the front quarter so the long body fits a tall frame
        cam_set((r * sin(a), r * cos(a) + 0.2, lerp(0.5, 0.7, u)), (0, 0.12, 0.02), 42)
    return up


# ---------------------------------------------------------------- ending
@shot("DAWN", 92.85, 96.20, fog=0.0022, fogcol=(0.11, 0.095, 0.10), exp=1.2)
def DAWN():
    reset()
    bg = sky(horizon=(0.17, 0.115, 0.105), zenith=(0.010, 0.050, 0.075), moon_dir=(0.0, 1, 0.02), moon=1.3, moon_disc=False, stars=0.4, glow=(0.70, 0.27, 0.10), clouds=1.0)
    sea = Sea(amp=0.10, seed=121, bump=0.22, lmin=0.8, deep=(0.004, 0.030, 0.040), crest=(0.02, 0.10, 0.12), foam=False)
    P = [(-1.05, 3.2), (0.95, 4.3), (-0.35, 6.3), (1.6, 8.0)]
    gl = mat("lg", (1.0, 0.72, 0.4), 0.3, emit=(1, 0.42, 0.12), es=1.7); wd = mat("wd", hexc("3A2A1E"), 0.6)
    B = []
    for x, y in P:
        R = empty("lan")
        lathe([(0.0001, 0.06), (0.095, 0.06), (0.115, 0.10), (0.115, 0.30), (0.095, 0.34), (0.0001, 0.34)], gl, 40).parent = R
        lathe([(0.0001, 0.0), (0.17, 0.0), (0.18, 0.03), (0.17, 0.06), (0.0001, 0.06)], wd, 40).parent = R
        l = light("POINT", (0, 0, 0.5), (1, 0.55, 0.22), 16, 0.12, parent=R); B.append((R, l, x, y))

    def up(t, u):
        T = t - 92.85
        sea.update(t * 0.7)
        for i, (R, l, x, y) in enumerate(B):
            yy = y + 0.16 * T * (1 + 0.2 * i); xx = x + 0.05 * sin(T + i)
            n = sea.normal(xx, yy, t * 0.7, 0.6)
            R.matrix_world = Matrix.Translation((xx, yy, sea.h(xx, yy, t * 0.7) - 0.02)) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4()
            l.data.energy = 16 * (1 + 0.12 * sin(t * 6 + i * 2))
        cam_set((lerp(0.25, -0.05, u), lerp(-2.4, -1.7, u), lerp(1.15, 1.55, ss(0, 1, u))), (0.15, 8, lerp(1.0, 0.9, u)), 48)
    return up


@shot("SWIM", 98.0, 100.80, fog=0, exp=1.2, bloom=0.05)
def SWIM():
    reset()
    sky(horizon=(0.20, 0.32, 0.36), zenith=(0.10, 0.20, 0.25), moon=0, stars=0)
    x = np.linspace(-9, 9, 260); y = np.linspace(-14, 16, 420)
    fm = bpy.data.materials.new("floor"); fm.use_nodes = True
    nt = fm.node_tree; N, L = nt.nodes, nt.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.6
    geo = N.new("ShaderNodeNewGeometry"); bk = N.new("ShaderNodeTexBrick"); bk.offset = 0; bk.inputs["Color1"].default_value = (0.10, 0.52, 0.60, 1); bk.inputs["Color2"].default_value = (0.08, 0.46, 0.55, 1); bk.inputs["Mortar"].default_value = (0.03, 0.26, 0.33, 1)
    bk.inputs["Scale"].default_value = 1; bk.inputs["Brick Width"].default_value = 0.30; bk.inputs["Row Height"].default_value = 0.30; bk.inputs["Mortar Size"].default_value = 0.012
    L.new(geo.outputs["Position"], bk.inputs["Vector"]); L.new(bk.outputs["Color"], b.inputs["Base Color"])
    vo = N.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "4D"; vo.feature = "F1"; vo.inputs["Scale"].default_value = 1.5; L.new(geo.outputs["Position"], vo.inputs["Vector"])
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 5; L.new(vo.outputs["Distance"], pw.inputs[0]); ml = N.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 1.1; L.new(pw.outputs[0], ml.inputs[0]); b.inputs["Emission Color"].default_value = (0.45, 0.95, 1.0, 1); L.new(ml.outputs[0], b.inputs["Emission Strength"])
    grid_mesh("fl", np.array([-9, 9.0]), np.array([-14, 16.0]), np.full((2, 2), -1.5), fm)
    dk = mat("ln", hexc("0B2C3C"), 0.6)
    wm = bpy.data.materials.new("wm"); wm.use_nodes = True; n2 = wm.node_tree; n2.nodes.clear()
    tb = n2.nodes.new("ShaderNodeBsdfTransparent"); tb.inputs[0].default_value = (0.72, 0.95, 0.98, 1); gs = n2.nodes.new("ShaderNodeBsdfGlossy"); gs.inputs["Roughness"].default_value = 0.05
    fr = n2.nodes.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.5; mxs = n2.nodes.new("ShaderNodeMixShader"); ou = n2.nodes.new("ShaderNodeOutputMaterial")
    n2.links.new(fr.outputs[0], mxs.inputs[0]); n2.links.new(tb.outputs[0], mxs.inputs[1]); n2.links.new(gs.outputs[0], mxs.inputs[2]); n2.links.new(mxs.outputs[0], ou.inputs[0])
    wt = grid_mesh("w", x, y, np.zeros((260, 420)), wm); wt.visible_shadow = False
    XX, YY = np.meshgrid(x, y, indexing="ij"); wco = np.stack([XX, YY, XX * 0], -1)
    LW = 1.5
    r_, w_ = mat("r", hexc("E2582A"), 0.4), mat("w_", hexc("E9EEEE"), 0.4)
    for i in range(-3, 4):
        box((i * LW, 0, -1.49), (0.10, 14, 0.008), dk, 0)
    for i in range(-3, 5):
        X_ = (i - 0.5) * LW; ys = np.arange(-12, 14, 0.13)
        for k, m in ((0, r_), (1, w_)):
            sel = ys[(np.arange(len(ys)) // 5) % 2 == k]; points_obj(np.c_[np.full(len(sel), X_), sel, np.full(len(sel), 0.02)], 0.055, m)
    M = HeroMats(False)
    lying_P = [("s", V(0, -0.10, 0), V(0.175, 0.27, 0.105)), ("c", V(-0.165, 0.12, 0), V(0.165, 0.12, 0), 0.075, 0.075), ("s", V(0, -0.42, 0), V(0.15, 0.15, 0.11)), ("c", V(0, 0.15, 0.02), V(0, 0.27, 0.04), 0.06, 0.055)]
    tops = [mat("t%d" % i, hexc(c), 0.5) for i, c in enumerate(("1B2F4D", "7E2A22", "20505C", "3A3A44"))]; caps = [mat("c%d" % i, hexc(c), 0.35, coat=0.3) for i, c in enumerate(("F0B23A", "E8EEF0", "E2582A", "2C8FA3", "F0F0F0"))]
    body = [sobj("b", lying_P, m, 0.014, 0.06) for m in tops]; legm = [sobj("l", [("c", V(0, 0, 0), V(0, -0.42, 0), 0.085, 0.06), ("c", V(0, -0.42, 0), V(0.0, -0.80, 0.0), 0.058, 0.038), ("c", V(0, -0.80, 0), V(0, -0.96, -0.02), 0.038, 0.022)], M.skin, 0.013, 0.02)]
    head = [sobj("h", [("s", V(0, 0.36, 0.05), V(0.095, 0.115, 0.095))], m, 0.011, 0.02) for m in caps]
    arm = sobj("a", [("c", V(0, 0, 0), V(0.03, 0.28, 0), 0.052, 0.042), ("c", V(0.03, 0.28, 0), V(0, 0.54, 0), 0.042, 0.030), ("s", V(0, 0.61, 0), V(0.040, 0.08, 0.016))], M.skin, 0.010, 0.02)
    g = np.random.default_rng(8); SW = []
    for l in range(-2, 3):
        for k in range(3):
            y0 = (0.0 if (l == 0 and k == 1) else g.uniform(-1, 1)) + (k - 1) * 5.0
            R = empty("s"); src = [body[(l + k) % 4], head[(l * 2 + k) % 5]]
            for s in src: link(bpy.data.objects.new("i", s.data)).parent = R
            A = [link(bpy.data.objects.new("i", arm.data)) for _ in range(2)]; G = [link(bpy.data.objects.new("i", legm[0].data)) for _ in range(2)]
            for o in A + G: o.parent = R
            SW.append((R, A, G, l * LW, y0, g.uniform(0, 6.28) if not (l == 0 and k == 1) else 0.0, g.uniform(0.9, 1.1)))
    for o in body + head + legm + [arm]: o.hide_render = True
    _sun((0.4, 0.3, 1), 3.0, (1, 0.95, 0.86), 0.05)
    fo = [points_obj(g.normal(0, 1, (70, 3)) * V(0.13, 0.22, 0.02), g.uniform(0.006, 0.022, 70), mat("fo", (0.9, 0.97, 1), 0.4)) for _ in SW]

    def up(t, u):
        T = t - 98.0
        vo.inputs["W"].default_value = t * 0.9
        z = np.zeros_like(XX)
        for L_, d, a_ in ((2.3, (0.8, 0.6), 0.018), (1.3, (-0.5, 0.85), 0.012), (0.7, (0.2, -1), 0.007), (0.45, (0.9, -0.3), 0.004)): z += a_ * np.sin(2 * pi / L_ * (XX * d[0] + YY * d[1]) - math.sqrt(9.81 * 2 * pi / L_) * t)
        for (R, A, G, x_, y0, ph, v), f in zip(SW, fo):
            yy = y0 + 0.75 * T * v - 0.75 * 1.4
            R.location = (x_, yy, -0.03); R.rotation_euler = (0, 0.22 * sin(t * 4.4 * v + ph), 0)
            for s_, a in zip((1, -1), A):
                q = -(t * 4.4 * v + ph + (0 if s_ > 0 else pi))
                a.location = (s_ * 0.19, 0.12, 0.02); a.rotation_euler = (q, 0, -s_ * 0.10)
            for s_, a in zip((1, -1), G): a.location = (s_ * 0.085, -0.46, 0); a.rotation_euler = (0.16 * sin(t * 13 + ph + s_ * 1.5), 0, 0)
            f.location = (x_, yy - 1.35, 0.03); f.rotation_euler = (0, 0, t * 2 + ph)
            rr = np.hypot(XX - x_, (YY - yy) * 0.5); z += 0.03 * np.sin(rr * 16 - t * 9) * np.exp(-rr * 2.2)
        wco[..., 2] = z; wt.data.vertices.foreach_set("co", wco.astype(np.float32).ravel()); wt.data.update()
        h = lerp(9.5, 8.0, ss(0, 1, u))
        cam = bpy.context.scene.camera; cam.matrix_world = Matrix.Translation((0, 0.4, h)) @ Matrix.Rotation(lerp(0.20, 0.0, ss(0, 0.95, u)), 4, "Z"); cam.data.angle = radians(52); cam.data.dof.use_dof = False
    return up


@shot("LAST", 100.80, 103.25, fog=0.0075, exp=1.35)
def LAST():
    """same framing, one swimmer, black sea; ends on the first frame of the film"""
    f = shots1.H1()
    import gc
    b = [v for v in f.__closure__ if isinstance(v.cell_contents, Bust)][0].cell_contents
    sea = [v for v in f.__closure__ if isinstance(v.cell_contents, Sea)][0].cell_contents
    cam = bpy.context.scene.camera
    top = light("AREA", (0, -1, 7), (0.55, 0.85, 1.0), 0, 2.5, target=(0, 0, 0))

    def up(t, u):
        tt = t - 103.25
        f(tt, 0.0)
        end = cam.matrix_world.copy(); T = t - 100.80
        k = ss(0.85, 2.45, T)
        w = 1 - ss(1.3, 2.1, T)
        top.data.energy = 330 * (1 - ss(0.9, 2.2, T))
        if w > 0:
            for s_ in (1, -1):
                q = T * 4.4 + (0 if s_ > 0 else pi)
                e = V(s_ * 0.33, 0.14 + 0.14 * cos(q), 0.10 + 0.12 * sin(q)); wr = V(s_ * 0.28, 0.32 + 0.30 * cos(q), 0.08 + 0.18 * sin(q))
                if s_ > 0:
                    a = 0.42 * sin(tt * 7.5); e1 = V(0.33, 0.02, 0.30); w1 = e1 + V(0.05 + 0.22 * sin(a), 0.03, 0.27 * cos(a) + 0.02)
                else:
                    c_ = 0.05 * sin(tt * 3.1); e1 = V(-0.40, 0.10, c_); w1 = V(-0.50, 0.33, 0.03 - c_)
                b.arm(s_, lerp(e1, e, w), lerp(w1, wr, w), up=(0, 1, 0) if s_ > 0 and w < 0.5 else (0, 0, 1), spread=0.2)
        h = lerp(8.0, 6.2, ss(0, 1.4, T))
        # curved crane move from straight above to the opening frame
        p0 = Vector((0, 0.4, h)); p1 = end.translation
        pc = Vector((p1.x * 1.35, p1.y * 1.25, 5.6))
        pos = p0.lerp(pc, k).lerp(pc.lerp(p1, k), k)
        q0 = Matrix.Identity(3).to_quaternion(); q1 = end.to_quaternion()
        cam.matrix_world = Matrix.Translation(pos) @ q0.slerp(q1, ss(0.0, 1.0, k)).to_matrix().to_4x4()
        cam.data.angle = radians(lerp(52, 54, k))
    return up
