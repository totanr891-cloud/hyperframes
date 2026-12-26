from lib import *

SHOTS = {}
FPS = 24


def shot(name, t0, t1, step=1, **post):
    def d(fn):
        SHOTS[name] = dict(fn=fn, t0=t0, t1=t1, step=step, post=post)
        return fn
    return d


def moon_key(dirv=(0.5, 1, 0.5), p=0.5, col=(0.55, 0.8, 0.95)):
    return light("SUN", (0, 0, 10), col, p, 0.03, target=None) if False else _sun(dirv, p, col)


def _sun(dirv, p, col, size=0.04):
    d = bpy.data.lights.new("moon", "SUN")
    d.energy, d.color, d.angle = p, col, size
    o = link(bpy.data.objects.new("moon", d))
    o.rotation_euler = Vector(dirv).to_track_quat("Z", "Y").to_euler()
    return o


def lamp_beam(boat, length=70, r1=5, s=2.2, power=60000, spot=9):
    b = beam(length, 0.12, r1, (1, 0.60, 0.28), s)
    l = light("SPOT", (0, 0, 0), (1, 0.58, 0.25), power, 0.12, spot=spot, blend=0.7)
    l.parent = b
    return b, l


def aim_beam(b, src, tgt):
    q = (Vector(tgt) - Vector(src)).to_track_quat("-Z", "Y")
    b.matrix_world = Matrix.Translation(Vector(src)) @ q.to_matrix().to_4x4()


def boat_lamp(R):
    return R.matrix_world @ Vector((-0.15, 0, 3.45))


def wave_arm(bust, t, side=1, sp=7.5):
    a = 0.42 * sin(t * sp)
    e = V(side * 0.33, 0.02, 0.30)
    w = e + V(side * 0.05 + 0.22 * sin(a), 0.03, 0.27 * cos(a) + 0.02)
    d = w - e
    d /= np.linalg.norm(d)
    hd = d + V(0.25 * sin(t * sp - 0.7), 0, 0)
    bust.arm(side, e, w, hd, up=(0, 1, 0), spread=0.3, curl=0.06)
    s2 = -side
    q = 0.05 * sin(t * 3.1)
    bust.arm(s2, (s2 * 0.40, 0.10, 0.0 + q), (s2 * 0.50, 0.33, 0.03 - q), up=(0, 0, 1), spread=0.25)


def place_bust(b, sea, t, x=0, y=0, yaw=0.0, sub=0.10, k=0.5, tilt=0.12):
    z = sea.h(x, y, t)
    n = sea.normal(x, y, t, 0.8)
    q = Vector((0, 0, 1)).lerp(n, k).normalized()
    M = Vector((0, 0, 1)).rotation_difference(q).to_matrix().to_4x4()
    b.root.matrix_world = Matrix.Translation((x, y, z - sub + 0.03 * sin(t * 3.0))) @ M @ Matrix.Rotation(yaw, 4, "Z") @ Matrix.Rotation(tilt * sin(t * 1.7) * 0.5, 4, "Y")
    return z


MOON = (0.42, 1, 0.42)


def frame2(cam, a, b, w=0.5, dz=0.0, dist=10):
    """aim between two subjects (azimuth mix w), dz = slope of the view axis"""
    c = np.array(cam)
    f = lambda p: math.atan2(p[0] - c[0], p[1] - c[1])
    az = lerp(f(a), f(b), w)
    return (c[0] + dist * sin(az), c[1] + dist * cos(az), c[2] + dz * dist)


def h1_cam(u):
    a = lerp(-0.55, 0.42, u)
    r = lerp(4.9, 3.7, u)
    return (r * sin(a), -r * cos(a), lerp(1.9, 1.0, u)), a


@shot("H1", 0.0, 2.35, fog=0.0075, exp=1.35)
def H1():
    reset()
    sky(moon_dir=(-0.55, 1, 0.62), moon=1.0)
    sea = Sea(amp=0.30, seed=5)
    _sun((-0.55, 1, 0.62), 0.9, (0.5, 0.8, 1.0))
    b = Bust(hh=0.007, h=0.011)
    R, Ls, _, _ = trawler()
    bm, sp = lamp_beam(R, 95, 5.5, 3.2, 120000, 7)
    light('AREA', (1.8, 3.4, 1.7), (1, 0.52, 0.2), 170, 0.9, target=(0, 0, 0.3))
    sn = Specks(500, (9, 14, 6), 0.012, emat("sn", (0.6, 0.8, 0.9), 0.5), (0.8, -0.4, -0.9))

    def up(t, u):
        sea.update(t)
        place_bust(b, sea, t)
        wave_arm(b, t)
        p, a = h1_cam(ss(-0.2, 1.15, u))
        ba = -a * 0.72 + 0.17
        bx, by = 38 * sin(ba), 38 * cos(ba)
        float_boat(R, sea, bx, by, 2.75 - ba, t)
        s = boat_lamp(R)
        px, py = cos(ba), -sin(ba)
        k = lerp(-9, -4.2, ss(0, 1, u))
        aim_beam(bm, s, (k * px, k * py, 0.6))
        p = (p[0], p[1], p[2] + sea.h(p[0], p[1], t) * 0.6)
        cam_set(p, frame2(p, (0, 0), (bx, by), 0.5, lerp(-0.17, -0.10, u)), 54)
        sn.update(t, (p[0], p[1] + 12, 3))
    return up


@shot("H2", 2.35, 3.77, fog=0.012, exp=1.4)
def H2():
    reset()
    sky(moon_dir=(-0.55, 1, 0.62))
    sea = Sea(amp=0.26, seed=8)
    _sun((-0.7, 0.8, 0.7), 1.3, (0.5, 0.8, 1.0))
    b = Bust()
    R, Ls, _, _ = trawler()
    bm, sp = lamp_beam(R, 60, 4, 2.6, 60000, 8)
    light("AREA", (1.6, 1.8, 1.3), (1, 0.52, 0.2), 55, 0.9, target=(0, 0, 0.4))

    def up(t, u):
        sea.update(t)
        place_bust(b, sea, t, yaw=-0.12)
        wave_arm(b, t, sp=8.2)
        float_boat(R, sea, 3.0, 30, 2.9, t)
        s = boat_lamp(R)
        aim_beam(bm, s, (lerp(-7, -4.5, u), -2, 0.8))
        z = sea.h(0, -2, t)
        p = (lerp(0.55, 0.35, u), lerp(-2.5, -1.95, u), 0.46 + z * 0.6)
        cam_set(p, frame2(p, (0.1, 0), (3.0, 30), 0.35, 0.05), 46, focus=2.3, fstop=1.8)
    return up


@shot("H3", 3.77, 6.25, fog=0.012, exp=1.4)
def H3():
    reset()
    sky(moon_dir=(-0.7, 1, 0.7), moon=0.7)
    sea = Sea(amp=0.28, seed=12)
    _sun((-0.9, 0.6, 0.7), 0.7, (0.45, 0.75, 1.0))
    b = Bust()
    R, Ls, _, _ = trawler()
    bm, sp = lamp_beam(R, 60, 4.2, 3.2, 60000, 9)
    key = light("AREA", (1.4, 2.4, 1.4), (1, 0.52, 0.2), 90, 0.8, target=(0, 0, 0.4))
    b.arm(1, (0.36, 0.12, 0.06), (0.46, 0.38, 0.10), up=(0, 0, 1), spread=0.3)
    b.arm(-1, (-0.38, 0.12, 0.0), (-0.5, 0.35, 0.02), up=(0, 0, 1), spread=0.3)

    def up(t, u):
        T = u * 2.48
        sea.update(t)
        place_bust(b, sea, t, yaw=-0.1)
        go = ss(0.25, 2.6, T)
        yaw = lerp(2.75, 0.75, go)
        float_boat(R, sea, lerp(1.0, 6.5, ss(0.2, 2.9, T)), lerp(22, 40, ss(0.4, 3.2, T)), yaw, t)
        s = boat_lamp(R)
        sw = ss(0.0, 1.25, T)
        aim_beam(bm, s, (lerp(-4.0, 10, sw), lerp(-4, 4, sw), lerp(1.2, 3.0, sw)))
        hit = exp(-(((sw - 0.33) / 0.17) ** 2))
        key.data.energy = 14 + 330 * hit - 13 * ss(0.8, 2.2, T)
        beam_s(bm, 3.2 * (1 - 0.55 * ss(1.2, 2.3, T)))
        z = sea.h(0.5, -2, t)
        p = (lerp(0.75, 0.5, u), lerp(-1.8, -2.2, u), 0.48 + z * 0.6)
        bp = R.matrix_world.translation
        cam_set(p, frame2(p, (0, 0), (bp.x, bp.y), 0.42, 0.0), 48, focus=lerp(2.0, 9, ss(0.6, 1.6, T)), fstop=1.8)
    return up


@shot("EYE", 6.25, 7.80, fog=0, exp=1.25)
def EYE():
    reset()
    sky(horizon=(0.02, 0.09, 0.11), zenith=(0.004, 0.02, 0.03), moon_dir=(-0.6, -1, 0.7), stars=0)
    skin = mat("skin", (0.50, 0.29, 0.21), 0.42, sss=0.25, coat=0.3, bump=(16, 0.25))
    skin.node_tree.nodes["Principled BSDF"].inputs["Subsurface Scale"].default_value = 0.35
    P = [("s", V(0.5, 3.4, -0.5), V(5.8, 3.6, 7.5)), ("s", V(0, 0, 0), V(1.17, 1.17, 1.17)), ("c", V(-2.4, 0.5, 1.55), V(1.7, -0.15, 1.75), 0.72, 0.85),
         ("s", V(-0.5, 1.2, -2.9), V(2.8, 1.6, 2.0)), ("c", V(2.6, 0.0, 1.3), V(3.2, -1.7, -3.4), 0.75, 1.1)]
    cut = [("s", V(0.0, -1.0, 0.02), V(1.0, 1.4, 0.47)), ("c", V(-1.12, -0.9, -0.04), V(1.16, -1.0, -0.1), 0.09, 0.07)]
    sobj("face", P, skin, 0.055, 0.75, cut=cut, kc=0.12)
    lid = sobj("lid", [("s", V(0, 0, 0), V(1.13, 1.13, 1.13))], skin, 0.045, 0.1, cut=[("s", V(0, -1.0, 0.0), V(1.0, 1.4, 0.45)), ("s", V(0, 0, 0), V(1.0, 1.0, 1.0))], kc=0.03)
    # eyeball with procedural iris
    e = lathe([(0, 1.0)] + [(sin(a), cos(a)) for a in np.linspace(0, pi, 90)[1:-1]] + [(0, -1.0)], None, 128) if False else None
    m = bpy.data.materials.new("eye"); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links; b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.25; b.inputs["Coat Weight"].default_value = 1; b.inputs["Coat Roughness"].default_value = 0.01
    v = []
    pr = [(1e-4, 1.0)] + [(sin(a), cos(a)) for a in np.linspace(0, pi, 200)[1:-1]] + [(1e-4, -1.0)]
    ball = lathe(pr, m, 160)
    co = np.empty(len(ball.data.vertices) * 3, np.float32); ball.data.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    r = np.hypot(co[:, 0], co[:, 1]); th = np.arctan2(co[:, 1], co[:, 0])
    th01 = th / (2 * pi)
    fib = fbm(np.cos(th) * 9 + 20, np.sin(th) * 9 + 20, 3, 5) * 0.5 + fbm(np.cos(th) * 26 + r * 3, np.sin(th) * 26, 5, 3) * 0.4
    up_ = co[:, 2] > 0
    blue = np.array([0.045, 0.20, 0.27]); lite = np.array([0.24, 0.50, 0.55]); amber = np.array([0.42, 0.24, 0.07])
    k = np.clip(0.5 + fib * 0.6, 0, 1)[:, None]
    q = np.clip((r - 0.17) / 0.29, 0, 1)[:, None]
    iris = (blue * (1 - k) + lite * k) * (0.6 + 0.6 * q) + amber * np.exp(-((q - 0.05) / 0.22) ** 2) * 0.7
    iris = iris * (1 - 0.9 * np.clip((q - 0.78) / 0.2, 0, 1))
    scl = np.array([0.56, 0.53, 0.50]) * (1 - 0.35 * np.clip(fbm(co[:, 0] * 3 + 9, co[:, 1] * 3, 9, 5), 0, 1)[:, None] * np.array([0.1, 1, 1]))
    c = np.where((r < 0.46)[:, None] & up_[:, None], iris, scl)
    edge = np.clip((r - 0.44) / 0.05, 0, 1)[:, None]
    c = np.where(up_[:, None] & (r < 0.49)[:, None], iris * (1 - edge) + scl * edge, c)
    c = np.where(up_[:, None] & (r < 0.175)[:, None], 0.0, c)
    at = ball.data.attributes.new("col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
    an = N.new("ShaderNodeAttribute"); an.attribute_name = "col"; L.new(an.outputs[0], b.inputs["Base Color"])
    g = np.random.default_rng(4)
    lash = mat("lash", (0.10, 0.055, 0.02), 0.4)
    def lashes(n, top):
        for i in range(n):
            x = lerp(-0.98, 0.98, (i + g.uniform(-0.3, 0.3)) / (n - 1))
            z = (0.45 if top else -0.43) * math.sqrt(max(0, 1 - x * x * 0.98))
            y = -math.sqrt(max(0.02, 1.14**2 - x * x - z * z))
            l = g.uniform(0.38, 0.6) * (1 if top else 0.5)
            s_ = 1 if top else -1
            p0 = V(x, y + 0.02, z)
            p1 = p0 + V(x * 0.25, -0.65, 0.12 * s_) * l
            p2 = p1 + V(x * 0.35 + g.normal(0, 0.08), -0.35, 0.6 * s_) * l
            tube([p0, (p0 + p1) / 2, p1, (p1 + p2) / 2 + V(0, -0.02, 0), p2], [0.021, 0.019, 0.015, 0.009, 0.002], lash, 6)
    lashes(46, True); lashes(34, False)
    brow = mat("brow", hexc("6B4820"), 0.5)
    # brow hairs hug the ridge by raycast
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    for i in range(520):
        x = g.uniform(-2.5, 1.5); z = 1.95 + 0.10 * x - 0.10 * x * x * 0.5 + g.normal(0, 0.15)
        ok, h, n, *_ = bpy.context.scene.ray_cast(dg, (x, -9, z), (0, 1, 0))
        if not ok: continue
        p0 = np.array(h); d = V(-0.42, -0.02, 0.10 + g.normal(0, 0.08)) * g.uniform(0.7, 1.3)
        n = np.array(n)
        tube([p0, p0 + d * 0.5 + n * 0.05, p0 + d + n * 0.015], [0.017, 0.013, 0.003], brow, 5)
    # the leaving boat, seen only as warm lights mirrored in the eye
    refl = [glow_ball((0, 0, 0), r_, (1, 0.55, 0.22), 260) for r_ in (0.34, 0.24, 0.24, 0.18)]
    off = [(0, 1.7), (-1.1, 0.4), (1.1, 0.4), (0.2, 3.2)]
    key = light("AREA", (5, -9, 2.5), (1, 0.42, 0.14), 700, 3.0, target=(0, 0, 0))
    light("AREA", (-7, -3, 6), (0.25, 0.7, 1.0), 380, 4, target=(0, 0, 0))

    def up(t, u):
        T = u * 1.55
        look = lerp(-0.10, 0.20, ss(0.1, 1.4, T)) + 0.015 * sin(t * 23) * ss(0.2, 0.5, T)
        ball.matrix_world = Matrix.Rotation(look, 4, "Z") @ Matrix.Rotation(0.03, 4, "X") @ Matrix.Rotation(pi / 2, 4, "X")
        far = lerp(1.0, 2.6, ss(0.0, 1.5, T))
        for o, (a, c_) in zip(refl, off):
            o.location = (4.2 + a / far**0.3 + 2.5 * u, -12 * far, 2.6 + c_ / far**0.3)
        key.data.energy = 620 * (1 - 0.95 * ss(0.35, 1.45, T))
        for r_ in refl:
            set_e(r_.data.materials[0], 260 * (1 - 0.35 * u))
        cam_set((0.1, lerp(-12.8, -10.4, ss(-0.1, 1.1, u)), 0.3), (0.12, 0, 0.25), 33, focus=lerp(12.8, 10.4, u) - 1.0, fstop=0.25)
    return up


@shot("ALONE", 7.80, 11.05, fog=0.0035, exp=1.6)
def ALONE():
    reset()
    sky(moon_dir=(-0.12, 1, 0.42), moon=1.3, clouds=1.2, mrad=0.03)
    sea = Sea(amp=0.32, seed=5, r0=0.25, n=(640, 460), bump=0.34, rmax=1600)
    _sun((-0.12, 1, 0.42), 1.1, (0.5, 0.8, 1.0))
    b = Bust(hh=0.009, h=0.014)
    b.arm(1, (0.42, 0.08, 0.02), (0.62, 0.26, 0.05), up=(0, 0, 1), spread=0.3)
    b.arm(-1, (-0.42, 0.08, 0.02), (-0.62, 0.26, 0.05), up=(0, 0, 1), spread=0.3)
    R, Ls, _, _ = trawler()
    pool = light("SPOT", (-6, 26, 30), (0.60, 0.88, 1.0), 60000, 0.8, target=(0, 0.3, 0), spot=9, blend=1.0)

    def up(t, u):
        sea.update(t)
        place_bust(b, sea, t)
        float_boat(R, sea, 26 + 10 * u, 210 + 90 * u, 1.35, t)
        k = ss(-0.10, 1.10, u) ** 1.5
        p = (lerp(0.5, 0.0, u), lerp(-3.6, -20, k), lerp(1.5, 18.5, k))
        cam_set(p, (p[0] + 0.2 * (1 - u), p[1] + 10, p[2] + lerp(-0.6, -4.9, k)), 54)
    return up


def leg_parts(M):
    shin = empty("shin")
    a = sobj("j", [("c", V(0, 0, 0.0), V(0, 0, -0.17), 0.082, 0.074), ("c", V(0, 0, -0.17), V(0, 0, -0.205), 0.079, 0.081, {"k": 0.008})], M.jeans, 0.007, 0.03)
    c = sobj("s1", [("c", V(0, 0, -0.2), V(0, 0.005, -0.42), 0.060, 0.050), ("c", V(0, 0, -0.262), V(0, 0, -0.285), 0.066, 0.066, {"k": 0.01})], M.sock, 0.005, 0.02)
    foot = empty("foot", shin)
    foot.location = (0, 0.005, -0.42)
    f = sobj("s2", [("s", V(0, 0, 0), V(0.05, 0.052, 0.055)), ("s", V(0, -0.035, -0.035), V(0.042, 0.045, 0.045)), ("c", V(0, 0.0, -0.025), V(0.004, 0.13, -0.05), 0.046, 0.044),
                    ("s", V(0.004, 0.155, -0.056), V(0.050, 0.062, 0.030)), ("s", V(-0.012, 0.19, -0.056), V(0.026, 0.032, 0.022))], M.sock, 0.005, 0.035)
    f.parent = foot
    a.parent = c.parent = shin
    return shin, foot


@shot("SHOES", 86.94, 88.42, fog=0.34, fogcol=(0.0025, 0.020, 0.027), fogsky=True, exp=1.55)
def SHOES():
    return FEET(True)


@shot("FEET", 11.05, 14.82, fog=0.34, fogcol=(0.0025, 0.020, 0.027), fogsky=True, exp=1.55)
def FEET(alt=False):
    reset()
    bg = sky(horizon=(0.004, 0.032, 0.04), zenith=(0.012, 0.06, 0.075), moon_dir=(0.1, 0.35, 1), moon=3, stars=0, clouds=0, mrad=0.09)
    sea = Sea(amp=0.30, seed=9, foam=False, bump=0.5, lmin=0.5, lmax=14, rmax=60)
    b = sea.m.node_tree.nodes["Principled BSDF"]
    b.inputs["Transmission Weight"].default_value = 1
    for l in list(b.inputs["Base Color"].links):
        sea.m.node_tree.links.remove(l)
    b.inputs["Base Color"].default_value = (0.65, 0.95, 1, 1)
    M = HeroMats()
    L_, R_ = leg_parts(M), leg_parts(M)
    light("AREA", (0.5, 0.9, 1.6), (0.72, 0.93, 1.0), 85, 0.5, target=(0, 0, -1.2))
    light("AREA", (-1.3, 0.9, -0.6), (0.2, 0.7, 0.8), 14, 1.0, target=(0, 0, -1.1))
    light("AREA", (0.8, -1.6, -0.6), (1.0, 0.75, 0.5), 9, 1.0, target=(0, 0, -1.1))
    th = [sobj("th", [("c", V(0, 0, 0), V(0, 0, -0.42), 0.105, 0.083)], M.jeans, 0.012, 0.02) for _ in range(2)]
    hip = sobj("hip", [("s", V(0, 0, 0.02), V(0.175, 0.125, 0.13)), ("c", V(-0.1, 0, -0.04), V(0.1, 0, -0.04), 0.1, 0.1)], M.jeans, 0.014, 0.05)
    bod = sobj("bod", [("s", V(0, 0, 0.26), V(0.19, 0.13, 0.26)), ("c", V(-0.15, 0, 0.4), V(0.15, 0, 0.4), 0.09, 0.09)], M.sweater, 0.014, 0.06)
    rays = []
    g = np.random.default_rng(3)
    for i in range(7):
        r = beam(3.6, 0.05, g.uniform(0.18, 0.42), (0.35, 0.85, 0.95), g.uniform(0.10, 0.28), 1.3)
        rays.append((r, g.uniform(-0.8, 0.8), g.uniform(0.5, 1.8), g.uniform(0, 6)))
    pl = Specks(420, (1.3, 1.6, 1.8), 0.0032, emat("pl", (0.6, 0.95, 1), 0.7), (0.02, 0.0, 0.06), 2)
    bub = Specks(60, (0.5, 0.4, 1.5), 0.008, mat("bub", (0.8, 0.95, 1), 0.05, spec=1), (0.0, 0, 0.35), 5)

    def up(t, u):
        T = t - (86.0 if alt else 11.05)
        sea.update(t)
        for (sh, ft), sx, ph in ((L_, -0.105, 0), (R_, 0.105, pi)):
            a = T * 2.3 + ph
            kick = 0.30 * sin(a)
            hp = Vector((sx, 0, -0.42))
            tq = Matrix.Rotation(0.16 + 0.20 * sin(a + 0.6), 4, "X") @ Matrix.Rotation(sx * 0.5, 4, "Y")
            i_ = 0 if sx < 0 else 1
            th[i_].matrix_world = Matrix.Translation(hp) @ tq
            kn = th[i_].matrix_world @ Vector((0, 0, -0.42))
            sh.matrix_world = Matrix.Translation(kn) @ Matrix.Rotation(-0.18 + kick, 4, "X") @ Matrix.Rotation(sx * 0.9, 4, "Y")
            ft.rotation_euler = (-0.55 + 0.30 * sin(a - 0.9), 0, -sx * 1.4)
        hip.location = bod.location = (0, 0, -0.38)
        for r, x, y, ph in rays:
            top = (x + 0.10 * sin(t * 0.6 + ph), y, 0.35)
            aim_beam(r, top, (x * 1.5 - 0.35, y - 0.2, -3))
        pl.update(t, (0, 0.2, -1.2))
        bub.update(t, (0.05, 0.05, -1.0))
        k = ss(-0.1, 1.05, u)
        if alt:
            cam_set((lerp(1.55, 1.30, u), lerp(0.30, 0.55, u), lerp(-1.42, -1.36, u)), (0, 0.05, -1.14), 40, focus=1.4, fstop=2.2)
            return
        cam_set((lerp(0.75, 0.42, k), lerp(1.75, 1.20, k), lerp(-1.90, -1.48, k)), (0.0, 0.05, lerp(-0.92, -1.10, k)), lerp(50, 42, k), roll=lerp(0.06, -0.03, u), focus=lerp(1.75, 1.2, k), fstop=2.2)
    return up
