from kit import *
from words import w, we


def build():
    P0 = 578.80
    # ---------------- mine the landfill
    t_mine = w('माइन', P0); t_haan = 581.90; t_25 = 582.52; t_kaam = 586.25; t_ash = 588.43; t_reti = w('रेत', t_ash); t_road = 592.41; t_res = 594.41
    bgmode(P0, 'A'); dust(P0, 0.4)
    flash(P0 + 0.05, 0.4)
    photo(S + 'ash_macro.jpg', P0, t_haan, move='in', amt=0.10, enter='fade', exit_=0.3, filt='brightness(.3) saturate(.6)', desc='dim ash texture bg')
    kicker(P0, t_haan, "SINGAPORE'S NEXT IDEA", y=330)
    text(t_mine - 0.2, t_haan, '<div class="h-xl glow" style="font-size:170px;color:#FFC94A">“MINE” THE LANDFILL</div>', 0, 420, w=1920, align='center', enter='slam')
    F.fx(t_mine - 0.2, 'bass', 0.9)
    text(t_haan, t_25, '<div class="h-xl wglow" style="font-size:200px">YES.</div>', 0, 400, w=1920, align='center', enter='slam')
    xs = 'xs8'
    svg = xsec(xs, top='forest', w=1400, x=160, y=250, ash_label='ASH · 25 YEARS', show_labels=True)
    svg = svg.replace('</g></g>\n<g id="xs8ticks"', '<rect id="xs8shaft" x="640" y="-110" width="120" height="0" fill="#0a0f1a" stroke="#FFC94A" stroke-width="3"/>'
                      + ''.join(f'<path class="xs8up" d="M{670+k*30},400 l0,-60 m-12,14 l12,-14 l12,14" stroke="#FFC94A" stroke-width="4" fill="none" opacity="0"/>' for k in range(3)) + '</g></g>\n<g id="xs8ticks"')
    js = xsec_js(xs, t_25, order_dt=0.1)
    js += tw('#xs8shaft', {'attr': {'height': 0}}, {'attr': {'height': 400}, 'duration': 1.2, 'ease': 'power2.inOut'}, t_25 + 1.4)
    js += tw('.xs8up', {'y': 40, 'opacity': 0}, {'y': -420, 'opacity': 1, 'duration': 1.2, 'stagger': 0.2, 'repeat': 1, 'ease': 'power1.in'}, t_25 + 2.4)
    svgscene(t_25, t_ash, svg, js, z=30, enter='none', note='simplified illustration')
    pill('DIG UP THE BURIED ASH', t_25 + 1.4, t_kaam, 110, 120)
    pill('TURN IT INTO SOMETHING USEFUL', t_kaam, t_ash, 110, 120, kind='A')
    F.fx(t_25 + 1.4, 'whoosh', 0.5)
    # ash -> treated -> sand-like material -> roads
    bgmode(t_ash, 'B'); dust(t_ash, 0.6)
    flow(t_ash, t_road, ['INCINERATION ASH', 'TREATED', 'SAND-LIKE MATERIAL'], y=400, bh=280, icons=['fire', 'drop', 'grass'], active_times=[t_ash + 0.3, t_ash + 1.0, t_reti])
    text(t_ash + 0.1, t_road, '<div class="h-xl wglow" style="font-size:70px">ASH → NEW SAND</div>', 0, 230, w=1920, align='center', enter='rise')
    text(t_road, t_res, f'<div style="display:flex;align-items:center;justify-content:center;gap:40px">{icon("road",170,"#FFC94A")}<div style="text-align:left"><div class="lbl" style="color:#7dff9a;font-size:30px">✓ ALREADY USED</div><div class="h-xl wglow" style="font-size:110px">TO BUILD ROADS</div></div></div>', 0, 380, w=1920, enter='slam')
    F.fx(t_road, 'hit', 0.7)
    # ---------------- research: fill the sea for Tuas Port
    t_port = w('तुआस', t_res); t_soch = 602.01; t_new = 603.91; t_zw = 606.05
    shot(C + 'ai_port.mp4', t_res, t_port + 1.2, ms=0.0, move='in', amt=0.08, desc='AI mega port reclamation')
    pill('RESEARCH UNDERWAY', t_res + 0.15, t_port, 110, 120, kind='A')
    pill('SEMAKAU ASH → RECLAIM THE SEA?', t_port, t_port + 1.2, 110, 120)
    card(I + '23.jpg', t_port + 1.2, t_soch, w=1300, h=732, mode='A', move='in', amt=0.08, desc='REAL Tuas Port (framed)')
    lower3('TUAS PORT', 'MEGA PORT · BUILT ON RECLAIMED LAND', t_port + 1.4, t_soch, bottom=110)
    # trash -> island ; trash -> port
    bgmode(t_soch, 'A')
    photo(S + 'drone2_freeze.jpg', t_soch, t_zw, 120, 250, 820, 520, move='in', amt=0.08, frame='A', enter='box', desc='island still (from AI drone)')
    photo(I + '23.jpg', t_new, t_zw, 980, 250, 820, 520, move='in', amt=0.08, frame='B', enter='box', pos='60% 50%', desc='Tuas Port again (right half)')
    text(t_soch + 0.2, t_zw, '<div class="lbl" style="font-size:30px">TRASH → <span class="gold">AN ISLAND</span></div>', 120, 800, w=820, align='center', enter='rise', z=50)
    text(t_new + 0.2, t_zw, '<div class="lbl" style="font-size:30px">SAME TRASH → <span style="color:#FF8A2A">A NEW PORT</span></div>', 980, 800, w=820, align='center', enter='rise', z=50)
    text(t_soch, t_zw, '<div class="h-xl wglow" style="font-size:66px">THINK ABOUT IT…</div>', 0, 120, w=1920, align='center', enter='blur', z=50)
    F.fx(t_new, 'whoosh', 0.5)
    # ---------------- zero waste masterplan: -30% by 2030
    t_tgt = 608.27; t_30 = w('30%', t_tgt); t_asar = 614.69; t_2025 = 616.19; t_083 = w('0.83', t_2025); t_21 = 620.85; t_city = 622.95
    bgmode(t_zw, 'B')
    doc = ('<div style="width:520px;height:640px;border-radius:16px;background:#f2efe8;box-shadow:0 30px 70px rgba(0,0,0,.6);padding:50px 44px;box-sizing:border-box">'
           '<div class="osw" style="font-size:52px;color:#111;line-height:1">ZERO WASTE<br>MASTERPLAN</div><div style="height:6px;width:120px;background:#FF8A2A;margin:26px 0"></div>'
           + ''.join(f'<div style="height:14px;width:{w_}%;background:#cfc8b8;border-radius:7px;margin:18px 0"></div>' for w_ in (100, 92, 96, 70, 88, 60, 94, 80)) + '</div>')
    text(t_zw, t_tgt, doc, 700, 200, enter='rise', z=50)
    pill('SINGAPORE', t_zw + 0.3, t_tgt, 1270, 260, kind='W')
    F.fx(t_zw, 'whoosh', 0.5)
    bgmode(t_tgt, 'A')
    hbars(t_tgt, t_asar, [('LANDFILL WASTE PER PERSON · BASELINE', 100, GREY, '100', t_tgt + 0.3), ('TARGET · 2030', 70, '#FFC94A', '−30%', t_30)], x=200, y=420, width=1100, maxv=100, title='TARGET 2030')
    # 0.83 kg per person per day
    bgmode(t_asar, 'B')
    text(t_asar, t_2025, '<div class="h-xl wglow" style="font-size:96px">AND IT\'S WORKING</div>', 0, 440, w=1920, align='center', enter='rise')
    counter(t_2025, t_city, 0, 0.83, t_083 + 0.6, 160, 330, size=240, dec=2, w=900, suf=' KG', sufsize=100, unit='PER PERSON · PER DAY · 2025', unit_size=24)
    text(t_2025 + 0.2, t_city, icon('building', 260, '#FFC94A'), 1250, 300, enter='rise', z=50)
    text(t_21, t_city, '<div class="num" style="font-size:150px;color:#7dff9a;text-shadow:0 0 30px rgba(125,255,154,.5)">−21%</div><div class="lbl">VS 2015</div>', 1180, 620, enter='slam', z=56)
    F.fx(t_21 + 0.2, 'hit', 0.7)
    # ---------------- your city: Ghazipur / Deonar
    t_ghz = 625.11; t_deo = 626.79; t_pahad = 628.23; t_prob = 631.21; t_karte = 633.60; t_isl = 635.90; t_jungle = 638.10; t_q = 641.07
    bgmode(t_city, 'A')
    text(t_city, t_ghz, f'<div style="display:flex;align-items:center;justify-content:center;gap:24px">{icon("pin",90,"#FF8A2A")}<span class="h-xl wglow" style="font-size:90px">NOW THINK OF YOUR CITY</span></div>', 0, 440, w=1920, enter='rise')
    photo(I + '24.jpg', t_ghz, t_pahad, 110, 190, 1060, 700, move='in', amt=0.08, frame='B', enter='box', desc='REAL Ghazipur landfill (framed)')
    lower3('GHAZIPUR', 'DELHI', t_ghz + 0.2, t_pahad, x=150, bottom=230)
    text(t_deo, t_pahad, f'<div style="width:560px;height:700px;border-radius:18px;border:1.5px solid rgba(255,150,60,.85);background:rgba(20,12,6,.75);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px">{icon("pin",120,"#FF8A2A")}<div class="h-xl" style="font-size:96px">DEONAR</div><div class="lbl" style="color:#ffd7b0">MUMBAI</div></div>', 1230, 190, enter='rise', z=50)
    F.fx(t_deo, 'tick', 0.6)
    photo(I + '24.jpg', t_pahad, t_prob, move='up', amt=0.12, enter='fade', exit_=0.2, pos='50% 40%', desc='Ghazipur trash mountain fullscreen')
    pill('MOUNTAINS OF TRASH', t_pahad + 0.15, t_prob, 110, 120, kind='R', sub='· VISIBLE FROM AFAR')
    # trash isn't the problem
    bgmode(t_prob, 'A'); dust(t_prob, 0.5)
    heading(t_prob, t_karte, 'TRASH ISN\'T THE PROBLEM', y=430, size=110, enter='slam')
    heading(t_karte, t_isl, 'WHAT WE DO WITH IT IS', y=430, size=110, enter='slam', glow=True, color='#FFC94A')
    F.fx(t_prob, 'hit', 0.6); F.fx(t_karte, 'hit', 0.7)
    still(S + 'drone2_freeze_bw.jpg', t_isl, t_jungle + 0.4, move='in', amt=0.06, desc='island still (desaturated)')
    pill('A COUNTRY BUILT AN ISLAND FROM ITS TRASH', t_isl + 0.15, t_jungle, 110, 120, kind='W')
    pf = photo(S + 'timelapse_end.jpg', t_jungle, t_q, move='in', amt=0.08, enter='none', exit_=0.3, desc='forest still (end of AI time-lapse)')
    F.items[-1]['js'] += tw(f'#{pf}b', {'opacity': 0}, {'opacity': 1, 'duration': 0.8}, t_jungle)
    pill('NATURE TURNED IT INTO A FOREST', t_jungle + 0.2, t_q, 110, 120)
    F.fx(t_jungle, 'riser', 0.5)
    # ---------------- the question: 2035 - will we learn?
    t_2035 = 642.61; t_learn = 645.35; t_cmt = 646.85; t_sub = 650.76; t_bye = 654.60; VOICE_END = 655.74; P8_END = 658.233
    bgmode(t_q, 'A'); dust(t_q, 0.6)
    kicker(t_q, t_2035, 'NOW THE QUESTION IS', y=470)
    yid = text(t_2035, t_learn, '<div class="num glow" style="font-size:300px;color:#FFC94A" id="q2035">2035</div>', 0, 320, w=1920, align='center', enter='slam')
    F.items[-1]['js'] += tw('#q2035', {'color': '#FFC94A'}, {'color': '#ff5a3c', 'duration': 0.5, 'repeat': 3, 'yoyo': True}, t_2035 + 0.5)
    text(t_2035 + 0.4, t_learn, '<div class="lbl" style="color:#c9d2e3">WHEN SEMAKAU IS FULL…</div>', 0, 680, w=1920, align='center', enter='rise')
    F.fx(t_2035, 'bass', 0.9)
    heading(t_learn, t_cmt, 'WILL WE HAVE LEARNED?', y=440, size=120, enter='blur')
    # comment prompt card
    cm = ('<div style="width:1180px;border-radius:20px;background:rgba(14,20,32,.92);border:1.5px solid rgba(245,184,46,.7);box-shadow:0 0 40px rgba(245,184,46,.25);padding:40px 46px;box-sizing:border-box">'
          '<div style="display:flex;align-items:center;gap:22px"><div style="width:72px;height:72px;border-radius:50%;background:#FFC94A;display:flex;align-items:center;justify-content:center" class="osw"><span style="color:#111;font-size:34px">?</span></div>'
          '<div class="lbl" style="font-size:24px;color:#9aa6bd">COMMENT BELOW</div></div>'
          '<div id="cmq" class="h-xl" style="font-size:64px;margin-top:30px;line-height:1.1">IF YOUR CITY BUILT A SEMAKAU…<br><span class="gold">WHERE WOULD IT GO?</span></div>'
          '<div style="margin-top:34px;height:60px;border-radius:12px;border:1.5px solid rgba(255,255,255,.25);display:flex;align-items:center;padding-left:22px"><span class="sub" style="font-size:22px">Add a comment…</span><span id="cmc" style="display:inline-block;width:3px;height:30px;background:#FFC94A;margin-left:8px"></span></div></div>')
    cid = text(t_cmt, t_sub, cm, 370, 220, enter='rise', z=50)
    F.items[-1]['js'] += tw('#cmc', {'opacity': 1}, {'opacity': 0, 'duration': 0.4, 'repeat': 7, 'yoyo': True, 'ease': 'steps(1)'}, t_cmt + 0.6)
    F.fx(t_cmt, 'whoosh', 0.5)
    # ---------------- end card: Fact TR + subscribe, hold ~2.5 s after voice, fade to black
    bgmode(t_sub, 'B'); dust(t_sub, 0.9)
    text(t_sub, P8_END, '<div class="h-xl glow" style="font-size:230px;color:#fff;letter-spacing:6px">FACT <span class="gold">TR</span></div>', 0, 260, w=1920, align='center', enter='blur', exit_=0)
    text(t_sub + 0.3, P8_END, '<div class="tag" style="letter-spacing:12px;font-size:24px;color:#ffd7b0">ENGINEERING STORIES</div>', 0, 520, w=1920, align='center', enter='wipe', exit_=0)
    sid = text(t_sub + 0.8, P8_END, '<div id="sbb" style="display:inline-flex;align-items:center;gap:18px;height:96px;padding:0 54px;border-radius:999px;background:#ff3b2f;box-shadow:0 0 40px rgba(255,60,40,.6)"><span style="width:0;height:0;border-left:26px solid #fff;border-top:16px solid transparent;border-bottom:16px solid transparent"></span><span class="osw" style="font-size:46px;letter-spacing:4px">SUBSCRIBE</span></div>', 0, 640, w=1920, align='center', enter='rise', exit_=0)
    F.items[-1]['js'] += tw('#sbb', {'scale': 1}, {'scale': 0.9, 'duration': 0.12, 'yoyo': True, 'repeat': 1}, w('सब्सक्राइब', t_sub) + 0.1)
    F.items[-1]['js'] += tto('#sbb', {'background': '#3a3f4a', 'boxShadow': '0 0 0px rgba(0,0,0,0)', 'duration': 0.2}, w('सब्सक्राइब', t_sub) + 0.3)
    F.fx(w('सब्सक्राइब', t_sub) + 0.1, 'tick', 0.8)
    text(t_bye, P8_END, '<div class="lbl" style="font-size:30px;color:#fff;letter-spacing:10px">SEE YOU IN THE NEXT STORY</div>', 0, 800, w=1920, align='center', enter='rise', exit_=0)
    blackfade(P8_END - 0.9, P8_END, a0=0, a1=1)
    return P8_END
