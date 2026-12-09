"""SVG builders: realistic dark maps, island diagram, cross-sections, charts, icons."""
from lib import *

GOLD = '#FFC94A'; AMBER = '#F5B82E'; ORANGE = '#FF8A2A'; GREY = '#7C8AA5'; RED = '#ff4b3a'


def P(lon, lat):
    return ((lon - 103.55) * 3200, (1.50 - lat) * 3200)


def poly(pts):
    s = ''
    for k, (lo, la) in enumerate(pts):
        x, y = P(lo, la)
        s += ('M' if k == 0 else 'L') + f'{x:.1f},{y:.1f} '
    return s + 'Z'


SG = [(103.604,1.322),(103.615,1.338),(103.640,1.350),(103.655,1.372),(103.672,1.395),(103.690,1.420),(103.708,1.433),(103.728,1.447),(103.752,1.447),(103.770,1.452),(103.790,1.462),(103.810,1.470),(103.826,1.463),(103.835,1.450),(103.850,1.442),(103.868,1.433),(103.880,1.420),(103.895,1.418),(103.910,1.412),(103.930,1.410),(103.948,1.400),(103.962,1.392),(103.980,1.390),(103.996,1.385),(104.018,1.374),(104.032,1.360),(104.030,1.340),(104.010,1.330),(103.985,1.318),(103.960,1.308),(103.935,1.302),(103.905,1.296),(103.885,1.290),(103.868,1.276),(103.852,1.270),(103.835,1.266),(103.818,1.268),(103.800,1.275),(103.780,1.285),(103.760,1.292),(103.742,1.300),(103.725,1.306),(103.705,1.310),(103.690,1.300),(103.672,1.298),(103.650,1.296),(103.630,1.296),(103.612,1.303)]
JOHOR = [(103.50,1.55),(104.20,1.55),(104.20,1.39),(104.10,1.37),(104.06,1.40),(104.02,1.43),(103.98,1.443),(103.93,1.458),(103.88,1.470),(103.83,1.478),(103.79,1.475),(103.76,1.469),(103.72,1.463),(103.68,1.447),(103.65,1.422),(103.62,1.397),(103.60,1.372),(103.58,1.362),(103.50,1.36)]
JURONG = [(103.665,1.285),(103.690,1.292),(103.715,1.285),(103.728,1.272),(103.722,1.255),(103.700,1.245),(103.678,1.250),(103.662,1.265)]
SENTOSA = [(103.808,1.255),(103.830,1.258),(103.848,1.252),(103.842,1.243),(103.820,1.240),(103.806,1.246)]
BUKOM = [(103.756,1.238),(103.775,1.236),(103.772,1.224),(103.757,1.226)]
SEMAKAU = [(103.750,1.214),(103.766,1.213),(103.777,1.206),(103.774,1.193),(103.760,1.189),(103.749,1.198)]
UBIN = [(103.94,1.418),(103.98,1.416),(103.995,1.406),(103.97,1.401),(103.945,1.405)]
SMALL = [[(103.79,1.22),(103.80,1.222),(103.802,1.214),(103.79,1.213)],[(103.715,1.225),(103.728,1.228),(103.73,1.22),(103.716,1.218)],
         [(103.83,1.215),(103.845,1.218),(103.846,1.208),(103.832,1.207)],[(103.69,1.21),(103.70,1.214),(103.705,1.205),(103.69,1.203)]]

PLACES = {'SEMAKAU': (103.763, 1.203), 'TUAS': (103.632, 1.300), 'LORONG HALUS': (103.925, 1.403),
          'TUAS PORT': (103.607, 1.283), 'PASIR PANJANG': (103.765, 1.288), 'CITY': (103.85, 1.29), 'SAKENG': (103.772, 1.210)}


def sgmap(pid, highlight=None, labels=True, sea='#08101d'):
    """Returns an SVG string 1920x1088. Ids: {pid}land, {pid}sem (Semakau)."""
    land = poly(SG)
    islands = ''.join(f'<path d="{poly(p)}"/>' for p in [JURONG, SENTOSA, BUKOM, UBIN] + SMALL)
    lab = ''
    if labels:
        for name, (lo, la), dx, dy, sz in [('SINGAPORE', (103.83, 1.36), 0, 0, 30), ('MALAYSIA', (103.75, 1.515), 0, 0, 22), ('JURONG IS.', (103.695, 1.268), 0, 0, 13), ('SENTOSA', (103.827, 1.249), 0, 22, 13), ('SINGAPORE STRAIT', (103.93, 1.22), 0, 0, 16)]:
            x, y = P(lo, la)
            op = '.85' if sz > 20 else '.55'
            lab += f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="middle" font-size="{sz}" letter-spacing="{8 if sz>20 else 4}" fill="rgba(220,228,240,{op})" font-weight="700">{name}</text>'
    # graticule
    grat = ''
    for k in range(1, 12):
        grat += f'<line x1="{k*170}" y1="0" x2="{k*170}" y2="1088" stroke="rgba(255,255,255,.04)"/>'
    for k in range(1, 7):
        grat += f'<line x1="0" y1="{k*160}" x2="1920" y2="{k*160}" stroke="rgba(255,255,255,.04)"/>'
    sx, sy = P(*PLACES['SEMAKAU'])
    return f'''<svg viewBox="0 0 1920 1088" width="1920" height="1088" xmlns="http://www.w3.org/2000/svg">
<defs>
<radialGradient id="{pid}sea" cx="50%" cy="60%" r="75%"><stop offset="0" stop-color="#0f2036"/><stop offset="1" stop-color="{sea}"/></radialGradient>
<linearGradient id="{pid}lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26324a"/><stop offset="1" stop-color="#18202f"/></linearGradient>
<filter id="{pid}tx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="5" seed="4"/><feColorMatrix values="0 0 0 0 .55  0 0 0 0 .62  0 0 0 0 .7  0 0 0 .55 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="{pid}gl"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="1920" height="1088" fill="url(#{pid}sea)"/>
{grat}
<g fill="url(#{pid}lg)" stroke="#4a5d80" stroke-width="1.4">
<path id="{pid}johor" d="{poly(JOHOR)}" fill="#151c29"/>
<path id="{pid}land" d="{land}"/>
{islands}
</g>
<g opacity=".55" style="mix-blend-mode:overlay"><path d="{land}" filter="url(#{pid}tx)" fill="#fff"/><path d="{poly(JOHOR)}" filter="url(#{pid}tx)" fill="#fff"/></g>
<path id="{pid}coast" d="{land}" fill="none" stroke="rgba(150,180,230,.35)" stroke-width="3" filter="url(#{pid}gl)"/>
<path id="{pid}sem" d="{poly(SEMAKAU)}" fill="#3d5a3a" stroke="{GOLD}" stroke-width="2"/>
{lab}
</svg>'''


def pin(pid, name, lo, la, color=ORANGE, side='right', size=15, sub=None):
    x, y = P(lo, la)
    tx = x + 26 if side == 'right' else x - 26
    anc = 'start' if side == 'right' else 'end'
    subt = f'<text x="{tx:.0f}" y="{y+30:.0f}" text-anchor="{anc}" font-size="15" letter-spacing="3" fill="rgba(255,215,170,.85)">{sub}</text>' if sub else ''
    return (f'<g id="{pid}" opacity="0"><circle cx="{x:.0f}" cy="{y:.0f}" r="{size*2.2}" fill="{color}" opacity=".18"/>'
            f'<circle id="{pid}r" cx="{x:.0f}" cy="{y:.0f}" r="{size}" fill="none" stroke="{color}" stroke-width="2"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{size*0.45}" fill="{color}" stroke="#fff" stroke-width="2"/>'
            f'<text x="{tx:.0f}" y="{y+7:.0f}" text-anchor="{anc}" font-size="22" font-weight="700" letter-spacing="4" fill="#fff">{name}</text>{subt}</g>')


def pin_js(pid, t):
    return (tw(f'#{pid}', {'opacity': 0, 'y': -20}, {'opacity': 1, 'y': 0, 'duration': 0.45, 'ease': 'back.out(1.6)'}, t)
            + tw(f'#{pid}r', {'attr': {'r': 8}, 'opacity': 1}, {'attr': {'r': 40}, 'opacity': 0, 'duration': 1.2, 'repeat': 3, 'ease': 'power1.out'}, t + 0.2))


def route(rid, pts, color=GOLD, width=4, dash=False):
    xy = [P(*p) for p in pts]
    d = f'M{xy[0][0]:.0f},{xy[0][1]:.0f} '
    if len(xy) == 3:
        d += f'Q{xy[1][0]:.0f},{xy[1][1]:.0f} {xy[2][0]:.0f},{xy[2][1]:.0f}'
    elif len(xy) == 4:
        d += f'C{xy[1][0]:.0f},{xy[1][1]:.0f} {xy[2][0]:.0f},{xy[2][1]:.0f} {xy[3][0]:.0f},{xy[3][1]:.0f}'
    else:
        d += ' '.join(f'L{x:.0f},{y:.0f}' for x, y in xy[1:])
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width*4}" opacity=".18" stroke-linecap="round" id="{rid}g"/>'
            f'<path id="{rid}" d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')


def route_js(rid, t, dur=1.4):
    return draw(f'#{rid}', t, dur) + draw(f'#{rid}g', t, dur)


def map_cam(lo, la, scale):
    """camera tween params to center (lo,la) at given scale (wrapper 1920x1080, origin center)."""
    x, y = P(lo, la)
    return (960 - x) * scale, (540 - y) * scale


# ------------------------------------------------ Semakau island top view (stylized)
ISLE_OUT = "M250,250 C330,190 470,200 560,215 L760,190 C830,180 885,220 888,300 L892,430 C892,482 862,506 820,520 L640,560 C622,602 600,650 560,672 C480,706 370,702 300,672 C220,632 190,562 205,482 C215,420 200,330 250,250 Z"
ISLE_DIV = "M262,300 C360,320 470,400 520,470 L640,560"
FOREST = "M150,120 C205,150 240,230 228,330 C215,430 175,520 120,575 C92,500 105,330 150,120 Z"
CELLS = [  # 11 cells (polygons) inside phase-1 (north-east) area
    "M300,262 L420,232 L455,330 L352,318 Z", "M420,232 L540,222 L560,350 L455,330 Z", "M540,222 L650,208 L668,360 L560,350 Z",
    "M650,208 L760,194 L780,370 L668,360 Z", "M760,194 C830,184 880,222 884,300 L886,380 L780,370 Z",
    "M455,330 L560,350 L590,440 L520,470 C500,430 480,400 455,375 Z", "M560,350 L668,360 L690,455 L590,440 Z",
    "M668,360 L780,370 L790,470 L690,455 Z", "M780,370 L886,380 L888,440 C886,485 860,505 820,518 L792,470 Z",
    "M590,440 L690,455 L700,535 L640,560 L520,470 Z", "M690,455 L790,470 L820,518 L700,535 Z"]
CELL_C = [(380, 285), (490, 285), (604, 290), (716, 290), (826, 288), (510, 395), (624, 400), (728, 410), (838, 440), (610, 498), (752, 500)]
LAGOON = "M262,300 C360,320 470,400 520,470 L640,560 C622,602 600,650 560,672 C480,706 370,702 300,672 C220,632 190,562 205,482 C215,420 220,340 262,300 Z"


def isle(pid, show_cells=True, w=1500, x=210, y=60):
    cells = ''.join(f'<path id="{pid}c{k}" d="{d}" fill="rgba(30,60,90,.55)" stroke="rgba(245,184,46,.55)" stroke-width="2"/>' for k, d in enumerate(CELLS)) if show_cells else ''
    nums = ''.join(f'<text id="{pid}n{k}" x="{cx}" y="{cy+9}" text-anchor="middle" font-size="26" font-weight="700" fill="#fff" opacity="0" style="font-family:FTOswald">{k+1}</text>' for k, (cx, cy) in enumerate(CELL_C))
    h = int(w * 0.72)
    return f'''<svg viewBox="80 100 900 650" width="{w}" height="{h}" style="position:absolute;left:{x}px;top:{y}px" xmlns="http://www.w3.org/2000/svg">
<defs><filter id="{pid}gl"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="{pid}hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="10" stroke="rgba(120,200,255,.18)" stroke-width="3"/></pattern></defs>
<path id="{pid}forest" d="{FOREST}" fill="#244a2c" stroke="#5f9a5f" stroke-width="2" opacity="0"/>
<path id="{pid}lag" d="{LAGOON}" fill="rgba(40,110,170,.35)" opacity="0"/>
<path id="{pid}lagh" d="{LAGOON}" fill="url(#{pid}hatch)" opacity="0"/>
<g id="{pid}cells">{cells}</g>
<path id="{pid}div" d="{ISLE_DIV}" fill="none" stroke="#d9c79a" stroke-width="6" opacity="0"/>
<path id="{pid}out" d="{ISLE_OUT}" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linejoin="round" filter="url(#{pid}gl)"/>
<g id="{pid}nums">{nums}</g>
<rect id="{pid}mts" x="770" y="168" width="70" height="22" rx="3" fill="#d6dde8" opacity="0"/>
</svg>'''


# ------------------------------------------------ cross section
def xsec(pid, top='forest', w=1500, x=210, y=120, ash_label='ASH', show_labels=True):
    """Layered ground cut-away. Bands (y in 0..700 box): surface 0-60, soil 60-120, ash 120-420, membrane 420-436, seabed 436-600."""
    bands = [('surf', 0, 70, f'url(#{pid}pF)' if top == 'forest' else f'url(#{pid}pS)'), ('soil', 70, 130, f'url(#{pid}pS)'), ('ash', 130, 430, f'url(#{pid}pA)'),
             ('mem', 430, 446, '#0b0b0b'), ('sea', 446, 620, f'url(#{pid}pB)')]
    names = {'surf': 'GRASS & TREES', 'soil': 'SOIL COVER', 'ash': ash_label, 'mem': 'MEMBRANE', 'sea': 'SEABED'}
    pats = ''.join(f'<pattern id="{pid}p{k}" patternUnits="userSpaceOnUse" x="140" y="{yy}" width="1100" height="{hh}"><image href="assets/tex/{f}.jpg" x="0" y="0" width="1100" height="{hh}" preserveAspectRatio="xMidYMid slice"/></pattern>'
                   for k, f, yy, hh in [('F', 'forest', -100, 170), ('S', 'soil', 70, 60), ('A', 'ash', 130, 300), ('B', 'seabed', 446, 174)])
    g = ''
    for k, (nm, y0, y1, c) in enumerate(bands):
        if nm == 'surf' and top == 'forest':
            continue
        g += f'<rect id="{pid}{nm}" x="140" y="{y0}" width="1100" height="{y1-y0}" fill="{c}"/>'
    import random as _r
    rr = _r.Random(3)
    # canopy line (irregular) filled with real forest texture
    pts = [(140, 70), (140, 0)]
    xx = 140
    d = 'M140,70 L140,-20 '
    while xx < 1240:
        nx = min(xx + rr.uniform(26, 48), 1240)
        hy = -rr.uniform(28, 62) if top == 'forest' else -rr.uniform(0, 5)
        d += f'Q{(xx+nx)/2:.0f},{hy*1.5:.0f} {nx:.0f},{hy*0.55:.0f} '
        xx = nx
    canopy = d + 'L1240,70 Z'
    trees_g = f'<path id="{pid}trees" d="{canopy}" fill="{bands[0][3]}"/><path d="{canopy}" fill="none" stroke="rgba(160,220,140,.35)" stroke-width="1.5"/>'
    shade = (f'<rect x="140" y="70" width="1100" height="550" fill="url(#{pid}sh)"/>'
             f'<line x1="140" y1="130" x2="1240" y2="130" stroke="rgba(0,0,0,.5)" stroke-width="2"/><line x1="140" y1="430" x2="1240" y2="430" stroke="rgba(0,0,0,.6)" stroke-width="2"/>'
             f'<line x1="140" y1="438" x2="1240" y2="438" stroke="{GOLD}" stroke-width="1.2" opacity=".5"/>')
    tex = shade
    ticks = ''
    for k in range(0, 7):
        yy = k * 100
        ticks += f'<line x1="96" y1="{yy}" x2="124" y2="{yy}" stroke="rgba(255,255,255,.6)" stroke-width="2"/><text x="86" y="{yy+7}" text-anchor="end" font-size="20" fill="rgba(220,228,240,.8)">{k*5}m</text>'
        for j in range(1, 5):
            ticks += f'<line x1="110" y1="{yy+j*20}" x2="124" y2="{yy+j*20}" stroke="rgba(255,255,255,.3)" stroke-width="1"/>'
    labels = ''
    if show_labels:
        ys = {'surf': 35, 'soil': 100, 'ash': 280, 'mem': 438, 'sea': 540}
        for nm, yy in ys.items():
            col = GOLD if nm == 'ash' else '#fff'
            labels += (f'<g id="{pid}L{nm}" opacity="0"><line x1="1250" y1="{yy}" x2="1300" y2="{yy}" stroke="{col}" stroke-width="2"/><circle cx="1250" cy="{yy}" r="5" fill="{col}"/>'
                       f'<text x="1312" y="{yy+8}" font-size="24" font-weight="700" letter-spacing="4" fill="{col}">{names[nm]}</text></g>')
    arrows = ''.join(f'<path id="{pid}ar{k}" d="M{300+k*230},160 l0,60 m-12,-14 l12,14 l12,-14" stroke="#fff" stroke-width="3" fill="none" opacity="0"/>' for k in range(4))
    hgt = int(w * 0.5)
    return f'''<svg viewBox="0 -110 1560 760" width="{w}" height="{int(w*760/1560)}" style="position:absolute;left:{x}px;top:{y}px" xmlns="http://www.w3.org/2000/svg">
<defs><filter id="{pid}gl"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="{pid}sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>{pats}<clipPath id="{pid}clip"><rect id="{pid}clipr" x="140" y="-110" width="1100" height="740"/></clipPath></defs>
<g clip-path="url(#{pid}clip)"><g id="{pid}body">{g}{tex}{trees_g}
<rect id="{pid}ashglow" x="140" y="130" width="1100" height="300" fill="none" stroke="{GOLD}" stroke-width="4" filter="url(#{pid}gl)" opacity="0"/>{arrows}</g></g>
<g id="{pid}ticks" opacity="0">{ticks}</g>{labels}
</svg>'''


def xsec_js(pid, t, order_dt=0.28, labels=True):
    js = tw(f'#{pid}clipr', {'attr': {'height': 0}}, {'attr': {'height': 740}, 'duration': 1.3, 'ease': 'power3.inOut'}, t)
    js += appear(f'#{pid}ticks', t + 0.2, 0.5)
    if labels:
        for k, nm in enumerate(['surf', 'soil', 'ash', 'mem', 'sea']):
            js += tw(f'#{pid}L{nm}', {'opacity': 0, 'x': -20}, {'opacity': 1, 'x': 0, 'duration': 0.35}, t + 0.3 + k * order_dt)
    return js


def xsec_arrows(pid, t, n=3):
    js = ''
    for k in range(4):
        js += tw(f'#{pid}ar{k}', {'opacity': 0, 'y': -30}, {'opacity': 0.9, 'y': 160, 'duration': 1.1, 'ease': 'power1.in', 'repeat': n, 'delay': k * 0.15}, t)
    return js


# ------------------------------------------------ icons (24-unit paths)
ICON = {
 'truck': '<path d="M1 6h13v10H1zM14 10h5l3 3v3h-8z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="5" cy="18" r="2" fill="currentColor"/><circle cx="17" cy="18" r="2" fill="currentColor"/>',
 'fire': '<path d="M12 2c1 4 5 6 5 11a5 5 0 0 1-10 0c0-3 2-4 2-7 2 1 3 3 3 5 1-2 1-5 0-9z" fill="currentColor"/>',
 'bolt': '<path d="M13 2L4 14h6l-2 8 10-13h-6z" fill="currentColor"/>',
 'shield': '<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 12l3 3 5-6" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'binoc': '<circle cx="6" cy="15" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="18" cy="15" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6 11l2-7h3v7M18 11l-2-7h-3v7M10 14h4" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'wave': '<path d="M2 14c3-3 5-3 8 0s5 3 8 0 4-2 4-2M2 19c3-3 5-3 8 0s5 3 8 0" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'star': '<path d="M12 2l2.9 6.6 7.1.7-5.4 4.7 1.6 7L12 17.3 5.8 21l1.6-7L2 9.3l7.1-.7z" fill="currentColor"/>',
 'fish': '<path d="M2 12c4-6 12-6 16 0-4 6-12 6-16 0zM18 12l4-4v8z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="7" cy="11" r="1.2" fill="currentColor"/>',
 'drop': '<path d="M12 2c4 6 6 9 6 12a6 6 0 0 1-12 0c0-3 2-6 6-12z" fill="currentColor"/>',
 'moon': '<path d="M20 15A8 8 0 1 1 9 4a7 7 0 0 0 11 11z" fill="currentColor"/>',
 'bird': '<path d="M2 8c4 0 6 2 8 5 2-4 5-7 12-8-4 3-6 7-8 11-3 1-6-1-8-3-1 1-3 1-4 1 1-1 2-2 2-3-1-1-1-2-2-3z" fill="currentColor"/>',
 'clock': '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 6v6l4 3" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'pin': '<path d="M12 2a7 7 0 0 1 7 7c0 5-7 13-7 13S5 14 5 9a7 7 0 0 1 7-7z" fill="currentColor"/><circle cx="12" cy="9" r="2.5" fill="#000"/>',
 'building': '<path d="M3 21V8l6-3v16M9 21V3l9 3v15M3 21h18" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'road': '<path d="M8 2L4 22M16 2l4 20M12 4v3M12 10v3M12 16v3" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'factory': '<path d="M2 21V11l6 3v-3l6 3V5h4v16z" fill="none" stroke="currentColor" stroke-width="1.8"/>',
 'pump': '<path d="M4 20h16M6 20V9h8v11M14 12h4v-4h2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M10 3c1.5 2 2 3 2 4a2 2 0 0 1-4 0c0-1 .5-2 2-4z" fill="currentColor"/>',
 'ship': '<path d="M2 15h20l-3 5H5zM6 15V9h8v6M14 11h4v4M9 9V5h2v4" fill="none" stroke="currentColor" stroke-width="1.7"/>',
 'tree': '<path d="M12 2l6 8h-3l4 6h-5v6h-4v-6H5l4-6H6z" fill="none" stroke="currentColor" stroke-width="1.7"/>',
 'grass': '<path d="M3 21c1-5 2-8 4-10M7 21c0-6 1-10 3-14M12 21c0-5 1-9 4-12M17 21c0-4 1-7 4-9M2 21h20" fill="none" stroke="currentColor" stroke-width="1.7"/>',
 'bush': '<path d="M4 19a4 4 0 0 1 1-7 5 5 0 0 1 9-3 4 4 0 0 1 6 4 3 3 0 0 1-1 6zM12 19v3" fill="none" stroke="currentColor" stroke-width="1.7"/>',
 'hand': '<path d="M8 13V5a1.5 1.5 0 0 1 3 0v6V3.5a1.5 1.5 0 0 1 3 0V11 5a1.5 1.5 0 0 1 3 0v8c0 5-3 8-7 8-3 0-5-2-6-4l-2-4a1.5 1.5 0 0 1 2.5-1.5L8 14" fill="none" stroke="currentColor" stroke-width="1.6"/>',
 'leaf': '<path d="M4 20C4 9 10 4 21 3c0 11-6 17-15 17M4 20l9-9" fill="none" stroke="currentColor" stroke-width="1.8"/>',
}


def icon(name, size=64, color='#FFC94A', extra=''):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" style="color:{color};{extra}">{ICON[name]}</svg>'
