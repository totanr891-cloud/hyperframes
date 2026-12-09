from kit import *
from words import w, we
from p3 import isle_plus


def bund_svg(pid):
    rocks = ''
    import random as _r
    rr = _r.Random(5)
    for k in range(140):
        y = rr.uniform(400, 990); half = (y - 380) / 620 * 160
        x = rr.uniform(860 - half + 14, 1000 + half - 14)
        r = rr.uniform(10, 22)
        g = int(rr.uniform(85, 140))
        rocks += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r*0.75:.0f}" fill="rgb({g},{g+4},{g+12})" stroke="rgba(0,0,0,.35)"/>'
    waves = ''.join(f'<path id="{pid}wv{k}" d="M-200,{480+k*40} ' + ' '.join(f'q40,-14 80,0 t80,0' for _ in range(12)) + f'" stroke="rgba(160,210,255,{.45-k*.1})" stroke-width="3" fill="none"/>' for k in range(3))
    arrows = ''.join(f'<g id="{pid}ar{k}" opacity="0"><path d="M1640,{620+k*110} L1290,{620+k*110}" stroke="#c9b03a" stroke-width="7" stroke-dasharray="18 10"/><path d="M1300,{604+k*110} L1270,{620+k*110} L1300,{636+k*110}" fill="#c9b03a"/></g>' for k in range(3))
    xs = ''.join(f'<text id="{pid}x{k}" x="{1235 - k*6}" y="{640+k*110}" text-anchor="middle" font-size="64" font-weight="900" fill="#ff4b3a" opacity="0">✕</text>' for k in range(3))
    return (f'<svg width="1920" height="1080" viewBox="0 0 1920 1080"><defs><linearGradient id="{pid}sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c5a8a"/><stop offset="1" stop-color="#08213a"/></linearGradient>'
            f'<filter id="{pid}n"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="2"/><feColorMatrix values="0 0 0 0 .42  0 0 0 0 .3  0 0 0 0 .2  0 0 0 1 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>'
            f'<rect x="0" y="480" width="900" height="600" fill="url(#{pid}sea)"/>{waves}'
            f'<rect x="1000" y="420" width="920" height="660" fill="#2a2119"/><rect x="1000" y="420" width="920" height="660" fill="#fff" filter="url(#{pid}n)" opacity=".55"/>'
            f'<text x="1600" y="520" text-anchor="middle" font-size="34" font-weight="800" letter-spacing="8" fill="rgba(255,255,255,.55)">WASTE CELL</text>'
            f'<text x="300" y="560" text-anchor="middle" font-size="34" font-weight="800" letter-spacing="8" fill="rgba(255,255,255,.55)">OPEN SEA</text>'
            f'<rect x="0" y="996" width="1920" height="84" fill="#3b2c1e"/><path d="M700,1000 L860,380 L1000,380 L1160,1000 Z" fill="#4b5262"/>{rocks}'
            f'<path id="{pid}clay" d="M1010,380 L1066,380 L1236,1000 L1172,1000 Z" fill="#6b4f35" opacity="0"/>'
            f'<path id="{pid}clayt" d="M1010,380 L1066,380 L1236,1000 L1172,1000 Z" fill="#fff" filter="url(#{pid}n)" opacity="0"/>'
            f'<path id="{pid}mem" d="M1004,380 L1166,1000" stroke="#0a0a0a" stroke-width="14"/>'
            f'<path id="{pid}memg" d="M1004,380 L1166,1000" stroke="#FFC94A" stroke-width="3" style="filter:drop-shadow(0 0 8px #FFC94A)"/>'
            f'{arrows}{xs}</svg>')


def cell_svg(pid, filled=False):
    sea = '<rect id="{p}wat" x="420" y="330" width="1080" height="470" fill="#1d5d8e" opacity=".85"/>'.format(p=pid)
    ash = f'<rect id="{pid}ash" x="420" y="800" width="1080" height="0" fill="#6a5a4a"/>'
    return (f'<svg width="1920" height="1080" viewBox="0 0 1920 1080">'
            f'<path d="M300,300 L420,300 L420,800 L1500,800 L1500,300 L1620,300 L1660,960 L260,960 Z" fill="#c9b27a"/>'
            f'<rect id="{pid}bed" x="420" y="800" width="1080" height="160" fill="#4b3a28"/>'
            + ('' if filled else sea) + ash +
            f'<text x="360" y="280" text-anchor="middle" font-size="24" font-weight="700" letter-spacing="4" fill="#e8d6a8">SAND WALL</text>'
            f'<text x="1560" y="280" text-anchor="middle" font-size="24" font-weight="700" letter-spacing="4" fill="#e8d6a8">SAND WALL</text>'
            f'<text id="{pid}bedt" x="960" y="895" text-anchor="middle" font-size="30" font-weight="800" letter-spacing="8" fill="#FFC94A" opacity="0">SEABED</text></svg>')


def build():
    P0 = 206.133
    # ---------------- inner side of the wall: special layer
    t_mem = 210.82; t_sheet = 212.86; t_clay = 217.15; t_mud = 220.47; t_dbl = 223.61; t_in = 226.11
    bgmode(P0, 'A'); dust(P0, 0.3)
    shot(C + 'ai_membrane.mp4', P0, t_mem, ms=0.0, move='in', amt=0.08, desc='AI membrane being laid on inner side of the bund')
    pill('INSIDE THE 7 KM WALL', P0 + 0.2, P0 + 2.4, 110, 120, kind='A')
    pill('A SPECIAL LAYER', P0 + 2.4, t_mem, 110, 120)
    # bund section diagram
    b = 'bd'
    js = ''
    for k in range(3):
        js += tw(f'#{b}wv{k}', {'x': 0}, {'x': 160, 'duration': t_dbl - t_mem, 'ease': 'none'}, t_mem)
    js += draw(f'#{b}mem', t_mem + 0.3, 0.9, length=700) + draw(f'#{b}memg', t_mem + 0.3, 0.9, length=700)
    for k in range(3):
        js += appear(f'#{b}ar{k}', t_sheet + 0.3 + k * 0.2, 0.3) + tw(f'#{b}ar{k}', {'x': 150}, {'x': 0, 'duration': 0.9, 'ease': 'power2.out'}, t_sheet + 0.3 + k * 0.2)
        js += appear(f'#{b}x{k}', t_sheet + 1.3 + k * 0.15, 0.25, scale=1.8)
    js += appear(f'#{b}clay', t_clay + 0.1, 0.6) + tw(f'#{b}clayt', {'opacity': 0}, {'opacity': 0.5, 'duration': 0.6}, t_clay + 0.1)
    svgscene(t_mem, t_dbl, bund_svg(b), js, z=30, note='simplified illustration')
    text(t_mem + 0.6, t_dbl, '<div style="display:flex;align-items:center;gap:14px"><div style="width:70px;height:2px;background:#FFC94A"></div><span class="lbl" style="color:#FFC94A">IMPERMEABLE MEMBRANE</span></div>', 1010, 250, enter='rise', z=50)
    pill('WATER CAN\'T PASS THROUGH', t_sheet + 1.3, t_clay, 1290, 900, kind='R')
    text(t_clay + 0.3, t_dbl, '<div style="display:flex;align-items:center;gap:14px"><div style="width:70px;height:2px;background:#c9a27a"></div><span class="lbl" style="color:#e0b98a">+ MARINE CLAY</span></div>', 1070, 320, enter='rise', z=50)
    pill('WET SEA MUD · ALSO BLOCKS WATER', t_mud + 0.1, t_dbl, 1150, 900, kind='W')
    F.fx(t_mem + 0.3, 'whoosh', 0.5); F.fx(t_sheet + 1.3, 'hit', 0.6); F.fx(t_clay + 0.1, 'whoosh', 0.4)
    # double protection
    bgmode(t_dbl, 'A')
    heading(t_dbl, t_in, 'DOUBLE PROTECTION', y=150, size=96, enter='slam')
    tiles(t_dbl, t_in, [('1', 'MEMBRANE SHEET', w('शीट', t_dbl)), ('2', 'MARINE CLAY', w('मिट्टी', t_dbl))], y=350)
    text(t_dbl + 0.2, t_in, icon('shield', 120, '#FFC94A'), 900, 900, enter='rise', z=46)
    # ---------------- inside: phase 1 in two halves, 11 cells, lagoon
    t_p1 = 227.41; t_11 = 230.47; t_box = 233.19; t_sand = 236.01; t_lag = 238.27; t_how = 241.77
    i3 = 'i3'
    svg = isle_plus(i3, '', w_=1400, x=260, y=90, cells=True)
    js = tset(f'#{i3}cells', {'opacity': 0}, t_in) + appear(f'#{i3}forest', t_in + 0.1, 0.4)
    js += appear(f'#{i3}div', t_p1 + 0.2, 0.3) + draw(f'#{i3}div', t_p1 + 0.2, 0.9, length=700)
    js += tset(f'#{i3}cells', {'opacity': 1}, t_11 - 0.05)
    for k in range(11):
        js += tw(f'#{i3}c{k}', {'opacity': 0, 'scale': 0.6, 'transformOrigin': f'{CELL_C[k][0]}px {CELL_C[k][1]}px'}, {'opacity': 1, 'scale': 1, 'transformOrigin': f'{CELL_C[k][0]}px {CELL_C[k][1]}px', 'duration': 0.3, 'ease': 'back.out(1.6)'}, t_11 + 0.1 + k * 0.12)
        js += appear(f'#{i3}n{k}', t_11 + 0.2 + k * 0.12, 0.2)
    js += tto(f'#{i3}c0, #{i3}c1, #{i3}c2, #{i3}c3, #{i3}c4, #{i3}c5, #{i3}c6, #{i3}c7, #{i3}c8, #{i3}c9, #{i3}c10', {'stroke': '#ffe6a0', 'strokeWidth': 5, 'duration': 0.4}, t_sand + 0.2)
    js += appear(f'#{i3}lag', t_lag, 0.5) + appear(f'#{i3}lagh', t_lag + 0.1, 0.5)
    svgscene(t_in, t_box, svg, js, z=30, note='simplified illustration', cam=[(t_in, 1.04, 0, 0, t_box - t_in)])
    pill('INSIDE THE WALL', t_in + 0.1, t_p1, 110, 120, kind='A')
    pill('PHASE 1 · SPLIT IN TWO', t_p1 + 0.1, t_11, 110, 120, kind='A')
    counter(t_11, t_box, 0, 11, t_11 + 1.4, 1500, 760, size=150, w=380, unit='CELLS', unit_size=26, z=56)
    card(I + '01.jpg', t_box, t_sand, w=1240, h=700, mode='A', move='in', amt=0.07, desc='REAL annotated map of Semakau cells (framed)')
    pill('BOXES INSIDE A BIG BOX', t_box + 0.2, t_sand, 370, 900, kind='A')
    i4 = 'i4'
    svg = isle_plus(i4, '', w_=1400, x=260, y=90, cells=True)
    js = appear(f'#{i4}forest', t_sand, 0.01) + appear(f'#{i4}div', t_sand, 0.01)
    js += ''.join(appear(f'#{i4}n{k}', t_sand, 0.01) for k in range(11))
    js += tto(f'#{i4}cells path', {'stroke': '#ffe6a0', 'strokeWidth': 6, 'duration': 0.4}, t_sand + 0.3)
    js += appear(f'#{i4}lag', t_lag, 0.5) + appear(f'#{i4}lagh', t_lag + 0.1, 0.5)
    js += tw(f'#{i4}lagh', {'x': 0}, {'x': 30, 'duration': t_how - t_lag, 'ease': 'none'}, t_lag)
    svgscene(t_sand, t_how, svg, js, z=30, note='simplified illustration')
    pill('EACH CELL · SAND WALLS', t_sand + 0.2, t_lag, 110, 120)
    pill('THE LAGOON · OPEN TO THE SEA', t_lag + 0.1, t_how, 110, 120, kind='A')
    text(t_lag + 0.4, t_how, f'<div style="display:flex;align-items:center;gap:12px">{icon("wave",56,"#7cc8ff")}<span class="lbl" style="color:#7cc8ff">SEA LINK</span></div>', 520, 840, enter='rise', z=50)
    F.fx(t_11 + 0.1, 'tick', 0.5); F.fx(t_box, 'whoosh', 0.4); F.fx(t_lag, 'whoosh', 0.4)
    # ---------------- how do you fill a cell?
    t_pump = 243.57; t_empty = 247.53; t_bed = 248.45; t_fill = 249.73; t_dirty = 252.31; t_treat = 255.69; t_fresh = 257.09
    heading(t_how, t_pump, 'HOW DO YOU FILL A CELL?', y=440, size=100, enter='blur')
    shot(C + 'ai_pump.mp4', t_pump, t_empty, ms=0.0, move='in', amt=0.08, desc='AI pumps draining a cell')
    pill('STEP 1 · PUMP OUT THE SEAWATER', t_pump + 0.15, t_empty, 110, 120)
    text(t_pump + 0.4, t_empty, icon('pump', 90, '#FFC94A'), 1700, 100, enter='slam')
    c1 = 'ce1'
    js = tw(f'#{c1}wat', {'attr': {'y': 330, 'height': 470}}, {'attr': {'y': 800, 'height': 0}, 'duration': 0.9, 'ease': 'power2.in'}, t_empty)
    js += appear(f'#{c1}bedt', t_bed, 0.3) + tw(f'#{c1}bed', {'fill': '#4b3a28'}, {'fill': '#6b5230', 'duration': 0.3, 'yoyo': True, 'repeat': 1}, t_bed)
    svgscene(t_empty, t_fill, cell_svg(c1), js, z=30, note='simplified illustration')
    pill('CELL EMPTY', t_empty + 0.1, t_fill, 110, 120, kind='A', sub='· ONLY THE SEABED LEFT')
    shot(C + 're_ash_sand.mp4', t_fill, t_dirty, ms=0.0, move='in', amt=0.08, desc='REAL ash/sand being spread in cell')
    pill('STEP 2 · DUMP & COMPACT', t_fill + 0.15, t_dirty, 110, 120)
    # leachate -> treatment, not sea
    lx = ('<svg width="1920" height="1080"><rect x="140" y="300" width="760" height="420" rx="16" fill="#3e3226" stroke="#c9b27a" stroke-width="4"/>'
          '<text x="520" y="520" text-anchor="middle" font-size="34" font-weight="800" letter-spacing="6" fill="rgba(255,255,255,.7)">FILLED CELL</text>'
          '<path id="lq1" d="M900,620 C1050,620 1080,760 1260,760" stroke="#c9b03a" stroke-width="10" fill="none" stroke-dasharray="20 12"/>'
          '<path id="lq2" d="M900,420 C1050,420 1100,300 1260,280" stroke="#c9b03a" stroke-width="10" fill="none" stroke-dasharray="20 12" opacity=".8"/>'
          '<rect x="1260" y="660" width="460" height="200" rx="16" fill="rgba(10,15,26,.9)" stroke="#7dff9a" stroke-width="3"/>'
          '<text x="1490" y="775" text-anchor="middle" font-size="32" font-weight="800" letter-spacing="5" fill="#7dff9a">TREATMENT</text>'
          '<rect x="1260" y="190" width="460" height="180" rx="16" fill="rgba(20,60,100,.6)" stroke="#5fb0ff" stroke-width="3"/>'
          '<text x="1490" y="292" text-anchor="middle" font-size="32" font-weight="800" letter-spacing="5" fill="#9fd0ff">SEA</text>'
          '<text id="lqx" x="1170" y="340" text-anchor="middle" font-size="120" font-weight="900" fill="#ff4b3a" opacity="0">✕</text></svg>')
    js = tw('#lq1', {'strokeDashoffset': 0}, {'strokeDashoffset': -320, 'duration': t_treat - t_dirty, 'ease': 'none'}, t_dirty)
    js += draw('#lq2', t_dirty + 0.1, 0.8, length=600) + appear('#lqx', t_dirty + 1.1, 0.3, scale=1.8)
    svgscene(t_dirty, t_treat, lx, js, z=30, enter='zoom', note='simplified illustration')
    pill('DIRTY WATER', t_dirty + 0.1, t_treat, 110, 120, kind='R', sub='· NEVER STRAIGHT TO SEA')
    F.fx(t_dirty + 1.1, 'hit', 0.6)
    shot(C + 're_wwtp.mp4', t_treat, t_fresh, ms=0.4, move='in', amt=0.08, desc='REAL wastewater treatment plant')
    pill('TREATED FIRST', t_treat + 0.1, t_fresh, 110, 120)
    # ---------------- empty cells: fresh seawater through pipes
    t_clean = 262.63; t_4 = 265.13
    shot(C + 're_discharge.mp4', t_fresh, t_fresh + 2.5, ms=0.0, move='in', amt=0.08, desc='REAL seawater pipe flow')
    pill('EMPTY CELLS · FRESH SEAWATER DAILY', t_fresh + 0.15, t_fresh + 2.5, 110, 120, kind='A')
    i5 = 'i5'
    pipes = ''
    for k in [5, 6, 7, 9, 10]:
        cx, cy = CELL_C[k]
        pipes += f'<path class="pp" d="M{cx},{cy} L{cx+60},{cy+120} L{cx+80},{760}" stroke="#7cc8ff" stroke-width="6" fill="none" stroke-dasharray="14 10"/>'
    svg = isle_plus(i5, pipes, w_=1400, x=260, y=60, cells=True)
    js = appear(f'#{i5}forest', t_fresh + 2.5, 0.01) + appear(f'#{i5}div', t_fresh + 2.5, 0.01)
    for k in range(11):
        col = '#1d5d8e' if k in (5, 6, 7, 9, 10) else '#6a5a4a'
        js += tset(f'#{i5}c{k}', {'fill': col}, t_fresh + 2.5)
    js += tw('.pp', {'strokeDashoffset': 0}, {'strokeDashoffset': -480, 'duration': t_4 - t_fresh - 2.5, 'ease': 'none'}, t_fresh + 2.5)
    svgscene(t_fresh + 2.5, t_4, svg, js, z=30, enter='zoom', note='simplified illustration')
    pill('PIPES · SEAWATER IN & OUT', t_fresh + 2.7, t_clean, 110, 120, kind='A')
    pill('WATER STAYS CLEAN', t_clean + 0.1, t_4, 110, 120, kind='W')
    text(t_clean + 0.2, t_4, f'<div style="display:flex;align-items:center;gap:14px">{icon("drop",60,"#7cc8ff")}<span class="lbl" style="color:#7cc8ff">NO ROT · NO SMELL</span></div>', 1260, 900, enter='rise')
    # ---------------- 4 years, S$610 million
    t_610 = 266.42; t_open = 268.74
    bgmode(t_4, 'B'); dust(t_4, 0.7)
    tiles(t_4, t_open, [('4', 'YEARS TO BUILD', t_4)], y=300)
    for it in F.items[-1:]:
        pass
    counter(t_610 - 0.3, t_open, 0, 610, w('610', t_610) + 0.6, 1000, 380, size=200, w=760, pre='S$', suf='M', sufsize=110, unit='TOTAL COST', unit_size=28, z=56)
    # tiles() centers a single tile; nudge it left via a wrapper text instead
    F.items[-2]['html'] = F.items[-2]['html'].replace('left:750px', 'left:330px')
    # ---------------- 1 April 1999 opens
    t_lh = 273.22; t_1day = 275.61; t_gap = 276.89; t_dl = 277.69; t_smart = 280.43
    vcard(C + 're_jetty.mp4', t_open, t_open + 2.55, cx=620, cy=520, w=980, h=552, mode='B', ms=0.0, desc='REAL Semakau jetty / arrival')
    calendar(t_open + 0.2, t_lh, '01', 'APRIL', '1999', 'SEMAKAU LANDFILL OPENS', 1270, 230)
    text(t_open + 2.4, t_lh, '<div class="h-xl" style="font-size:90px;color:#7dff9a;border:6px solid #7dff9a;padding:6px 26px;border-radius:12px;transform:rotate(-8deg);text-shadow:0 0 20px rgba(125,255,154,.6)">OPEN</div>', 470, 430, enter='slam', z=60)
    F.fx(t_open + 2.4, 'hit', 0.8)
    # Lorong Halus closed one day before
    bgmode(t_lh, 'A')
    text(t_lh + 0.1, t_1day, '<div class="h-xl wglow" style="font-size:84px">AND LORONG HALUS CLOSED…?</div>', 0, 450, w=1920, align='center', enter='rise')
    calendar(t_1day, t_dl, '31', 'MARCH', '1999', 'LORONG HALUS CLOSES', 430, 220, color='#ff5a3c')
    calendar(t_1day + 0.35, t_dl, '01', 'APRIL', '1999', 'SEMAKAU OPENS', 1070, 220)
    text(t_gap, t_dl, '<div style="display:flex;justify-content:center;align-items:center;gap:20px"><div style="width:120px;height:3px;background:#FFC94A"></div><span class="h-xl glow" style="font-size:60px;color:#FFC94A">1 DAY GAP</span><div style="width:120px;height:3px;background:#FFC94A"></div></div>', 0, 830, w=1920, align='center', enter='wipe', z=60)
    F.fx(t_gap, 'hit', 0.7)
    clock(t_dl, t_smart, 600, 260, size=440, h0=10, h1=11.98, land=t_dl + 1.6, label='23:59')
    text(t_dl + 0.1, t_smart, '<div class="lbl" style="color:#ff5a3c;letter-spacing:10px">DEADLINE MET · AT THE LAST SECOND</div>', 0, 160, w=1920, align='center', enter='wipe')
    # ---------------- the smartest part: it's not garbage, it's ash
    t_jata = 283.23; t_nahi = 284.88; t_raakh = 286.36; P4_END = 287.067
    bgmode(t_smart, 'B'); dust(t_smart, 0.8)
    heading(t_smart, t_jata, 'THE SMARTEST PART', y=400, size=120, enter='blur', sub='IS STILL AHEAD', glow=True, color='#FFC94A')
    still(S + 'ash_macro.jpg', t_jata, P4_END, move='in', amt=0.10, desc='ash macro still (from AI clip)')
    text(t_jata + 0.1, t_nahi, '<div class="h-xl wglow" style="font-size:80px">WHAT GOES TO SEMAKAU…</div>', 0, 460, w=1920, align='center', enter='rise', z=58)
    text(t_nahi, t_raakh, '<div class="h-xl" style="font-size:150px;color:#fff;position:relative;display:inline-block">GARBAGE<div style="position:absolute;left:-20px;right:-20px;top:50%;height:12px;background:#ff4b3a;box-shadow:0 0 20px #ff4b3a"></div></div>', 0, 420, w=1920, align='center', enter='slam', z=58)
    text(t_raakh, P4_END + 1.4, '<div class="h-xl glow" style="font-size:230px;color:#FFC94A">ASH</div>', 0, 380, w=1920, align='center', enter='slam', z=58)
    F.fx(t_nahi, 'hit', 0.7); F.fx(t_raakh, 'bass', 1.0)
    return P4_END
