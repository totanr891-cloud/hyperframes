from kit import *
from words import w, we
from p3 import isle_plus
from p1 import sub_map


def callout(t0, t1, x, y, dx, dy, label, color='#FFC94A', z=62):
    """dot at (x,y) + elbow line to label."""
    i = F.uid('co')
    lx, ly = x + dx, y + dy
    side = 'start' if dx >= 0 else 'end'
    svg = (f'<svg width="1920" height="1080"><circle id="{i}d" cx="{x}" cy="{y}" r="9" fill="{color}" stroke="#fff" stroke-width="3"/>'
           f'<path id="{i}l" d="M{x},{y} L{lx},{ly} L{lx + (160 if dx >= 0 else -160)},{ly}" stroke="{color}" stroke-width="2.5" fill="none"/>'
           f'<text id="{i}t" x="{lx + (10 if dx >= 0 else -10)}" y="{ly-14}" text-anchor="{side}" font-size="26" font-weight="800" letter-spacing="4" fill="#fff" style="paint-order:stroke;stroke:rgba(0,0,0,.6);stroke-width:4px">{label}</text></svg>')
    js = appear(f'#{i}d', t0, 0.3, scale=0.2) + draw(f'#{i}l', t0 + 0.15, 0.5, length=600) + appear(f'#{i}t', t0 + 0.45, 0.3)
    svgscene(t0, t1, svg, js, z=z, enter='none')
    F.fx(t0, 'tick', 0.4)


def chip(t0, t1, txt, x, y, kind='A', z=62):
    text(t0, t1, f'<div class="pill {kind}" style="position:relative"><span class="pd"></span><span class="pt">{txt}</span></div>', x, y, enter='rise', z=z)
    F.fx(t0, 'tick', 0.45)


def build():
    P0 = 383.733
    # ---------------- was it easy? no. nature paid
    t_no = 385.87; t_price = 386.47; t_136 = 389.11; t_sci = 394.53; t_back = 396.07; t_mang = 398.85; t_coral = 401.53; t_res = 404.39
    bgmode(P0, 'A'); dust(P0, 0.3)
    flash(P0 + 0.05, 0.5)
    text(P0 + 0.1, t_no, '<div class="h-xl wglow" style="font-size:96px">WAS IT REALLY THAT EASY?</div>', 0, 440, w=1920, align='center', enter='rise')
    text(t_no, t_price, '<div class="h-xl" style="font-size:240px;color:#ff4b3a;text-shadow:0 0 40px rgba(255,60,40,.7)">NO.</div>', 0, 360, w=1920, align='center', enter='slam')
    F.fx(t_no, 'bass', 0.9)
    card(I + '04.jpg', t_price, t_136, w=1240, h=700, mode='B', move='in', amt=0.08, desc='REAL photo: forest clearing during construction (framed)')
    pill('NATURE PAID THE PRICE', t_price + 0.2, t_136, 370, 900, kind='R')
    # 13.6 ha mangroves lost
    bgmode(t_136, 'B')
    leaves = ''.join(f'<span class="lf" style="display:inline-block;margin:3px">{icon("leaf",30,"#5fbf6f")}</span>' for _ in range(136))
    lid = text(t_136, t_sci, f'<div style="width:760px">{leaves}</div>', 1060, 260, enter='fade', z=50)
    F.items[-1]['js'] += tto(f'#{lid}c .lf', {'color': '#5a3a2a', 'opacity': 0.25, 'duration': 0.2, 'stagger': {'each': 0.012, 'from': 'random'}}, w('13.6', t_136) + 0.2)
    counter(t_136 + 0.1, t_sci, 0, 13.6, w('13.6', t_136) + 0.9, 140, 340, size=220, dec=1, w=860, unit='HECTARES OF MANGROVE LOST', unit_size=26, color='#ff5a3c')
    # give back
    bgmode(t_sci, 'A')
    text(t_sci, t_back, '<div class="tag gold" style="letter-spacing:10px;font-size:24px">SCIENTISTS DECIDED</div>', 0, 330, w=1920, align='center', enter='wipe')
    heading(t_back, t_mang, 'WHAT WE TOOK, WE GIVE BACK', y=420, size=100, enter='slam', sub='⇄  REPLACE · RESTORE · PROTECT')
    card(I + '22.jpg', t_mang, t_coral, w=1240, h=700, mode='A', move='right', amt=0.08, desc='REAL photo: replanted mangroves (framed)')
    pill('NEW MANGROVES PLANTED', t_mang + 0.2, t_coral, 370, 900, kind='A', sub='· ELSEWHERE')
    rr = ('<svg width="1920" height="1080"><rect x="160" y="300" width="560" height="440" rx="20" fill="rgba(120,40,20,.25)" stroke="#ff5a3c" stroke-width="3" stroke-dasharray="12 10"/>'
          '<text x="440" y="790" text-anchor="middle" font-size="26" font-weight="800" letter-spacing="5" fill="#ff8a7a">CONSTRUCTION ZONE</text>'
          '<rect x="1200" y="300" width="560" height="440" rx="20" fill="rgba(20,90,60,.25)" stroke="#7dff9a" stroke-width="3"/>'
          '<text x="1480" y="790" text-anchor="middle" font-size="26" font-weight="800" letter-spacing="5" fill="#7dff9a">SAFE REEF</text>'
          '<path id="rra" d="M760,520 C900,420 1020,420 1160,520" stroke="#FFC94A" stroke-width="5" fill="none" stroke-dasharray="14 10"/>'
          + ''.join(f'<g class="crl"><g transform="translate({300+(k%3)*140},{420+(k//3)*170})"><circle r="40" fill="#ff7f8a"/><circle cx="-30" cy="-26" r="24" fill="#ffb0b6"/><circle cx="30" cy="-24" r="22" fill="#ff9a5a"/></g></g>' for k in range(6))
          + '</svg>')
    js = draw('#rra', t_coral + 0.2, 0.7, length=500) + tw('.crl', {'x': 0}, {'x': 900, 'duration': 1.2, 'stagger': 0.12, 'ease': 'power2.inOut'}, t_coral + 0.6)
    svgscene(t_coral, t_res, rr, js, z=30, note='simplified illustration')
    pill('CORAL REEFS PROTECTED', t_coral + 0.15, t_res, 110, 120, sub='· CORALS RELOCATED')
    text(t_coral + 0.3, t_res, icon('shield', 110, '#FFC94A'), 1690, 100, enter='slam')
    # ---------------- the result: 66 bird species
    t_dekh = 405.18; t_66 = 406.06; t_gbh = 410.35; t_neck = 412.63; t_end = 415.19; t_safe = 417.07
    heading(t_res, t_66, 'THE RESULT?', y=430, size=150, enter='blur', glow=True, color='#FFC94A')
    F.fx(t_res, 'riser', 0.6)
    birds = ''.join(f'<span class="bd" style="display:inline-block;margin:6px">{icon("bird",54,"#FFC94A")}</span>' for _ in range(66))
    bid = text(t_66, t_gbh, f'<div style="width:700px">{birds}</div>', 1080, 300, enter='fade', z=50)
    F.items[-1]['js'] += tw(f'#{bid}c .bd', {'opacity': 0, 'scale': 0}, {'opacity': 1, 'scale': 1, 'duration': 0.2, 'stagger': 0.025}, t_66 + 0.1)
    counter(t_66, t_gbh, 0, 66, w('66', t_66) + 1.0, 140, 340, size=260, w=860, unit='BIRD SPECIES RECORDED', unit_size=28)
    # great-billed heron
    shot(C + 'ai_heron.mp4', t_gbh, t_neck, ms=2.2, move='in', amt=0.06, desc='AI heron (later section)')
    pill('GREAT-BILLED HERON', t_gbh + 0.15, t_neck, 110, 120, sub='· THE STAR RESIDENT')
    card(I + '10.jpg', t_neck, 419.74, w=1240, h=760, mode='B', move='in', amt=0.07, pos='40% 50%', desc='REAL great-billed heron (framed)')
    callout(t_neck + 0.3, t_end, 880, 380, -160, -150, 'LONG NECK')
    callout(t_neck + 0.8, t_end, 1050, 560, 260, 120, 'BIG HERON')
    pill('ENDANGERED IN SINGAPORE', t_end, t_safe, 360, 940, kind='R')
    pill('SAFE HOME · SEMAKAU', t_safe, 419.74, 360, 940, kind='A')
    text(t_safe + 0.1, 419.74, icon('shield', 100, '#FFC94A'), 1450, 120, enter='slam', z=62)
    F.fx(t_end, 'hit', 0.5)
    # ---------------- bird carousel
    t_plv = 419.74; t_beach = 420.96; t_plend = 423.14; t_egr = 424.74; t_grey = 426.24; t_nj = 427.32; t_sw = 430.94; t_eag = 434.04; t_under = 436.46
    bgmode(t_plv, 'B'); dust(t_plv, 0.5)
    carousel_card(I + '11.jpg', t_plv, t_egr, 'MALAYSIAN PLOVER', sub='· SMALL BEACH BIRD')
    pill('ENDANGERED', t_plend, t_egr - 0.2, 1240, 120, kind='R')
    carousel_card(I + '12.jpg', t_egr, t_grey, 'PACIFIC REEF EGRET')
    carousel_card(I + '13.jpg', t_grey, t_nj, 'GREY HERON')
    carousel_card(I + '14.jpg', t_nj, t_sw, 'LARGE-TAILED NIGHTJAR')
    text(w('रात', t_nj), t_sw - 0.2, f'<div style="display:flex;align-items:center;gap:14px">{icon("moon",60,"#c9d2ff")}<span class="lbl" style="color:#c9d2ff">HUNTS AT NIGHT</span></div>', 1220, 900, enter='rise', z=62)
    carousel_card(I + '15.jpg', t_sw, t_eag, 'BARN SWALLOW')
    # migration arc
    arc = '<svg width="700" height="300"><path id="mig" d="M20,260 C200,-60 500,-60 680,240" stroke="#FFC94A" stroke-width="4" fill="none" stroke-dasharray="12 10"/><circle cx="680" cy="240" r="10" fill="#FFC94A"/></svg>'
    svgscene(t_sw + 0.8, t_eag - 0.2, arc, draw('#mig', t_sw + 0.9, 1.4, length=1000), x=1160, y=60, w=700, h=300, z=62, enter='none')
    text(t_sw + 1.6, t_eag - 0.2, '<div class="lbl" style="color:#FFC94A">LONG-DISTANCE MIGRANT</div>', 1240, 340, enter='rise', z=62)
    # eagles circling
    bgmode(t_eag, 'A')
    eg = ('<svg width="900" height="900" viewBox="-450 -450 900 900"><circle r="300" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="2" stroke-dasharray="6 10"/>'
          + ''.join(f'<g id="eg{k}" transform="rotate({k*120})"><g transform="translate(300,0) rotate(90)">{ICON["bird"].replace("currentColor","#FFC94A").replace("<path", "<path transform=\'translate(-36,-36) scale(3)\'")}</g></g>' for k in range(3))
          + '</svg>')
    js = ''.join(tw(f'#eg{k}', {'rotation': k * 120, 'svgOrigin': '0 0'}, {'rotation': k * 120 + 200, 'svgOrigin': '0 0', 'duration': t_under - t_eag, 'ease': 'none'}, t_eag) for k in range(3))
    svgscene(t_eag, t_under, eg, js, x=510, y=90, w=900, h=900, z=30)
    text(t_eag + 0.2, t_under, '<div class="h-xl wglow" style="font-size:90px">EAGLES</div><div class="lbl" style="color:#FFC94A;margin-top:10px">CIRCLING OVERHEAD</div>', 0, 450, w=1920, align='center', enter='rise', z=50)
    # ---------------- underwater / low tide
    t_low = 437.62; t_sg = 441.84; t_ks = 443.64; t_red = 446.30; t_endg = 450.36; t_sq = 453.94; t_inch = 454.82
    wv = ('<svg width="1920" height="1080"><defs><linearGradient id="uwg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b6fa8"/><stop offset="1" stop-color="#04182b"/></linearGradient></defs>'
          '<path id="uw" d="M0,1080 L0,1080 Q480,1040 960,1080 T1920,1080 L1920,1080 Z" fill="url(#uwg)"/></svg>')
    js = tw('#uw', {'attr': {'d': 'M0,1080 L0,1080 Q480,1040 960,1080 T1920,1080 L1920,1080 Z'}}, {'attr': {'d': 'M0,1080 L0,-40 Q480,-100 960,-40 T1920,-40 L1920,1080 Z'}, 'duration': 0.9, 'ease': 'power2.inOut'}, t_under)
    svgscene(t_under, t_low + 0.3, wv, js, z=31, enter='none', exit_=0)
    text(t_under + 0.5, t_low, '<div class="h-xl wglow" style="font-size:110px">UNDER THE WATER</div>', 0, 450, w=1920, align='center', enter='rise', z=50)
    F.fx(t_under, 'whoosh', 0.8)
    # low tide diagram
    td = ('<svg width="1920" height="1080"><defs><linearGradient id="tdg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b6fa8" stop-opacity=".9"/><stop offset="1" stop-color="#04182b"/></linearGradient></defs>'
          '<path d="M0,1080 L0,760 C300,700 600,820 960,760 S1600,700 1920,780 L1920,1080 Z" fill="#7a6648"/>'
          + ''.join(f'<path d="M{150+k*130},{790-(k%3)*12} q-10,-50 6,-90 M{160+k*130},{790-(k%3)*12} q8,-40 22,-60" stroke="#3f8a4a" stroke-width="5" fill="none"/>' for k in range(14))
          + ''.join(f'<path transform="translate({300+k*330},{820+(k%2)*40}) scale(1.6)" d="{ICON["star"].split(chr(34))[1]}" fill="#ff7a3a"/>' for k in range(5))
          + '<rect id="tide" x="0" y="300" width="1920" height="780" fill="url(#tdg)"/>'
          '<g id="tgg"><line x1="1700" y1="250" x2="1700" y2="900" stroke="#fff" stroke-width="3"/><path id="tga" d="M1680,300 l20,0" stroke="#FFC94A" stroke-width="6"/><text x="1720" y="270" font-size="22" font-weight="700" letter-spacing="3" fill="#fff">HIGH</text><text x="1720" y="890" font-size="22" font-weight="700" letter-spacing="3" fill="#fff">LOW</text></g></svg>')
    js = tw('#tide', {'attr': {'y': 300}}, {'attr': {'y': 880}, 'duration': 2.4, 'ease': 'power2.inOut'}, t_low + 0.4)
    js += tw('#tga', {'y': 0}, {'y': 560, 'duration': 2.4, 'ease': 'power2.inOut'}, t_low + 0.4)
    svgscene(t_low, t_sg, td, js, z=30, note='simplified illustration')
    pill('LOW TIDE', t_low + 0.2, t_sg, 110, 120, kind='A', sub='· A HIDDEN WORLD APPEARS')
    F.fx(t_low + 0.4, 'whoosh', 0.4)
    photo(I + '21.jpg', t_sg, t_ks, move='in', amt=0.10, enter='fade', exit_=0, desc='REAL seagrass underwater')
    pill('SEAGRASS MEADOWS', t_sg + 0.15, t_ks, 110, 120)
    shot(C + 'ai_tidal.mp4', t_ks, t_red, ms=1.9, move='in', amt=0.08, desc='AI knobbly sea stars on tidal flat (later section)')
    pill('KNOBBLY SEA STAR', t_ks + 0.15, t_red, 110, 120)
    card(I + '16.jpg', t_red, t_endg, w=1240, h=700, mode='B', move='in', amt=0.08, desc='REAL knobbly sea star (framed)')
    callout(t_red + 0.4, t_endg, 900, 480, -200, -170, 'RED-ORANGE')
    callout(t_red + 1.2, t_endg, 1060, 520, 220, 150, 'KNOBBLY SPIKES')
    bgmode(t_endg, 'A')
    text(t_endg, t_sq, '<div style="display:flex;justify-content:center;gap:80px">'
         '<div style="width:640px;height:380px;border-radius:18px;border:1.5px solid #ff4b3a;background:rgba(20,5,5,.6);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px"><div class="lbl" style="color:#ff8a7a">SINGAPORE</div><div class="h-xl" style="font-size:90px;color:#ff4b3a">ENDANGERED</div></div>'
         '<div style="width:640px;height:380px;border-radius:18px;border:1.5px solid #7dff9a;background:rgba(5,20,10,.6);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px"><div class="lbl" style="color:#a8ffbd">SEMAKAU</div><div class="h-xl" style="font-size:90px;color:#7dff9a">THRIVING</div></div></div>',
         0, 330, w=1920, enter='rise', z=50)
    text(t_endg + 0.1, t_sq, '<div class="lbl" style="color:#9aa6bd">KNOBBLY SEA STAR</div>', 0, 250, w=1920, align='center', enter='fade', z=50)
    F.fx(t_endg, 'hit', 0.5)
    # pygmy squid
    t_anem = 458.52; t_crab = 459.68; t_spon = 460.42; t_hc = 461.36; t_bar = 462.44; t_big = 463.36; t_hawk = 464.62
    bgmode(t_sq, 'B')
    card(I + '17.jpg', t_sq, t_anem, cx=760, w=1100, h=700, mode='B', move='in', amt=0.10, desc='REAL pygmy squid (framed)')
    pill('PYGMY SQUID', t_sq + 0.2, t_anem, 210, 900)
    rl = ('<svg width="420" height="140"><line x1="20" y1="70" x2="400" y2="70" stroke="#FFC94A" stroke-width="4"/>'
          + ''.join(f'<line x1="{20+k*47.5:.0f}" y1="{50 if k%4==0 else 60}" x2="{20+k*47.5:.0f}" y2="70" stroke="#FFC94A" stroke-width="3"/>' for k in range(9)) + '</svg>')
    svgscene(t_inch, t_anem, rl, '', x=1380, y=400, w=420, h=140, z=50, enter='zoom')
    text(t_inch + 0.2, t_anem, '<div class="num glow" style="font-size:130px;color:#FFC94A">1 INCH</div><div class="lbl">≈ 2.5 CM · TINY HUNTER</div>', 1370, 520, enter='slam', z=50)
    text(w('श्रिम्प्स', t_inch), t_anem, '<div class="lbl" style="color:#ffd7b0">PREY: SMALL SHRIMPS</div>', 1370, 760, enter='rise', z=50)
    F.fx(t_inch + 0.2, 'hit', 0.6)
    # anemones / crabs / sponges / hard corals
    photo(I + '20.jpg', t_anem, t_bar, move='in', amt=0.10, enter='fade', exit_=0, desc='REAL sea anemones')
    text(t_anem, t_bar, '', 0, 0, enter='fade', style='width:1920px;height:1080px;background:linear-gradient(90deg,rgba(6,10,18,.7),rgba(6,10,18,0) 60%)', z=40)
    for k, (lab, tt) in enumerate([('SEA ANEMONES', t_anem + 0.1), ('CRABS', t_crab), ('SPONGES', t_spon), ('HARD CORALS', t_hc)]):
        chip(tt, t_bar, lab, 120, 300 + k * 110, kind='A' if k else '')
    photo(I + '19.jpg', t_bar, t_big, move='left', amt=0.10, enter='none', exit_=0, desc='REAL barracuda')
    pill('BARRACUDA', t_bar + 0.1, t_big, 110, 120)
    # hawksbill turtle
    t_mostend = 466.20; t_seen = 469.46; t_dol = 471.64; t_land = 474.36
    bgmode(t_big, 'A')
    heading(t_big, t_hawk, 'AND THE BIGGEST OF ALL…', y=450, size=96, enter='rise')
    shot(C + 'ai_turtle.mp4', t_hawk, t_seen, ms=0.0, move='in', amt=0.08, desc='AI hawksbill turtle swimming')
    pill('HAWKSBILL TURTLE', t_hawk + 0.15, t_seen, 110, 120)
    pill('AMONG THE MOST ENDANGERED SEA TURTLES', t_mostend, t_seen, 110, 200, kind='R')
    F.fx(t_mostend, 'hit', 0.6)
    card(I + '18.jpg', t_seen, t_dol, w=1240, h=700, mode='A', move='in', amt=0.08, desc='REAL hawksbill turtle (framed)')
    pill('SEEN AROUND SEMAKAU', t_seen + 0.2, t_dol, 370, 900, kind='A')
    # dolphins sighted (map)
    sx, sy = P(*PLACES['SEMAKAU'])
    ex = ''.join(f'<g id="dsp{k}" opacity="0"><circle cx="{sx+dx}" cy="{sy+dy}" r="10" fill="#7cc8ff"/><circle id="dsr{k}" cx="{sx+dx}" cy="{sy+dy}" r="10" fill="none" stroke="#7cc8ff" stroke-width="3"/></g>' for k, (dx, dy) in enumerate([(-80, 40), (60, 70), (120, -30), (-30, 110)]))
    js = ''
    for k in range(4):
        js += appear(f'#dsp{k}', t_dol + 0.3 + k * 0.3, 0.3) + tw(f'#dsr{k}', {'attr': {'r': 10}, 'opacity': 1}, {'attr': {'r': 50}, 'opacity': 0, 'duration': 1.0, 'repeat': 1}, t_dol + 0.4 + k * 0.3)
    ax, ay = map_cam(103.763, 1.205, 4.0)
    s = sgmap('m6').replace('</svg>', ex + '</svg>')
    svgscene(t_dol, t_land, s, js, z=30, cam=[(t_dol, 4.0, ax, ay, 0.01)])
    pill('DOLPHINS SIGHTED', t_dol + 0.2, t_land, 110, 120, kind='A')
    text(t_dol + 0.3, t_land, icon('fish', 110, '#7cc8ff'), 1690, 100, enter='slam', z=50)
    # ---------------- on land: 5 / 12 / 6
    t_5 = w('5', t_land); t_12 = w('12', t_land); t_6 = w('6', t_12); t_bug = 480.31; t_ajeeb = 483.49
    bgmode(t_land, 'B'); dust(t_land, 0.6)
    text(t_land, t_5, '<div class="h-xl wglow" style="font-size:110px">AND ON LAND?</div>', 0, 450, w=1920, align='center', enter='rise')
    tiles(t_5, t_bug, [('5', 'AMPHIBIAN SPECIES', t_5), ('12', 'REPTILE SPECIES', t_12), ('6', 'MAMMAL SPECIES', t_6)], y=300)
    for k, (lab, wd) in enumerate([('BUTTERFLIES', 'तितलियां'), ('BEES', 'मधुमक्खियां'), ('DRAGONFLIES', 'ड्रैगनफ्लाइज़')]):
        tt = w(wd, t_bug - 0.1)
        text(tt, t_ajeeb, f'<div class="h-xl" style="font-size:110px;color:{["#FFC94A","#fff","#7cc8ff"][k]}">{lab}</div>', 0, 250 + k * 190, w=1920, align='center', enter='slam', z=50)
        F.fx(tt, 'hit', 0.4)
    # ---------------- strangest: coral & fish living inside unfilled cells
    t_cells = 484.73; t_soch = 490.46; t_dust = 491.02; t_cr = 492.36; P6_END = 493.533
    bgmode(t_ajeeb, 'A')
    heading(t_ajeeb, t_cells, 'THE STRANGEST PART', y=430, size=120, enter='blur', glow=True, color='#FFC94A')
    i7 = 'i7'
    fish = ''.join(f'<g class="fs7" transform="translate({CELL_C[k][0]-14},{CELL_C[k][1]-24})"><path d="M0,10 c8,-12 24,-12 32,0 c-8,12 -24,12 -32,0z M32,10 l8,-8 v16z" fill="#ffd08a"/></g>' for k in (5, 6, 7, 9, 10))
    corals = ''.join(f'<circle cx="{CELL_C[k][0]+18}" cy="{CELL_C[k][1]+22}" r="9" fill="#ff7f8a"/><circle cx="{CELL_C[k][0]+30}" cy="{CELL_C[k][1]+16}" r="6" fill="#ffb0b6"/>' for k in (5, 6, 7, 9, 10))
    svg = isle_plus(i7, f'<g id="{i7}life" opacity="0">{corals}{fish}</g>', w_=1400, x=260, y=90, cells=True)
    js = appear(f'#{i7}forest', t_cells, 0.01) + appear(f'#{i7}div', t_cells, 0.01)
    for k in range(11):
        js += tset(f'#{i7}c{k}', {'fill': '#1d5d8e' if k in (5, 6, 7, 9, 10) else '#6a5a4a'}, t_cells)
    js += tw(f'#{i7}c5, #{i7}c6, #{i7}c7, #{i7}c9, #{i7}c10', {'stroke': 'rgba(245,184,46,.55)'}, {'stroke': '#7cc8ff', 'strokeWidth': 7, 'duration': 0.4}, t_cells + 0.6)
    js += appear(f'#{i7}life', w('कोरल', t_cells), 0.5)
    js += tw('.fs7', {'x': 0}, {'x': 24, 'duration': 2.5, 'ease': 'sine.inOut', 'yoyo': True, 'repeat': 1}, w('कोरल', t_cells))
    svgscene(t_cells, t_soch, svg, js, z=30, note='simplified illustration')
    pill('UNFILLED CELLS · STILL SEAWATER', t_cells + 0.3, t_soch, 110, 120, kind='A')
    pill('CORAL & FISH MOVED IN', w('कोरल', t_cells) + 0.2, t_soch, 1260, 900)
    # think: a coral reef inside a dustbin
    bin_svg = ('<svg width="520" height="620" viewBox="0 0 420 520"><defs><clipPath id="bn7"><path d="M70,120 L350,120 L320,500 L100,500 Z"/></clipPath></defs>'
               '<rect x="60" y="150" width="300" height="360" fill="#1d5d8e" clip-path="url(#bn7)"/>'
               '<g id="cr7" opacity="0" clip-path="url(#bn7)"><circle cx="150" cy="470" r="34" fill="#ff7f8a"/><circle cx="210" cy="480" r="26" fill="#ffb0b6"/><circle cx="270" cy="465" r="30" fill="#ff9a5a"/><path d="M120,400 c10,-14 30,-14 40,0 c-10,14 -30,14 -40,0z" fill="#ffd08a"/><path d="M240,330 c10,-14 30,-14 40,0 c-10,14 -30,14 -40,0z" fill="#ffd08a"/></g>'
               '<path d="M70,120 L350,120 L320,500 L100,500 Z" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
               '<rect x="40" y="88" width="340" height="24" rx="6" fill="#fff"/><rect x="170" y="62" width="80" height="26" rx="6" fill="none" stroke="#fff" stroke-width="6"/></svg>')
    svgscene(t_soch, P6_END, bin_svg, appear('#cr7', t_cr - 0.2, 0.5, scale=0.6), x=700, y=260, w=520, h=620, z=40, enter='zoom')
    text(t_soch, t_dust, '<div class="h-xl wglow" style="font-size:80px">THINK…</div>', 0, 120, w=1920, align='center', enter='blur')
    text(t_dust, P6_END, '<div class="lbl" style="font-size:30px">INSIDE A DUSTBIN…</div>', 220, 520, enter='rise', z=50)
    text(t_cr, P6_END, '<div class="h-xl glow" style="font-size:80px;color:#FFC94A">A CORAL REEF</div>', 1270, 500, enter='slam', z=50)
    F.fx(t_cr, 'hit', 0.8)
    return P6_END
