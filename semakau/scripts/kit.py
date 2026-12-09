from gfx import *

C = 'assets/clips/'; I = 'assets/img/'; S = 'assets/stills/'


def heading(t0, t1, txt, y=420, size=120, color='#fff', enter='slam', sub=None, subcolor='#FFC94A', z=58, glow=False):
    cls = 'glow' if glow else 'wglow'
    text(t0, t1, f'<div class="h-xl {cls}" style="font-size:{size}px;color:{color}">{txt}</div>', 0, y, w=1920, align='center', enter=enter, z=z)
    if sub:
        text(t0 + 0.35, t1, f'<div class="lbl" style="color:{subcolor};font-size:26px;letter-spacing:8px">{sub}</div>', 0, y + int(size * 1.05) + 20, w=1920, align='center', enter='rise', z=z)


def kicker(t0, t1, txt, y=250, color='#FFC94A'):
    text(t0, t1, f'<div class="tag" style="color:{color};letter-spacing:10px;font-size:22px">{txt}</div>', 0, y, w=1920, align='center', enter='wipe')


def hbars(t0, t1, rows, x=260, y=380, width=1300, bh=86, gap=60, maxv=None, z=40, title=None):
    """rows: list of (label, value, color, valtext, t_appear). Bars grow at t_appear."""
    maxv = maxv or max(r[1] for r in rows)
    i = F.uid('hb')
    h = ''
    js = ''
    for k, (lab, v, col, vt, ta) in enumerate(rows):
        yy = k * (bh + gap)
        wpx = max(8, width * v / maxv)
        h += (f'<div class="abs lbl" style="left:0;top:{yy-40}px;font-size:24px;color:#c9d2e3">{lab}</div>'
              f'<div class="abs" style="left:0;top:{yy}px;width:{width}px;height:{bh}px;background:rgba(255,255,255,.06);border-radius:6px"></div>'
              f'<div id="{i}b{k}" class="abs" style="left:0;top:{yy}px;width:{wpx:.0f}px;height:{bh}px;background:{col};border-radius:6px;transform-origin:left;box-shadow:0 0 {30 if col!=GREY else 0}px {col}"></div>'
              f'<div id="{i}v{k}" class="abs num" style="left:{wpx+24:.0f}px;top:{yy+bh/2-40:.0f}px;font-size:80px;color:{"#fff" if col==GREY else col}">{vt}</div>')
        js += tw(f'#{i}b{k}', {'scaleX': 0}, {'scaleX': 1, 'duration': 0.9, 'ease': 'power3.out'}, ta)
        js += tw(f'#{i}v{k}', {'opacity': 0, 'x': -20}, {'opacity': 1, 'x': 0, 'duration': 0.4}, ta + 0.6)
        F.fx(ta + 0.6, 'tick', 0.5)
    if title:
        h += f'<div class="abs h-xl" style="left:0;top:-150px;font-size:54px;color:#fff">{title}</div>'
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:{x}px;top:{y}px;width:{width+400}px;height:600px;z-index:{z}">'
            f'<div id="{i}c" class="abs" style="left:0;top:0;width:{width+400}px;height:600px">{h}</div></div>')
    js = tw(f'#{i}c', {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0) + js + tto(f'#{i}c', {'opacity': 0, 'duration': 0.25}, t1 - 0.25)
    F.add(t0, html, js, z)
    return i


def gauge(t0, t1, keys, x=680, y=200, size=560, label='CAPACITY USED', z=40, color='#FFC94A', sub=None):
    """keys: list of (t, fraction). Number counter follows."""
    i = F.uid('gg')
    R = size * 0.41; circ = 2 * math.pi * R; c = size / 2
    svg = (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
           + ''.join(f'<line x1="{c+ (R+26)*math.cos(a):.1f}" y1="{c+(R+26)*math.sin(a):.1f}" x2="{c+(R+36)*math.cos(a):.1f}" y2="{c+(R+36)*math.sin(a):.1f}" stroke="rgba(255,255,255,.35)" stroke-width="2"/>' for a in [k * math.pi / 20 for k in range(40)])
           + f'<circle cx="{c}" cy="{c}" r="{R:.0f}" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="24"/>'
           f'<circle id="{i}a" cx="{c}" cy="{c}" r="{R:.0f}" fill="none" stroke="{color}" stroke-width="24" stroke-linecap="round" transform="rotate(-90 {c} {c})" stroke-dasharray="{circ:.0f}" stroke-dashoffset="{circ:.0f}" style="filter:drop-shadow(0 0 12px {color})"/></svg>')
    js = ''
    prev = 0
    for (tk, fr) in keys:
        js += tw(f'#{i}a', {'strokeDashoffset': circ * (1 - prev)}, {'strokeDashoffset': circ * (1 - fr), 'duration': 1.4, 'ease': 'power2.out', 'immediateRender': False}, tk)
        prev = fr
    svgscene(t0, t1, svg, js, x=x, y=y, w=size, h=size, z=z)
    # number
    tl0 = keys[0][0]
    v_end = keys[-1][1] * 100
    counter(t0, t1, 0, round(v_end), keys[-1][0] + 1.3, x - 100, y + size / 2 - 85, size=120, suf='%', w=size + 200, unit=label, unit_size=20, z=z + 1)


def flow(t0, t1, steps, y=400, z=40, bh=240, active_times=None, thumbs=None, mode='A', top=False, wbox=None, icons=None):
    """Process flow: boxes joined by thin yellow arrows. active_times: per step global time it lights up."""
    n = len(steps)
    gap = 56
    wbox = wbox or min(300, int((1720 - gap * (n - 1)) / n))
    total = n * wbox + (n - 1) * gap
    x0 = (1920 - total) // 2
    i = F.uid('fw')
    h = ''
    js = ''
    for k, s in enumerate(steps):
        xx = k * (wbox + gap)
        th = thumbs[k] if thumbs else None
        img = (f'<div class="abs" style="left:10px;top:10px;width:{wbox-20}px;height:{bh-80}px;border-radius:10px;overflow:hidden;background:#000">'
               f'<img src="{th}" style="width:100%;height:100%;object-fit:cover;filter:saturate(.85)"></div>') if th else ''
        if icons:
            img = f'<div class="abs" style="left:0;top:{bh*0.16:.0f}px;width:{wbox}px;display:flex;justify-content:center">{icon(icons[k], int(bh*0.38), "#FFC94A")}</div>'
        h += (f'<div id="{i}s{k}" class="abs" style="left:{xx}px;top:0;width:{wbox}px;height:{bh}px;border-radius:14px;border:1.5px solid rgba(124,138,165,.6);background:rgba(10,15,26,.75);opacity:.0">'
              f'{img}<div id="{i}t{k}" class="abs osw" style="left:0;bottom:16px;width:{wbox}px;text-align:center;font-size:{26 if wbox>220 else 21}px;letter-spacing:2px;color:#9aa6bd">{s}</div></div>')
        if k < n - 1:
            ax = xx + wbox + 6
            h += f'<svg class="abs" style="left:{ax}px;top:{bh/2-12:.0f}px" width="{gap-12}" height="24"><path id="{i}a{k}" d="M0,12 L{gap-22},12 M{gap-30},4 L{gap-20},12 L{gap-30},20" stroke="#FFC94A" stroke-width="2.5" fill="none" opacity="0"/></svg>'
    for k in range(n):
        js += tw(f'#{i}s{k}', {'opacity': 0, 'y': 30}, {'opacity': 1, 'y': 0, 'duration': 0.4, 'ease': 'power3.out'}, t0 + 0.08 * k)
        if k < n - 1:
            js += tw(f'#{i}a{k}', {'opacity': 0}, {'opacity': 1, 'duration': 0.3}, t0 + 0.08 * k + 0.2)
    if active_times:
        for k, ta in enumerate(active_times):
            if ta is None:
                continue
            js += tto(f'#{i}s{k}', {'borderColor': '#FFC94A', 'boxShadow': '0 0 26px rgba(245,184,46,.55)', 'scale': 1.06, 'duration': 0.3}, ta)
            js += tto(f'#{i}t{k}', {'color': '#FFC94A', 'duration': 0.3}, ta)
            nxt = active_times[k + 1] if k + 1 < len(active_times) and active_times[k + 1] else None
            if nxt:
                js += tto(f'#{i}s{k}', {'borderColor': 'rgba(124,138,165,.6)', 'boxShadow': '0 0 0px rgba(0,0,0,0)', 'scale': 1, 'duration': 0.3}, nxt)
                js += tto(f'#{i}t{k}', {'color': '#e8ecf3', 'duration': 0.3}, nxt)
            F.fx(ta, 'tick', 0.45)
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:{x0}px;top:{y}px;width:{total}px;height:{bh}px;z-index:{z}">'
            f'<div id="{i}c" class="abs" style="left:0;top:0;width:{total}px;height:{bh}px">{h}</div></div>')
    js = js + tto(f'#{i}c', {'opacity': 0, 'duration': 0.25}, t1 - 0.25)
    F.add(t0, html, js, z)
    return i


def iconrow(t0, t1, items, y=430, size=110, z=45, color='#FFC94A'):
    """items: list of (icon, label, t_appear)."""
    n = len(items); gap = 90
    wcell = 300
    total = n * wcell + (n - 1) * gap
    x0 = (1920 - total) // 2
    for k, (ic, lab, ta) in enumerate(items):
        xx = x0 + k * (wcell + gap)
        text(ta, t1, f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px"><div style="width:{size+60}px;height:{size+60}px;border-radius:50%;border:1.5px solid rgba(245,184,46,.7);display:flex;align-items:center;justify-content:center;box-shadow:0 0 30px rgba(245,184,46,.3);background:rgba(10,15,26,.6)">{icon(ic,size,color)}</div><div class="lbl" style="font-size:24px;text-align:center">{lab}</div></div>',
             xx, y, w=wcell, align='center', enter='rise', z=z)
        F.fx(ta, 'tick', 0.45)


def tiles(t0, t1, items, y=330, z=45):
    """big number tiles: (num, label, t)."""
    n = len(items); wcell = 420; gap = 60
    total = n * wcell + (n - 1) * gap; x0 = (1920 - total) // 2
    for k, (num, lab, ta) in enumerate(items):
        xx = x0 + k * (wcell + gap)
        text(ta, t1, f'<div style="width:{wcell}px;height:400px;border-radius:18px;border:1.5px solid rgba(255,150,60,.85);background:rgba(20,12,6,.7);box-shadow:0 0 30px rgba(255,120,30,.3);display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="num glow" style="font-size:210px;color:#FFC94A">{num}</div><div class="lbl" style="font-size:28px;margin-top:14px">{lab}</div></div>',
             xx, y, enter='rise', z=z)
        F.fx(ta, 'hit', 0.6)


def calendar(t0, t1, day, mon, yr, caption, x, y, color='#FFC94A', z=45, day_size=None):
    day_size = day_size or (230 if len(str(day)) <= 2 else 150)
    i = F.uid('cal')
    html = (f'<div id="{i}" class="clip abs" {clipattr(t0,t1)} data-track-index="3" style="left:{x}px;top:{y}px;width:420px;height:470px;z-index:{z};perspective:900px">'
            f'<div id="{i}c" class="abs" style="left:0;top:0;width:420px;height:470px;border-radius:18px;background:#f2efe8;box-shadow:0 30px 70px rgba(0,0,0,.6),0 0 40px rgba(245,184,46,.25);overflow:hidden;transform-origin:50% 0%">'
            f'<div style="height:96px;background:{color};display:flex;align-items:center;justify-content:center" class="osw"><span style="font-size:46px;color:#111;letter-spacing:6px">{mon} {yr}</span></div>'
            f'<div class="num" style="font-size:{day_size}px;color:#111;text-align:center;line-height:340px;height:340px">{day}</div></div>'
            f'<div id="{i}t" class="abs lbl" style="left:-80px;top:500px;width:580px;text-align:center;font-size:26px;color:{color}">{caption}</div></div>')
    js = tw(f'#{i}c', {'rotationX': -95, 'opacity': 0}, {'rotationX': 0, 'opacity': 1, 'duration': 0.7, 'ease': 'back.out(1.4)'}, t0)
    js += tw(f'#{i}t', {'opacity': 0, 'y': 20}, {'opacity': 1, 'y': 0, 'duration': 0.4}, t0 + 0.4)
    js += tto(f'#{i}c', {'opacity': 0, 'duration': 0.25}, t1 - 0.25)
    js += tto(f'#{i}t', {'opacity': 0, 'duration': 0.25}, t1 - 0.25)
    F.add(t0, html, js, z)
    F.fx(t0, 'whoosh', 0.4)
    return i


def clock(t0, t1, x, y, size=380, h0=0, h1=6, land=None, label='', z=45):
    """Clock face; hour hand sweeps from h0 to h1 o'clock, landing at `land`."""
    i = F.uid('ck')
    c = size / 2; R = size * 0.44
    ticks = ''.join(f'<line x1="{c+R*0.86*math.sin(a):.1f}" y1="{c-R*0.86*math.cos(a):.1f}" x2="{c+R*math.sin(a):.1f}" y2="{c-R*math.cos(a):.1f}" stroke="{"#FFC94A" if k%3==0 else "rgba(255,255,255,.5)"}" stroke-width="{5 if k%3==0 else 2}"/>' for k, a in enumerate([j * math.pi / 6 for j in range(12)]))
    svg = (f'<svg width="{size}" height="{size}"><circle cx="{c}" cy="{c}" r="{R}" fill="rgba(10,15,26,.85)" stroke="#FFC94A" stroke-width="3" style="filter:drop-shadow(0 0 16px rgba(245,184,46,.6))"/>{ticks}'
           f'<path id="{i}sw" d="M{c},{c} L{c},{c-R*0.8}" stroke="none"/>'
           f'<line id="{i}h" x1="{c}" y1="{c}" x2="{c}" y2="{c-R*0.55}" stroke="#fff" stroke-width="8" stroke-linecap="round" style="transform-origin:{c}px {c}px"/>'
           f'<line id="{i}m" x1="{c}" y1="{c}" x2="{c}" y2="{c-R*0.8}" stroke="#FFC94A" stroke-width="4" stroke-linecap="round" style="transform-origin:{c}px {c}px"/>'
           f'<circle cx="{c}" cy="{c}" r="9" fill="#FFC94A"/></svg>')
    land = land or (t1 - 0.5)
    d = max(0.4, land - t0 - 0.2)
    js = tw(f'#{i}h', {'rotation': h0 * 30}, {'rotation': h1 * 30, 'duration': d, 'ease': 'power2.inOut'}, t0 + 0.2)
    js += tw(f'#{i}m', {'rotation': 0}, {'rotation': (h1 - h0) * 360, 'duration': d, 'ease': 'power2.inOut'}, t0 + 0.2)
    svgscene(t0, t1, svg, js, x=x, y=y, w=size, h=size, z=z, enter='zoom')
    if label:
        text(land, t1, f'<div class="num glow" style="font-size:150px;color:#FFC94A">{label}</div>', x + size + 60, y + size / 2 - 90, enter='slam', z=z)
        F.fx(land, 'hit', 0.7)


def isle_scene(t0, t1, pid, js_fn, note='simplified illustration', w=1500, x=210, y=60, cells=True, z=30, cam=None):
    svg = isle(pid, cells, w=w, x=x, y=y)
    return svgscene(t0, t1, svg, js_fn, z=z, note=note, cam=cam)


def carousel_card(src, t0, t1, name, sub=None, kind='', z=30, w=1100, h=640, from_right=True, pos='50% 50%'):
    """framed photo sliding in from the right, exiting to the left."""
    i = photo(src, t0, t1, 960 - w // 2, 470 - h // 2, w, h, z=z, move='in', amt=0.07, frame='B', enter='none', exit_=0, pos=pos, desc=f'CAROUSEL {name}')
    js = tw(f'#{i}b', {'x': 700, 'opacity': 0, 'rotationY': -18}, {'x': 0, 'opacity': 1, 'rotationY': 0, 'duration': 0.55, 'ease': 'power3.out'}, t0)
    js += tw(f'#{i}f', {'x': 700, 'opacity': 0, 'rotationY': -18}, {'x': 0, 'opacity': 1, 'rotationY': 0, 'duration': 0.55, 'ease': 'power3.out'}, t0)
    js += tto(f'#{i}b', {'x': -700, 'opacity': 0, 'duration': 0.35, 'ease': 'power2.in'}, t1 - 0.3)
    js += tto(f'#{i}f', {'x': -700, 'opacity': 0, 'duration': 0.35, 'ease': 'power2.in'}, t1 - 0.3)
    F.items[-1]['js'] += js
    pill(name, t0 + 0.25, t1 - 0.2, 960 - w // 2 + 20, 470 + h // 2 + 30, kind=kind, sub=sub)
    F.fx(t0, 'whoosh', 0.35)
    return i
