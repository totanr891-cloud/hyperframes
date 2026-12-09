from kit import *
from words import w, we
from p2 import mapfull


def isle_plus(pid, extra='', w_=1500, x=210, y=60, cells=False):
    return isle(pid, cells, w=w_, x=x, y=y).replace('</svg>', extra + '</svg>')


SAKENG = '<ellipse id="{p}sak" cx="850" cy="330" rx="42" ry="92" fill="#2c5a34" stroke="#7fbf7f" stroke-width="2" opacity="0"/>'
SEA = '<rect x="80" y="100" width="900" height="650" fill="#0c1a2c"/>'


def build():
    P0 = 138.10
    # ---------------- 8 km south: two islands
    t_sem = 143.65; t_sak = 145.47; t_fun = 146.89
    bgmode(P0, 'A'); dust(P0, 0.3)
    px, py = P(*PLACES['PASIR PANJANG']); sx, sy = P(*PLACES['SEMAKAU'])
    ex = f'<line id="dl" x1="{px:.0f}" y1="{py:.0f}" x2="{sx:.0f}" y2="{sy-30:.0f}" stroke="#FFC94A" stroke-width="3" stroke-dasharray="10 8"/>'
    ex += f'<g id="dlt" opacity="0"><rect x="{(px+sx)/2+18:.0f}" y="{(py+sy)/2-50:.0f}" width="210" height="64" rx="32" fill="rgba(6,10,18,.85)" stroke="#FFC94A" stroke-width="2"/><text x="{(px+sx)/2+123:.0f}" y="{(py+sy)/2-7:.0f}" text-anchor="middle" font-size="32" font-weight="800" fill="#FFC94A" letter-spacing="3">≈ 8 KM</text></g>'
    ex += pin('ps', 'PULAU SEMAKAU', 103.757, 1.203, color=GOLD, side='left', size=12) + pin('pk', 'PULAU SAKENG', 103.773, 1.209, color=GOLD, side='right', size=12)
    js = tw('#dl', {'strokeDashoffset': 300, 'opacity': 0}, {'strokeDashoffset': 0, 'opacity': 1, 'duration': 1.2}, P0 + 0.8)
    js += appear('#dlt', P0 + 1.8, 0.4, scale=0.6) + pin_js('ps', t_sem) + pin_js('pk', t_sak)
    ax, ay = map_cam(103.77, 1.24, 2.6)
    bx, by = map_cam(103.765, 1.208, 5.2)
    mapfull(P0, t_fun, 'm3a', ex, js, cam=[(P0, 2.6, ax, ay, 1.6), (t_sem - 0.4, 5.2, bx, by, 1.4)], enter='fade')
    pill('8 KM SOUTH OF THE MAINLAND', P0 + 0.6, t_sem - 0.2, 110, 120, kind='A')
    pill('TWO SMALL ISLANDS', t_sem, t_fun, 110, 120, kind='A')
    F.fx(t_sem, 'tick', 0.5); F.fx(t_sak, 'tick', 0.5)
    # ---------------- name origin: bakau = mangrove
    t_bak = w('बाकाउ', t_fun); t_mang = 151.08; t_pehchan = 153.18; t_plan = 156.42
    bgmode(t_fun, 'B'); dust(t_fun, 0.7)
    kicker(t_fun, t_mang, 'FUN FACT', y=250)
    text(t_fun + 0.2, t_mang, '<div class="h-xl wglow" style="font-size:190px;letter-spacing:10px">SE<span class="gold glow">MAKAU</span></div>', 0, 360, w=1920, align='center', enter='blur')
    text(t_bak, t_mang, '<div class="lbl" style="font-size:34px;color:#ffd7b0">FROM MALAY <span style="color:#FFC94A;font-size:44px">“BAKAU”</span></div>', 0, 620, w=1920, align='center', enter='rise')
    F.fx(t_bak, 'tick', 0.6)
    vcard(C + 're_mangrove_road.mp4', t_mang, t_pehchan, w=1180, h=664, mode='B', ms=0.0, desc='REAL Semakau mangroves')
    pill('BAKAU = MANGROVE TREE', t_mang + 0.2, t_pehchan, 370, 860, sub='· MALAY')
    text(t_mang + 0.4, t_pehchan, icon('leaf', 90, '#7dff9a'), 1480, 160, enter='slam')
    shot(C + 'ai_drone.mp4', t_pehchan, t_plan, ms=1.4, move='in', amt=0.10, desc='AI island aerial — identity is its forest')
    pill('AN ISLAND KNOWN FOR ITS FOREST', t_pehchan + 0.2, t_plan, 110, 120)
    # ---------------- the plan: enclose the sea between the islands, fill it
    t_wall = 157.42; t_gher = 161.22; t_bhar = 163.18; t_simple = 164.20
    bgmode(t_plan, 'A'); dust(t_plan, 0.0)
    ex = SAKENG.format(p='i1') + '<path id="i1fill" d="' + ISLE_OUT + '" fill="#a0602a" opacity="0"/>'
    svg = isle_plus('i1', ex)
    js = appear('#i1forest', t_plan + 0.1, 0.5) + appear('#i1sak', t_plan + 0.3, 0.5)
    js += tset('#i1out', {'opacity': 1}, t_plan) + draw('#i1out', t_wall + 0.3, 2.6, length=2600)
    js += appear('#i1lag', t_gher, 0.6) + appear('#i1lagh', t_gher + 0.2, 0.6)
    js += tw('#i1fill', {'opacity': 0}, {'opacity': 0.85, 'duration': 0.8}, t_bhar)
    js += tto('#i1forest', {'opacity': 0, 'duration': 0.01}, t_plan - 0.05)
    svgscene(t_plan, t_simple, svg, js, z=30, note='simplified illustration')
    pill('THE PLAN', t_plan + 0.1, t_wall, 110, 120, kind='A')
    pill('1 · BUILD A WALL IN THE SEA', t_wall + 0.2, t_gher, 110, 120, kind='A')
    pill('2 · ENCLOSE THE WATER', t_gher + 0.1, t_bhar, 110, 120, kind='A')
    pill('3 · FILL IT WITH WASTE', t_bhar + 0.05, t_simple, 110, 120, kind='R')
    text(t_plan + 0.6, t_simple, '<div class="lbl" style="font-size:20px;color:#7fbf7f">SEMAKAU</div>', 330, 560, enter='fade', z=40)
    text(t_plan + 0.8, t_simple, '<div class="lbl" style="font-size:20px;color:#7fbf7f">SAKENG</div>', 1600, 380, enter='fade', z=40)
    F.fx(t_wall + 0.3, 'whoosh', 0.5); F.fx(t_bhar, 'hit', 0.6)
    # ---------------- simple? waves, tides, pressure
    t_lekin = 165.44; t_lehr = 167.08; t_galti = 169.24; t_1995 = 171.10
    shot(C + 'ai_barge2.mp4', t_simple, t_lehr, ms=0.4, move='right', amt=0.08, desc='AI sea & barge — "sounds simple"')
    text(t_simple + 0.1, t_lekin, '<div class="h-xl wglow" style="font-size:110px">SOUNDS SIMPLE?</div>', 0, 440, w=1920, align='center', enter='slam')
    text(t_lekin, t_lehr, '<div class="h-xl" style="font-size:96px">BUT ENCLOSING <span class="gold">THE SEA?</span></div>', 0, 440, w=1920, align='center', enter='rise')
    bgmode(t_lehr, 'A')
    iconrow(t_lehr, t_galti, [('wave', 'WAVES', t_lehr), ('moon', 'TIDES', w('टाइड्स', t_lehr)), ('drop', 'WATER PRESSURE', w('प्रेशर', t_lehr))], y=360)
    shot(C + 'ai_tidal.mp4', t_galti, t_1995, ms=0.0, move='in', amt=0.10, rate=1.0, desc='AI waves on the shore — one mistake')
    text(t_galti, t_1995, '', 0, 0, enter='fade', style='width:1920px;height:1080px;background:radial-gradient(70% 70% at 50% 50%,rgba(120,0,0,.0),rgba(120,0,0,.55))', z=40)
    heading(t_galti + 0.05, t_1995, 'ONE MISTAKE', y=380, size=150, color='#ff5a3c', sub='AND EVERYTHING WASHES AWAY', subcolor='#fff')
    F.fx(t_galti, 'bass', 0.8)
    # ---------------- April 1995 work begins
    t_rocks = 173.56; t_wall2 = 175.98; t_bund = 178.78; t_len = 179.91; t_7 = 181.89
    bgmode(t_1995, 'B'); dust(t_1995, 0.6)
    photo(I + '04.jpg', t_1995, t_rocks, move='in', amt=0.08, enter='fade', exit_=0.2, filt='brightness(.4) blur(4px) saturate(.7)', desc='bg blurred construction photo')
    calendar(t_1995, t_rocks, '1995', 'APRIL', '', 'CONSTRUCTION BEGINS', 750, 220)
    shot(C + 'ai_rocks.mp4', t_rocks, t_wall2, ms=0.0, move='in', amt=0.08, desc='AI boulders dumped into sea')
    pill('BOULDERS INTO THE SEA', t_rocks + 0.15, t_wall2, 110, 120)
    shot(C + 're_bund3d.mp4', t_wall2, t_bund, ms=0.0, move='left', amt=0.10, desc='REAL rock bund rendering/aerial')
    pill('A WALL RISES', t_wall2 + 0.15, t_bund, 110, 120)
    card(I + '06.jpg', t_bund, t_7, w=1240, h=700, mode='B', move='right', amt=0.08, desc='REAL photo: rock bund under construction (framed)')
    lower3('ROCK BUND', 'A SEA WALL OF STONE', t_bund + 0.2, t_7, bottom=110)
    text(t_len, t_7, '<div class="h-xl wglow" style="font-size:80px">TOTAL LENGTH?</div>', 1220, 120, enter='rise', z=62)
    F.fx(t_bund, 'whoosh', 0.5)
    # ---------------- 7 km / 350 ha / 490 football fields
    t_350 = 185.71; t_490 = 188.53; t_kafi = 192.07
    bgmode(t_7, 'A'); dust(t_7, 0.0)
    svg = isle_plus('i2', '', w_=1250, x=60, y=150)
    js = tset('#i2out', {'opacity': 1}, t_7) + draw('#i2out', t_7 + 0.05, 1.6, length=2600)
    js += appear('#i2lag', t_350, 0.5) + appear('#i2lagh', t_350, 0.5) + appear('#i2forest', t_7 + 0.1, 0.4)
    svgscene(t_7, t_kafi, svg, js, z=30, note='simplified illustration')
    counter(t_7, t_350, 0, 7, t_7 + 1.6, 1250, 330, size=240, w=600, suf=' KM', sufsize=110, unit='ROCK BUND · TOTAL LENGTH', unit_size=24)
    counter(t_350, t_490, 0, 350, w('350', t_350) + 0.6, 1250, 330, size=240, w=600, unit='HECTARES ENCLOSED', unit_size=26)
    # football grid
    fb = ''
    for k in range(490):
        cx = 1265 + (k % 22) * 25; cy = 300 + (k // 22) * 17
        fb += f'<rect class="fb" x="{cx-1265}" y="{cy-300}" width="21" height="13" rx="2" fill="#3fae5a" stroke="#c8ffd0" stroke-width=".6" opacity="0"/>'
    svgscene(t_490, t_kafi, f'<svg width="560" height="400">{fb}</svg>', tw('.fb', {'opacity': 0}, {'opacity': 0.95, 'duration': 0.15, 'stagger': 0.004}, t_490 + 0.1), x=1265, y=280, w=560, h=400, z=40)
    counter(t_490, t_kafi, 0, 490, t_490 + 1.9, 1250, 700, size=130, w=600, unit='FOOTBALL FIELDS', unit_size=24, z=56)
    F.fx(t_7 + 0.05, 'whoosh', 0.5)
    # ---------------- a wall is not enough — the real danger: LEAK
    t_khatra = 194.66; t_leak = 197.14; t_ganda = 197.86; t_kya = 205.00; P3_END = 206.12
    card(I + '09.jpg', t_kafi, t_khatra, w=1240, h=700, mode='A', move='in', amt=0.08, desc='REAL aerial Phase I/II (framed)')
    pill('A WALL IS NOT ENOUGH', t_kafi + 0.2, t_khatra, 370, 900, kind='A')
    bgmode(t_khatra, 'A')
    heading(t_khatra + 0.05, t_leak, 'THE REAL DANGER', y=420, size=120, enter='blur', sub='WAS SOMETHING ELSE', subcolor='#ff5a3c')
    # leak diagram
    lk = ('<svg width="1920" height="1080" viewBox="0 0 1920 1080">'
          '<defs><radialGradient id="plg"><stop offset="0" stop-color="#6b5a1a" stop-opacity=".95"/><stop offset=".6" stop-color="#4a4a12" stop-opacity=".6"/><stop offset="1" stop-color="#4a4a12" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="seag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b4f7a"/><stop offset="1" stop-color="#0a2236"/></linearGradient></defs>'
          '<rect x="0" y="380" width="1920" height="700" fill="url(#seag)"/>'
          '<rect x="0" y="330" width="700" height="750" fill="#4a3a2a"/><rect x="0" y="330" width="700" height="750" fill="url(#ashp)" opacity=".0"/>'
          '<text x="350" y="600" text-anchor="middle" font-size="40" font-weight="800" letter-spacing="8" fill="rgba(255,255,255,.75)">WASTE</text>'
          '<path d="M700,330 L780,330 L860,1080 L700,1080 Z" fill="#6c7280" stroke="#9aa3b5" stroke-width="2"/>'
          '<text x="790" y="300" text-anchor="middle" font-size="24" font-weight="700" letter-spacing="4" fill="#fff">WALL</text>'
          '<ellipse id="plume" cx="860" cy="760" rx="520" ry="260" fill="url(#plg)" opacity="0"/>'
          + ''.join(f'<path id="lk{k}" d="M780,{520+k*120} C840,{530+k*120} 900,{560+k*120} 990,{550+k*120}" stroke="#c9b03a" stroke-width="6" fill="none" opacity="0"/>' for k in range(3))
          + ''.join(f'<g id="cor{k}"><circle cx="{1180+k*190}" cy="{900-(k%2)*90}" r="46" fill="#ff7f8a"/><circle cx="{1150+k*190}" cy="{870-(k%2)*90}" r="28" fill="#ff9aa2"/><circle cx="{1212+k*190}" cy="{865-(k%2)*90}" r="24" fill="#ffb0b6"/></g>' for k in range(4))
          + ''.join(f'<path id="fsh{k}" d="M{1250+k*170},{560+(k%2)*80} c30,-24 80,-24 110,0 c-30,24 -80,24 -110,0 z m110,0 l24,-18 l0,36 z" fill="#ffd08a"/>' for k in range(3))
          + '</svg>')
    js = ''
    for k in range(3):
        js += draw(f'#lk{k}', t_ganda + 0.2 + k * 0.25, 0.8, length=400)
    js += tw('#plume', {'opacity': 0, 'scale': 0.2, 'transformOrigin': '780px 700px'}, {'opacity': 1, 'scale': 1, 'transformOrigin': '780px 700px', 'duration': 3.0, 'ease': 'power1.out'}, t_ganda + 0.6)
    for k in range(4):
        js += tto(f'#cor{k}', {'filter': 'grayscale(1) brightness(.5)', 'duration': 0.6}, w('कोरल', t_ganda) + 0.3 + k * 0.2)
    for k in range(3):
        js += tto(f'#fsh{k}', {'opacity': 0, 'y': 40, 'rotation': 90, 'duration': 0.6}, w('मछलियां', t_ganda) + 0.3 + k * 0.15)
    svgscene(t_leak, t_kya + 0.5, lk, js, z=30, note='simplified illustration')
    text(t_leak, t_ganda + 1.2, '<div class="h-xl" style="font-size:200px;color:#ff4b3a;text-shadow:0 0 40px rgba(255,60,40,.7)">⚠ LEAK</div>', 0, 60, w=1920, align='center', enter='slam', z=60)
    F.fx(t_leak, 'bass', 1.0)
    shot(C + 'ai_coral.mp4', t_ganda + 1.3, 201.95, ms=1.6, move='in', amt=0.06, z=35, fade_in=0.2, fade_out=0.25, desc='AI toxic plume spreading over reef (later section)')
    pill('TOXIC WATER INTO THE SEA', t_ganda + 1.3, t_kya, 110, 120, kind='R')
    pill('CORAL REEFS', w('कोरल', t_ganda) + 0.2, t_kya, 1200, 300, kind='W')
    pill('FISH', w('मछलियां', t_ganda) + 0.2, t_kya, 1560, 380, kind='W')
    text(w('खत्म', t_ganda) - 0.15, t_kya + 0.5, '<div class="h-xl" style="font-size:110px;color:#ff4b3a">ALL GONE</div>', 1150, 170, enter='slam', z=60)
    F.fx(w('खत्म', t_ganda), 'hit', 0.8)
    # what did the engineers do?
    bgmode(t_kya + 0.3, 'A')
    heading(t_kya + 0.35, P3_END, 'SO WHAT DID THE ENGINEERS DO?', y=450, size=96, enter='rise')
    flash(P3_END - 0.1, 0.5)
    F.fx(P3_END - 0.2, 'whoosh', 0.6)
    return P3_END
