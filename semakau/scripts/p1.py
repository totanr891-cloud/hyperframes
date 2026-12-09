from gfx import *
from words import w, we, line

C = 'assets/clips/'; I = 'assets/img/'; S = 'assets/stills/'


def sub_map(vb, W, H, pid, extra=''):
    s = sgmap(pid)
    s = s.replace('viewBox="0 0 1920 1088" width="1920" height="1088"', f'viewBox="{vb}" width="{W}" height="{H}"')
    return s.replace('</svg>', extra + '</svg>')


def build():
    # ============ H1 0.00–2.68  drone + pill + coordinates
    t_mang = w('हरे-भरे')
    shot(C + 'ai_drone.mp4', 0, t_mang, ms=0.0, move='in', amt=0.10, rate=1.0, desc='H1 AI drone island push-in')
    blackfade(0, 0.55)
    dust(0, 0.55)
    F.fx(0.0, 'whoosh', 0.7)
    pill('PULAU SEMAKAU', 0.35, t_mang - 0.05, 110, 120, sub='· SINGAPORE')
    text(0.6, t_mang - 0.05, '<div class="tag" style="color:rgba(255,255,255,.75)">01°12′N&nbsp;&nbsp;103°45′E</div>'
         '<div style="width:220px;height:1px;background:linear-gradient(90deg,#FFC94A,transparent);margin-top:10px"></div>', 112, 900, enter='wipe')
    # ============ H2 paradise montage
    t_coral = w('पानी', 4.0); t_bird = w('आसमान')
    photo(I + '22.jpg', t_mang, t_coral, move='in', amt=0.12, enter='none', exit_=0, desc='H2 mangroves (real photo 22)')
    pill('MANGROVES', t_mang + 0.1, t_coral, 110, 120)
    F.fx(t_mang, 'tick', 0.5)
    shot(C + 'ai_coral.mp4', t_coral, t_bird, ms=0.0, rate=0.8, move='in', amt=0.08, desc='H2 coral reef (AI, before leak)')
    pill('CORAL REEF', t_coral + 0.1, t_bird, 110, 120)
    F.fx(t_coral, 'tick', 0.5)
    t_sing = w('सिंगापुर', t_bird)
    shot(C + 'ai_heron.mp4', t_bird, t_sing, ms=0.0, move='in', amt=0.07, desc='H2 heron catching fish (AI)')
    pill('ENDANGERED BIRDS', t_bird + 0.1, t_sing, 110, 120)
    F.fx(t_bird, 'tick', 0.5)
    t_ask = w('अब', 11.0)
    photo(I + '10.jpg', t_sing, t_ask, move='left', amt=0.10, enter='none', exit_=0, pos='40% 50%', desc='Great-billed heron real photo')
    pill('GREAT-BILLED HERON', t_sing + 0.1, t_ask, 110, 120, kind='R', sub='· NEAR-EXTINCT IN SINGAPORE')
    # ============ H3 freeze + desaturate + cross-section
    t_iss = w('खूबसूरत') - 0.3
    t_kachra = w('कचरा', 15.0)
    shot(C + 'ai_drone2.mp4', t_ask, t_ask + 0.62, ms=0.33, rate=1.0, move='in', amt=0.02, desc='H3 back to drone')
    still(S + 'drone2_freeze.jpg', t_ask + 0.62, t_iss + 0.6, move='in', amt=0.03, desc='H3 freeze frame')
    pf = photo(S + 'drone2_freeze_bw.jpg', t_ask + 0.62, t_kachra, move='in', amt=0.05, enter='none', exit_=0, desc='H3 freeze desaturated')
    F.items[-1]['js'] += tw(f'#{pf}b', {'opacity': 0}, {'opacity': 1, 'duration': 0.7, 'ease': 'power1.inOut'}, t_ask + 0.62)
    F.fx(t_ask + 0.62, 'freeze', 0.6)
    text(t_ask + 0.7, t_iss + 0.4, '<div class="tag" style="color:#fff;font-size:20px;letter-spacing:8px">◼ PAUSE</div>', 110, 120, enter='fade')
    # cut-away: freeze photo slides up, section appears
    xs = 'xs1'
    svg = xsec(xs, top='forest', w=1560, x=150, y=250, ash_label='ASH')
    t_x = t_iss + 0.15
    js = xsec_js(xs, t_x) + xsec_arrows(xs, t_x + 1.4, n=2)
    js += tw(f'#{xs}ashglow', {'opacity': 0}, {'opacity': 1, 'duration': 0.3, 'repeat': 5, 'yoyo': True}, t_x + 1.1)
    # dark navy panel behind section
    text(t_x, t_kachra, '', 0, 0, w=1920, enter='fade', style='width:1920px;height:1080px;background:linear-gradient(180deg,rgba(8,14,26,.0) 0%,rgba(8,14,26,.92) 22%,#0A0F1A 100%)', z=28)
    svgscene(t_x, t_kachra, svg, js, z=30, enter='none', exit_=0, note='simplified illustration')
    pill('WHAT LIES BENEATH', t_x + 0.3, t_kachra, 110, 120, kind='A')
    F.fx(t_x, 'whoosh', 0.6)
    F.note(t_x, t_kachra, 'H3 Mode A cross-section cut-away GRASS→SOIL→ASH→MEMBRANE→SEABED')
    # ============ H4 GARBAGE
    t_haan = w('हां', 17.0); t_k2 = w('कचरा', 17.5); t_roz = w('रोज़', 18.0)
    shot(C + 'ai_ashcell.mp4', t_kachra, t_roz, ms=0.0, move='in', amt=0.05, rate=1.0, desc='H4 hard cut: ash landfill (AI)')
    gid = text(t_kachra, t_roz, '<div class="h-xl wglow" style="font-size:250px;color:#fff">GARBAGE</div>', 0, 380, w=1920, align='center', enter='slam', exit_=0.15)
    F.items[-1]['js'] += tto(f'#{gid}c', {'scale': 1.16, 'duration': 0.14, 'ease': 'power4.out'}, t_k2)
    F.fx(t_kachra, 'bass', 1.0); F.fx(t_k2, 'hit', 0.9)
    flash(t_k2, 0.25, kind='white')
    # punch-in on the footage too
    F.items[-3]['js'] += ''
    # ============ H5 2,000 tonnes counter
    t_sham = w('शाम')
    bgmode(t_roz, 'A')
    counter(t_roz, t_sham, 0, 2000, w('2,000'), 260, 300, size=230, unit='TONNES / DAY', unit_size=40, w=1400)
    text(t_roz + 0.1, t_sham, '<div style="width:900px;height:3px;background:rgba(255,255,255,.12)"><div id="h5bar" style="width:100%;height:3px;background:#FFC94A;box-shadow:0 0 14px #FFC94A;transform-origin:left"></div></div>', 510, 690, enter='fade')
    F.items[-1]['js'] += tw('#h5bar', {'scaleX': 0}, {'scaleX': 1, 'duration': w('2,000') - t_roz, 'ease': 'power2.out'}, t_roz + 0.1)
    text(t_roz + 0.2, t_sham, '<div class="sub">EVERY SINGLE DAY</div>', 0, 760, w=1920, align='center', enter='fade')
    # barge at dusk + map inset
    t_mal = w('अपना', 23.0)
    shot(C + 'ai_barge.mp4', t_sham, t_mal, ms=0.0, move='left', amt=0.08, desc='H5 AI barge at dusk')
    pill('EVERY EVENING', t_sham + 0.15, t_mal, 110, 120)
    tp = P(*PLACES['TUAS']); sp = P(*PLACES['SEMAKAU'])
    extra = route('r1', [PLACES['TUAS'], (103.66, 1.245), (103.72, 1.212), PLACES['SEMAKAU']]) + pin('pa', 'TUAS', *PLACES['TUAS'], side='left') + pin('pb', 'SEMAKAU', *PLACES['SEMAKAU'])
    mp = sub_map('150 560 720 432', 640, 384, 'm1', extra)
    mx, my = 1180, 600
    js = route_js('r1', t_sham + 0.9, 1.6) + pin_js('pa', t_sham + 0.6) + pin_js('pb', t_sham + 2.2)
    svgscene(t_sham + 0.4, t_mal, f'<div style="position:absolute;left:0;top:0;width:640px;height:384px;border-radius:16px;overflow:hidden">{mp}</div>', js, z=40, enter='zoom', x=mx, y=my, w=640, h=384)
    boxline(t_sham + 0.4, t_mal, mx, my, 644, 388, 'A', z=41)
    # unload (real, framed)
    t_25 = w('पिछले')
    vcard(C + 're_grab.mp4', t_mal, t_25, w=1240, h=698, mode='B', ms=0.2, desc='REAL grab unloading barge (framed)')
    lower3('SEMAKAU RECEPTION', 'ASH UNLOADED FROM BARGES', t_mal + 0.3, t_25)
    dust(t_mal, 0.6)
    # ============ H6 1999 → 2026 year roll + flashes
    t_ajeeb = w('अजीब')
    bgmode(t_25, 'B')
    fl = [(C + 're_barge_tip.mp4', 0.3), (C + 're_ash_tip.mp4', 0.4), (C + 're_dozer.mp4', 0.2)]
    seg = (t_ajeeb - t_25) / 3
    for k, (src, ms) in enumerate(fl):
        x0 = [140, 1240, 690][k]; y0 = [150, 150, 640][k]
        shot(src, t_25 + k * seg, t_25 + (k + 1) * seg, ms=ms, rate=1.0, x=x0, y=y0, w=540, h=304, radius=14, frame='B', enter='box', z=20, move='in', amt=0.08, desc=f'H6 flash real {src}')
    counter(t_25, t_ajeeb, 1999, 2026, w('बिना') - 0.1, 260, 380, size=260, comma=False, unit='25+ YEARS · NON-STOP', unit_size=34, w=1400, z=50, ease='none')
    F.fx(t_25, 'whoosh', 0.5)
    # ============ weird facts: no smell / fish / weekend
    t_badbu = w('बदबू'); t_fish = w('मछलियां'); t_log = w('लोग', 31.0)
    vcard(C + 're_visitors.mp4', t_ajeeb, t_fish, w=1300, h=732, mode='B', ms=0.0, rate=None, desc='REAL visitors arriving at Semakau')
    text(t_ajeeb, t_badbu, '<div class="h-xl" style="font-size:96px;color:#fff">THE STRANGEST PART?</div>', 0, 470, w=1920, align='center', enter='slam', z=62)
    pill('NO SMELL', t_badbu + 0.1, t_fish, 380, 830, kind='W')
    vcard(C + 're_coral_real.mp4', t_fish, t_log, w=1300, h=732, mode='B', ms=0.1, desc='REAL healthy coral')
    pill('HEALTHY MARINE LIFE', t_fish + 0.1, t_log, 380, 830)
    vcard(C + 're_path.mp4', t_log, w('दुनिया', 34.5), w=1300, h=732, mode='B', ms=0.0, desc='REAL visitor path & pavilion')
    pill('OPEN TO PUBLIC', t_log + 0.1, w('दुनिया', 34.5), 380, 830)
    text(w('बर्ड', 33.0), w('दुनिया', 34.5), f'<div style="display:flex;align-items:center;gap:14px">{icon("binoc",44,"#FFC94A")}<span class="lbl">BIRD WATCHING</span></div>', 1180, 845, enter='rise')
    # ============ split screen normal landfill vs Semakau
    t_dun = w('दुनिया', 34.5); t_to = w('तो', 40.5)
    shot(C + 'ai_landfill.mp4', t_dun, t_to, ms=0.0, rate=0.68, x=0, y=0, w=958, h=1080, move='in', amt=0.06, desc='SPLIT left: normal landfill (AI)')
    photo(I + '05.jpg', t_dun, t_to, 962, 0, 958, 1080, move='in', amt=0.06, enter='wipe', exit_=0, desc='SPLIT right: Semakau aerial (real photo)')
    text(t_dun + 0.2, t_to, '<div style="width:4px;height:1080px;background:#FFC94A;box-shadow:0 0 22px #FFC94A,0 0 4px #fff"></div>', 958, 0, enter='fade', exit_=0, z=58)
    pill('NORMAL LANDFILL', t_dun + 0.3, t_to, 80, 90, kind='R')
    pill('SEMAKAU', t_dun + 0.6, t_to, 1040, 90)
    for k, (wd, lab) in enumerate([('पहाड़', 'MOUNTAINS OF TRASH'), ('मक्खियां', 'FLIES'), ('ज़हरीला', 'TOXIC WATER')]):
        tt = w(wd, t_dun)
        text(tt, t_to, f'<div style="display:flex;align-items:center;gap:12px"><span style="color:#ff4b3a;font-size:30px;font-weight:900">✕</span><span class="lbl" style="font-size:26px">{lab}</span></div>', 90, 760 + k * 66, enter='rise', z=60)
        F.fx(tt, 'tick', 0.5)
    for k, lab in enumerate(['NO SMELL', 'CLEAN WATER', 'FOREST']):
        tt = w(['पहाड़', 'मक्खियां', 'ज़हरीला'][k], t_dun) + 0.25
        text(tt, t_to, f'<div style="display:flex;align-items:center;gap:12px"><span style="color:#7dff9a;font-size:30px;font-weight:900">✓</span><span class="lbl" style="font-size:26px">{lab}</span></div>', 1050, 760 + k * 66, enter='rise', z=60)
    # ============ what did Singapore do?  real aerial + question
    t_kahani = w('कहानी', 44.5)
    shot(C + 're_ph2_aerial.mp4', t_to, t_to + 2.9, ms=0.0, move='in', amt=0.08, desc='REAL Semakau Phase II aerial')
    still(S + 'drone2_freeze.jpg', t_to + 2.9, t_kahani - 0.05, move='in', amt=0.05, filt='brightness(.8)', desc='island still under question')
    text(t_to + 0.3, t_kahani - 0.05, '<div class="h-xl" style="font-size:110px;color:#fff">DUMP <span class="gold glow">→</span> JUNGLE<span class="gold">?</span></div>', 0, 450, w=1920, align='center', enter='slam')
    # ============ Title card
    t_ek = w('ऐसा', 49.0); t_aaj = w('ज़िंदा', 51.0)
    bgmode(t_kahani, 'B'); dust(t_kahani, 0.9)
    photo(I + '05.jpg', t_kahani, t_ek, move='out', amt=0.10, enter='fade', exit_=0.3, filt='brightness(.42) saturate(.8) blur(2px)', desc='TITLE CARD bg')
    text(t_kahani + 0.15, t_ek, '<div class="tag gold" style="letter-spacing:10px">FACT TR · ENGINEERING STORIES</div>', 0, 330, w=1920, align='center', enter='blur')
    text(t_kahani + 0.35, t_ek, '<div class="h-xl wglow" style="font-size:132px">THE ISLAND MADE<br>FROM GARBAGE</div>', 0, 400, w=1920, align='center', enter='rise')
    text(w('पहला'), t_ek, '<div style="display:flex;justify-content:center"><div class="pill" style="position:relative"><span class="pd"></span><span class="pt">WORLD\'S FIRST OFFSHORE LANDFILL</span></div></div>', 0, 720, w=1920, enter='rise')
    F.fx(t_kahani, 'riser', 0.6); F.fx(t_kahani + 0.35, 'hit', 0.7)
    # island built from trash... and a living forest
    t_lekin = w('लेकिन', 53.5)
    shot(C + 'ai_drone2.mp4', t_ek, t_lekin, ms=1.2, move='in', amt=0.07, desc='AI drone along bund & forest')
    pill('BUILT FROM TRASH', t_ek + 0.15, t_aaj, 110, 120, kind='W')
    pill('A LIVING FOREST', t_aaj + 0.05, t_lekin, 110, 120)
    # ============ countdown 2035 / 9 years left
    t_9 = w('9', 57.0)
    bgmode(t_lekin, 'A'); dust(t_lekin, 0.0)
    # capacity gauge
    R = 230; circ = 2 * math.pi * R
    gsvg = (f'<svg width="560" height="560" viewBox="0 0 560 560"><circle cx="280" cy="280" r="{R}" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="22"/>'
            f'<circle id="g1" cx="280" cy="280" r="{R}" fill="none" stroke="#FFC94A" stroke-width="22" stroke-linecap="round" transform="rotate(-90 280 280)" stroke-dasharray="{circ:.0f}" stroke-dashoffset="{circ:.0f}" style="filter:drop-shadow(0 0 10px #FFC94A)"/></svg>')
    gjs = tw('#g1', {'strokeDashoffset': circ}, {'strokeDashoffset': circ * 0.42, 'duration': 2.4, 'ease': 'power2.out'}, t_lekin + 0.3)
    svgscene(t_lekin, t_9 - 0.05, gsvg, gjs, x=680, y=230, w=560, h=560, z=40)
    counter(t_lekin + 0.2, t_9 - 0.05, 0, 58, t_lekin + 2.6, 660, 440, size=130, suf='%', w=600, unit='CAPACITY USED', unit_size=22)
    text(t_lekin + 0.3, t_9 - 0.05, '<div class="lbl" style="color:#7C8AA5">SEMAKAU LANDFILL</div>', 0, 160, w=1920, align='center', enter='fade')
    P1_END = 60.10
    big = text(t_9, P1_END, '<div class="num" style="font-size:300px;color:#FFC94A" id="y2035">2035</div>', 0, 300, w=1920, align='center', enter='slam', exit_=0.3, cls='glow')
    F.items[-1]['js'] += tw('#y2035', {'color': '#FFC94A'}, {'color': '#ff5a3c', 'duration': 0.45, 'repeat': 3, 'yoyo': True, 'ease': 'sine.inOut'}, t_9 + 0.4)
    pill('9 YEARS LEFT', t_9 + 0.35, P1_END, 820, 700, kind='R')
    text(t_9 + 0.5, P1_END, '<div class="sub">FULL CAPACITY · PROJECTED</div>', 0, 790, w=1920, align='center', enter='fade')
    F.fx(t_9, 'bass', 0.9)
    return P1_END
