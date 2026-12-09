"""Fact TR Semakau — HyperFrames generator core.
All times are GLOBAL seconds (MP3 time). Emitter converts to part-local."""
import json, re, random, math

FPS = 30
_rng = random.Random(7)


def q(t):  # snap to frame
    return round(t * FPS) / FPS


class Film:
    def __init__(self):
        self.items = []   # dict(t0, html, js, z)
        self.n = 0
        self.sfx = []     # (time, kind, gain)
        self.bg = []      # (time, mode) background switches
        self.dust = []    # (time, opacity)
        self.plan = []    # (t0, t1, desc) for edit_plan.md

    def uid(self, p='e'):
        self.n += 1
        return f"{p}{self.n}"

    def add(self, t0, html='', js='', z=10):
        self.items.append(dict(t0=q(t0), html=html, js=js, z=z))

    def note(self, t0, t1, desc):
        self.plan.append((q(t0), q(t1), desc))

    def fx(self, t, kind, gain=1.0):
        self.sfx.append((t, kind, gain))

    # ---------------- emit -----------------
    def emit_part(self, name, P0, P1, path):
        dur = q(P1 - P0)
        body, js = [], []
        def loc(m):
            return f"{max(0.0, float(m.group(1)) - P0):.3f}"
        for it in sorted(self.items, key=lambda i: (i['z'], i['t0'])):
            if not (P0 - 1e-6 <= it['t0'] < P1 - 1e-6):
                continue
            h = re.sub(r'@T\(([-\d.]+)\)', loc, it['html'])
            # clamp durations past part end
            def clampdur(m):
                s, d = float(m.group(1)), float(m.group(2))
                d = min(d, dur - s)
                return f'data-start="{s:.3f}" data-duration="{max(d, 0.034):.3f}"'
            h = re.sub(r'data-start="([\d.]+)" data-duration="([\d.]+)"', clampdur, h)
            body.append(h)
            js.append(re.sub(r'@T\(([-\d.]+)\)', loc, it['js']))
        # backgrounds + dust: persistent layers
        bgjs = []
        for t, mode in self.bg:
            if P0 - 1e-6 <= t < P1:
                tt = max(0, t - P0)
                bgjs.append(f"tl.to('#bgA',{{opacity:{1 if mode=='A' else 0},duration:0.35,ease:'power1.inOut'}},{tt:.3f});")
                bgjs.append(f"tl.to('#bgB',{{opacity:{1 if mode=='B' else 0},duration:0.35,ease:'power1.inOut'}},{tt:.3f});")
        # initial bg state = last switch before P0
        prev = [m for t, m in self.bg if t < P0]
        m0 = prev[-1] if prev else 'A'
        dprev = [o for t, o in self.dust if t < P0]
        d0 = dprev[-1] if dprev else 0
        for t, o in self.dust:
            if P0 - 1e-6 <= t < P1:
                bgjs.append(f"tl.to('#dust',{{opacity:{o},duration:0.4}},{max(0,t-P0):.3f});")
        dots, dotjs = [], []
        r = random.Random(hash(name) & 0xffff)
        for i in range(46):
            x, y = r.uniform(0, 1920), r.uniform(0, 1150)
            s = r.uniform(2, 5.5)
            dots.append(f'<div id="pd{i}" class="dot" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;opacity:{r.uniform(.25,.9):.2f}"></div>')
            dy = -r.uniform(120, 320) * dur / 60
            dx = r.uniform(-60, 60) * dur / 60
            dotjs.append(f"tl.fromTo('#pd{i}',{{x:0,y:0}},{{x:{dx:.0f},y:{dy:.0f},duration:{dur:.3f},ease:'none'}},0);")
        html = f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<script src="assets/js/gsap.min.js"></script>
<link rel="stylesheet" href="assets/css/fx.css">
<style>@font-face{{font-family:FTOswald;src:url('assets/fonts/oswald-latin-500-normal.woff2') format('woff2');font-weight:500;font-style:normal;font-display:block}}@font-face{{font-family:FTOswald;src:url('assets/fonts/oswald-latin-600-normal.woff2') format('woff2');font-weight:600;font-style:normal;font-display:block}}@font-face{{font-family:FTOswald;src:url('assets/fonts/oswald-latin-700-normal.woff2') format('woff2');font-weight:700;font-style:normal;font-display:block}}@font-face{{font-family:FTInter;src:url('assets/fonts/inter-latin-400-normal.woff2') format('woff2');font-weight:400;font-style:normal;font-display:block}}@font-face{{font-family:FTInter;src:url('assets/fonts/inter-latin-600-normal.woff2') format('woff2');font-weight:600;font-style:normal;font-display:block}}@font-face{{font-family:FTInter;src:url('assets/fonts/inter-latin-700-normal.woff2') format('woff2');font-weight:700;font-style:normal;font-display:block}}@font-face{{font-family:FTInter;src:url('assets/fonts/inter-latin-800-normal.woff2') format('woff2');font-weight:800;font-style:normal;font-display:block}}</style>
</head>
<body>
<div id="root" data-composition-id="{name}" data-start="0" data-duration="{dur:.3f}" data-width="1920" data-height="1080">
<div id="bgA" class="L bgA" style="opacity:{1 if m0=='A' else 0}"><div class="L grid"></div></div>
<div id="bgB" class="L bgB" style="opacity:{1 if m0=='B' else 0}"><div class="L gridB"></div></div>
{chr(10).join(body)}
<div id="dust" class="L" style="opacity:{d0};z-index:900;pointer-events:none">{''.join(dots)}</div>
<div id="vigx" class="L vig" style="z-index:950"></div>
<div id="wm">Fact TR</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(bgjs)}
{chr(10).join(dotjs)}
{chr(10).join(js)}
tl.set({{}},{{}},{dur:.3f});
window.__timelines = window.__timelines || {{}};
window.__timelines["{name}"] = tl;
</script>
</body>
</html>'''
        open(path, 'w').write(html)
        return dur


F = Film()

# ---------------------------------------------------------------- helpers

def T(t):
    return f"@T({q(t):.3f})"


def clipattr(t0, t1):
    return f'data-start="{T(t0)}" data-duration="{q(t1)-q(t0):.3f}"'


def J(d):
    return json.dumps(d).replace('"ease": "', "\"ease\":\"")


def tw(sel, fr, to, t):
    to = dict(to)
    return f"tl.fromTo('{sel}',{json.dumps(fr)},{json.dumps(to)},{T(t)});\n"


def tto(sel, to, t):
    return f"tl.to('{sel}',{json.dumps(to)},{T(t)});\n"


def tset(sel, to, t):
    return f"tl.set('{sel}',{json.dumps(to)},{T(t)});\n"


AI_LEN = 4.03
REAL_LEN = 2.6


def media_len(src):
    return AI_LEN if '/ai_' in src else REAL_LEN


# ---------------------------------------------------------------- footage

def shot(src, t0, t1, ms=0.0, move='in', amt=0.06, z=10, rate=None, x=0, y=0, w=1920, h=1080,
         radius=0, frame=None, fade_in=0.0, fade_out=0.0, enter=None, desc=None, zoom0=None):
    """Video in an untimed wrapper (wrapper animates), video itself is the timed clip."""
    i = F.uid('v')
    d = q(t1) - q(t0)
    L = media_len(src)
    if rate is None:
        rate = min(1.0, max(0.35, (L - ms - 0.04) / d))
    rate = round(rate, 3)
    style = f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};border-radius:{radius}px;opacity:0"
    html = (f'<div id="{i}w" class="vw" style="{style}"><div id="{i}m" class="L" style="width:{w}px;height:{h}px">'
            f'<video id="{i}" class="clip" src="{src}" {clipattr(t0,t1)} data-media-start="{ms:.3f}" '
            f'data-playback-rate="{rate}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover"></video></div></div>')
    js = ''
    if enter == 'box':
        js += tw(f'#{i}w', {'opacity': 0, 'scale': 0.94, 'y': 30}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.5, 'ease': 'power3.out'}, t0)
    elif fade_in > 0:
        js += tw(f'#{i}w', {'opacity': 0}, {'opacity': 1, 'duration': fade_in, 'ease': 'power1.inOut'}, t0)
    else:
        js += tset(f'#{i}w', {'opacity': 1}, t0)
    if fade_out > 0:
        js += tto(f'#{i}w', {'opacity': 0, 'duration': fade_out, 'ease': 'power1.in'}, t1 - fade_out)
    else:
        js += tset(f'#{i}w', {'opacity': 0}, t1)
    z0 = zoom0 or 1.0
    if move == 'in':
        js += tw(f'#{i}m', {'scale': z0}, {'scale': z0 + amt, 'duration': d, 'ease': 'none'}, t0)
    elif move == 'out':
        js += tw(f'#{i}m', {'scale': z0 + amt}, {'scale': z0, 'duration': d, 'ease': 'none'}, t0)
    elif move in ('left', 'right'):
        dx = w * amt * 0.5 * (1 if move == 'right' else -1)
        js += tw(f'#{i}m', {'scale': 1 + amt, 'x': -dx}, {'scale': 1 + amt, 'x': dx, 'duration': d, 'ease': 'none'}, t0)
    elif move in ('up', 'down'):
        dy = h * amt * 0.5 * (1 if move == 'down' else -1)
        js += tw(f'#{i}m', {'scale': 1 + amt, 'y': -dy}, {'scale': 1 + amt, 'y': dy, 'duration': d, 'ease': 'none'}, t0)
    F.add(t0, html, js, z)
    if frame:
        boxline(t0, t1, x, y, w, h, frame, z + 1, enter == 'box')
    F.note(t0, t1, desc or f"VIDEO {src.split('/')[-1]} @{ms:.1f}s x{rate}")
    return i


def boxline(t0, t1, x, y, w, h, kind='B', z=21, pop=True, radius=18):
    i = F.uid('bl')
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="2" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}">'
            f'<div id="{i}c" class="boxline box{kind}" style="left:0;top:0;width:{w-4}px;height:{h-4}px;border-radius:{radius}px"></div></div>')
    js = ''
    if pop:
        js += tw(f'#{i}c', {'opacity': 0, 'scale': 0.94, 'y': 30}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.5, 'ease': 'power3.out'}, t0)
    js += tto(f'#{i}c', {'opacity': 0, 'duration': 0.2}, t1 - 0.2)
    F.add(t0, html, js, z)


def photo(src, t0, t1, x=0, y=0, w=1920, h=1080, z=10, move='in', amt=0.07, frame=None, radius=None,
          enter='fade', exit_=0.25, pos='50% 50%', desc=None, filt=None, parallax=False):
    """Still image with Ken Burns inside a timed box (img animated as child)."""
    i = F.uid('p')
    d = q(t1) - q(t0)
    if radius is None:
        radius = 18 if frame else 0
    fst = f"filter:{filt};" if filt else ''
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="1" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}">'
            f'<div id="{i}b" class="abs" style="left:0;top:0;width:{w}px;height:{h}px;border-radius:{radius}px;overflow:hidden;background:#000">'
            f'<img id="{i}i" src="{src}" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};{fst}"></div>'
            + (f'<div id="{i}f" class="boxline box{frame}" style="left:0;top:0;width:{w-4}px;height:{h-4}px;border-radius:{radius}px"></div>' if frame else '')
            + '</div>')
    js = ''
    if enter == 'box':
        js += tw(f'#{i}b', {'opacity': 0, 'scale': 0.93, 'y': 34}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.55, 'ease': 'power3.out'}, t0)
        if frame:
            js += tw(f'#{i}f', {'opacity': 0, 'scale': 0.93, 'y': 34}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.55, 'ease': 'power3.out'}, t0)
    elif enter == 'wipe':
        js += tw(f'#{i}b', {'clipPath': 'inset(0% 100% 0% 0%)'}, {'clipPath': 'inset(0% 0% 0% 0%)', 'duration': 0.6, 'ease': 'power3.inOut'}, t0)
        if frame:
            js += tw(f'#{i}f', {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0 + 0.4)
    elif enter == 'fade':
        js += tw(f'#{i}b', {'opacity': 0}, {'opacity': 1, 'duration': 0.35, 'ease': 'power1.out'}, t0)
    if exit_:
        js += tto(f'#{i}b', {'opacity': 0, 'duration': exit_}, t1 - exit_)
        if frame:
            js += tto(f'#{i}f', {'opacity': 0, 'duration': exit_}, t1 - exit_)
    if move == 'in':
        js += tw(f'#{i}i', {'scale': 1.0}, {'scale': 1 + amt, 'duration': d, 'ease': 'none'}, t0)
    elif move == 'out':
        js += tw(f'#{i}i', {'scale': 1 + amt}, {'scale': 1.0, 'duration': d, 'ease': 'none'}, t0)
    elif move in ('left', 'right'):
        dx = w * amt * 0.45 * (1 if move == 'right' else -1)
        js += tw(f'#{i}i', {'scale': 1 + amt, 'x': -dx}, {'scale': 1 + amt, 'x': dx, 'duration': d, 'ease': 'none'}, t0)
    elif move in ('up', 'down'):
        dy = h * amt * 0.45 * (1 if move == 'down' else -1)
        js += tw(f'#{i}i', {'scale': 1 + amt, 'y': -dy}, {'scale': 1 + amt, 'y': dy, 'duration': d, 'ease': 'none'}, t0)
    F.add(t0, html, js, z)
    F.note(t0, t1, desc or f"PHOTO {src.split('/')[-1]}")
    return i


def card(src, t0, t1, cx=960, cy=520, w=1180, h=664, mode='B', move='in', amt=0.08, pos='50% 50%', desc=None, z=20):
    """Framed photo on the documentary background (Mode A/B)."""
    F.bg.append((q(t0), mode))
    return photo(src, t0, t1, cx - w // 2, cy - h // 2, w, h, z=z, move=move, amt=amt, frame=mode, enter='box', pos=pos, desc=desc)


def vcard(src, t0, t1, cx=960, cy=520, w=1180, h=664, mode='B', ms=0.0, move='in', amt=0.08, desc=None, z=20, rate=None):
    F.bg.append((q(t0), mode))
    return shot(src, t0, t1, ms=ms, move=move, amt=amt, z=z, x=cx - w // 2, y=cy - h // 2, w=w, h=h, radius=18, frame=mode, enter='box', desc=desc, rate=rate)


def still(src, t0, t1, z=10, move='in', amt=0.05, filt=None, desc=None, enter='none'):
    return photo(src, t0, t1, z=z, move=move, amt=amt, enter=enter, exit_=0, filt=filt, desc=desc)


def bgmode(t, mode):
    F.bg.append((q(t), mode))


def dust(t, o):
    F.dust.append((q(t), o))


# ---------------------------------------------------------------- text graphics

def pill(text, t0, t1, x, y, kind='', sub=None, z=60, dot=True):
    i = F.uid('pl')
    subh = f'<span id="{i}s" class="ps">{sub}</span>' if sub else ''
    doth = f'<span id="{i}d" class="pd"></span>' if dot else ''
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:{x}px;top:{y}px;z-index:{z}">'
            f'<div id="{i}c" class="pill {kind}" style="position:relative">{doth}<span id="{i}t" class="pt">{text}</span>{subh}</div></div>')
    js = tw(f'#{i}c', {'scaleX': 0.0, 'opacity': 0}, {'scaleX': 1, 'opacity': 1, 'duration': 0.42, 'ease': 'power3.out'}, t0)
    if dot:
        js += tw(f'#{i}d', {'scale': 0}, {'scale': 1, 'duration': 0.3, 'ease': 'back.out(2)'}, t0 + 0.08)
    js += tw(f'#{i}t', {'opacity': 0, 'x': -14}, {'opacity': 1, 'x': 0, 'duration': 0.35, 'ease': 'power2.out'}, t0 + 0.14)
    if sub:
        js += tw(f'#{i}s', {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0 + 0.3)
    js += tto(f'#{i}c', {'opacity': 0, 'y': -8, 'duration': 0.22}, t1 - 0.22)
    F.add(t0, html, js, z)
    return i


def lower3(l1, l2, t0, t1, x=110, bottom=150, z=60):
    i = F.uid('lt')
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:0;top:0;width:1920px;height:1080px;z-index:{z}">'
            f'<div class="L" style="background:linear-gradient(0deg,rgba(0,0,0,.55),rgba(0,0,0,0) 40%)"></div>'
            f'<div class="lt" style="left:{x}px;bottom:{bottom}px"><div id="{i}b" class="bar"></div><div>'
            f'<div class="mask"><span id="{i}1" class="l1">{l1}</span></div>'
            f'<div class="mask"><span id="{i}2" class="l2">{l2}</span></div></div></div></div>')
    js = tw(f'#{i}b', {'scaleY': 0}, {'scaleY': 1, 'duration': 0.4, 'ease': 'power3.out'}, t0)
    js += tw(f'#{i}1', {'y': 70}, {'y': 0, 'duration': 0.5, 'ease': 'power3.out'}, t0 + 0.1)
    js += tw(f'#{i}2', {'y': 40, 'opacity': 0}, {'y': 0, 'opacity': 1, 'duration': 0.45, 'ease': 'power3.out'}, t0 + 0.25)
    js += tto(f'#{i}1', {'y': -70, 'duration': 0.3, 'ease': 'power2.in'}, t1 - 0.32)
    js += tto(f'#{i}2', {'opacity': 0, 'duration': 0.25}, t1 - 0.3)
    js += tto(f'#{i}b', {'scaleY': 0, 'duration': 0.3}, t1 - 0.3)
    F.add(t0, html, js, z)
    return i


def text(t0, t1, html_inner, x, y, w=None, align='left', z=55, enter='rise', exit_=0.25, cls='', style='', delay=0.0, origin='50% 50%'):
    i = F.uid('tx')
    wst = f"width:{w}px;" if w else ''
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:{x}px;top:{y}px;{wst}text-align:{align};z-index:{z}">'
            f'<div id="{i}c" class="{cls}" style="{style};transform-origin:{origin}">{html_inner}</div></div>')
    js = ''
    ts = t0 + delay
    if enter == 'rise':
        js += tw(f'#{i}c', {'opacity': 0, 'y': 46}, {'opacity': 1, 'y': 0, 'duration': 0.5, 'ease': 'power3.out'}, ts)
    elif enter == 'slam':
        js += tw(f'#{i}c', {'opacity': 0, 'scale': 1.35, 'filter': 'blur(14px)'}, {'opacity': 1, 'scale': 1, 'filter': 'blur(0px)', 'duration': 0.5, 'ease': 'expo.out'}, ts)
    elif enter == 'fade':
        js += tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': 0.5}, ts)
    elif enter == 'wipe':
        js += tw(f'#{i}c', {'clipPath': 'inset(0% 100% 0% 0%)'}, {'clipPath': 'inset(0% 0% 0% 0%)', 'duration': 0.55, 'ease': 'power3.inOut'}, ts)
    elif enter == 'blur':
        js += tw(f'#{i}c', {'opacity': 0, 'filter': 'blur(10px)', 'scale': 1.12}, {'opacity': 1, 'filter': 'blur(0px)', 'scale': 1, 'duration': 0.8, 'ease': 'power3.out'}, ts)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'duration': exit_}, t1 - exit_)
    F.add(t0, html, js, z)
    return i


def fmtjs(dec, comma=True):
    if comma:
        return f"(function(v){{return v.toLocaleString('en-US',{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})}})"
    return f"(function(v){{return v.toFixed({dec})}})"


def counter(t0, t1, v0, v1, land, x, y, size=200, color='#FFC94A', pre='', suf='', dec=0, comma=True,
            unit=None, unit_size=34, align='center', w=1400, z=56, sufsize=None, glow=True, ease='power2.out', exit_=0.25):
    """Number rolls v0→v1 and lands exactly at `land` (global)."""
    i = F.uid('ct')
    sufsize = sufsize or int(size * 0.55)
    g = 'glow' if glow else 'wglow'
    unith = f'<div id="{i}u" class="lbl" style="font-size:{unit_size}px;letter-spacing:8px;margin-top:{int(size*0.08)}px;color:#e9edf5">{unit}</div>' if unit else ''
    start = fmtjs(dec, comma)(v0) if False else None
    init = f"{v0:,.{dec}f}" if comma else f"{v0:.{dec}f}"
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};z-index:{z}">'
            f'<div id="{i}c"><div class="num {g}" style="font-size:{size}px;color:{color}">'
            f'<span style="font-size:{sufsize}px">{pre}</span><span id="{i}n">{init}</span><span style="font-size:{sufsize}px">{suf}</span></div>{unith}</div></div>')
    roll = max(0.4, q(land) - q(t0) - 0.1)
    js = tw(f'#{i}c', {'opacity': 0, 'y': 40}, {'opacity': 1, 'y': 0, 'duration': 0.4, 'ease': 'power3.out'}, t0)
    js += (f"(function(){{var o={{v:{v0}}};var f={fmtjs(dec, comma)};tl.fromTo(o,{{v:{v0}}},{{v:{v1},duration:{roll:.3f},ease:'{ease}',"
           f"onUpdate:function(){{document.getElementById('{i}n').textContent=f(o.v)}}}},{T(t0+0.1)});}})();\n")
    js += tw(f'#{i}n', {'textShadow': '0 0 0px rgba(255,200,80,0)'}, {'textShadow': '0 0 60px rgba(255,200,80,.95)', 'duration': 0.15, 'yoyo': True, 'repeat': 1}, land)
    if unit:
        js += tw(f'#{i}u', {'opacity': 0, 'y': 20}, {'opacity': 1, 'y': 0, 'duration': 0.4}, t0 + 0.25)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'duration': exit_}, t1 - exit_)
    F.add(t0, html, js, z)
    F.fx(land, 'hit', 0.8)
    return i


def flash(t, dur=0.5, color='rgba(255,170,80,.85)', z=880, kind='leak'):
    i = F.uid('fl')
    if kind == 'leak':
        bg = f"radial-gradient(60% 80% at 75% 40%,{color},rgba(255,80,20,.35) 45%,rgba(0,0,0,0) 75%)"
    elif kind == 'white':
        bg = 'rgba(255,255,255,.9)'
    else:
        bg = '#000'
    html = f'<div id="{i}" class="clip abs" {clipattr(t-0.02,t+dur)} data-track-index="4" style="left:0;top:0;width:1920px;height:1080px;z-index:{z}"><div id="{i}c" class="L" style="background:{bg};mix-blend-mode:{"screen" if kind!="black" else "normal"}"></div></div>'
    js = tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': dur * 0.35, 'ease': 'power2.out'}, t - 0.02)
    js += tto(f'#{i}c', {'opacity': 0, 'duration': dur * 0.6, 'ease': 'power2.in'}, t - 0.02 + dur * 0.38)
    F.add(t, html, js, z)


def blackfade(t0, t1, z=870, a0=1, a1=0):
    i = F.uid('bk')
    html = f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="4" style="left:0;top:0;width:1920px;height:1080px;z-index:{z}"><div id="{i}c" class="L" style="background:#000"></div></div>'
    js = tw(f'#{i}c', {'opacity': a0}, {'opacity': a1, 'duration': q(t1) - q(t0), 'ease': 'power1.inOut'}, t0)
    F.add(t0, html, js, z)


def svgscene(t0, t1, svg, js_extra='', z=30, enter='fade', exit_=0.3, x=0, y=0, w=1920, h=1080, cam=None, note=None):
    """Raw SVG layer; js_extra may reference ids inside. cam = list of (t, scale, x, y, dur)."""
    i = F.uid('sv')
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="2" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}">'
            f'<div id="{i}c" class="abs" style="left:0;top:0;width:{w}px;height:{h}px;transform-origin:50% 50%">{svg}</div>'
            + (f'<div class="note" style="right:36px;top:30px">{note}</div>' if note else '') + '</div>')
    js = ''
    if enter == 'fade':
        js += tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': 0.4}, t0)
    elif enter == 'zoom':
        js += tw(f'#{i}c', {'opacity': 0, 'scale': 1.12}, {'opacity': 1, 'scale': 1, 'duration': 0.8, 'ease': 'power3.out'}, t0)
    if cam:
        for (tc, sc, cx, cy, du) in cam:
            js += tto(f'#{i}c', {'scale': sc, 'x': cx, 'y': cy, 'duration': du, 'ease': 'power2.inOut'}, tc)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'duration': exit_}, t1 - exit_)
    js += js_extra
    F.add(t0, html, js, z)
    return i


def draw(sel, t, dur=1.0, ease='power2.inOut', length=4000):
    return tw(sel, {'strokeDasharray': length, 'strokeDashoffset': length}, {'strokeDashoffset': 0, 'duration': dur, 'ease': ease}, t)


def appear(sel, t, dur=0.4, y=0, scale=None, ease='power3.out'):
    fr, to = {'opacity': 0}, {'opacity': 1, 'duration': dur, 'ease': ease}
    if y:
        fr['y'] = y; to['y'] = 0
    if scale is not None:
        fr['scale'] = scale; to['scale'] = 1
        fr['transformOrigin'] = '50% 50%'; to['transformOrigin'] = '50% 50%'
    return tw(sel, fr, to, t)


def hide(sel, t, dur=0.3):
    return tto(sel, {'opacity': 0, 'duration': dur}, t)
