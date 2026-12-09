from kit import *
from words import w, we
from p1 import sub_map
from p4 import cell_svg


def build():
    P0 = 287.067
    # carry "ASH" from part 4
    still(S + 'ash_macro.jpg', P0, P0 + 0.9, move='in', amt=0.04, desc='ash still carry-over')
    text(P0, P0 + 0.9, '<div class="h-xl glow" style="font-size:230px;color:#FFC94A">ASH</div>', 0, 380, w=1920, align='center', enter='none', exit_=0.3, z=58)
    # ---------------- journey overview
    t0 = 287.20; t_truck = 291.58; t_tsip = 293.04; t_600 = w('600', t_tsip); t_burn = 299.62
    bgmode(P0 + 0.6, 'A'); dust(P0 + 0.6, 0.3)
    steps = ['TRUCKS', 'INCINERATION', 'TRANSFER STATION', 'COVERED BARGE', 'SEMAKAU']
    flow(P0 + 0.9, t_tsip, steps, y=420, bh=260, icons=['truck', 'fire', 'factory', 'ship', 'leaf'], active_times=[t_truck, None, None, None, None])
    text(P0 + 1.0, t_tsip, '<div class="h-xl wglow" style="font-size:76px">THE JOURNEY OF YOUR TRASH</div>', 0, 230, w=1920, align='center', enter='rise')
    F.fx(P0 + 0.9, 'whoosh', 0.6)
    # Tuas South Incineration Plant + 600 trucks/day
    card(I + '07.jpg', t_tsip, t_600 - 1.2, w=1300, h=732, mode='B', move='in', amt=0.08, desc='REAL Tuas South Incineration Plant (framed)')
    lower3('TUAS SOUTH', 'INCINERATION PLANT · SINGAPORE', t_tsip + 0.3, t_600 - 1.2, bottom=110)
    bgmode(t_600 - 1.2, 'B')
    trucks = ''.join(f'<div class="tk" style="opacity:0">{icon("truck", 46, "#FFC94A")}</div>' for _ in range(60))
    tid = text(t_600 - 1.2, t_burn, f'<div style="display:grid;grid-template-columns:repeat(12,58px);gap:10px 6px">{trucks}</div>', 1060, 330, enter='fade', z=50)
    F.items[-1]['js'] += tw(f'#{tid}c .tk', {'opacity': 0, 'y': 12}, {'opacity': 1, 'y': 0, 'duration': 0.2, 'stagger': 0.025}, t_600 - 1.0)
    counter(t_600 - 1.2, t_burn, 0, 600, t_600 + 0.3, 140, 360, size=240, w=820, unit='TRUCKS / DAY · ONE PLANT', unit_size=26)
    text(t_600 + 0.4, t_burn, '<div class="sub" style="color:#ffd7b0">EACH ICON = 10 TRUCKS</div>', 1060, 760, enter='fade')
    # ---------------- burned in intense fire
    t_two = 303.60; t_first = 305.68; t_90 = w('90', t_first)
    shot(C + 'ai_furnace.mp4', t_burn, t_two, ms=0.0, move='in', amt=0.10, desc='AI incinerator furnace flames')
    pill('BURNED', t_burn + 0.15, t_two, 110, 120, sub='· INTENSE HEAT')
    text(w('आग', t_burn) - 0.2, t_two, icon('fire', 130, '#FF8A2A', 'filter:drop-shadow(0 0 24px #ff6a00)'), 1660, 820, enter='slam', z=60)
    F.fx(t_burn, 'whoosh', 0.6)
    # ---------------- two big benefits
    bgmode(t_two, 'A'); dust(t_two, 0.0)
    heading(t_two, t_first, '2 BIG BENEFITS', y=440, size=130, enter='slam', glow=True, color='#FFC94A')
    # benefit 1: -90% volume
    t_10 = 310.75; t_1 = 312.59; t_second = 314.91
    kicker(t_first, t_10, 'BENEFIT 1 · VOLUME', y=200)
    hbars(t_first, t_10, [('BEFORE BURNING', 100, GREY, '100%', t_first + 0.3), ('AFTER BURNING', 10, '#FFC94A', '10%', t_90 - 0.2)], x=200, y=420, width=860, maxv=100)
    counter(t_90 - 0.3, t_10, 0, -90, t_90 + 0.6, 1360, 330, size=200, w=500, suf='%', unit='VOLUME', unit_size=28, color='#7dff9a', z=57)
    # 10 trucks -> 1 truck of ash
    tr10 = ''.join(f'<div class="t10" style="display:inline-block;margin:0 8px">{icon("truck", 120, "#c9d2e3")}</div>' for _ in range(10))
    tid = text(t_10, t_second, f'<div style="width:1500px;text-align:center">{tr10}</div>', 210, 380, enter='fade', z=50)
    js = tw(f'#{tid}c .t10', {'opacity': 0, 'y': 30}, {'opacity': 1, 'y': 0, 'duration': 0.25, 'stagger': 0.06}, t_10 + 0.05)
    js += tto(f'#{tid}c .t10:not(:first-child)', {'opacity': 0.08, 'duration': 0.4, 'stagger': 0.04}, t_1 + 0.6)
    js += tto(f'#{tid}c .t10:first-child', {'color': '#FFC94A', 'scale': 1.3, 'duration': 0.4}, t_1 + 0.6)
    F.items[-1]['js'] += js
    text(t_10 + 0.3, t_1 + 0.5, '<div class="h-xl wglow" style="font-size:80px">10 TRUCKS OF TRASH…</div>', 0, 640, w=1920, align='center', enter='rise', z=55)
    text(t_1 + 0.6, t_second, '<div class="h-xl glow" style="font-size:80px;color:#FFC94A">= 1 TRUCK OF ASH</div>', 0, 640, w=1920, align='center', enter='slam', z=55)
    F.fx(t_1 + 0.6, 'hit', 0.7)
    # benefit 2: electricity ~3%
    t_elec = 315.65; t_3 = 318.13; t_tmts = 322.46
    kicker(t_second, t_tmts, 'BENEFIT 2 · ENERGY', y=170)
    pw = ('<svg width="1300" height="400"><path id="pwl" d="M40,300 C300,300 340,120 650,120 S1000,300 1260,300" stroke="#FFC94A" stroke-width="5" fill="none" style="filter:drop-shadow(0 0 10px #FFC94A)"/>'
          + ''.join(f'<circle class="pwd" cx="{40+k*122}" cy="0" r="0"/>' for k in range(1)) + '</svg>')
    svgscene(t_elec - 0.5, t_3, pw, draw('#pwl', t_elec - 0.3, 1.5, length=1600), x=310, y=420, w=1300, h=400, z=40)
    text(t_second + 0.1, t_3, f'<div style="display:flex;align-items:center;justify-content:center;gap:40px">{icon("fire",150,"#FF8A2A")}<span class="h-xl" style="font-size:90px;color:#fff">→</span>{icon("bolt",150,"#FFC94A","filter:drop-shadow(0 0 30px #FFC94A)")}</div>', 0, 330, w=1920, align='center', enter='rise', z=50)
    text(t_elec + 0.2, t_3, '<div class="h-xl wglow" style="font-size:70px">HEAT → ELECTRICITY</div>', 0, 720, w=1920, align='center', enter='rise', z=50)
    F.fx(t_elec + 0.2, 'riser', 0.4)
    gauge(t_3, t_tmts, [(t_3 + 0.4, 0.03)], x=680, y=250, size=560, label="OF SINGAPORE'S POWER", color='#FFC94A')
    text(t_3 + 0.2, t_tmts, f'<div>{icon("bolt",90,"#FFC94A")}</div>', 1380, 460, enter='slam', z=50)
    # ---------------- ash + non-burnables -> Tuas Marine Transfer Station
    t_tms = w('ट्रांसफर', t_tmts); t_barge = 330.49
    bgmode(t_tmts, 'B'); dust(t_tmts, 0.6)
    text(t_tmts + 0.1, t_tms - 1.6, '<div style="display:flex;gap:60px;justify-content:center">'
         '<div style="width:520px;height:300px;border-radius:18px;border:1.5px solid rgba(255,150,60,.85);background:rgba(20,12,6,.7);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px"><div class="h-xl glow" style="font-size:96px;color:#FFC94A">ASH</div><div class="sub">FROM INCINERATION</div></div>'
         '<div style="width:520px;height:300px;border-radius:18px;border:1.5px solid rgba(255,255,255,.6);background:rgba(20,12,6,.7);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px"><div class="h-xl" style="font-size:66px;color:#fff">CONSTRUCTION<br>DEBRIS</div><div class="sub">NON-BURNABLE WASTE</div></div></div>',
         0, 300, w=1920, enter='rise', z=50)
    text(t_tmts + 1.4, t_tms - 1.6, '<div class="h-xl" style="font-size:90px;color:#FFC94A">↓</div>', 0, 640, w=1920, align='center', enter='rise', z=50)
    F.fx(t_tmts + 0.1, 'whoosh', 0.4)
    card(I + '08.jpg', t_tms - 1.6, t_barge, w=1300, h=732, mode='B', move='in', amt=0.08, desc='REAL Tuas Marine Transfer Station (framed)')
    lower3('TUAS MARINE', 'TRANSFER STATION · TMTS', t_tms - 1.4, t_barge, bottom=110)
    # ---------------- covered barge 3,000 t
    t_3000 = 333.35; t_cov = 335.39; t_tug = 340.59
    shot(C + 're_barge_tip2.mp4', t_barge, t_barge + 2.6, ms=0.0, move='in', amt=0.08, desc='REAL ash barge')
    pill('THE BARGE', t_barge + 0.15, t_barge + 2.55, 110, 120)
    bgmode(t_barge + 2.6, 'A')
    hull = ('<svg width="1400" height="520" viewBox="0 0 1400 520"><path d="M60,300 L1340,300 L1240,460 L160,460 Z" fill="#3a4558" stroke="#9aa6bd" stroke-width="3"/>'
            '<rect x="200" y="210" width="1000" height="90" fill="#6a5a4a"/>'
            '<path id="lid" d="M180,300 C180,120 1220,120 1220,300" fill="rgba(245,184,46,.18)" stroke="#FFC94A" stroke-width="6" style="filter:drop-shadow(0 0 12px #FFC94A)"/>'
            + ''.join(f'<circle class="bpt" cx="{300+k*90}" cy="200" r="7" fill="#c9b9a0"/>' for k in range(10))
            + '<path d="M0,480 q60,-14 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0" stroke="rgba(150,200,255,.5)" stroke-width="4" fill="none"/></svg>')
    js = draw('#lid', t_cov + 0.2, 1.0, length=1500)
    js += tw('.bpt', {'y': 0, 'opacity': 1}, {'y': -160, 'x': 120, 'opacity': 0, 'duration': 1.2, 'stagger': 0.05, 'ease': 'power1.out'}, t_cov - 1.4)
    svgscene(t_barge + 2.6, t_tug, hull, js, x=260, y=320, w=1400, h=520, z=40, note='simplified illustration')
    counter(t_barge + 2.6, t_cov, 0, 3000, w('3,000', t_3000) + 0.5, 0, 130, size=170, unit='TONNES CAPACITY', unit_size=28, w=1920, z=56)
    pill('COVERED', t_cov + 0.3, t_tug, 760, 130, kind='A', sub='· NOT A PINCH OF ASH LOST AT SEA')
    F.fx(t_cov + 0.2, 'whoosh', 0.5)
    # ---------------- tugboat + 33 km / 3 hours
    t_33 = 342.55; t_3h = 345.43; t_arr = 346.74
    shot(C + 're_tug.mp4', t_tug, t_33, ms=0.3, move='left', amt=0.08, desc='REAL tugboat pulling barge')
    pill('TUGBOAT', t_tug + 0.15, t_33, 110, 120)
    ex = route('r5', [PLACES['TUAS'], (103.66, 1.245), (103.72, 1.212), PLACES['SEMAKAU']], width=6) + pin('p5a', 'TUAS', *PLACES['TUAS'], side='left') + pin('p5b', 'SEMAKAU', *PLACES['SEMAKAU'])
    js = pin_js('p5a', t_33 + 0.2) + route_js('r5', t_33 + 0.4, 2.2) + pin_js('p5b', t_33 + 2.6)
    ax, ay = map_cam(103.70, 1.25, 2.2)
    s = sgmap('m5').replace('</svg>', ex + '</svg>')
    svgscene(t_33, t_arr, s, js, z=30, enter='fade', cam=[(t_33, 2.2, ax, ay, 0.01)])
    counter(t_33 + 0.2, t_arr, 0, 33, w('33', t_33) + 0.8, 120, 600, size=170, w=600, suf=' KM', sufsize=80, unit='BY SEA', unit_size=24, z=56)
    text(t_3h, t_arr, f'<div style="display:flex;align-items:center;gap:16px">{icon("clock",70,"#FFC94A")}<span class="num glow" style="font-size:90px;color:#FFC94A">~3 HRS</span></div>', 250, 880, enter='slam', z=56)
    F.fx(t_3h, 'hit', 0.5)
    # ---------------- arrival: enclosed building, ash into trucks, 6 hours
    t_trk = 350.54; t_6 = 352.34; t_cell = 355.41
    shot(C + 're_bldg_sea.mp4', t_arr, t_arr + 2.6, ms=0.0, move='in', amt=0.08, desc='REAL Semakau enclosed reception building')
    pill('ENCLOSED RECEPTION BUILDING', t_arr + 0.15, t_arr + 2.55, 110, 120)
    shot(C + 're_platform.mp4', t_arr + 2.6, t_6, ms=0.0, move='right', amt=0.08, desc='REAL unloading platform')
    pill('ASH → TRUCKS', t_trk, t_6, 110, 120)
    bgmode(t_6, 'A')
    clock(t_6, t_cell, 560, 300, size=420, h0=0, h1=6, land=t_6 + 1.4, label='6 HRS')
    text(t_6 + 0.1, t_cell, '<div class="lbl" style="color:#9aa6bd">ONE FULL BARGE · EMPTIED IN</div>', 0, 190, w=1920, align='center', enter='fade')
    # ---------------- trucks to the cell, dump, bulldoze & compact
    t_daily = 361.37; t_2000 = 362.35
    shot(C + 'ai_ashcell.mp4', t_cell, t_cell + 3.0, ms=1.6, move='in', amt=0.08, desc='AI ash dumped into cell (later section)')
    pill('DUMPED INTO THE CELL', t_cell + 0.15, t_cell + 3.0, 110, 120)
    c = 'ce5'
    cs = cell_svg(c, filled=True).replace('</svg>', '<g id="roller"><rect x="-120" y="-80" width="200" height="70" rx="10" fill="#FFC94A"/><circle cx="-80" cy="0" r="38" fill="#333" stroke="#FFC94A" stroke-width="6"/><circle cx="50" cy="0" r="28" fill="#333" stroke="#FFC94A" stroke-width="6"/></g></svg>')
    js = tw(f'#{c}ash', {'attr': {'y': 800, 'height': 0}}, {'attr': {'y': 420, 'height': 380}, 'duration': 0.8, 'ease': 'power2.out'}, t_cell + 3.0)
    js += tw(f'#{c}ash', {'attr': {'y': 420, 'height': 380}}, {'attr': {'y': 560, 'height': 240}, 'duration': 1.2, 'ease': 'power2.inOut', 'immediateRender': False}, t_cell + 4.0)
    js += tw('#roller', {'x': 420, 'y': 420}, {'x': 1460, 'y': 520, 'duration': 2.0, 'ease': 'power1.inOut'}, t_cell + 3.6)
    svgscene(t_cell + 3.0, t_daily, cs, js, z=30, note='simplified illustration')
    pill('BULLDOZERS & COMPACTORS', t_cell + 3.1, t_daily, 110, 120)
    pill('PRESSED FLAT', t_cell + 4.4, t_daily, 1450, 150, kind='A')
    F.fx(t_cell + 4.0, 'bass', 0.6)
    # every day ~2,000 t
    t_full = 363.97
    bgmode(t_daily, 'B')
    days = ''.join(f'<div class="dy" style="width:150px;height:70px;border-radius:12px;border:1.5px solid rgba(255,150,60,.8);display:flex;align-items:center;justify-content:center" ><span class="lbl" style="font-size:22px">{d}</span></div>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'])
    did = text(t_daily, t_full, f'<div style="display:flex;gap:18px;justify-content:center">{days}</div>', 0, 210, w=1920, enter='fade', z=50)
    F.items[-1]['js'] += tw(f'#{did}c .dy', {'background': 'rgba(0,0,0,0)'}, {'background': 'rgba(255,140,40,.55)', 'duration': 0.15, 'stagger': 0.12}, t_daily + 0.1)
    counter(t_daily + 0.1, t_full, 0, 2000, w('2,000', t_2000) + 0.3, 0, 400, size=220, w=1920, unit='TONNES · EVERY DAY', unit_size=34)
    # ---------------- when the cell is full -> real magic -> soil cover
    t_magic = 366.37; t_soil = 367.53; t_bas = 369.94; t_ins = 370.86; t_wind = 373.12
    i6 = 'i6'
    from p3 import isle_plus
    svg = isle_plus(i6, '', w_=1300, x=310, y=110, cells=True)
    js = appear(f'#{i6}forest', t_full, 0.01) + appear(f'#{i6}div', t_full, 0.01)
    for k in range(11):
        js += tset(f'#{i6}c{k}', {'fill': '#6a5a4a' if k != 3 else '#1d5d8e'}, t_full)
    js += tto(f'#{i6}c3', {'fill': '#8a6a4a', 'duration': 1.4}, t_full + 0.3)
    js += tw(f'#{i6}c3', {'stroke': 'rgba(245,184,46,.55)'}, {'stroke': '#FFC94A', 'strokeWidth': 8, 'duration': 0.3, 'yoyo': True, 'repeat': 3}, t_full + 1.4)
    svgscene(t_full, t_magic, svg, js, z=30, note='simplified illustration')
    pill('CELL FULL', t_full + 1.4, t_magic, 110, 120, kind='R')
    heading(t_magic, t_soil, 'THE REAL MAGIC', y=420, size=140, enter='blur', glow=True, color='#FFC94A')
    F.fx(t_magic, 'riser', 0.6)
    bgmode(t_soil, 'A')
    xs = 'xs5'
    svg = xsec(xs, top='soil', w=1560, x=180, y=230, ash_label='ASH', show_labels=True)
    svgscene(t_soil, t_wind, svg, xsec_js(xs, t_soil, order_dt=0.12), z=30, enter='none', note='simplified illustration')
    pill('A LAYER OF SOIL ON TOP', t_soil + 0.6, t_bas, 110, 120, kind='A')
    text(t_bas, t_wind, '<div class="h-xl wglow" style="font-size:96px">THAT\'S IT.</div>', 110, 110, enter='slam', z=60)
    text(t_ins, t_wind, f'<div style="display:flex;align-items:center;gap:18px">{icon("hand",64,"#ff5a3c")}<span class="lbl" style="font-size:28px;color:#ff5a3c">NO HUMAN HELP</span></div>', 1250, 140, enter='rise', z=60)
    # ---------------- seeds by wind & birds
    t_bird = 374.62; t_grass = 376.08; t_shrub = 377.45; t_cas = 378.39; t_few = 379.87; t_forest = 380.75; P5_END = 383.733
    iconrow(t_wind, t_grass, [('wave', 'WIND BRINGS SEEDS', t_wind + 0.1), ('bird', 'BIRDS BRING SEEDS', t_bird)], y=330, size=120)
    sd = ''.join(f'<circle class="sd" cx="{200+k*60}" cy="{100+(k%5)*40}" r="6" fill="#d8f5a0"/>' for k in range(24))
    svgscene(t_wind, t_grass, f'<svg width="1920" height="400">{sd}</svg>', tw('.sd', {'x': -300, 'y': -80, 'opacity': 0}, {'x': 200, 'y': 160, 'opacity': 1, 'duration': 2.4, 'stagger': 0.04, 'ease': 'power1.out'}, t_wind + 0.1), x=0, y=650, w=1920, h=400, z=40)
    F.fx(t_wind, 'whoosh', 0.5)
    shot(C + 'ai_timelapse.mp4', t_grass, t_forest, ms=0.0, move='in', amt=0.06, desc='AI time-lapse: grass → shrubs → casuarina')
    for k, (ic, lab, tt) in enumerate([('grass', 'GRASS', t_grass), ('bush', 'SHRUBS', t_shrub), ('tree', 'CASUARINA TREES', t_cas)]):
        text(tt, t_forest, f'<div class="pill A" style="position:relative;gap:12px">{icon(ic,36,"#FFC94A")}<span class="pt">{lab}</span></div>', 110 + k * 420, 900, enter='rise', z=60)
        if k:
            text(tt, t_forest, '<div class="h-xl" style="font-size:44px;color:#FFC94A">→</div>', 110 + k * 420 - 60, 905, enter='fade', z=60)
        F.fx(tt, 'tick', 0.6)
    text(t_few, t_forest, '<div class="tag" style="color:#fff;letter-spacing:8px;font-size:22px">A FEW YEARS LATER…</div>', 110, 120, enter='wipe', z=60)
    # forest on top of ash (callback to the hook)
    xs = 'xs6'
    svg = xsec(xs, top='forest', w=1560, x=180, y=230, ash_label='ASH · BURIED', show_labels=True)
    svgscene(t_forest, P5_END, svg, xsec_js(xs, t_forest, order_dt=0.1) + tw(f'#{xs}ashglow', {'opacity': 0}, {'opacity': 1, 'duration': 0.4, 'repeat': 3, 'yoyo': True}, t_forest + 1.2), z=30, enter='none', note='simplified illustration')
    pill('WHERE THERE WAS TRASH…', t_forest + 0.2, t_forest + 1.6, 110, 120, kind='W')
    pill('…NOW STANDS A FOREST', t_forest + 1.6, P5_END, 110, 120)
    F.fx(t_forest, 'riser', 0.5); F.fx(t_forest + 1.6, 'hit', 0.6)
    return P5_END
