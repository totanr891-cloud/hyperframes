"""Roy Tv 26 Rockets Short — HyperFrames generator core (1080x1920, one composition).
All times are global MP3 seconds."""
import json, math, random

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open('/home/user/hyperframes/rocket/analysis/words.json'))


def q(t):
    return round(t * FPS) / FPS


def _n(s):
    import re
    return re.sub(r'[^\w]', '', s.replace(',', '').replace('़', '')).lower()


def w(text, after=0.0):
    k = _n(text)
    for x in WORDS:
        if x['s'] >= after - 0.01 and k in _n(x['w']):
            return x['s']
    raise KeyError(f'{text} after {after}')


def we(text, after=0.0):
    k = _n(text)
    for x in WORDS:
        if x['s'] >= after - 0.01 and k in _n(x['w']):
            return x['e']
    raise KeyError(text)


class Film:
    def __init__(self):
        self.html = []   # (z, html)
        self.js = []
        self.n = 0
        self.sfx = []    # (t, kind, gain)
        self.notes = []  # (t0, t1, desc)
        self.bg = []     # (t, mode)
        self.real = []   # (name, t0, t1)

    def uid(self, p='e'):
        self.n += 1
        return f'{p}{self.n}'

    def add(self, html, js='', z=10):
        self.html.append((z, html))
        if js:
            self.js.append(js)

    def fx(self, t, kind, gain=1.0):
        self.sfx.append((round(t, 3), kind, gain))

    def note(self, t0, t1, d):
        self.notes.append((q(t0), q(t1), d))


F = Film()


def T(t):
    return f'{q(t):.3f}'


def ca(t0, t1, track=1):
    return f'data-start="{T(t0)}" data-duration="{q(t1) - q(t0):.3f}" data-track-index="{track}"'


def tw(sel, fr, to, t):
    return f"tl.fromTo('{sel}',{json.dumps(fr)},{json.dumps(to)},{T(t)});\n"


def tto(sel, to, t):
    return f"tl.to('{sel}',{json.dumps(to)},{T(t)});\n"


def tset(sel, to, t):
    return f"tl.set('{sel}',{json.dumps(to)},{T(t)});\n"


def raw(js):
    F.js.append(js)


# ------------------------------------------------------------- layers

def layer(t0, t1, inner, z=20, track=2, style='', lid=None):
    i = lid or F.uid('ly')
    F.add(f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:0;top:0;width:{W}px;height:{H}px;z-index:{z};{style}">{inner}</div>', z=z)
    return i


def video(src, t0, t1, ms=0.0, rate=1.0, x=0, y=0, w=W, h=H, z=10, radius=0, frame=False, enter='cut', amt=0.06,
          move='in', origin='50% 50%', track=0, bg=None, desc=None, exit_=0.0):
    """Timed video in an animated wrapper. frame=True -> rounded orange-glow frame over blurred bg copy."""
    i = F.uid('v')
    d = q(t1) - q(t0)
    out = ''
    js = ''
    if bg:
        out += (f'<div id="{i}bgw" class="vw" style="left:0;top:0;width:{W}px;height:{H}px;z-index:{z};filter:brightness(.4)">'
                f'<video id="{i}bg" class="clip" src="{bg}" {ca(t0, t1, track + 10)} data-media-start="{ms:.3f}" data-playback-rate="{rate}" muted playsinline></video></div>')
        js += tw(f'#{i}bgw', {'scale': 1.15}, {'scale': 1.25, 'duration': d, 'ease': 'none'}, t0)
    out += (f'<div id="{i}w" class="vw" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z + 1};border-radius:{radius}px;opacity:0">'
            f'<div id="{i}m" class="abs" style="left:0;top:0;width:{w}px;height:{h}px;transform-origin:{origin}">'
            f'<video id="{i}" class="clip" src="{src}" {ca(t0, t1, track)} data-media-start="{ms:.3f}" data-playback-rate="{rate}" muted playsinline '
            f'style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover"></video></div></div>')
    if frame:
        out += f'<div id="{i}f" class="oframe" style="left:{x - 2}px;top:{y - 2}px;width:{w}px;height:{h}px;z-index:{z + 2};opacity:0"></div>'
    if enter == 'cut':
        js += tset(f'#{i}w', {'opacity': 1}, t0)
        if frame:
            js += tset(f'#{i}f', {'opacity': 1}, t0)
    elif enter == 'pop':
        js += tw(f'#{i}w', {'opacity': 0, 'scale': 0.9, 'y': 40}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.45, 'ease': 'back.out(1.6)'}, t0)
        if frame:
            js += tw(f'#{i}f', {'opacity': 0, 'scale': 0.9, 'y': 40}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.45, 'ease': 'back.out(1.6)'}, t0)
    elif enter == 'fade':
        js += tw(f'#{i}w', {'opacity': 0}, {'opacity': 1, 'duration': 0.35}, t0)
        if frame:
            js += tw(f'#{i}f', {'opacity': 0}, {'opacity': 1, 'duration': 0.35}, t0)
    elif enter == 'whip':
        js += tw(f'#{i}w', {'opacity': 1, 'y': -700, 'filter': 'blur(24px)'}, {'y': 0, 'filter': 'blur(0px)', 'duration': 0.34, 'ease': 'power3.out'}, t0)
    if move == 'in':
        js += tw(f'#{i}m', {'scale': 1.0}, {'scale': 1 + amt, 'duration': d, 'ease': 'sine.inOut'}, t0)
    elif move == 'out':
        js += tw(f'#{i}m', {'scale': 1 + amt}, {'scale': 1.0, 'duration': d, 'ease': 'sine.inOut'}, t0)
    elif move == 'up':
        js += tw(f'#{i}m', {'scale': 1 + amt, 'y': 30}, {'scale': 1 + amt * 1.4, 'y': -30, 'duration': d, 'ease': 'sine.inOut'}, t0)
    if exit_:
        js += tto(f'#{i}w', {'opacity': 0, 'duration': exit_}, t1 - exit_)
        if frame:
            js += tto(f'#{i}f', {'opacity': 0, 'duration': exit_}, t1 - exit_)
    js += tset(f'#{i}w', {'opacity': 0}, t1)
    if frame:
        js += tset(f'#{i}f', {'opacity': 0}, t1)
    F.add(out, js, z)
    F.note(t0, t1, desc or f"VIDEO {src.split('/')[-1]} ms={ms} x{rate}")
    return i


def photo(src, t0, t1, x=40, y=200, w=1000, h=1500, z=12, frame=True, amt=0.06, origin='50% 50%', enter='pop', exit_=0.25,
          blurbg=True, pos='50% 50%', credit=None, desc=None, track=3, move='in'):
    i = F.uid('p')
    d = q(t1) - q(t0)
    out = f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:0;top:0;width:{W}px;height:{H}px;z-index:{z}">'
    if blurbg:
        out += (f'<div id="{i}bg" class="L" style="overflow:hidden"><img src="{src}" style="position:absolute;left:-80px;top:-80px;width:{W + 160}px;height:{H + 160}px;'
                f'object-fit:cover;filter:blur(38px) brightness(.45) saturate(1.2)"></div>')
    cr = f'<div class="credit">{credit}</div>' if credit else ''
    out += (f'<div id="{i}b" class="vw" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:36px">'
            f'<img id="{i}i" src="{src}" style="object-position:{pos};transform-origin:{origin}">{cr}</div>')
    if frame:
        out += f'<div id="{i}f" class="oframe" style="left:{x - 2}px;top:{y - 2}px;width:{w}px;height:{h}px"></div>'
    out += '</div>'
    js = ''
    tgt = [f'#{i}b'] + ([f'#{i}f'] if frame else [])
    for s in tgt:
        if enter == 'pop':
            js += tw(s, {'opacity': 0, 'scale': 0.9, 'y': 50}, {'opacity': 1, 'scale': 1, 'y': 0, 'duration': 0.5, 'ease': 'back.out(1.5)'}, t0)
        elif enter == 'right':
            js += tw(s, {'opacity': 0, 'x': 700, 'rotation': 4}, {'opacity': 1, 'x': 0, 'rotation': 0, 'duration': 0.55, 'ease': 'power3.out'}, t0)
        elif enter == 'fade':
            js += tw(s, {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0)
        if exit_:
            js += tto(s, {'opacity': 0, 'duration': exit_}, t1 - exit_)
    if blurbg and enter != 'cut':
        js += tw(f'#{i}bg', {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0)
    if move == 'in':
        js += tw(f'#{i}i', {'scale': 1.0}, {'scale': 1 + amt, 'duration': d, 'ease': 'sine.inOut'}, t0)
    F.add(out, js, z)
    F.note(t0, t1, desc or f"PHOTO {src.split('/')[-1]}")
    return i


# ------------------------------------------------------------- text

def kinetic(t0, t1, html, y, x=0, w=W, size=150, cls='hero white og', enter='slam', exit_=0.2, z=60, align='center', style='', track=4, shake=True):
    i = F.uid('k')
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};z-index:{z}">'
           f'<div id="{i}c" class="{cls}" style="font-size:{size}px;{style}">{html}</div></div>')
    js = ''
    if enter == 'slam':
        js += tw(f'#{i}c', {'opacity': 0, 'scale': 1.7, 'filter': 'blur(18px)'}, {'opacity': 1, 'scale': 1, 'filter': 'blur(0px)', 'duration': 0.32, 'ease': 'expo.out'}, t0)
        js += tw(f'#{i}c', {'textShadow': '10px 0 0 rgba(255,0,70,.85),-10px 0 0 rgba(0,230,255,.85)'}, {'textShadow': '0px 0 0 rgba(255,0,70,0),0px 0 0 rgba(0,230,255,0)', 'duration': 0.12, 'ease': 'none', 'clearProps': 'textShadow'}, t0 + 0.05)
        if shake:
            js += tw(f'#{i}', {'x': x - 12}, {'x': x + 12, 'duration': 0.035, 'repeat': 3, 'yoyo': True, 'ease': 'none'}, t0 + 0.1)
            js += tset(f'#{i}', {'x': x}, t0 + 0.25)
        F.fx(t0, 'hit', 0.9)
    elif enter == 'pop':
        js += tw(f'#{i}c', {'opacity': 0, 'scale': 0.3}, {'opacity': 1, 'scale': 1, 'duration': 0.5, 'ease': 'back.out(2.2)'}, t0)
        F.fx(t0, 'pop', 0.6)
    elif enter == 'wipe':
        js += tw(f'#{i}c', {'clipPath': 'inset(0% 100% 0% 0%)', 'x': -30}, {'clipPath': 'inset(0% 0% 0% 0%)', 'x': 0, 'duration': 0.5, 'ease': 'power3.inOut'}, t0)
        F.fx(t0, 'swish', 0.5)
    elif enter == 'rise':
        js += tw(f'#{i}c', {'opacity': 0, 'y': 60, 'filter': 'blur(8px)'}, {'opacity': 1, 'y': 0, 'filter': 'blur(0px)', 'duration': 0.5, 'ease': 'power3.out'}, t0)
    elif enter == 'drop':
        js += tw(f'#{i}c', {'opacity': 0, 'y': -120, 'filter': 'blur(10px)'}, {'opacity': 1, 'y': 0, 'filter': 'blur(0px)', 'duration': 0.45, 'ease': 'back.out(1.4)'}, t0)
        F.fx(t0, 'thud', 0.7)
    elif enter == 'fade':
        js += tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': 0.4}, t0)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'filter': 'blur(10px)', 'duration': exit_}, t1 - exit_)
    F.add(out, js, z)
    return i


def letters(t0, t1, text, y, size=140, cls='hero white og', stagger=0.035, z=60, exit_=0.2, track=4, spread=None):
    """letter-by-letter rise; optional letter-spacing animation tight->wide"""
    i = F.uid('lt')
    spans = ''.join(f'<span id="{i}s{k}" class="{i}s" style="display:inline-block">{c if c != " " else "&nbsp;"}</span>' for k, c in enumerate(text))
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:0;top:{y}px;width:{W}px;text-align:center;z-index:{z}">'
           f'<div id="{i}c" class="{cls}" style="font-size:{size}px">{spans}</div></div>')
    js = tw(f'.{i}s', {'opacity': 0, 'y': 70, 'filter': 'blur(6px)'}, {'opacity': 1, 'y': 0, 'filter': 'blur(0px)', 'duration': 0.45, 'ease': 'power3.out', 'stagger': stagger}, t0)
    if spread:
        c = (len(text) - 1) / 2
        for k in range(len(text)):
            js += tw(f'#{i}s{k}', {'x': (k - c) * spread[0]}, {'x': (k - c) * spread[1], 'duration': q(t1) - q(t0) - 0.3, 'ease': 'power2.out'}, t0)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'filter': 'blur(10px)', 'duration': exit_}, t1 - exit_)
    F.add(out, js, z)
    F.fx(t0, 'swish', 0.4)
    return i


ICON = {
    'check': '<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#1d8f4c" stroke="#3BE07A" stroke-width="2.5"/><path d="M11 21 l6 6 l12 -14" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'cross': '<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#a11c1c" stroke="#FF3B3B" stroke-width="2.5"/><path d="M13 13 L27 27 M27 13 L13 27" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></svg>',
    'dot': '<span class="dot"></span>',
}


def pill(t0, t1, text, x, y, kind='', icon='dot', z=62, center=False, size=None, track=5):
    i = F.uid('pl')
    ic = ICON.get(icon, '') if icon else ''
    fs = f'font-size:{size}px;' if size else ''
    left = f'left:0;width:{W}px;text-align:center' if center else f'left:{x}px'
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="{left};top:{y}px;z-index:{z}">'
           f'<div id="{i}c" class="pill {kind}" style="{fs}transform-origin:50% 50%">{ic}<span id="{i}t">{text}</span></div></div>')
    js = tw(f'#{i}c', {'opacity': 0, 'scale': 0.5}, {'opacity': 1, 'scale': 1, 'duration': 0.42, 'ease': 'back.out(2)'}, t0)
    js += tw(f'#{i}t', {'opacity': 0, 'x': -16}, {'opacity': 1, 'x': 0, 'duration': 0.3, 'ease': 'power2.out'}, t0 + 0.12)
    js += tto(f'#{i}c', {'opacity': 0, 'scale': 0.9, 'filter': 'blur(8px)', 'duration': 0.2}, t1 - 0.2)
    F.add(out, js, z)
    F.fx(t0, 'pop', 0.5)
    return i


def panel(t0, t1, l1, l2, x, y, w=600, kind='', z=58, track=5):
    i = F.uid('gp')
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:{x}px;top:{y}px;width:{w}px;z-index:{z}">'
           f'<div id="{i}c" class="glass {kind}" style="position:relative;width:{w}px"><div id="{i}1" class="t1">{l1}</div>'
           + (f'<div id="{i}2" class="t2">{l2}</div>' if l2 else '') + '</div></div>')
    js = tw(f'#{i}c', {'opacity': 0, 'x': 60}, {'opacity': 1, 'x': 0, 'duration': 0.45, 'ease': 'power3.out'}, t0)
    js += tw(f'#{i}1', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0, 'duration': 0.35}, t0 + 0.15)
    if l2:
        js += tw(f'#{i}2', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0, 'duration': 0.35}, t0 + 0.3)
    js += tto(f'#{i}c', {'opacity': 0, 'x': 40, 'duration': 0.22}, t1 - 0.22)
    F.add(out, js, z)
    F.fx(t0, 'swish', 0.35)
    return i


def counter(t0, t1, v0, v1, land, y, size=180, cls='num gold gg', suf='', sufsize=None, unit=None, z=60, x=0, w=W, dec=0, exit_=0.2, track=4, pre=''):
    i = F.uid('ct')
    sufsize = sufsize or int(size * 0.42)
    unit_h = f'<div id="{i}u" class="lbl" style="font-size:34px;letter-spacing:.3em;color:#e9edf5;margin-top:10px">{unit}</div>' if unit else ''
    init = f'{v0:,.{dec}f}'
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:{x}px;top:{y}px;width:{w}px;text-align:center;z-index:{z}">'
           f'<div id="{i}c"><div id="{i}nn" class="{cls}" style="font-size:{size}px"><span style="font-size:{sufsize}px">{pre}</span><span id="{i}n">{init}</span>'
           f'<span style="font-size:{sufsize}px;margin-left:12px">{suf}</span></div>{unit_h}</div></div>')
    roll = max(0.35, q(land) - q(t0) - 0.05)
    js = tw(f'#{i}c', {'opacity': 0, 'scale': 0.6}, {'opacity': 1, 'scale': 1, 'duration': 0.4, 'ease': 'back.out(1.8)'}, t0)
    js += (f"(function(){{var o={{v:{v0}}};tl.fromTo(o,{{v:{v0}}},{{v:{v1},duration:{roll:.3f},ease:'power2.out',onUpdate:function(){{"
           f"document.getElementById('{i}n').textContent=o.v.toLocaleString('en-US',{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}});}}}},{T(t0)});}})();\n")
    js += tw(f'#{i}nn', {'filter': 'blur(6px)'}, {'filter': 'blur(0px)', 'duration': roll, 'ease': 'power3.in'}, t0)
    js += tw(f'#{i}nn', {'scale': 1}, {'scale': 1.08, 'duration': 0.12, 'yoyo': True, 'repeat': 1, 'ease': 'power2.out'}, land)
    if unit:
        js += tw(f'#{i}u', {'opacity': 0, 'y': 16}, {'opacity': 1, 'y': 0, 'duration': 0.35}, t0 + 0.2)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'filter': 'blur(10px)', 'duration': exit_}, t1 - exit_)
    F.add(out, js, z)
    k = 0
    tt = t0 + 0.05
    while tt < land - 0.05 and k < 14:
        F.fx(tt, 'tick', 0.35)
        tt += 0.08 + k * 0.012
        k += 1
    F.fx(land, 'hit', 0.85)
    return i


def lower3(t0, t1, a, b, x=70, y=1450, z=64, track=5):
    i = F.uid('l3')
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:{x}px;top:{y}px;z-index:{z}">'
           f'<div class="l3"><div id="{i}b" class="bar"></div><div id="{i}x" class="box"><div id="{i}a" class="a">{a}</div><div id="{i}bb" class="b">{b}</div></div></div></div>')
    js = tw(f'#{i}b', {'scaleY': 0}, {'scaleY': 1, 'duration': 0.35, 'ease': 'power3.out'}, t0)
    js += tw(f'#{i}x', {'clipPath': 'inset(0% 100% 0% 0%)'}, {'clipPath': 'inset(0% 0% 0% 0%)', 'duration': 0.5, 'ease': 'power3.inOut'}, t0 + 0.1)
    js += tw(f'#{i}a', {'opacity': 0, 'y': 20}, {'opacity': 1, 'y': 0, 'duration': 0.35}, t0 + 0.3)
    js += tw(f'#{i}bb', {'opacity': 0}, {'opacity': 1, 'duration': 0.35}, t0 + 0.45)
    js += tto(f'#{i}', {'opacity': 0, 'duration': 0.25}, t1 - 0.25)
    F.add(out, js, z)
    F.fx(t0, 'swish', 0.4)
    return i


def flash(t, dur=0.35, kind='white', z=900):
    i = F.uid('fl')
    bg = {'white': 'rgba(255,255,255,.95)', 'orange': 'radial-gradient(70% 60% at 50% 45%,rgba(255,190,110,.95),rgba(255,110,30,.6) 50%,rgba(0,0,0,0) 85%)',
          'black': '#000'}[kind]
    out = f'<div id="{i}" class="clip abs" {ca(t - 0.02, t + dur, 6)} style="left:0;top:0;width:{W}px;height:{H}px;z-index:{z};pointer-events:none"><div id="{i}c" class="L" style="background:{bg};opacity:0"></div></div>'
    js = tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': 0.05, 'ease': 'none'}, t - 0.02)
    js += tto(f'#{i}c', {'opacity': 0, 'duration': dur - 0.06, 'ease': 'power2.out'}, t + 0.04)
    F.add(out, js, z)


def dim(t0, t1, a=0.65, z=40, fade=0.35, color='#000'):
    i = F.uid('dm')
    out = f'<div id="{i}" class="clip abs" {ca(t0, t1, 6)} style="left:0;top:0;width:{W}px;height:{H}px;z-index:{z};pointer-events:none"><div id="{i}c" class="L" style="background:{color};opacity:0"></div></div>'
    js = tw(f'#{i}c', {'opacity': 0}, {'opacity': a, 'duration': fade}, t0)
    F.add(out, js, z)


def svg(t0, t1, body, z=30, track=2, enter='fade', exit_=0.25, defs='', lid=None, origin='50% 50%'):
    i = lid or F.uid('sv')
    out = (f'<div id="{i}" class="clip abs" {ca(t0, t1, track)} style="left:0;top:0;width:{W}px;height:{H}px;z-index:{z}">'
           f'<div id="{i}c" class="L" style="transform-origin:{origin}"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;overflow:visible">'
           f'<defs>{STD_DEFS}{defs}</defs>{body}</svg></div></div>')
    js = ''
    if enter == 'fade':
        js += tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0)
    if exit_:
        js += tto(f'#{i}c', {'opacity': 0, 'duration': exit_}, t1 - exit_)
    F.add(out, js, z)
    return i


STD_DEFS = ('<filter id="glow" filterUnits="userSpaceOnUse" x="-3000" y="-3000" width="8000" height="8000"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            '<filter id="glow2" filterUnits="userSpaceOnUse" x="-3000" y="-3000" width="8000" height="8000"><feGaussianBlur stdDeviation="12"/></filter>'
            '<marker id="ahO" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#FF7A1A"/></marker>'
            '<marker id="ahG" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#FFC83D"/></marker>'
            '<marker id="ahW" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#ffffff"/></marker>'
            '<marker id="ahR" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 L3,5 z" fill="#FF3B3B"/></marker>'
            '<linearGradient id="rkBody" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#9aa3ad"/><stop offset=".35" stop-color="#ffffff"/><stop offset=".6" stop-color="#e9edf2"/><stop offset="1" stop-color="#7d8792"/></linearGradient>'
            '<linearGradient id="rkDark" x1="0" x2="1"><stop offset="0" stop-color="#05070a"/><stop offset=".4" stop-color="#2a2f36"/><stop offset="1" stop-color="#05070a"/></linearGradient>'
            '<radialGradient id="plume" cx="50%" cy="10%" r="90%"><stop offset="0" stop-color="#ffffff"/><stop offset=".18" stop-color="#fff2c8"/><stop offset=".45" stop-color="#FFB040"/><stop offset=".75" stop-color="#FF5A14" stop-opacity=".6"/><stop offset="1" stop-color="#FF3A00" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="ballG" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ff8a7a"/><stop offset=".35" stop-color="#d0281e"/><stop offset=".8" stop-color="#7a0d0b"/><stop offset="1" stop-color="#3d0605"/></radialGradient>')


def rocket(rid, s=1.0, plume=1.0):
    """Realistic rocket silhouette centred on (0,0) = nose-to-base midpoint, pointing up (-y). Height ~ 120*s."""
    return (f'<g id="{rid}"><g transform="scale({s})">'
            f'<g id="{rid}pl" style="transform-origin:0px 58px"><ellipse cx="0" cy="{58 + 46 * plume}" rx="{13 * plume:.1f}" ry="{50 * plume:.1f}" fill="url(#plume)" filter="url(#glow)"/>'
            f'<ellipse cx="0" cy="{62 + 18 * plume}" rx="5" ry="{18 * plume:.1f}" fill="#fff"/></g>'
            '<path d="M-7,-40 L-7,52 L7,52 L7,-40 Z" fill="url(#rkBody)"/>'
            '<path d="M-7,-40 C-7,-52 -4,-60 0,-66 C4,-60 7,-52 7,-40 Z" fill="url(#rkBody)"/>'
            '<rect x="-7" y="-22" width="14" height="9" fill="url(#rkDark)"/>'
            '<rect x="-7" y="44" width="14" height="8" fill="url(#rkDark)"/>'
            '<path d="M-7,40 L-12,56 L-7,52 Z M7,40 L12,56 L7,52 Z" fill="#2a2f36"/>'
            '<line x1="-6.5" y1="-40" x2="-6.5" y2="52" stroke="rgba(255,255,255,.9)" stroke-width="0.8"/>'
            '</g></g>')


def flicker(sel, t0, t1):
    """deterministic plume flicker"""
    n = int((q(t1) - q(t0)) / 0.067)
    return f"tl.fromTo('{sel}',{{scaleY:0.88,scaleX:1}},{{scaleY:1.12,scaleX:0.92,duration:0.067,repeat:{max(1, n)},yoyo:true,ease:'none'}},{T(t0)});\n"


def along(target, path_id, t0, dur, p0=0.0, p1=1.0, ease='none', rotate=False, trail=None, offset=90, extra=''):
    """Move SVG element `target` along path; optional trail path whose dash follows."""
    rot = (f"var b=P.getPointAtLength(Math.max(0,Math.min(L,l+1)));var a=P.getPointAtLength(Math.max(0,l-1));"
           f"var ang=Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI+{offset};") if rotate else 'var ang=0;'
    tr = (f"var TR=document.getElementById('{trail}');TR.style.strokeDasharray=L+' '+L;TR.style.strokeDashoffset=(L-l);") if trail else ''
    return (f"(function(){{var o={{p:{p0}}};tl.fromTo(o,{{p:{p0}}},{{p:{p1},duration:{dur:.3f},ease:'{ease}',onUpdate:function(){{"
            f"var P=document.getElementById('{path_id}');var L=P.getTotalLength();var l=o.p*L;var pt=P.getPointAtLength(l);{rot}"
            f"document.getElementById('{target}').setAttribute('transform','translate('+pt.x.toFixed(2)+','+pt.y.toFixed(2)+') rotate('+ang.toFixed(2)+')');{tr}{extra}"
            f"}}}},{T(t0)});}})();\n")


def drawp(sel, t, dur=0.8, ease='power2.inOut', length=3000):
    return tw(sel, {'strokeDasharray': length, 'strokeDashoffset': length}, {'strokeDashoffset': 0, 'duration': dur, 'ease': ease}, t)


def appear(sel, t, dur=0.35, y=0, scale=None, ease='power3.out'):
    fr, to = {'opacity': 0}, {'opacity': 1, 'duration': dur, 'ease': ease}
    if y:
        fr['y'] = y
        to['y'] = 0
    if scale is not None:
        fr['scale'] = scale
        to['scale'] = 1
        fr['transformOrigin'] = '50% 50%'
        to['transformOrigin'] = '50% 50%'
    return tw(sel, fr, to, t)


def hide(sel, t, dur=0.25):
    return tto(sel, {'opacity': 0, 'duration': dur}, t)


def bgmode(t, mode):
    F.bg.append((q(t), mode))


def glowpath(pid, d, color='#FFC83D', core=4, glow=14, dash=None, marker=None, opacity=1.0, extra=''):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    mk = f' marker-end="url(#{marker})"' if marker else ''
    return (f'<g id="{pid}g" opacity="{opacity}" {extra}><path id="{pid}h" d="{d}" fill="none" stroke="{color}" stroke-width="{glow}" stroke-opacity=".35" stroke-linecap="round" filter="url(#glow2)"{da}/>'
            f'<path id="{pid}" d="{d}" fill="none" stroke="{color}" stroke-width="{core}" stroke-linecap="round"{da}{mk}/>'
            f'<path id="{pid}c" d="{d}" fill="none" stroke="#fff" stroke-width="{max(1, core * 0.35):.1f}" stroke-opacity=".8" stroke-linecap="round"{da}/></g>')


def drawglow(pid, t, dur=0.8, ease='power2.inOut', length=3000):
    return ''.join(drawp(f'#{pid}{s}', t, dur, ease, length) for s in ('h', '', 'c'))
