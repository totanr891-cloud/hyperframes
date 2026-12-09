from kit import *
from words import w, we
from p1 import sub_map


def mapfull(t0, t1, pid, extra='', js='', cam=None, z=30, enter='zoom', note=None):
    s = sgmap(pid).replace('</svg>', extra + '</svg>')
    return svgscene(t0, t1, s, js, z=z, enter=enter, cam=cam, note=note)


def build():
    P0 = 60.10
    # ---------------- rewind to the 1990s
    flash(P0 + 0.1, 0.6)
    F.fx(P0 + 0.05, 'riser', 0.6)
    bgmode(P0, 'A'); dust(P0, 0.3)
    t90 = w('1990')
    photo(I + '03.jpg', P0, t90 + 1.2, move='out', amt=0.12, enter='fade', exit_=0.3, filt='grayscale(1) brightness(.35) blur(3px)', desc='P2 rewind bg (old village photo, blurred)')
    text(P0 + 0.1, t90, '<div class="tag" style="color:#ff5a3c;letter-spacing:8px;font-size:24px">◀◀ REWIND</div>', 110, 120, enter='fade')
    counter(P0 + 0.05, t90 + 1.25, 2026, 1990, t90, 260, 360, size=280, comma=False, unit='THE 1990s', unit_size=40, ease='power3.inOut')
    # 1990s Singapore — real city + lower third
    t_sg = 63.17; t_small = 64.17
    shot(C + 're_city_river.mp4', t90 + 1.2, t_small + 0.1, ms=0.0, move='right', amt=0.10, desc='REAL Singapore river city (framed full)')
    lower3('SINGAPORE', '1990s · A NATION IN A HURRY', t90 + 1.35, t_small + 0.05)
    # ---------------- tiny country: map + 1-hour drive
    t_eta = 65.57; t_pop = 70.89
    ex = route('cr', [(103.635, 1.335), (103.74, 1.38), (103.90, 1.35), (104.00, 1.37)], color=GOLD, width=5)
    x0, y0 = P(103.62, 1.255); x1, y1 = P(104.03, 1.255)
    ex += f'<g id="rul" opacity="0"><line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#fff" stroke-width="2"/><line x1="{x0:.0f}" y1="{y0-12:.0f}" x2="{x0:.0f}" y2="{y0+12:.0f}" stroke="#fff" stroke-width="2"/><line x1="{x1:.0f}" y1="{y1-12:.0f}" x2="{x1:.0f}" y2="{y1+12:.0f}" stroke="#fff" stroke-width="2"/><text x="{(x0+x1)/2:.0f}" y="{y0+40:.0f}" text-anchor="middle" font-size="26" font-weight="700" letter-spacing="6" fill="#fff">≈ 50 KM</text></g>'
    ex += pin('ca', 'WEST', 103.635, 1.335, side='left', color=GOLD) + pin('cb', 'EAST', 104.00, 1.37, color=GOLD)
    js = draw('#m2acoast', t_small + 0.1, 1.4, length=9000) + pin_js('ca', t_eta + 0.2) + route_js('cr', t_eta + 0.5, 2.2) + pin_js('cb', t_eta + 2.6) + appear('#rul', t_small + 0.9, 0.5)
    mapfull(t_small + 0.05, t_pop, 'm2a', ex, js, cam=[(t_small + 0.05, 1.08, 0, 0, t_pop - t_small - 0.1)])
    pill('A TINY COUNTRY', t_small + 0.3, t_eta, 110, 120, kind='A')
    pill('COAST TO COAST', t_eta + 0.2, t_pop - 0.1, 110, 120, kind='A', sub='· BY CAR')
    text(we('अंदर', t_eta) - 0.2, t_pop, f'<div style="display:flex;align-items:center;gap:18px">{icon("clock",70,"#FFC94A")}<span class="num glow" style="font-size:110px;color:#FFC94A">&lt; 1 HOUR</span></div>', 1210, 820, enter='slam', z=60)
    F.fx(we('अंदर', t_eta) - 0.2, 'hit', 0.7)
    # ---------------- population 4,000,000
    t_eco = 73.57
    shot(C + 're_city_hdb.mp4', t_pop, t_eco, ms=0.0, move='in', amt=0.10, desc='REAL HDB housing blocks')
    text(t_pop, t_eco, '', 0, 0, enter='fade', style='width:1920px;height:1080px;background:rgba(6,10,18,.55)', z=40)
    counter(t_pop + 0.1, t_eco, 0, 4000000, w('40', t_pop), 260, 330, size=200, unit='PEOPLE', unit_size=40, z=56)
    pill('POPULATION', t_pop + 0.2, t_eco, 110, 120)
    # ---------------- booming economy  (line chart over towers)
    t_paisa = 75.85; t_kach = 77.57
    shot(C + 're_city_towers.mp4', t_eco, t_paisa, ms=0.2, move='up', amt=0.10, desc='REAL CBD towers')
    pts = ' '.join(f'{40+k*95},{300-(k**1.55)*9.5-(12 if k%2 else 0):.0f}' for k in range(10))
    gsv = (f'<svg width="980" height="340"><polyline id="gdp" points="{pts}" fill="none" stroke="#FFC94A" stroke-width="7" stroke-linejoin="round" style="filter:drop-shadow(0 0 10px #FFC94A)"/>'
           f'<line x1="30" y1="310" x2="960" y2="310" stroke="rgba(255,255,255,.5)" stroke-width="2"/></svg>')
    svgscene(t_eco + 0.1, t_paisa, gsv, draw('#gdp', t_eco + 0.2, 1.6, ease='power2.out', length=1400), z=45, x=860, y=560, w=980, h=340)
    pill('BOOMING ECONOMY', t_eco + 0.15, t_paisa, 110, 120, sub='· ↑ FAST')
    # money -> trash equation
    shot(C + 're_city_skyline.mp4', t_paisa, t_kach, ms=0.3, move='left', amt=0.10, desc='REAL city skyline (money)')
    text(t_paisa + 0.15, t_kach + 1.5, '<div class="h-xl wglow" style="font-size:130px">MONEY <span style="color:#7dff9a">↑</span></div>', 0, 330, w=1920, align='center', enter='slam', z=58)
    shot(C + 'ai_dump.mp4', t_kach, 79.12, ms=0.0, move='in', amt=0.08, desc='AI garbage dump (waste grows)')
    text(t_kach, 79.12, '<div class="h-xl" style="font-size:130px;color:#ff5a3c;text-shadow:0 0 30px rgba(255,60,40,.6)">= WASTE ↑</div>', 0, 520, w=1920, align='center', enter='slam', z=58)
    F.fx(t_kach, 'hit', 0.8)
    # ---------------- all waste to one place: Lorong Halus
    t_lh = 82.88; t_234 = 84.22
    lh = PLACES['LORONG HALUS']
    srcs = [(103.66, 1.34), (103.70, 1.40), (103.78, 1.33), (103.82, 1.29), (103.86, 1.35), (103.95, 1.34), (103.99, 1.37), (103.76, 1.43), (103.88, 1.30)]
    ex = ''.join(route(f'tr{k}', [s, ((s[0]+lh[0])/2, (s[1]+lh[1])/2 + 0.02), lh], color=ORANGE, width=2.5) for k, s in enumerate(srcs))
    ex += ''.join(f'<circle id="td{k}" cx="{P(*s)[0]:.0f}" cy="{P(*s)[1]:.0f}" r="7" fill="#fff" opacity="0"/>' for k, s in enumerate(srcs))
    ex += pin('plh', 'LORONG HALUS', *lh, color=RED, side='left', size=18, sub='THE ONLY DUMP')
    js = ''
    for k in range(len(srcs)):
        js += appear(f'#td{k}', 79.3 + k * 0.12, 0.3) + route_js(f'tr{k}', 79.5 + k * 0.18, 1.6)
    js += pin_js('plh', t_lh)
    ax, ay = map_cam(*lh, 1.9)
    mapfull(79.12, t_234, 'm2b', ex, js, cam=[(t_lh - 0.2, 1.9, ax, ay, 1.2)])
    pill('ALL OF SINGAPORE\'S TRASH', 79.3, t_lh - 0.2, 110, 120, kind='R', sub='· ONE PLACE')
    F.fx(79.4, 'whoosh', 0.5); F.fx(t_lh, 'hit', 0.6)
    # 234 hectares
    t_prob = 87.28
    vcard(C + 'ai_landfill.mp4', t_234, t_prob, w=1180, h=664, cx=700, mode='B', ms=1.6, desc='AI mainland dumping ground (Lorong Halus stand-in)')
    counter(t_234 + 0.1, t_prob, 0, 234, w('234', t_234), 1300, 330, size=200, w=560, unit='HECTARES', unit_size=30, z=56)
    lower3('LORONG HALUS', 'MAINLAND DUMPING GROUND', t_234 + 0.3, t_prob, x=110, bottom=90)
    # ---------------- full by 1999 gauge
    t_soch = 91.48
    bgmode(t_prob, 'A')
    text(t_prob + 0.1, t_soch, '<div class="lbl" style="color:#9aa6bd">LORONG HALUS · CAPACITY</div>', 0, 140, w=1920, align='center', enter='fade')
    gauge(t_prob, t_soch, [(t_prob + 0.3, 0.72), (w('1999', t_prob) - 1.2, 1.0)], x=680, y=230, size=560, label='FULL', color='#ff5a3c')
    text(w('1999', t_prob) + 0.2, t_soch, '<div class="num glow" style="font-size:120px;color:#FFC94A">1999</div>', 1350, 440, enter='slam', z=60)
    text(w('1999', t_prob) + 0.4, t_soch, '<div class="lbl" style="color:#ff5a3c">DEADLINE</div>', 1355, 580, enter='rise', z=60)
    F.fx(w('1999', t_prob) + 0.2, 'bass', 0.8)
    # ---------------- dustbin analogy
    t_ghar = 92.24; t_desh = 95.42; t_kahan = 97.50; t_zameen = 98.60
    bin_svg = ('<svg width="420" height="520" viewBox="0 0 420 520"><defs><clipPath id="bnc"><path d="M70,120 L350,120 L320,500 L100,500 Z"/></clipPath></defs>'
               '<rect id="bnf" x="60" y="500" width="300" height="0" fill="#ff7a2a" clip-path="url(#bnc)" opacity=".85"/>'
               '<path d="M70,120 L350,120 L320,500 L100,500 Z" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
               '<g id="bnl"><rect x="40" y="88" width="340" height="24" rx="6" fill="#fff"/><rect x="170" y="62" width="80" height="26" rx="6" fill="none" stroke="#fff" stroke-width="6"/></g>'
               + ''.join(f'<line x1="{150+k*60}" y1="170" x2="{148+k*58}" y2="450" stroke="rgba(255,255,255,.35)" stroke-width="5"/>' for k in range(3)) + '</svg>')
    bjs = tw('#bnf', {'attr': {'y': 500, 'height': 0}}, {'attr': {'y': 130, 'height': 370}, 'duration': 2.0, 'ease': 'power2.in'}, t_ghar + 0.2)
    bjs += tw('#bnl', {'rotation': 0, 'transformOrigin': '40px 100px'}, {'rotation': -28, 'transformOrigin': '40px 100px', 'duration': 0.35, 'ease': 'back.out(2)'}, t_ghar + 2.2)
    svgscene(t_soch, t_desh, bin_svg, bjs, x=750, y=260, w=420, h=520, z=40, enter='zoom')
    text(t_soch + 0.1, t_ghar, '<div class="h-xl wglow" style="font-size:90px">NOW THINK…</div>', 0, 120, w=1920, align='center', enter='blur')
    pill('YOUR HOME', t_ghar + 0.1, t_desh, 150, 470, kind='W')
    text(t_ghar + 2.3, t_desh, '<div class="lbl" style="font-size:30px;color:#7dff9a">→ THROW IT OUT</div>', 1240, 480, enter='rise')
    F.fx(t_ghar + 2.2, 'tick', 0.6)
    # the whole country is the bin
    sgfill = (f'<clipPath id="sgcl"><rect id="sgr" x="0" y="770" width="1920" height="0"/></clipPath>'
              f'<path d="{poly(SG)}" fill="#ff6a2a" opacity=".78" clip-path="url(#sgcl)"/>')
    js = tw('#sgr', {'attr': {'y': 770, 'height': 0}}, {'attr': {'y': 160, 'height': 610}, 'duration': 2.0, 'ease': 'power2.in'}, t_desh + 0.1)
    mapfull(t_desh, t_zameen, 'm2c', sgfill, js)
    pill('THE WHOLE COUNTRY', t_desh + 0.15, t_kahan, 110, 120, kind='R', sub='· FULL')
    text(t_kahan, t_zameen, '<div class="h-xl" style="font-size:210px;color:#fff;text-shadow:0 0 40px rgba(0,0,0,.8)">WHERE<span class="gold">?</span></div>', 0, 380, w=1920, align='center', enter='slam', z=60)
    F.fx(t_kahan, 'bass', 0.9)
    # ---------------- no spare land: building / road / factory
    t_inch = 101.92; t_naya = 105.19
    grid = ''
    import random as _r
    rr = _r.Random(11)
    for gx in range(170, 1540, 38):
        for gy in range(160, 770, 38):
            grid += f'<rect class="lu" x="{gx}" y="{gy}" width="34" height="34" fill="{rr.choice(["#3a4b6b","#5a4a3a","#2f5a45","#6b5a2f"])}" opacity="0"/>'
    ex = f'<clipPath id="sgc2"><path d="{poly(SG)}"/></clipPath><g clip-path="url(#sgc2)">{grid}</g>'
    js = tw('.lu', {'opacity': 0}, {'opacity': 0.9, 'duration': 0.2, 'stagger': {'each': 0.0016, 'from': 'random'}}, t_zameen + 0.2)
    mapfull(t_zameen, t_inch, 'm2d', ex, js)
    pill('NO SPARE LAND', t_zameen + 0.3, t_inch, 110, 120, kind='R')
    bgmode(t_inch, 'A')
    iconrow(t_inch, t_naya, [('building', 'BUILDINGS', t_inch + 0.35), ('road', 'ROADS', w('रोड', t_inch)), ('factory', 'FACTORIES', w('फैक्ट्री', t_inch))], y=360)
    text(t_inch, t_naya, '<div class="lbl" style="color:#9aa6bd">EVERY INCH TAKEN</div>', 0, 200, w=1920, align='center', enter='fade')
    # ---------------- new landfill = homes/schools/hospitals; 1984 vs 2025
    t_ghar2 = 108.13; t_kam = 111.25
    photo(I + '02a.jpg', t_naya, t_ghar2, 110, 190, 830, 600, move='in', amt=0.06, frame='W', enter='box', desc='Singapore 1984 (real photo half)')
    photo(I + '02b.jpg', t_naya + 0.4, t_ghar2, 980, 190, 830, 600, move='in', amt=0.06, frame='A', enter='box', desc='Singapore 2025 (real photo half)')
    pill('1984', t_naya + 0.2, t_ghar2, 140, 820, kind='W')
    pill('2025', t_naya + 0.6, t_ghar2, 1010, 820, kind='A', sub='· CITY FILLED EVERY GAP')
    F.fx(t_naya, 'whoosh', 0.5)
    for k, (lab, wd) in enumerate([('HOMES', 'घर'), ('SCHOOLS', 'स्कूल'), ('HOSPITALS', 'हॉस्पिटल')]):
        tt = w(wd, t_ghar2 - 0.1)
        text(tt, t_kam, f'<div style="width:440px;height:300px;border-radius:18px;border:1.5px solid rgba(255,255,255,.4);background:rgba(10,15,26,.8);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">{icon("building",110,"#fff")}<div class="lbl" style="font-size:28px">{lab}</div></div>', 190 + k * 520, 340, enter='rise', z=50)
        text(tt + 0.35, t_kam, '<div style="font-size:260px;line-height:1;color:#ff4b3a;font-weight:900;text-shadow:0 0 30px rgba(255,60,40,.7)">✕</div>', 190 + k * 520 + 130, 330, enter='slam', z=52)
        F.fx(tt + 0.35, 'hit', 0.5)
    text(t_ghar2 + 0.1, t_kam, '<div class="lbl" style="color:#ff5a3c">REPLACED BY A LANDFILL?</div>', 0, 760, w=1920, align='center', enter='fade')
    # ---------------- 7,200,000 tonnes in 2019
    t_dead = 118.28
    shot(C + 'ai_dump.mp4', t_kam, t_dead, ms=1.0, move='out', amt=0.10, rate=None, desc='AI garbage dump (slow) behind waste counter')
    text(t_kam, t_dead, '', 0, 0, enter='fade', style='width:1920px;height:1080px;background:rgba(6,10,18,.62)', z=40)
    text(t_kam + 0.1, t_dead, '<div class="h-xl" style="font-size:70px">AND THE WASTE KEPT COMING</div>', 0, 180, w=1920, align='center', enter='rise', z=56)
    kicker(w('2019', t_kam), t_dead, 'IN 2019 ALONE', y=300)
    counter(w('2019', t_kam), t_dead, 0, 7200000, w('72', t_kam) + 0.4, 260, 380, size=200, unit='TONNES OF WASTE', unit_size=38, z=56)
    # ---------------- deadline 1999 (clock)
    t_sol = 122.08; t_truck = 124.50
    bgmode(t_dead, 'A')
    clock(t_dead, t_sol, 520, 300, size=420, h0=0, h1=11.9, land=120.52, label='1999')
    text(t_dead + 0.1, t_sol, '<div class="lbl" style="color:#ff5a3c;font-size:30px;letter-spacing:12px">DEADLINE</div>', 0, 160, w=1920, align='center', enter='wipe', z=56)
    heading(t_sol, t_truck, 'NEW SOLUTION NEEDED', y=420, size=110, sub='BEFORE 1999', enter='slam')
    # ---------------- trucks with nowhere to go
    t_jagah = 127.80; t_eng = 130.34
    shot(C + 're_truck_gate.mp4', t_truck, t_eng - 3.0, ms=0.0, move='in', amt=0.08, desc='REAL refuse trucks at gate')
    pill('TRUCKS FULL OF TRASH', t_truck + 0.15, t_eng - 3.05, 110, 120)
    shot(C + 're_truck_road.mp4', t_eng - 3.0, t_eng, ms=0.0, move='left', amt=0.08, desc='REAL refuse truck on road')
    pill('NOWHERE TO GO', t_jagah, t_eng, 110, 120, kind='R')
    F.fx(t_jagah, 'tick', 0.6)
    # ---------------- the crazy idea
    t_if = 135.15; t_sea = 136.47; P2_END = 138.10
    bgmode(t_eng, 'A'); dust(t_eng, 0.5)
    bp = ''.join(f'<line x1="0" y1="{k*54}" x2="1920" y2="{k*54}" stroke="rgba(120,180,255,.10)"/>' for k in range(21)) + ''.join(f'<line x1="{k*54}" y1="0" x2="{k*54}" y2="1080" stroke="rgba(120,180,255,.10)"/>' for k in range(36))
    bp += '<circle id="bulb" cx="960" cy="400" r="120" fill="none" stroke="#FFC94A" stroke-width="5" style="filter:drop-shadow(0 0 20px #FFC94A)"/><path id="bulbs" d="M915,520 L1005,520 M925,550 L995,550 M940,580 L980,580" stroke="#FFC94A" stroke-width="6"/>'
    bp += ''.join(f'<line id="ray{k}" x1="{960+150*math.cos(a):.0f}" y1="{400+150*math.sin(a):.0f}" x2="{960+200*math.cos(a):.0f}" y2="{400+200*math.sin(a):.0f}" stroke="#FFC94A" stroke-width="5" opacity="0"/>' for k, a in enumerate([-math.pi/2 + (j-3)*0.42 for j in range(7)]))
    js = draw('#bulb', t_eng + 0.2, 1.0, length=800) + draw('#bulbs', t_eng + 0.6, 0.6, length=300)
    for k in range(7):
        js += tw(f'#ray{k}', {'opacity': 0}, {'opacity': 1, 'duration': 0.2}, t_eng + 1.2 + k * 0.05)
    svgscene(t_eng, t_if, f'<svg width="1920" height="1080">{bp}</svg>', js, z=30)
    text(t_eng + 0.2, t_if, '<div class="tag gold" style="letter-spacing:10px;font-size:24px">THE ENGINEERS\' IDEA</div>', 0, 690, w=1920, align='center', enter='wipe')
    text(w('पागलपन', t_eng), t_if, '<div class="h-xl wglow" style="font-size:120px">SOUNDED <span style="color:#ff5a3c">CRAZY</span></div>', 0, 760, w=1920, align='center', enter='slam', z=58)
    F.fx(w('पागलपन', t_eng), 'hit', 0.7)
    # no space on land -> build land in the sea (map pans south)
    sx, sy = P(*PLACES['SEMAKAU'])
    cxx, cyy = P(103.86, 1.33)
    ex = f'<g id="xl" opacity="0"><text x="{cxx:.0f}" y="{cyy+60:.0f}" text-anchor="middle" font-size="200" font-weight="900" fill="#ff4b3a" style="filter:drop-shadow(0 0 20px rgba(255,60,40,.8))">✕</text></g>'
    ex += f'<circle id="seaq" cx="{sx:.0f}" cy="{sy:.0f}" r="60" fill="none" stroke="#FFC94A" stroke-width="4" stroke-dasharray="10 8" opacity="0"/>'
    ex += f'<text id="seaqt" x="{sx:.0f}" y="{sy+20:.0f}" text-anchor="middle" font-size="64" font-weight="800" fill="#FFC94A" opacity="0">?</text>'
    js = tw('#xl', {'opacity': 0, 'scale': 1.6, 'transformOrigin': f'{cxx:.0f}px {cyy:.0f}px'}, {'opacity': 1, 'scale': 1, 'transformOrigin': f'{cxx:.0f}px {cyy:.0f}px', 'duration': 0.35, 'ease': 'back.out(2)'}, t_if + 0.2)
    js += appear('#seaq', t_sea + 0.3, 0.4, scale=0.4) + appear('#seaqt', t_sea + 0.5, 0.3)
    js += tto('#m2esem', {'opacity': 0, 'duration': 0.01}, t_if)
    ax, ay = map_cam(103.80, 1.25, 1.5)
    mapfull(t_if, P2_END, 'm2e', ex, js, cam=[(t_sea, 1.5, ax, ay, 1.3)])
    pill('NO SPACE ON LAND', t_if + 0.2, t_sea, 110, 120, kind='R')
    pill('BUILD LAND IN THE SEA', t_sea + 0.2, P2_END, 110, 120, kind='A')
    F.fx(t_sea, 'whoosh', 0.7)
    return P2_END
