"""Shared 3D kit: SDF modeller, night sea, trawler, hero, lights. Blender Cycles."""
import bpy, numpy as np, math
from math import sin, cos, pi, radians, exp
from mathutils import Vector, Matrix
from skimage.measure import marching_cubes

V = lambda *a: np.array(a, dtype=float)
C = bpy.context


def hexc(h):
    h = h.lstrip("#")
    c = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c)


TEAL, DARK, ORANGE, GOLD, MOON = map(hexc, ("06222C", "040D14", "FF7A2F", "FFC247", "BFD8E0"))


def ss(a, b, x):
    x = min(1, max(0, (x - a) / (b - a)))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


# ---------------------------------------------------------------- scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    c.samples = 16
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.07
    c.adaptive_min_samples = 4
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.denoising_prefilter = "FAST"
    c.denoising_quality = "BALANCED"
    c.max_bounces = 5
    c.diffuse_bounces = 2
    c.glossy_bounces = 3
    c.transmission_bounces = 4
    c.transparent_max_bounces = 48
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 2.5
    c.sample_clamp_direct = 12
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    s.render.fps = 24
    s.view_layers[0].use_pass_z = True
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    s.collection.objects.link(cam)
    s.camera = cam
    cam.data.sensor_fit = "VERTICAL"
    cam.data.clip_end = 5000
    cam.data.clip_start = 0.01
    return s


def cam_set(pos, target, fov=40, roll=0, focus=None, fstop=None):
    cam = bpy.context.scene.camera
    d = Vector(target) - Vector(pos)
    q = d.to_track_quat("-Z", "Y")
    cam.matrix_world = Matrix.Translation(Vector(pos)) @ q.to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, "Z")
    cam.data.angle = radians(fov)
    if fstop:
        cam.data.dof.use_dof = True
        cam.data.dof.focus_distance = focus if focus else d.length
        cam.data.dof.aperture_fstop = fstop
    else:
        cam.data.dof.use_dof = False


def link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def mesh_obj(name, v, f, mat=None, smooth=True):
    me = bpy.data.meshes.new(name)
    v = np.asarray(v, np.float32)
    f = np.asarray(f, np.int32)
    n = f.shape[1]
    me.vertices.add(len(v))
    me.vertices.foreach_set("co", v.ravel())
    me.loops.add(f.size)
    me.loops.foreach_set("vertex_index", f.ravel())
    me.polygons.add(len(f))
    me.polygons.foreach_set("loop_start", np.arange(0, f.size, n, dtype=np.int32))
    me.update(calc_edges=True)
    if smooth:
        me.shade_smooth()
    o = link(bpy.data.objects.new(name, me))
    if mat:
        me.materials.append(mat)
    return o


def swap_mesh(o, v, f):
    """Replace geometry of o, keep its material."""
    m = o.data.materials[0] if o.data.materials else None
    old = o.data
    t = mesh_obj("t", v, f, m)
    o.data = t.data
    bpy.data.objects.remove(t)
    bpy.data.meshes.remove(old)


# ---------------------------------------------------------------- materials
def mat(name, col, rough=0.5, metal=0, emit=None, es=0, sss=0, bump=None, coat=0, noise_col=None, spec=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col[:3], 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Specular IOR Level"].default_value = spec
    m["n"] = name
    b.inputs["Coat Weight"].default_value = coat
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (1, 0.45, 0.3)
        b.inputs["Subsurface Scale"].default_value = 0.03
    if es:
        b.inputs["Emission Color"].default_value = (*(emit or col)[:3], 1)
        b.inputs["Emission Strength"].default_value = es
    if bump or noise_col:
        tc = nt.nodes.new("ShaderNodeTexCoord")
    if bump:
        scale, strength, kind = (*bump, "noise")[:3]
        if kind == "knit":
            t = nt.nodes.new("ShaderNodeTexWave")
            t.bands_direction = "Z"
            t.inputs["Scale"].default_value = scale
            t.inputs["Distortion"].default_value = 1.2
            t.inputs["Detail Scale"].default_value = 6
        else:
            t = nt.nodes.new("ShaderNodeTexNoise")
            t.inputs["Scale"].default_value = scale
            t.inputs["Detail"].default_value = 6
        nt.links.new(tc.outputs["Object"], t.inputs["Vector"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = strength
        bp.inputs["Distance"].default_value = 0.02
        nt.links.new(t.outputs["Fac"], bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if noise_col:
        c2, scale = noise_col
        t = nt.nodes.new("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value = scale
        t.inputs["Detail"].default_value = 8
        r = nt.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].position = 0.38
        r.color_ramp.elements[1].position = 0.66
        r.color_ramp.elements[0].color = (*col[:3], 1)
        r.color_ramp.elements[1].color = (*c2[:3], 1)
        nt.links.new(tc.outputs["Object"], t.inputs["Vector"])
        nt.links.new(t.outputs["Fac"], r.inputs["Fac"])
        nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    return m


def emat(name, col, s):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "E"
    e.inputs[0].default_value = (*col[:3], 1)
    e.inputs[1].default_value = s
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def set_e(m, s):
    n = m.node_tree.nodes
    if "E" in n:
        n["E"].inputs[1].default_value = s
    else:
        n["Principled BSDF"].inputs["Emission Strength"].default_value = s


def hide_shadow(o):
    o.visible_shadow = False
    o.visible_diffuse = False
    o.visible_glossy = False


# ---------------------------------------------------------------- SDF modeller
def _prim(P, p):
    k = p[0]
    if k == "s":  # ellipsoid centre, radii, optional rotation
        q = P - p[1]
        if len(p) > 3 and p[3] is not None:
            q = q @ np.asarray(p[3])
        r = np.broadcast_to(np.asarray(p[2], float), 3)
        k0 = np.linalg.norm(q / r, axis=-1)
        k1 = np.linalg.norm(q / (r * r), axis=-1) + 1e-9
        return k0 * (k0 - 1) / k1
    if k == "c":  # round cone a b ra rb
        a, b, ra, rb = p[1:5]
        ab = np.asarray(b, float) - a
        h = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-9), 0, 1)
        return np.linalg.norm(P - a - h[..., None] * ab, axis=-1) - (ra + (rb - ra) * h)
    if k == "b":  # rounded box centre half r rot
        q = P - p[1]
        if len(p) > 4:
            q = q @ np.asarray(p[4])
        d = np.abs(q) - (np.asarray(p[2], float) - p[3])
        return np.linalg.norm(np.maximum(d, 0), axis=-1) + np.minimum(d.max(-1), 0) - p[3]


def _bounds(prims):
    lo, hi = [], []
    for p in prims:
        if p[0] == "s":
            r = np.max(p[2]) if len(p) > 3 and p[3] is not None else np.asarray(p[2])
            lo.append(p[1] - r), hi.append(p[1] + r)
        elif p[0] == "c":
            r = max(p[3], p[4])
            lo.append(np.minimum(p[1], p[2]) - r), hi.append(np.maximum(p[1], p[2]) + r)
        else:
            r = np.linalg.norm(p[2]) if len(p) > 4 else np.asarray(p[2])
            lo.append(p[1] - r), hi.append(p[1] + r)
    return np.min(lo, 0), np.max(hi, 0)


def sdf(prims, h=0.02, k=0.03, cut=(), kc=0.01, disp=None):
    """Smooth-union mesh (verts, tris)."""
    lo, hi = _bounds(prims)
    lo, hi = lo - 3 * h - k, hi + 3 * h + k
    ax = [np.arange(lo[i], hi[i] + h, h) for i in range(3)]
    P = np.stack(np.meshgrid(*ax, indexing="ij"), -1)
    D = np.full(P.shape[:3], 1e3)
    for p in prims:
        kk = p[-1]["k"] if isinstance(p[-1], dict) else k
        pp = p[:-1] if isinstance(p[-1], dict) else p
        plo, phi = _bounds([pp])
        m = 4 * h + 2 * kk
        sl = tuple(
            slice(max(0, int((plo[i] - m - lo[i]) / h)), min(D.shape[i], int((phi[i] + m - lo[i]) / h) + 2)) for i in range(3)
        )
        d = _prim(P[sl], pp)
        a = D[sl]
        q = np.maximum(kk - np.abs(a - d), 0) / max(kk, 1e-9)
        D[sl] = np.minimum(a, d) - q * q * kk * 0.25
    for p in cut:
        d = -_prim(P, p)
        q = np.maximum(kc - np.abs(D - d), 0) / kc
        D = np.maximum(D, d) + q * q * kc * 0.25
    if disp is not None:
        D = D + disp(P)
    v, f, _, _ = marching_cubes(D, 0.0)
    return v * h + lo, f[:, ::-1]


def sobj(name, prims, m, h=0.02, k=0.03, **kw):
    v, f = sdf(prims, h, k, **kw)
    return mesh_obj(name, v, f, m)


# ---------------------------------------------------------------- sea
class Sea:
    """Gerstner sum on a grid that gets coarser with distance."""

    def __init__(s, amp=0.5, seed=3, center=(0, 0), rmax=900, n=(520, 420), r0=0.05, wind=0.6, foam=True, lmin=0.9, lmax=38, bump=0.32, deep=(0.002, 0.016, 0.022), crest=(0.012, 0.10, 0.115), flat=None):
        r = np.random.default_rng(seed)
        N = 44
        s.L = np.geomspace(lmin, lmax, N) * r.uniform(0.9, 1.1, N)
        s.k = 2 * pi / s.L
        s.a = 0.012 * s.L * r.uniform(0.5, 1.4, N) * np.where(s.L > 20, 1.1, 1) * amp / 0.5
        th = wind + r.normal(0, 0.55, N)
        s.d = np.stack([np.cos(th), np.sin(th)], 1)
        s.w = np.sqrt(9.81 * s.k)
        s.p = r.uniform(0, 2 * pi, N)
        s.c = np.array(center, float)
        s.extra = None
        s.flat = flat
        rr = r0 * ((rmax / r0) ** np.linspace(0, 1, n[1]))
        # finer spacing in mid distance
        a = np.linspace(0, 2 * pi, n[0], endpoint=False)
        R, A = np.meshgrid(rr, a, indexing="ij")
        s.X = np.stack([R * np.cos(A), R * np.sin(A)], -1).reshape(-1, 2)
        s.R = R.ravel()
        s.cell = np.maximum(s.R * 2 * pi / n[0], s.R * math.log(rmax / r0) / n[1])
        i = np.arange((n[1] - 1) * n[0])
        j = (i % n[0] + 1) % n[0] + (i // n[0]) * n[0]
        f = np.stack([i, i + n[0], j + n[0], j], 1)
        s.m = s.material(deep, crest, bump, foam)
        s.o = mesh_obj("sea", np.c_[s.X, np.zeros(len(s.X))], f, s.m)
        s.o.data.attributes.new("foam", "FLOAT", "POINT")
        s.o.data.attributes.new("hgt", "FLOAT", "POINT")
        s.amp = amp

    def eval(s, X, t, cell=None):
        P = np.zeros((len(X), 3))
        P[:, :2] = X
        J = np.zeros(len(X))
        for i in range(len(s.L)):
            w = 1.0
            if cell is not None:
                w = np.clip(s.L[i] / (cell * 2.5) - 0.6, 0, 1)
                if w.max() == 0:
                    continue
            ph = s.k[i] * (X @ s.d[i]) - s.w[i] * t + s.p[i]
            c, q = np.cos(ph) * w, np.sin(ph) * w
            P[:, 2] += s.a[i] * c
            P[:, 0] -= 0.8 * s.a[i] * s.d[i, 0] * q
            P[:, 1] -= 0.8 * s.a[i] * s.d[i, 1] * q
            J += 0.8 * s.a[i] * s.k[i] * c
        if s.extra:
            z, fo = s.extra(X, t)
            P[:, 2] += z
            J += fo
        return P, J

    def h(s, x, y, t):
        return float(s.eval(np.array([[x, y]], float), t)[0][0, 2])

    def normal(s, x, y, t, e=1.0):
        a, b, c = s.h(x, y, t), s.h(x + e, y, t), s.h(x, y + e, t)
        return Vector((-(b - a) / e, -(c - a) / e, 1)).normalized()

    def update(s, t):
        P, J = s.eval(s.X + s.c, t, s.cell)
        me = s.o.data
        me.vertices.foreach_set("co", P.astype(np.float32).ravel())
        me.attributes["foam"].data.foreach_set("value", J.astype(np.float32))
        me.attributes["hgt"].data.foreach_set("value", (P[:, 2] / (s.amp * 2) + 0.5).astype(np.float32))
        me.update()
        for n in s.m.node_tree.nodes:
            if n.type == "TEX_NOISE":
                n.inputs["W"].default_value = t * 0.55

    def material(s, deep, crest, bump, foam):
        m = bpy.data.materials.new("sea")
        m.use_nodes = True
        nt = m.node_tree
        N, L = nt.nodes, nt.links
        b = N["Principled BSDF"]
        b.inputs["Roughness"].default_value = 0.09
        b.inputs["IOR"].default_value = 1.33
        geo = N.new("ShaderNodeNewGeometry")
        cd = N.new("ShaderNodeCameraData")
        fall = N.new("ShaderNodeMapRange")
        fall.inputs["From Min"].default_value = 2
        fall.inputs["From Max"].default_value = 90
        fall.inputs["To Min"].default_value = bump
        fall.inputs["To Max"].default_value = bump * 0.18
        L.new(cd.outputs["View Distance"], fall.inputs["Value"])
        prev = None
        for sc, st in ((1.6, 0.16), (6.5, 0.05)):
            n = N.new("ShaderNodeTexNoise")
            n.noise_dimensions = "4D"
            n.inputs["Scale"].default_value = sc
            n.inputs["Detail"].default_value = 3
            n.inputs["Distortion"].default_value = 0.6
            L.new(geo.outputs["Position"], n.inputs["Vector"])
            bp = N.new("ShaderNodeBump")
            bp.inputs["Distance"].default_value = st * 2.2
            L.new(fall.outputs[0], bp.inputs["Strength"])
            L.new(n.outputs["Fac"], bp.inputs["Height"])
            if prev:
                L.new(prev.outputs[0], bp.inputs["Normal"])
            prev = bp
        L.new(prev.outputs[0], b.inputs["Normal"])
        at = N.new("ShaderNodeAttribute")
        at.attribute_name = "hgt"
        mx = N.new("ShaderNodeValToRGB")
        mx.color_ramp.elements[0].color = (*deep, 1)
        mx.color_ramp.elements[1].color = (*crest, 1)
        mx.color_ramp.elements[0].position = 0.35
        mx.color_ramp.elements[1].position = 1.0
        L.new(at.outputs["Fac"], mx.inputs[0])
        L.new(mx.outputs[0], b.inputs["Base Color"])
        if foam:
            fa = N.new("ShaderNodeAttribute")
            fa.attribute_name = "foam"
            fn = N.new("ShaderNodeTexNoise")
            fn.noise_dimensions = "4D"
            fn.inputs["Scale"].default_value = 3.2
            fn.inputs["Detail"].default_value = 9
            fn.inputs["Roughness"].default_value = 0.72
            L.new(geo.outputs["Position"], fn.inputs["Vector"])
            ad = N.new("ShaderNodeMath")
            ad.operation = "MULTIPLY_ADD"
            ad.inputs[1].default_value = 1.6
            L.new(fn.outputs["Fac"], ad.inputs[0])
            L.new(fa.outputs["Fac"], ad.inputs[2])
            rg = N.new("ShaderNodeMapRange")
            rg.interpolation_type = "SMOOTHSTEP"
            rg.inputs["From Min"].default_value = 1.28
            rg.inputs["From Max"].default_value = 1.75
            rg.inputs["To Max"].default_value = 0.8
            L.new(ad.outputs[0], rg.inputs["Value"])
            d = N.new("ShaderNodeBsdfDiffuse")
            d.inputs[0].default_value = (0.55, 0.72, 0.76, 1)
            ms = N.new("ShaderNodeMixShader")
            L.new(rg.outputs[0], ms.inputs[0])
            L.new(b.outputs[0], ms.inputs[1])
            L.new(d.outputs[0], ms.inputs[2])
            L.new(ms.outputs[0], N["Material Output"].inputs[0])
        return m


# ---------------------------------------------------------------- sky + lights
def sky(horizon=(0.010, 0.045, 0.058), zenith=(0.0008, 0.004, 0.0075), moon_dir=(0.3, 1, 0.45), moon=1.0, moon_disc=True, stars=1.0, glow=(0.10, 0.22, 0.26), clouds=0.9, strength=1.0, mrad=0.022, dense=14.0, neb=0.0):
    w = bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    N, L = nt.nodes, nt.links
    N.clear()
    tc = N.new("ShaderNodeTexCoord")
    d = tc.outputs["Generated"]

    def math(op, a, b=None, c=None):
        n = N.new("ShaderNodeMath")
        n.operation = op
        for i, x in enumerate((a, b, c)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = x
            else:
                L.new(x, n.inputs[i])
        return n.outputs[0]

    def cadd(col, fac, base):
        n = N.new("ShaderNodeVectorMath")
        n.operation = "SCALE"
        if isinstance(col, tuple):
            n.inputs[0].default_value = col
        else:
            L.new(col, n.inputs[0])
        L.new(fac, n.inputs["Scale"])
        if base is None:
            return n.outputs[0]
        a = N.new("ShaderNodeVectorMath")
        L.new(base, a.inputs[0])
        L.new(n.outputs[0], a.inputs[1])
        return a.outputs[0]

    sp = N.new("ShaderNodeSeparateXYZ")
    L.new(d, sp.inputs[0])
    z = math("ABSOLUTE", sp.outputs[2])
    g = math("POWER", math("SUBTRACT", 1.0, math("MINIMUM", z, 1.0)), 5.0)
    col = cadd(tuple(h - q for h, q in zip(horizon, zenith)), g, None)
    a = N.new("ShaderNodeVectorMath")
    a.inputs[1].default_value = zenith
    L.new(col, a.inputs[0])
    col = a.outputs[0]
    md = Vector(moon_dir).normalized()
    dt = N.new("ShaderNodeVectorMath")
    dt.operation = "DOT_PRODUCT"
    L.new(d, dt.inputs[0])
    dt.inputs[1].default_value = md
    dot = math("MAXIMUM", dt.outputs["Value"], 0.0)
    cl = N.new("ShaderNodeTexNoise")
    cl.inputs["Scale"].default_value = 3.2
    cl.inputs["Detail"].default_value = 6
    mp = N.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1, 1, 3.5)
    L.new(d, mp.inputs[0])
    L.new(mp.outputs[0], cl.inputs["Vector"])
    cf = math("MULTIPLY", math("MAXIMUM", math("SUBTRACT", cl.outputs[0], 0.42), 0.0), 3.0 * clouds)
    if moon:
        halo = math("ADD", math("MULTIPLY", math("POWER", dot, 14.0), 0.35), math("POWER", dot, 220.0))
        halo = math("MULTIPLY", halo, moon)
        lit = math("ADD", 0.55, cf)
        col = cadd(glow, math("MULTIPLY", halo, lit), col)
        if moon_disc:
            r = N.new("ShaderNodeMapRange")
            r.inputs["From Min"].default_value = cos(mrad * 1.12)
            r.inputs["From Max"].default_value = cos(mrad)
            L.new(dt.outputs["Value"], r.inputs["Value"])
            col = cadd((2.6 * moon, 3.2 * moon, 3.3 * moon), r.outputs[0], col)
    if stars:
        v = N.new("ShaderNodeTexVoronoi")
        v.inputs["Scale"].default_value = 130
        L.new(d, v.inputs["Vector"])
        s1 = N.new("ShaderNodeMapRange")
        s1.inputs["From Min"].default_value = 0.06
        s1.inputs["From Max"].default_value = 0.02
        L.new(v.outputs["Distance"], s1.inputs["Value"])
        sc = N.new("ShaderNodeSeparateXYZ")
        L.new(v.outputs["Color"], sc.inputs[0])
        br = math("MULTIPLY", math("POWER", sc.outputs[0], dense), 1.1 * stars)
        up = N.new("ShaderNodeMapRange")
        up.inputs["From Min"].default_value = 0.05
        up.inputs["From Max"].default_value = 0.4
        L.new(sp.outputs[2], up.inputs["Value"])
        col = cadd((0.8, 0.95, 1.0), math("MULTIPLY", math("MULTIPLY", s1.outputs[0], br), up.outputs[0]), col)
    if neb:
        nd = N.new("ShaderNodeVectorMath")
        nd.operation = "DOT_PRODUCT"
        L.new(d, nd.inputs[0])
        nd.inputs[1].default_value = Vector((0.75, 0.25, 0.6)).normalized()
        q = math("POWER", math("SUBTRACT", 1.0, math("ABSOLUTE", nd.outputs["Value"])), 6.0)
        n2 = N.new("ShaderNodeTexNoise")
        n2.inputs["Scale"].default_value = 4.5
        n2.inputs["Detail"].default_value = 9
        n2.inputs["Roughness"].default_value = 0.62
        L.new(d, n2.inputs["Vector"])
        nn = math("MULTIPLY", math("MAXIMUM", math("SUBTRACT", n2.outputs[0], 0.36), 0.0), neb)
        col = cadd((0.10, 0.22, 0.30), math("MULTIPLY", q, nn), col)
    bg = N.new("ShaderNodeBackground")
    bg.inputs[1].default_value = strength
    L.new(col, bg.inputs[0])
    o = N.new("ShaderNodeOutputWorld")
    L.new(bg.outputs[0], o.inputs[0])
    w.cycles.sampling_method = "MANUAL"
    w.cycles.sample_map_resolution = 512
    return bg


def light(kind, pos, col=(1, 1, 1), power=100, size=0.3, target=None, spot=30, blend=0.5, parent=None):
    d = bpy.data.lights.new("l", kind)
    d.color = col[:3]
    d.energy = power
    if kind == "AREA":
        d.size = size
    elif kind == "SUN":
        d.angle = size
    else:
        d.shadow_soft_size = size
    if kind == "SPOT":
        d.spot_size = radians(spot)
        d.spot_blend = blend
    o = link(bpy.data.objects.new("l", d))
    o.visible_camera = False
    o.location = pos
    if target is not None:
        aim(o, target)
    if parent:
        o.parent = parent
    return o


def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()


def beam(length=60, r0=0.15, r1=5, col=ORANGE, s=0.6, power=1.6):
    """Visible light cone along -Z (same axis as a spot light)."""
    n = 64
    m = 24
    a = np.linspace(0, 2 * pi, n, endpoint=False)
    u = np.linspace(0, 1, m) ** 1.6
    r = r0 + (r1 - r0) * u
    v = np.stack([np.outer(r, np.cos(a)), np.outer(r, np.sin(a)), np.repeat(-length * u[:, None], n, 1)], -1).reshape(-1, 3)
    i = np.arange((m - 1) * n)
    j = (i % n + 1) % n + (i // n) * n
    M = bpy.data.materials.new("beam")
    M.use_nodes = True
    nt = M.node_tree
    N, L = nt.nodes, nt.links
    N.clear()
    e = N.new("ShaderNodeEmission")
    e.name = "E"
    e.inputs[0].default_value = (*col[:3], 1)
    tr = N.new("ShaderNodeBsdfTransparent")
    ad = N.new("ShaderNodeAddShader")
    lw = N.new("ShaderNodeLayerWeight")
    lw.inputs[0].default_value = 0.5
    tc = N.new("ShaderNodeTexCoord")
    sp = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sp.inputs[0])

    def math(op, a, b):
        n = N.new("ShaderNodeMath")
        n.operation = op
        for i, x in enumerate((a, b)):
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = x
            else:
                L.new(x, n.inputs[i])
        return n.outputs[0]

    core = math("POWER", math("SUBTRACT", 1.0, lw.outputs["Facing"]), 2.2)
    dist = math("DIVIDE", sp.outputs[2], -length)
    fall = math("POWER", math("SUBTRACT", 1.0, dist), power)
    fall = math("DIVIDE", fall, math("ADD", math("MULTIPLY", dist, 9.0), 0.35))
    val = math("MULTIPLY", core, fall)
    g = N.new("ShaderNodeValue")
    g.name = "S"
    g.outputs[0].default_value = s
    L.new(math("MULTIPLY", val, g.outputs[0]), e.inputs[1])
    L.new(e.outputs[0], ad.inputs[0])
    L.new(tr.outputs[0], ad.inputs[1])
    o = N.new("ShaderNodeOutputMaterial")
    L.new(ad.outputs[0], o.inputs[0])
    ob = mesh_obj("beam", v, np.stack([i, i + n, j + n, j], 1), M)
    ob.visible_shadow = ob.visible_diffuse = ob.visible_glossy = False
    return ob


def beam_s(ob, s):
    ob.data.materials[0].node_tree.nodes["S"].outputs[0].default_value = s


def glow_ball(pos, r, col, s, parent=None):
    o = lathe([(0, -r)] + [(r * cos(a), r * sin(a)) for a in np.linspace(-pi / 2, pi / 2, 14)[1:-1]] + [(0, r)], emat("g", col, s), 24)
    o.location = pos
    if parent:
        o.parent = parent
    return o


# ---------------------------------------------------------------- primitives
def lathe(prof, m, n=48, name="lathe"):
    prof = np.array(prof, float)
    a = np.linspace(0, 2 * pi, n, endpoint=False)
    v = np.stack([np.outer(prof[:, 0], np.cos(a)), np.outer(prof[:, 0], np.sin(a)), np.repeat(prof[:, 1:2], n, 1)], -1).reshape(-1, 3)
    i = np.arange((len(prof) - 1) * n)
    j = (i % n + 1) % n + (i // n) * n
    o = mesh_obj(name, v, np.stack([i, j, j + n, i + n], 1), m)
    return o


def box(c, half, m, bev=0.04, rot=None, parent=None, name="box"):
    x, y, z = half
    v = [(sx * x, sy * y, sz * z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh_obj(name, v, f, m)
    if bev:
        b = o.modifiers.new("b", "BEVEL")
        b.width = bev
        b.segments = 4
        b.limit_method = "NONE"
    o.location = c
    if rot:
        o.rotation_euler = rot
    if parent:
        o.parent = parent
    return o


def tube(pts, r, m, n=12, parent=None):
    """Tube through points; r scalar or per-point."""
    pts = np.array(pts, float)
    r = np.broadcast_to(np.asarray(r, float), len(pts))
    T = np.gradient(pts, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    up = V(0, 0, 1) if abs(T[0][2]) < 0.9 else V(1, 0, 0)
    vs = []
    a = np.linspace(0, 2 * pi, n, endpoint=False)
    for p, t, rr in zip(pts, T, r):
        x = np.cross(t, up)
        x /= np.linalg.norm(x) + 1e-9
        y = np.cross(t, x)
        up = -y if False else up
        vs.append(p + rr * (np.outer(np.cos(a), x) + np.outer(np.sin(a), y)))
    v = np.concatenate(vs)
    i = np.arange((len(pts) - 1) * n)
    j = (i % n + 1) % n + (i // n) * n
    o = mesh_obj("tube", v, np.stack([i, j, j + n, i + n], 1), m)
    if parent:
        o.parent = parent
    return o


def empty(name="e", parent=None):
    o = link(bpy.data.objects.new(name, None))
    if parent:
        o.parent = parent
    return o


# ---------------------------------------------------------------- trawler (11 m, bow +X)
def trawler(lit=True):
    R = empty("boat")
    red = mat("hred", hexc("A81F1B"), 0.35, coat=0.4, noise_col=(hexc("7E1512"), 1.4))
    white = mat("hwhite", hexc("DDE3E0"), 0.4, coat=0.2, noise_col=(hexc("B9C2BF"), 2.0))
    dark = mat("hdark", hexc("20262A"), 0.5)
    wood = mat("deck", hexc("5B4636"), 0.6, bump=(8, 0.3))
    keel = mat("keel", hexc("3A1512"), 0.55, noise_col=(hexc("23100E"), 3))
    glass = emat("win", (1.0, 0.55, 0.20), 9 if lit else 0.0)
    xs = np.linspace(0, 1, 60)
    us = np.linspace(0, 1, 26)

    def sec(x, u):  # u: 0 keel .. 1 gunwale
        L = (x - 0.45) * 11
        bow = max(0, (x - 0.55) / 0.45)
        half = 1.75 * (1 - bow**2.4) * (0.80 + 0.2 * min(1, x / 0.18)) + 0.015
        sheer = 1.25 + 1.0 * bow**2 + 0.22 * max(0, (0.3 - x) / 0.3) ** 2
        kz = -1.15 + 0.75 * bow**3
        z = kz + (sheer - kz) * u
        w = half * (u ** (0.42 + 0.5 * bow)) * (1 + 0.05 * u)
        return L + bow**2 * u * 1.0, w, z

    G = np.array([[sec(x, u) for u in us] for x in xs])
    for (a, b), M in (((0, 11), keel), ((11, 21), red), ((21, 25), white)):
        P = G[:, a : b + 1]
        for sgn in (1, -1):
            q = P * V(1, sgn, 1)
            n, m = q.shape[:2]
            i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel()
            f = np.stack([i, i + m, i + m + 1, i + 1], 1)
            o = mesh_obj("hull", q.reshape(-1, 3), f if sgn < 0 else f[:, ::-1], M)
            o.parent = R
    # transom
    T = G[0]
    n = len(us)
    v = np.r_[T, T * V(1, -1, 1)]
    i = np.arange(n - 1)
    o = mesh_obj("transom", v, np.stack([i, i + 1, i + 1 + n, i + n], 1), red)
    o.parent = R
    # deck
    D = G[:, 21] - V(0, 0, 0.12)
    v = np.r_[D, D * V(1, -1, 1)]
    n = len(D)
    i = np.arange(n - 1)
    o = mesh_obj("deck", v, np.stack([i, i + n, i + n + 1, i + 1], 1), wood)
    o.parent = R
    for sgn in (1, -1):
        tube(G[:, -1] * V(1, sgn, 1) + V(0, 0, 0.02), 0.07, dark, parent=R)
        tube(G[:, 21] * V(1, sgn, 1) * V(1, 1.012, 1), 0.045, dark, parent=R)
        top = G[4:48:1, -1] * V(1, sgn * 0.97, 1) + V(0, 0, 0.55)
        tube(top, 0.022, white, 8, parent=R)
        for k in range(4, 48, 6):
            p = G[k, -1] * V(1, sgn * 0.97, 1)
            tube([p, p + V(0, 0, 0.55)], 0.018, white, 8, parent=R)
    # wheelhouse
    box((-1.7, 0, 1.95), (1.35, 1.1, 1.05), white, 0.16, parent=R)
    box((-1.65, 0, 3.08), (1.55, 1.27, 0.09), red, 0.07, parent=R)
    for y in (-0.62, 0, 0.62):
        box((-0.335, y, 2.35), (0.02, 0.25, 0.26), glass, 0.015, parent=R)
        box((-0.352, y, 2.35), (0.02, 0.29, 0.30), dark, 0.03, parent=R)
    for sgn in (1, -1):
        for x in (-2.4, -1.55, -0.8):
            box((x, sgn * 1.095, 2.35), (0.26, 0.02, 0.25), glass, 0.015, parent=R)
            box((x, sgn * 1.085, 2.35), (0.30, 0.02, 0.29), dark, 0.03, parent=R)
    box((-3.055, 0, 2.3), (0.02, 0.35, 0.25), glass, 0.015, parent=R)
    # mast, boom, lamps
    tube([(-2.2, 0, 3.0), (-2.2, 0, 6.4)], [0.085, 0.045], white, parent=R)
    tube([(-2.2, 0, 4.4), (-4.9, 0, 5.3)], [0.06, 0.04], dark, parent=R)
    tube([(3.2, 0, 1.5), (3.2, 0, 4.6)], [0.09, 0.05], white, parent=R)
    tube([(3.2, 0, 4.4), (-2.2, 0, 6.2)], 0.012, dark, 6, parent=R)
    tube([(5.9, 0, 2.3), (3.2, 0, 4.5)], 0.012, dark, 6, parent=R)
    tube([(-4.9, 0, 1.4), (-2.2, 0, 6.2)], 0.012, dark, 6, parent=R)
    lathe([(0.0, 0), (0.42, 0.02), (0.42, 0.1), (0, 0.13)], dark, parent_set(R, (-2.2, 0, 6.35))) if False else None
    dr = lathe([(0, -0.4), (0.38, -0.36), (0.42, 0), (0.38, 0.36), (0, 0.4)], dark)
    dr.rotation_euler = (pi / 2, 0, 0)
    dr.location = (-4.3, 0, 1.75)
    dr.parent = R
    lamps = [glow_ball(p, r, (1, 0.62, 0.28), 60 if lit else 0, R) for p, r in (((-2.2, 0, 6.5), 0.10), ((3.2, 0, 4.7), 0.09), ((-0.15, 0, 3.32), 0.15))]
    R["lamps"] = [l.name for l in lamps]
    Ls = []
    if lit:
        Ls = [
            light("POINT", (-4.0, 0, 3.6), (1, 0.55, 0.22), 420, 0.15, parent=R),
            light("POINT", (1.4, 0, 3.4), (1, 0.55, 0.22), 420, 0.15, parent=R),
            light("POINT", (-2.2, 0, 6.9), (1, 0.55, 0.22), 300, 0.1, parent=R),
        ]
    return R, Ls, glass, lamps


def float_boat(R, sea, x, y, yaw, t, sink=0.0, k=0.6):
    n = sea.normal(x, y, t, 4.0)
    up = Vector((0, 0, 1)).lerp(n, k).normalized()
    fx = Vector((cos(yaw), sin(yaw), 0))
    r = up.cross(fx).normalized()
    fx = r.cross(up)
    z = sea.h(x, y, t) * 0.7
    R.matrix_world = Matrix.Translation((x, y, z - sink)) @ Matrix((fx, r, up)).transposed().to_4x4()


# ---------------------------------------------------------------- hero
class HeroMats:
    def __init__(s, wet=True):
        s.skin = mat("skin", (0.62, 0.36, 0.25), 0.38, sss=0.12, coat=0.08 if wet else 0)
        s.hair = mat("hair", hexc("CBAE7C"), 0.42, coat=0.2, noise_col=(hexc("9A7A4C"), 16))
        s.sweater = mat("sweater", hexc("1B2F4D"), 0.62, bump=(95, 0.35, "knit"), coat=0.12 if wet else 0)
        s.jeans = mat("jeans", hexc("2A4461"), 0.7, bump=(60, 0.25))
        s.sock = mat("sock", hexc("B9AE98"), 0.9, bump=(70, 0.6, "knit"))


def head_parts(c, R, scale=1.0, face=True, seed=1, lock=1.0):
    """c centre, R columns = right, forward, up. Returns skin prims, hair prims."""
    s = scale
    W = lambda x, y, z: c + R @ (V(x, y, z) * s)
    e = lambda x, y, z, a, b, d: ("s", W(x, y, z), V(a, b, d) * s, R)
    skin = [e(0, -0.005, 0.03, 0.098, 0.112, 0.112), e(0, 0.03, -0.06, 0.074, 0.076, 0.075), e(0, 0.062, -0.098, 0.036, 0.034, 0.028)]
    k = lambda p, kk: (*p, {"k": kk * s})
    for sg in (1, -1):
        skin.append(k(e(sg * 0.101, -0.008, -0.005, 0.016, 0.028, 0.036), 0.012))
    if face:
        skin.append(k(("c", W(0, 0.096, 0.03), W(0, 0.125, -0.022), 0.011 * s, 0.019 * s), 0.03))
        for sg in (1, -1):
            skin.append(k(e(sg * 0.04, 0.09, 0.043, 0.03, 0.014, 0.011), 0.03))  # brow
            skin.append(k(e(sg * 0.039, 0.088, 0.012, 0.021, 0.016, 0.014), 0.008))  # closed lid
            skin.append(k(e(sg * 0.052, 0.07, -0.035, 0.03, 0.028, 0.028), 0.04))
        skin.append(k(e(0, 0.101, -0.064, 0.026, 0.011, 0.007), 0.01))
        skin.append(k(e(0, 0.098, -0.078, 0.022, 0.012, 0.008), 0.01))
    skin.append(("c", W(0, -0.015, -0.07), W(0, -0.022, -0.155), 0.055 * s, 0.056 * s))
    r = np.random.default_rng(seed)
    hair = [e(0, -0.022, 0.05, 0.104, 0.111, 0.106), e(0, -0.05, -0.02, 0.085, 0.075, 0.07)]
    crown = V(0.02, -0.05, 1.0)
    crown /= np.linalg.norm(crown)
    for i in range(260):
        th = r.uniform(0, 2 * pi)
        front = cos(th) > 0.45
        el = 1.5 - r.uniform(0.05, 1.0) ** 0.8 * (1.0 if front else 1.95)
        n = V(sin(th) * cos(el), cos(th) * cos(el), sin(el))
        surf = lambda n: V(n[0] * 0.106, n[1] * 0.113 - 0.021, n[2] * 0.108 + 0.049)
        tn = -(crown - n * (crown @ n))
        tn /= np.linalg.norm(tn) + 1e-6
        sw = np.cross(n, tn)
        tn = tn + sw * (0.45 + r.normal(0, 0.28))
        tn /= np.linalg.norm(tn)
        l = r.uniform(0.5, 0.95) * lock
        pts = []
        for q in (0, 0.5, 1):
            m = n + tn * l * q
            m /= np.linalg.norm(m)
            pts.append(surf(m) + m * (0.002 + r.uniform(0.0, 0.010) * (q > 0)))
        rr = r.uniform(0.0055, 0.0085)
        hair += [k(("c", W(*pts[0]), W(*pts[1]), rr * s, rr * 0.95 * s), 0.004), k(("c", W(*pts[1]), W(*pts[2]), rr * 0.95 * s, 0.0025 * s), 0.004)]
    return skin, hair


def hand_prims(w, d, up, s=1.0, spread=0.25, curl=0.1, thumb=1, fist=False):
    """Hand from wrist w pointing along d, palm normal up."""
    d = d / np.linalg.norm(d)
    x = np.cross(d, up)
    x /= np.linalg.norm(x)
    u = np.cross(x, d)
    P = [("s", w + d * 0.05 * s, V(0.042, 0.052, 0.020) * s, np.stack([x, d, u], 1)), ("c", w - d * 0.02 * s, w + d * 0.03 * s, 0.026 * s, 0.03 * s)]
    if fist:
        curl = 1.5
    for i, (o, l) in enumerate(((-0.031, 0.066), (-0.011, 0.076), (0.011, 0.072), (0.030, 0.056))):
        a = (o / 0.031) * spread
        b = w + d * 0.092 * s + x * o * s
        dr = d * cos(a) + x * sin(a)
        p = b
        for j, sg in enumerate((0.42, 0.33, 0.27)):
            c = curl * (j + 0.6)
            dd = dr * cos(c) - u * sin(c)
            q = p + dd * l * sg * s
            P.append(("c", p, q, (0.0118 - 0.001 * j) * s, (0.0108 - 0.001 * j) * s, {"k": 0.009 * s}))
            p = q
    b = w + d * 0.025 * s - x * thumb * 0.03 * s
    dr = d * 0.62 - x * thumb * 0.75
    q = b + dr * 0.05 * s
    P += [("c", b, q, 0.017 * s, 0.013 * s, {"k": 0.02 * s}), ("c", q, q + (d * 0.9 - x * thumb * 0.25) * 0.036 * s, 0.013 * s, 0.010 * s, {"k": 0.006 * s})]
    return P


def rot_basis(yaw=0, pitch=0, roll=0):
    """columns right, forward, up ; yaw 0 looks along +Y"""
    return np.array(Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(pitch, 3, "X") @ Matrix.Rotation(roll, 3, "Y"))


class Bust:
    """Hero in water, seen from behind / side. Rigid torso + head, moving arms rebuilt per frame."""

    def __init__(s, M=None, h=0.0075, face=False, seed=1, hh=0.0045):
        s.M = M or HeroMats()
        s.root = empty("hero")
        s.h = h
        sk, hr = head_parts(V(0, 0, 0), np.eye(3), 1.15, face, seed)
        s.head = empty("head", s.root)
        for n, p, m, k in (("sk", sk, s.M.skin, 0.03), ("hr", hr, s.M.hair, 0.012)):
            o = sobj(n, p, m, hh, k)
            o.parent = s.head
        s.head.location = (0, 0, 0.36)
        T = [
            ("s", V(0, -0.01, -0.05), V(0.19, 0.12, 0.24)),
            ("c", V(-0.17, -0.015, 0.09), V(0.17, -0.015, 0.09), 0.075, 0.075),
            ("c", V(0, -0.02, 0.1), V(0, -0.02, 0.19), 0.085, 0.074),
            ("s", V(0, 0, -0.32), V(0.17, 0.115, 0.2)),
        ]
        s.torso = sobj("torso", T, s.M.sweater, h, 0.07)
        s.torso.parent = s.root
        s.arms = {}

    def arm(s, side, elbow, wrist, hd=None, up=(0, 1, 0), **kw):
        sh = V(side * 0.2, -0.015, 0.085)
        e, w = np.array(elbow, float), np.array(wrist, float)
        d = w - e
        d /= np.linalg.norm(d)
        v1 = sdf([("c", sh, e, 0.076, 0.058), ("c", e, w, 0.058, 0.046)], s.h, 0.03)
        hd = np.array(hd, float) if hd is not None else d
        v2 = sdf(hand_prims(w, hd, np.array(up, float), 1.18, thumb=side, **kw), s.h * 0.62, 0.02)
        if side not in s.arms:
            a = mesh_obj("arm", *v1, s.M.sweater)
            b = mesh_obj("hand", *v2, s.M.skin)
            a.parent = b.parent = s.root
            s.arms[side] = (a, b)
        else:
            swap_mesh(s.arms[side][0], *v1)
            swap_mesh(s.arms[side][1], *v2)


# ---------------------------------------------------------------- land
def fbm(x, y, seed=0, oct=6, f=1.0, ridged=False):
    r = np.random.default_rng(seed)
    out = np.zeros(np.broadcast(x, y).shape)
    a = 1.0
    T = r.random((256, 256))
    for _ in range(oct):
        ox, oy = r.uniform(0, 256, 2)
        X, Y = x * f + ox, y * f + oy
        i, j = np.floor(X).astype(int), np.floor(Y).astype(int)
        u, v = X - i, Y - j
        u, v = u * u * u * (u * (6 * u - 15) + 10), v * v * v * (v * (6 * v - 15) + 10)
        g = lambda p, q: T[p % 256, q % 256]
        n = (g(i, j) * (1 - u) + g(i + 1, j) * u) * (1 - v) + (g(i, j + 1) * (1 - u) + g(i + 1, j + 1) * u) * v
        out += a * ((1 - abs(2 * n - 1)) if ridged else (2 * n - 1))
        a *= 0.5
        f *= 2.03
    return out


def grid_mesh(name, x, y, Z, m):
    X, Y = np.meshgrid(x, y, indexing="ij")
    n, k = X.shape
    i = (np.arange(n - 1)[:, None] * k + np.arange(k - 1)).ravel()
    return mesh_obj(name, np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([i, i + k, i + k + 1, i + 1], 1), m)


def lighthouse(pos, s=1.0, col=(1, 0.75, 0.4)):
    R = empty("lh")
    R.location = pos
    R.scale = (s,) * 3
    w = mat("lhw", hexc("D9DDD8"), 0.5)
    r = mat("lhr", hexc("B4302A"), 0.45)
    for a, b, m in ((0, 3, w), (3, 6, r), (6, 9, w)):
        q = lambda z: 1.5 - 0.075 * z
        lathe([(q(a), a), (q(b), b)], m).parent = R
    lathe([(1.35, 9), (1.4, 9.1), (1.35, 9.3), (0, 9.3)], r).parent = R
    g = emat("lamp", col, 60)
    lathe([(0.55, 9.3), (0.6, 10.4), (0, 10.4)], g).parent = R
    lathe([(0.95, 10.4), (0.8, 10.8), (0, 11.5)], r).parent = R
    return R, g


def island(cx, cy, rx, ry, h, m, seed=4, n=170):
    x = np.linspace(-1.3, 1.3, n)
    X, Y = np.meshgrid(x, x, indexing="ij")
    r = np.sqrt(X**2 + Y**2) + 0.28 * fbm(X, Y, seed, 5, 2.2)
    e = np.clip((1 - r) / 0.22, 0, 1)
    e = e * e * (3 - 2 * e)
    Z = h * e * (0.62 + 0.5 * fbm(X, Y, seed + 1, 6, 1.6) * 0.8 + 0.3 * np.clip(X, -1, 1)) - 1.5 * (1 - e)
    return grid_mesh("isl", x * rx + cx, x * ry + cy, Z, m)


def points_obj(P, r, m, name="pts"):
    """Many small spheres as one mesh."""
    P = np.asarray(P, float)
    r = np.broadcast_to(np.asarray(r, float), len(P))
    t = (1 + 5**0.5) / 2
    iv = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]) / math.sqrt(1 + t * t)
    fi = np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    v = (P[:, None] + r[:, None, None] * iv).reshape(-1, 3)
    f = (fi[None] + 12 * np.arange(len(P))[:, None, None]).reshape(-1, 3)
    return mesh_obj(name, v, f, m)


class Specks:
    """Snow / plankton / bubbles drifting in a box around a centre."""

    def __init__(s, n, half, r, m, vel=(0.3, 0.1, -0.5), seed=0):
        g = np.random.default_rng(seed)
        s.h = np.array(half, float)
        s.p = g.uniform(-1, 1, (n, 3)) * s.h
        s.ph = g.uniform(0, 6.28, (n, 3))
        s.v = np.array(vel, float)
        s.r = r * g.uniform(0.5, 1.4, n)
        s.o = points_obj(np.zeros((n, 3)), s.r, m)
        s.base = np.empty(len(s.o.data.vertices) * 3, np.float32)
        s.o.data.vertices.foreach_get("co", s.base)
        hide_shadow(s.o)

    def update(s, t, c=(0, 0, 0)):
        c = np.array(c, float)
        q = s.p + s.v * t + 0.12 * np.sin(t * 1.3 + s.ph)
        q = (q - c + s.h) % (2 * s.h) - s.h + c
        v = s.base.reshape(-1, 12, 3) + q[:, None]
        s.o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        s.o.data.update()


def text3d(txt, m, size=1, ext=0.12, bev=0.02, font=None, side=None):
    c = bpy.data.curves.new("txt", "FONT")
    c.body = txt
    c.size = size
    c.extrude = ext
    c.bevel_depth = bev
    c.bevel_resolution = 3
    c.align_x = "CENTER"
    c.align_y = "CENTER"
    c.space_character = 1.06
    if font:
        c.font = bpy.data.fonts.load(font)
    o = link(bpy.data.objects.new("txt", c))
    c.materials.append(m)
    return o
