from kit import *
from words import w, we
from p3 import isle_plus
from p2 import mapfull


def build():
    P0 = 493.533
    # ---------------- 2005: opened to the public
    t_open = 499.39; t_bw = 502.63; t_it = 503.79; t_star = 505.05; t_fish = 506.35; t_log = 507.21; t_prob = 510.07
    bgmode(P0, 'B'); dust(P0, 0.7)
    flash(P0 + 0.05, 0.5)
    counter(P0, P0 + 3.2, 1999, 2005, w('2005', P0) + 0.5, 0, 300, size=280, comma=False, w=1920, unit='SINGAPORE DID SOMETHING RARE', unit_size=30)
    text(P0 + 3.2, t_open, '<div class="h-xl wglow" style="font-size:84px">ALMOST NO COUNTRY<br>HAS DONE THIS</div>', 0, 400, w=1920, align='center', enter='blur')
    # doors open onto the island
    i = photo(I + '05.jpg', t_open, t_bw, 260, 150, 1400, 780, move='in', amt=0.10, frame='B', enter='fade', desc='REAL Semakau aerial behind opening doors')
    dr = ('<svg width="1400" height="780"><rect id="dl7" x="0" y="0" width="700" height="780" fill="#1a120b" stroke="#FFC94A" stroke-width="3"/>'
          '<rect id="dr7" x="700" y="0" width="700" height="780" fill="#1a120b" stroke="#FFC94A" stroke-width="3"/>'
          '<text id="dt7" x="700" y="410" text-anchor="middle" font-size="60" font-weight="800" letter-spacing="10" fill="#FFC94A">LANDFILL</text></svg>')
    js = tw('#dl7', {'x': 0}, {'x': -700, 'duration': 0.9, 'ease': 'power3.inOut'}, t_open + 0.5)
    js += tw('#dr7', {'x': 0}, {'x': 700, 'duration': 0.9, 'ease': 'power3.inOut'}, t_open + 0.5) + hide('#dt7', t_open + 0.45, 0.2)
    svgscene(t_open, t_bw, f'<div style="position:absolute;left:0;top:0;width:1400px;height:780px;overflow:hidden;border-radius:18px">{dr}</div>', js, x=260, y=150, w=1400, h=780, z=25, enter='none')
    pill('OPEN TO THE PUBLIC', t_open + 1.2, t_bw, 290, 960)
    F.fx(t_open + 0.5, 'whoosh', 0.6)
    iconrow(t_bw, t_log, [('binoc', 'BIRD WATCHING', t_bw), ('wave', 'INTERTIDAL WALKS', t_it), ('star', 'STARGAZING', t_star), ('fish', 'FISHING', t_fish)], y=360, size=100)
    card(I + '09.jpg', t_log, t_prob, w=1240, h=700, mode='B', move='left', amt=0.08, desc='REAL aerial (people visiting a landfill)')
    pill('TOURISTS · ON A LANDFILL', t_log + 0.2, t_prob, 370, 900)
    # ---------------- new problem: phase 1 filling fast, full by 2016
    t_fast = 512.97; t_2016 = 515.50; t_ph2 = 518.46; t_smart = 521.12
    bgmode(t_prob, 'A'); dust(t_prob, 0.0)
    heading(t_prob, t_fast, 'A NEW PROBLEM', y=430, size=140, color='#ff5a3c', enter='slam')
    F.fx(t_prob, 'bass', 0.8)
    i8 = 'i8'
    svg = isle_plus(i8, '', w_=1300, x=310, y=110, cells=True)
    js = appear(f'#{i8}forest', t_fast, 0.01) + appear(f'#{i8}div', t_fast, 0.01)
    js += tw(f'#{i8}cells path', {'fill': 'rgba(30,60,90,.55)'}, {'fill': '#7a5a3a', 'duration': 0.3, 'stagger': 0.18}, t_fast + 0.2)
    svgscene(t_fast, t_2016, svg, js, z=30, note='simplified illustration')
    pill('PHASE 1 CELLS · FILLING FAST', t_fast + 0.1, t_2016, 110, 120, kind='R')
    counter(t_2016, t_ph2, 1999, 2016, w('2016', t_2016) + 0.6, 0, 300, size=260, comma=False, w=1920, unit='PHASE 1 · PROJECTED FULL', unit_size=30, color='#ff5a3c')
    # ---------------- 2014 phase 2
    bgmode(t_ph2, 'B')
    calendar(t_ph2, t_smart, '2014', 'PHASE 2', '', 'CONSTRUCTION BEGINS', 1320, 240)
    photo(I + '09.jpg', t_ph2, t_smart, 160, 200, 1040, 680, move='right', amt=0.08, frame='A', enter='box', desc='REAL Phase I / Phase II aerial (framed)')
    # ---------------- smart move: seal the 160 m gap
    t_gap = 524.49; t_160 = w('160', t_gap); t_band = 530.87; t_less = 536.15; t_cost = 538.83
    bgmode(t_smart, 'A')
    heading(t_smart, t_gap, 'THE SMART MOVE', y=430, size=130, enter='blur', glow=True, color='#FFC94A')
    F.fx(t_smart, 'riser', 0.5)
    shot(C + 're_ph2_gap.mp4', t_gap, t_gap + 2.6, ms=0.0, move='in', amt=0.08, desc='REAL lagoon gap / Phase II bund')
    pill('THE LAGOON GAP', t_gap + 0.15, t_gap + 2.55, 110, 120, kind='A')
    i9 = 'i9'
    gap = ('<path id="i9gapw" d="M560,672 C520,690 480,700 440,702" stroke="#4a8bd0" stroke-width="16" fill="none"/>'
           '<path id="i9seal" d="M560,672 C520,690 480,700 440,702" stroke="#FFC94A" stroke-width="10" fill="none" style="filter:drop-shadow(0 0 10px #FFC94A)"/>'
           '<g id="i9dim" opacity="0"><path d="M560,712 L440,738" stroke="#fff" stroke-width="2"/><text x="500" y="770" text-anchor="middle" font-size="26" font-weight="800" fill="#fff" letter-spacing="3">160 M</text></g>'
           + ''.join(f'<path class="i9fl" d="M{470+k*30},780 l0,-50 m-10,12 l10,-12 l10,12" stroke="#7cc8ff" stroke-width="4" fill="none"/>' for k in range(3)))
    svg = isle_plus(i9, gap, w_=1300, x=310, y=60, cells=True)
    js = appear(f'#{i9}forest', t_gap + 2.6, 0.01) + appear(f'#{i9}div', t_gap + 2.6, 0.01) + appear(f'#{i9}lag', t_gap + 2.6, 0.01) + appear(f'#{i9}lagh', t_gap + 2.6, 0.01)
    js += tset(f'#{i9}cells path', {'fill': '#7a5a3a'}, t_gap + 2.6)
    js += appear('#i9dim', t_gap + 2.8, 0.4)
    js += tw('.i9fl', {'y': 20, 'opacity': 0.2}, {'y': -20, 'opacity': 1, 'duration': 0.6, 'repeat': 3, 'yoyo': True}, t_gap + 2.6)
    js += draw('#i9seal', we('बंद', t_gap) - 0.2, 0.6, length=200) + hide('.i9fl', we('बंद', t_gap) - 0.2)
    js += tto(f'#{i9}lag', {'fill': 'rgba(122,90,58,.85)', 'duration': 0.8}, t_band + 0.2) + hide(f'#{i9}lagh', t_band + 0.2)
    js += tw(f'#{i9}lag', {'stroke': 'rgba(0,0,0,0)', 'strokeWidth': 0}, {'stroke': '#FFC94A', 'strokeWidth': 6, 'duration': 0.4}, t_band + 0.8)
    svgscene(t_gap + 2.6, t_less, svg, js, z=30, note='simplified illustration')
    pill('160 M GAP TO THE SEA', t_gap + 2.7, we('बंद', t_gap) - 0.2, 110, 120, kind='A')
    pill('GAP SEALED', we('बंद', t_gap) - 0.2, t_band, 110, 120)
    F.fx(we('बंद', t_gap) - 0.2, 'hit', 0.6)
    pill('ONE GIANT CELL', t_band + 0.3, t_less, 110, 120)
    text(t_band + 0.6, t_less, '<div class="lbl" style="color:#ff8a7a;text-decoration:line-through">MANY SMALL CELLS</div>', 1380, 300, enter='rise', z=50)
    bgmode(t_less, 'B')
    text(t_less, t_cost, '<div style="display:flex;gap:80px;justify-content:center"><div class="h-xl" style="font-size:120px;color:#7dff9a">SPACE ↑</div><div class="h-xl" style="font-size:120px;color:#FFC94A">COST ↓</div></div>', 0, 420, w=1920, enter='slam')
    F.fx(t_less, 'hit', 0.6)
    # ---------------- cost: 36M vs 610M
    t_36 = w('36', t_cost); t_16 = 542.59; t_wall = 545.30; t_145 = 547.41; t_truth = 551.37
    bgmode(t_cost, 'A')
    hbars(t_cost, t_wall, [('PHASE 1 · 1999', 610, GREY, 'S$610M', t_cost + 0.2), ('PHASE 2 · 2014', 36, '#FFC94A', 'S$36M', t_36 - 0.4)], x=200, y=420, width=1200, maxv=610, title='THIS TIME, THE COST?')
    text(t_16, t_wall, '<div class="num glow" style="font-size:150px;color:#7dff9a">≈ 1/16</div><div class="lbl">OF PHASE 1</div>', 1460, 640, enter='slam', z=56)
    F.fx(t_16, 'hit', 0.6)
    shot(C + 're_ph2_fill.mp4', t_wall, t_145, ms=0.0, move='in', amt=0.08, desc='REAL Phase II filling / existing wall')
    pill('THE WALL WAS ALREADY THERE', t_wall + 0.15, t_145, 110, 120)
    # 14.5 million m3
    bgmode(t_145, 'B')
    cube = ('<svg width="520" height="520" viewBox="0 0 520 520"><g id="cb" stroke="#FFC94A" stroke-width="4" fill="rgba(245,184,46,.12)">'
            '<path d="M260,60 L460,160 L260,260 L60,160 Z"/><path d="M60,160 L260,260 L260,470 L60,370 Z" fill="rgba(245,184,46,.22)"/><path d="M460,160 L260,260 L260,470 L460,370 Z" fill="rgba(245,184,46,.06)"/></g></svg>')
    svgscene(t_145, t_truth, cube, tw('#cb', {'scale': 0.2, 'opacity': 0, 'transformOrigin': '260px 260px'}, {'scale': 1, 'opacity': 1, 'transformOrigin': '260px 260px', 'duration': 0.8, 'ease': 'back.out(1.5)'}, t_145 + 0.1), x=1200, y=280, w=520, h=520, z=40)
    counter(t_145, t_truth, 0, 14.5, w('14.5', t_145) + 1.0, 120, 330, size=230, dec=1, w=1000, suf='M', sufsize=130, unit='CUBIC METRES · EXTRA SPACE', unit_size=28)
    # ---------------- one truth: more than half full -> 2035
    t_half = 554.73; t_gov = 557.85; t_2035 = w('2035', t_gov); t_after = 565.46; t_nosem = 565.90; t_3035 = 568.18; t_what = 575.30; t_crazy = 577.26; P7_END = 578.80
    bgmode(t_truth, 'A')
    heading(t_truth, t_half, 'BUT ONE TRUTH DIDN\'T CHANGE', y=440, size=96, enter='blur')
    gauge(t_half, t_gov, [(t_half + 0.3, 0.58)], x=680, y=230, size=560, label='ALREADY FULL', color='#ff8a2a')
    text(t_half + 0.4, t_gov, '<div class="lbl" style="color:#ff8a7a">MORE THAN HALF</div>', 1340, 490, enter='rise', z=50)
    # timeline 1999 -> 2035
    tl_ = ('<svg width="1600" height="300"><line x1="40" y1="150" x2="1560" y2="150" stroke="rgba(255,255,255,.25)" stroke-width="6"/>'
           '<line id="tlp" x1="40" y1="150" x2="1560" y2="150" stroke="#ff8a2a" stroke-width="6" style="filter:drop-shadow(0 0 8px #ff8a2a)"/>'
           + ''.join(f'<g><line x1="{40+(y-1999)/36*1520:.0f}" y1="130" x2="{40+(y-1999)/36*1520:.0f}" y2="170" stroke="#fff" stroke-width="3"/><text x="{40+(y-1999)/36*1520:.0f}" y="215" text-anchor="middle" font-size="26" font-weight="700" fill="rgba(255,255,255,.8)">{y}</text></g>' for y in (1999, 2005, 2014, 2026))
           + '<circle id="tlend" cx="1560" cy="150" r="18" fill="#ff4b3a" opacity="0"/></svg>')
    js = draw('#tlp', t_gov + 0.3, t_2035 - t_gov - 0.4, ease='power1.inOut', length=1600) + appear('#tlend', t_2035 - 0.1, 0.3, scale=0.2)
    svgscene(t_gov, t_after, tl_, js, x=160, y=560, w=1600, h=300, z=40)
    text(t_gov, t_after, '<div class="tag gold" style="letter-spacing:8px;font-size:22px">SINGAPORE GOVERNMENT · PROJECTION</div>', 0, 230, w=1920, align='center', enter='wipe')
    text(t_gov + 0.4, t_2035, '<div class="lbl" style="color:#c9d2e3">IF WASTE KEEPS COMING AT THIS RATE…</div>', 0, 330, w=1920, align='center', enter='rise')
    text(t_2035, t_after, '<div class="num" style="font-size:200px;color:#ff4b3a;text-shadow:0 0 40px rgba(255,60,40,.7)">2035</div>', 1240, 300, enter='slam', z=56)
    text(t_2035 + 0.3, t_after, '<div class="lbl" style="color:#ff8a7a">SEMAKAU FULL</div>', 1330, 520, enter='rise', z=56)
    F.fx(t_2035, 'bass', 1.0)
    # after that? no second Semakau
    text(t_after, t_3035, '<div class="h-xl wglow" style="font-size:110px">AFTER THAT?</div>', 0, 200, w=1920, align='center', enter='slam', z=56)
    s2 = (f'<svg width="1100" height="420" viewBox="0 0 1100 420"><path d="{ISLE_OUT}" transform="translate(-130,-170) scale(.7)" fill="rgba(245,184,46,.15)" stroke="#FFC94A" stroke-width="7"/>'
          f'<path id="ghost" d="{ISLE_OUT}" transform="translate(320,-170) scale(.7)" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="5" stroke-dasharray="14 12"/>'
          '<text id="gx" x="680" y="260" text-anchor="middle" font-size="200" font-weight="900" fill="#ff4b3a" opacity="0">✕</text></svg>')
    svgscene(t_after + 0.2, t_3035, s2, appear('#gx', t_nosem + 0.3, 0.3, scale=1.8), x=410, y=420, w=1100, h=420, z=40)
    text(t_nosem + 0.5, t_3035, '<div class="lbl" style="color:#ff8a7a">NO SECOND SEMAKAU</div>', 0, 880, w=1920, align='center', enter='rise', z=56)
    F.fx(t_nosem + 0.3, 'hit', 0.7)
    # every 30-35 years a new island: the sea runs out
    sea_isles = [(103.70, 1.22), (103.82, 1.215), (103.90, 1.23), (103.64, 1.235), (103.98, 1.265), (103.77, 1.185), (103.87, 1.19)]
    ex = ''
    for k, (lo, la) in enumerate(sea_isles):
        x, y = P(lo, la)
        ex += f'<g id="ni{k}" opacity="0"><path d="{ISLE_OUT}" transform="translate({x-90:.0f},{y-70:.0f}) scale(.2)" fill="#7a5a3a" stroke="#FFC94A" stroke-width="10"/></g>'
    js = ''
    for k in range(len(sea_isles)):
        js += appear(f'#ni{k}', t_3035 + 0.6 + k * 0.75, 0.3, scale=0.3)
        F.fx(t_3035 + 0.6 + k * 0.75, 'tick', 0.4)
    ax, ay = map_cam(103.82, 1.25, 1.6)
    mapfull(t_3035, t_what, 'm7', ex, js, cam=[(t_3035, 1.6, ax, ay, 0.01)], note='illustrative projection', enter='fade')
    counter(t_3035 + 0.5, t_what, 2035, 2245, t_3035 + 0.6 + 6 * 0.75, 1240, 150, size=110, comma=False, w=640, unit='NEW LANDFILL EVERY 30–35 YRS', unit_size=16, ease='none')
    pill('THE SEA RUNS OUT', t_what - 2.0, t_what, 110, 120, kind='R')
    # what now? even crazier
    heading(t_what, t_crazy, 'SO WHAT IS SINGAPORE DOING NOW?', y=440, size=84, enter='rise')
    text(t_crazy, P7_END, '<div class="h-xl glow" style="font-size:150px;color:#FFC94A">EVEN CRAZIER</div>', 0, 400, w=1920, align='center', enter='slam')
    flash(t_crazy, 0.3, kind='white')
    F.fx(t_crazy, 'bass', 1.0)
    return P7_END
