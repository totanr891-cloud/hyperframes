import sys, json, math, random
sys.path.insert(0, '/home/user/hyperframes/rocket/scripts')
from rl import *
from globe import proj

DUR = 109.9
C = 'assets/clips/'
I = 'assets/img/'
GM = json.load(open('/home/user/hyperframes/rocket/film/assets/globe/spin_meta.json'))


def arrowhead(aid, x, y, ang, color='#FF7A1A', s=1.0):
    return (f'<g id="{aid}" transform="translate({x},{y}) rotate({ang})" opacity="0"><path d="M{-26*s},{-17*s} L{6*s},0 L{-26*s},{17*s} L{-17*s},0 Z" fill="{color}" filter="url(#glow)"/></g>')


def pts(points):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in points)


# ============================================================ PART 1 — HOOK (0 – 9.05)
def part1():
    bgmode(0, 'A')
    # P1 night launch photo, rounded orange frame, already on screen (no fade-in)
    pid = photo(I + 'P1.jpg', 0, 3.43, x=40, y=200, w=1000, h=1520, z=12, enter='cut', exit_=0, move=None,
                origin='50.6% 46.6%', desc='P1 Crew-3 night launch photo, framed, push-in + zoom-freeze')
    raw(tw(f'#{pid}i', {'scale': 1.0}, {'scale': 1.07, 'duration': 2.5, 'ease': 'none'}, 0))
    raw(tw(f'#{pid}i', {'scale': 1.07}, {'scale': 1.6, 'duration': 0.32, 'ease': 'expo.out'}, 2.52))
    raw(tw(f'#{pid}i', {'scale': 1.6}, {'scale': 1.66, 'duration': 0.6, 'ease': 'none'}, 2.84))
    raw(tw(f'#{pid}bg', {'scale': 1.0}, {'scale': 1.12, 'duration': 3.43, 'ease': 'none'}, 0))
    F.fx(0, 'sub', 1.0); F.fx(0, 'whoosh', 0.7)
    flash(2.52, 0.3, 'white')
    F.fx(2.52, 'freeze', 0.8)
    # expected (dashed gold) vs real (orange curved light-trail)
    body = (f'<g id="h1exp" opacity="0"><line x1="552" y1="960" x2="552" y2="445" stroke="#FFC83D" stroke-width="5" stroke-dasharray="16 12" filter="url(#glow)"/>'
            f'<rect x="360" y="672" width="168" height="44" rx="22" fill="rgba(5,8,15,.7)" stroke="#FFC83D" stroke-width="1.5"/>'
            f'<text x="444" y="703" text-anchor="middle" font-family="RInter" font-weight="800" font-size="24" letter-spacing="3" fill="#FFC83D">EXPECTED</text></g>'
            + glowpath('h1arc', 'M552,540 C565,470 680,445 900,455', '#FF7A1A', core=6, glow=18)
            + arrowhead('h1ah', 900, 455, 3)
            + '<circle id="h1dot" r="9" fill="#fff" filter="url(#glow)" opacity="0"/>')
    sid = svg(0, 2.55, body, z=30, enter=None, exit_=0.15)
    raw(tw('#h1exp', {'opacity': 0, 'scaleY': 0, 'transformOrigin': '50% 100%'}, {'opacity': 1, 'scaleY': 1, 'duration': 0.4, 'ease': 'power2.out'}, 0.15))
    raw(drawglow('h1arc', 0.55, 0.65, 'power2.inOut', 400))
    raw(along('h1dot', 'h1arc', 0.55, 0.65, ease='power2.inOut'))
    raw(tset('#h1dot', {'opacity': 1}, 0.55) + tto('#h1dot', {'opacity': 0, 'duration': 0.15}, 1.2) + appear('#h1ah', 1.15, 0.15))
    F.fx(0.55, 'swish', 0.6)
    kinetic(1.2, 3.43, 'TILTING?!', 190, size=150)
    pill(2.26, 3.43, 'ON PURPOSE', 0, 350, kind='gold', center=True)
    # angle gauge after freeze
    gb = ('<g id="h1g" transform="translate(700,1010)">'
          '<path d="M0,-170 A170,170 0 0,1 170,0" fill="none" stroke="rgba(255,200,61,.25)" stroke-width="26"/>'
          '<path d="M0,-170 A170,170 0 0,1 170,0" fill="none" stroke="#FFC83D" stroke-width="3" filter="url(#glow)"/>'
          + ''.join(f'<line x1="{150*math.cos(math.radians(a)):.1f}" y1="{-150*math.sin(math.radians(a)):.1f}" x2="{(170 if a%30 else 186)*math.cos(math.radians(a)):.1f}" y2="{-(170 if a%30 else 186)*math.sin(math.radians(a)):.1f}" stroke="#FFC83D" stroke-width="{3 if a%30==0 else 1.5}"/>' for a in range(0, 91, 10))
          + '<text x="205" y="8" font-family="RInter" font-weight="800" font-size="24" fill="#FFC83D" text-anchor="start">0°</text>'
          '<text x="0" y="-205" font-family="RInter" font-weight="800" font-size="24" fill="#FFC83D" text-anchor="middle">90°</text>'
          '<g id="h1n"><line x1="0" y1="0" x2="0" y2="-160" stroke="#FF7A1A" stroke-width="6" stroke-linecap="round" filter="url(#glow)"/></g>'
          '<circle r="12" fill="#FFC83D"/></g>'
          '<rect x="0" y="1380" width="1080" height="340" fill="url(#h1fade)"/>')
    svg(2.62, 3.43, gb, z=31, defs='<linearGradient id="h1fade" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></linearGradient>', exit_=0.12)
    raw(tw('#h1g', {'opacity': 0, 'scale': 0.6, 'transformOrigin': '0px 0px'}, {'opacity': 1, 'scale': 1, 'duration': 0.3, 'ease': 'back.out(1.8)'}, 2.62))
    raw(tw('#h1n', {'rotation': 0, 'transformOrigin': '50% 100%'}, {'rotation': 20, 'transformOrigin': '50% 100%', 'duration': 0.45, 'ease': 'back.out(2)'}, 2.90))
    counter(2.66, 3.43, 90, 70, 3.15, 1500, size=120, pre='90° → ', suf='°', sufsize=120, cls='num white og', exit_=0.1)
    # T+ timer chip
    F.add('<div id="tchip" class="clip chip" ' + ca(0, 9.0, 7) + ' style="left:70px;top:118px;z-index:80;opacity:0"><span style="color:#FF7A1A">●</span> <span id="tchipt">T+00:00</span></div>',
          "(function(){var o={v:0};tl.fromTo(o,{v:0},{v:9,duration:9,ease:'none',onUpdate:function(){var s=Math.floor(o.v);document.getElementById('tchipt').textContent='T+00:0'+s;}},0);})();\n"
          + tw('#tchip', {'opacity': 0, 'x': -30}, {'opacity': 1, 'x': 0, 'duration': 0.3, 'ease': 'power2.out'}, 0.15) + tto('#tchip', {'opacity': 0, 'duration': 0.3}, 8.65), z=80)
    # V1 — real liftoff with speed-ramp into slow motion
    flash(3.43, 0.3, 'white'); F.fx(3.43, 'whoosh', 0.8); F.fx(3.43, 'rumble', 1.0)
    v = video(C + 'R_ign.mp4', 3.43, 4.10, ms=0.30, rate=1.1, x=40, y=460, w=1000, h=1000, radius=36, frame=True, enter='cut', bg=C + 'R_ign_bg.mp4', amt=0.03, z=12, desc='REAL V1 Falcon 9 night liftoff (NROL-87 B-roll) 1.1x')
    v2 = video(C + 'R_ign.mp4', 4.10, 5.37, ms=1.04, rate=0.55, x=40, y=460, w=1000, h=1000, radius=36, frame=True, enter='cut', bg=C + 'R_ign_bg.mp4', amt=0.05, z=12, desc='REAL V1 slow-motion ramp 0.55x at ignition')
    F.real.append(('R_ign (california 60.8-62.2s)', 3.43, 5.37))
    kinetic(4.15, 5.37, 'STRAIGHT UP?', 210, size=130, cls='hero white og')
    # AI2 — straight up then falls back
    flash(5.37, 0.3, 'white'); F.fx(5.37, 'whoosh', 0.8)
    a2 = video(C + 'AI2.mp4', 5.37, 9.05, ms=0.2, rate=1.25, z=12, amt=0.05, desc='AI2 rocket straight up then falls back')
    pill(5.40, 8.75, 'SPACE', 110, 300, kind='green', icon='check')
    pill(6.55, 8.75, 'ORBIT', 600, 300, kind='red', icon='cross')
    fb = ('<path d="M-60,1520 Q540,1405 1140,1520" fill="none" stroke="#6fc3ff" stroke-width="3" stroke-opacity=".9" filter="url(#glow)"/>'
          '<path d="M-60,1528 Q540,1413 1140,1528" fill="none" stroke="#2b7bd8" stroke-width="14" stroke-opacity=".35" filter="url(#glow2)"/>'
          + glowpath('h1fall', 'M520,1420 C520,760 600,600 650,600 C705,600 735,900 750,1400', '#FF3B3B', core=5, glow=16, dash='22 14')
          + arrowhead('h1fah', 750, 1400, 88, '#FF3B3B'))
    svg(5.5, 9.05, fb, z=30, exit_=0)
    raw(drawglow('h1fall', 6.75, 1.25, 'power1.inOut', 2000))
    raw(appear('#h1fah', 7.95, 0.15))
    pill(7.89, 8.75, 'FALLS BACK', 0, 1520, kind='red', center=True, icon=None)
    # whip-pan down
    F.fx(8.70, 'whoosh', 1.0)
    whip = F.uid('wp')
    F.add(f'<div id="{whip}" class="clip abs" {ca(8.70, 9.10, 6)} style="left:0;top:0;width:{W}px;height:{H}px;z-index:85;opacity:0;background:linear-gradient(180deg,rgba(5,8,15,0),rgba(5,8,15,.95) 40%,rgba(5,8,15,.95) 60%,rgba(5,8,15,0))"></div>',
          tw(f'#{whip}', {'opacity': 0, 'y': -1900}, {'opacity': 1, 'y': 0, 'duration': 0.35, 'ease': 'power2.in'}, 8.70), z=85)
    raw(tto(f'#{a2}w', {'y': 500, 'filter': 'blur(26px)', 'duration': 0.33, 'ease': 'power2.in'}, 8.72))


# ============================================================ PART 2 — KÁRMÁN LINE (9.05 – 28.83)
def part2():
    t0, t1 = 9.05, 24.45
    bgmode(9.05, 'A')
    ky = {0: 1150, 25: 1017, 50: 885, 75: 752, 100: 620}
    sky = (f'<div class="L" style="background:linear-gradient(180deg,#05080F 0%,#0a1838 30%,#1d4f9a 52%,#3f86d6 60%,#6fb2ee 61%,rgba(0,0,0,0) 61%)"></div>'
           f'<div id="kspace" class="abs" style="left:0;top:0;width:{W}px;height:660px;opacity:0;background:linear-gradient(180deg,#02040a 0%,#04070f 85%,rgba(4,7,15,0) 100%)">'
           + ''.join(f'<div class="star" style="left:{random.Random(k).uniform(0,1080):.0f}px;top:{random.Random(k+99).uniform(0,600):.0f}px;width:{random.Random(k+7).uniform(1.5,3.5):.1f}px;height:{random.Random(k+7).uniform(1.5,3.5):.1f}px;opacity:{random.Random(k+3).uniform(.3,.95):.2f}"></div>' for k in range(70))
           + '</div>'
           f'<img id="klimb" src="assets/globe/limb_full.png" class="abs" style="left:0;top:0;width:{W}px;height:{H}px;transform-origin:50% 100%">')
    ksc = layer(t0, t1, f'<div id="kcam" class="L" style="transform-origin:50% 60%">{sky}</div>', z=11)
    raw(tw(f'#{ksc}', {'y': -900, 'filter': 'blur(20px)', 'opacity': 1}, {'y': 0, 'filter': 'blur(0px)', 'duration': 0.4, 'ease': 'power3.out'}, t0))
    raw(tw('#kcam', {'scale': 1.0}, {'scale': 1.05, 'duration': t1 - t0, 'ease': 'sine.inOut'}, t0))
    raw(tw('#kspace', {'opacity': 0}, {'opacity': 1, 'duration': 0.9, 'ease': 'power2.inOut'}, 13.73))
    raw(tto(f'#{ksc}', {'opacity': 0, 'duration': 0.3}, t1 - 0.3))
    F.note(t0, t1, 'GFX Earth limb (Blue Marble render), altitude scale, Karman line')
    # altitude scale + karman line + rocket
    sc = '<line x1="118" y1="1150" x2="118" y2="600" stroke="rgba(255,255,255,.6)" stroke-width="2"/>'
    for k, (v, yy) in enumerate(ky.items()):
        sc += (f'<g id="kt{k}" opacity="0"><line x1="104" y1="{yy}" x2="140" y2="{yy}" stroke="#fff" stroke-width="3"/>'
               f'<text x="96" y="{yy + 9}" text-anchor="end" font-family="RInter" font-weight="800" font-size="26" fill="#fff">{v}</text></g>')
    sc += '<text x="118" y="580" text-anchor="middle" font-family="RInter" font-weight="800" font-size="22" letter-spacing="3" fill="#FFC83D">KM</text>'
    sc += glowpath('kline', 'M118,620 L1020,620', '#FFC83D', core=4, glow=18)
    sc += ('<text id="klsp" x="170" y="596" font-family="RInter" font-weight="800" font-size="26" letter-spacing="6" fill="#ffffff" opacity="0">SPACE ↑</text>'
           '<text id="klat" x="170" y="662" font-family="RInter" font-weight="800" font-size="26" letter-spacing="6" fill="#9fd2ff" opacity="0">ATMOSPHERE ↓</text>')
    sc += '<path id="kup" d="M540,1100 L540,706" fill="none" stroke="none"/>'
    sc += glowpath('ktrail', 'M540,1150 L540,700', '#ffffff', core=3, glow=12, opacity=0.9)
    sc += glowpath('kfall', 'M540,706 C540,600 640,560 700,640 C760,720 790,960 800,1150', '#FF3B3B', core=4, glow=14)
    sc += f'<g id="krk" transform="translate(540,1100)" opacity="0">{rocket("krr", 1.25)}</g>'
    # speedometer
    sp = '<g id="kspd" transform="translate(860,930)" opacity="0"><circle r="150" fill="rgba(5,8,15,.72)" stroke="rgba(255,255,255,.25)" stroke-width="2"/>'
    sp += '<path d="M-106,106 A150,150 0 1,1 106,106" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="18" transform="scale(.82)"/>'
    sp += '<path id="kspa" d="M-106,106 A150,150 0 1,1 106,106" fill="none" stroke="#FF7A1A" stroke-width="18" stroke-linecap="round" transform="scale(.82)" filter="url(#glow)"/>'
    for k in range(11):
        a = math.radians(225 - k * 27)
        sp += f'<line x1="{108*math.cos(a):.1f}" y1="{-108*math.sin(a):.1f}" x2="{(96 if k%5 else 88)*math.cos(a):.1f}" y2="{-(96 if k%5 else 88)*math.sin(a):.1f}" stroke="#fff" stroke-width="{3 if k%5==0 else 1.5}"/>'
    sp += ('<g id="kspn"><path d="M-5,0 L0,-112 L5,0 Z" fill="#FF7A1A" filter="url(#glow)"/></g><circle r="14" fill="#1a1f2b" stroke="#FF7A1A" stroke-width="3"/>'
           '<text y="70" text-anchor="middle" font-family="RInter" font-weight="800" font-size="24" letter-spacing="3" fill="#fff">KM/H</text></g>')
    sc += sp
    sid = svg(t0, t1, sc, z=20, exit_=0.3)
    for k in range(5):
        raw(tw(f'#kt{k}', {'opacity': 0, 'x': -30}, {'opacity': 1, 'x': 0, 'duration': 0.3, 'ease': 'power2.out'}, 9.5 + k * 0.18))
    raw(drawglow('kline', 11.86, 0.6, 'power3.out', 1000))
    F.fx(11.86, 'swish', 0.7)
    raw(appear('#klsp', 13.73, 0.4, y=10) + appear('#klat', 13.9, 0.4, y=-10))
    counter(11.55, 15.2, 0, 100, 12.10, 270, size=190, suf='KM', sufsize=90)
    pill(12.89, 15.3, 'KÁRMÁN LINE', 560, 528, kind='gold')
    # rocket rises straight up
    raw(tset('#krk', {'opacity': 1}, 15.42) + along('krk', 'kup', 15.42, 5.4, ease='power1.inOut'))
    raw(drawglow('ktrail', 15.42, 5.4, 'power1.inOut', 460))
    raw(flicker('#krrpl', 15.42, 24.3))
    F.fx(15.42, 'rumble', 0.6)
    # real tracking-cam PIP
    video(C + 'R_track.mp4', 15.42, 17.55, ms=0.2, rate=1.0, x=340, y=150, w=400, h=400, radius=36, frame=True, enter='pop', z=40, amt=0.05,
          desc='REAL Falcon 9 tracking shot (classified mission) PIP')
    F.real.append(('R_track (classified 45.2-47.3s)', 15.42, 17.55))
    pill(15.6, 17.4, 'STRAIGHT UP', 0, 575, kind='', center=True, size=32)
    # speed
    raw(tw('#kspd', {'opacity': 0, 'scale': 0.5}, {'opacity': 1, 'scale': 1, 'duration': 0.4, 'ease': 'back.out(1.8)'}, 17.6))
    raw(tw('#kspn', {'rotation': -135, 'transformOrigin': '50% 100%'}, {'rotation': 60, 'transformOrigin': '50% 100%', 'duration': 1.4, 'ease': 'power2.out'}, 17.75))
    raw(tw('#kspa', {'strokeDasharray': 760, 'strokeDashoffset': 760}, {'strokeDashoffset': 210, 'duration': 1.4, 'ease': 'power2.out'}, 17.75))
    raw(hide('#kspd', 21.3))
    counter(17.62, 21.45, 0, 3500, 19.06, 250, size=170, suf='KM/H', sufsize=70)
    # falls back
    raw(along('krk', 'kfall', 21.6, 2.3, ease='power1.in', rotate=True, trail='kfall'))
    raw(tset('#kfallh', {'strokeDasharray': 2000, 'strokeDashoffset': 2000}, 9.06) + drawp('#kfallh', 21.6, 2.3, 'power1.in', 2000))
    raw(tset('#kfallc', {'strokeDasharray': 2000, 'strokeDashoffset': 2000}, 9.06) + drawp('#kfallc', 21.6, 2.3, 'power1.in', 2000))
    raw(tset('#kfall', {'strokeDasharray': 2000, 'strokeDashoffset': 2000}, 9.06))
    raw(hide('#krk', 23.85, 0.2))
    F.fx(21.6, 'fall', 0.8)
    pill(22.36, 24.2, '&lt; 10 MIN', 80, 300, kind='gold', icon=None)
    panel(21.86, 24.3, 'SUBORBITAL', 'Touches space, can&#39;t stay', 70, 1330, w=640)
    # UPAR JAANA ≠ UPAR RUKNA
    video(C + 'AI2.mp4', 24.02, 28.83, ms=2.4, rate=0.5, z=13, amt=0.04, enter='fade', desc='AI2 (falling section) at 30% behind kinetic text')
    dim(24.02, 28.83, 0.7, z=14)
    letters(25.18, 28.75, 'UPAR JAANA', 690, size=150, spread=(-4, 10))
    neq = ('<svg width="170" height="130" viewBox="0 0 170 130" style="overflow:visible"><g filter="url(#glowN)" stroke="#FF7A1A" stroke-width="16" stroke-linecap="round">'
           '<line x1="20" y1="45" x2="150" y2="45"/><line x1="20" y1="90" x2="150" y2="90"/><line x1="115" y1="5" x2="55" y2="125"/></g>'
           '<defs><filter id="glowN" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs></svg>')
    kinetic(25.98, 28.75, neq, 880, size=10, cls='', enter='pop')
    letters(27.58, 28.75, 'UPAR RUKNA', 1060, size=150, cls='hero orange og', spread=(-4, 10))
    flash(28.83, 0.3, 'white'); F.fx(28.83, 'whoosh', 0.8)


# ============================================================ PART 3 — NEWTON'S CANNONBALL (28.83 – 55.39)
def ball(bid, x=540, y=592, r=15, vis=False):
    return (f'<g id="{bid}" transform="translate({x},{y})" opacity="{1 if vis else 0}"><circle r="{r+6}" fill="rgba(255,80,60,.25)" filter="url(#glow2)"/>'
            f'<circle r="{r}" fill="url(#ballG)"/>'
            f'<path d="M{-r*0.75:.1f},{-r*0.62:.1f} Q0,{-r*0.05:.1f} {r*0.75:.1f},{r*0.62:.1f}" fill="none" stroke="#fff3d0" stroke-width="1.6" stroke-dasharray="2.2 2"/>'
            f'<path d="M{-r*0.62:.1f},{-r*0.75:.1f} Q{r*0.1:.1f},{-r*0.1:.1f} {r*0.62:.1f},{r*0.75:.1f}" fill="none" stroke="#fff3d0" stroke-width="1.2" stroke-opacity=".8"/>'
            f'<ellipse cx="{-r*0.35:.1f}" cy="{-r*0.4:.1f}" rx="{r*0.35:.1f}" ry="{r*0.22:.1f}" fill="#fff" opacity=".55"/></g>')


def dust(did, x, y, ang):
    s = f'<g id="{did}" transform="translate({x},{y}) rotate({ang})" opacity="0">'
    rr = random.Random(int(x))
    for k in range(9):
        dx, dy, r = rr.uniform(-28, 28), rr.uniform(-22, 0), rr.uniform(8, 16)
        s += f'<circle class="{did}p" cx="{dx:.1f}" cy="{dy:.1f}" r="{r:.1f}" fill="#d8c4a6" opacity=".7" filter="url(#glow)"/>'
    return s + '</g>'


def puff(did, t):
    return (tset(f'#{did}', {'opacity': 1}, t) + tw(f'.{did}p', {'scale': 0.2, 'opacity': 0.9, 'transformOrigin': '50% 50%'},
            {'scale': 2.2, 'opacity': 0, 'duration': 0.9, 'ease': 'power2.out', 'transformOrigin': '50% 50%'}, t))


def part3():
    t0, t1 = 28.83, 55.39
    bgmode(28.83, 'A')
    CX, CY, R = 540, 1150, 433
    mt = ('<g id="mount"><path d="M418,742 L492,650 L515,628 L540,604 L560,622 L585,650 L662,742 Z" fill="url(#mtG)" filter="url(#rock)"/>'
          '<path d="M540,604 L560,622 L585,650 L620,700 L560,690 Z" fill="rgba(0,0,0,.28)"/>'
          '<path d="M515,628 L540,604 L560,622 L548,634 L536,624 L525,640 Z" fill="#eef3f8" opacity=".92"/></g>')
    orbit_d = f'M540,592 A558,558 0 1,1 539.9,592'
    body = (f'<circle cx="{CX}" cy="{CY}" r="455" fill="none" stroke="#3f8fe0" stroke-width="22" stroke-opacity=".45" filter="url(#glow2)" id="atmo"/>'
            f'<image href="assets/globe/newton.png" x="{CX-500}" y="{CY-500}" width="1000" height="1000"/>'
            + mt
            + '<path id="np1" d="M540,592 L540,300" fill="none" stroke="none"/>'
            + glowpath('nt1', 'M540,592 L540,300', '#ffffff', core=3, glow=10)
            + '<path id="np2" d="M540,592 Q610,530 674,736" fill="none" stroke="none"/>'
            + glowpath('nt2', 'M540,592 Q610,530 674,736', '#ffffff', core=3, glow=10)
            + '<path id="np3" d="M540,592 Q720,450 818,816" fill="none" stroke="none"/>'
            + glowpath('nt3', 'M540,592 Q720,450 818,816', '#ffffff', core=3, glow=10)
            + glowpath('nt4', orbit_d, '#FF7A1A', core=5, glow=18)
            + dust('nd2', 674, 736, 18) + dust('nd3', 818, 816, 40)
            + '<g id="nburst" transform="translate(540,592)" opacity="0">'
            + ''.join(f'<line x1="{40*math.cos(math.radians(a)):.1f}" y1="{40*math.sin(math.radians(a)):.1f}" x2="{110*math.cos(math.radians(a)):.1f}" y2="{110*math.sin(math.radians(a)):.1f}" stroke="#FFC83D" stroke-width="4" stroke-linecap="round"/>' for a in range(0, 360, 24))
            + '</g>'
            + ball('nb1', vis=True) + ball('nb2') + ball('nb3') + ball('nb4')
            + '<g id="narw" opacity="0"><g transform="translate(0,0)">'
            + '<line x1="0" y1="26" x2="0" y2="112" stroke="#fff" stroke-width="7" stroke-linecap="round" filter="url(#glow)"/><path d="M-16,104 L0,132 L16,104 Z" fill="#fff"/>'
            + '<path id="narc" d="M-60,140 A433,433 0 0,1 183,177" fill="none" stroke="#FF7A1A" stroke-width="7" stroke-linecap="round" filter="url(#glow)"/>'
            + '<path id="narh" d="M168,166 L196,182 L172,196 Z" fill="#FF7A1A" opacity="0"/>'
            + ball('nb5', 0, 0, vis=True) + '</g></g>')
    defs = ('<linearGradient id="mtG" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#8a7c6c"/><stop offset=".5" stop-color="#5d5247"/><stop offset="1" stop-color="#2f2924"/></linearGradient>'
            '<filter id="rock"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.45  0 0 0 0 0.4  0 0 0 0.55 0"/><feComposite in2="SourceGraphic" operator="in" result="n"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="n"/></feMerge></filter>')
    nid = svg(t0, t1, body, z=20, defs=defs, origin='540px 1150px', exit_=0.3)
    F.note(t0, t1, "GFX Newton's cannonball rebuilt: Blue Marble globe, mountain, cricket ball, 4 throws, orbit")
    raw(tw(f'#{nid}c', {'scale': 1.12, 'opacity': 0}, {'scale': 1.0, 'opacity': 1, 'duration': 0.7, 'ease': 'power3.out'}, t0))
    raw(tw(f'#{nid}c', {'scale': 1.0}, {'scale': 1.03, 'duration': 11.0, 'ease': 'sine.inOut'}, 29.6))
    # throw 1: straight up and back
    raw(along('nb1', 'np1', 29.87, 0.8, 0, 1, 'power2.out') + along('nb1', 'np1', 30.67, 0.85, 1, 0, 'power2.in'))
    raw(drawglow('nt1', 29.87, 0.8, 'power2.out', 300) + hide('#nt1g', 31.0, 0.4))
    F.fx(29.87, 'throw', 0.7)
    panel(29.8, 32.9, 'THROW 1 · STRAIGHT UP', 'It comes right back', 70, 150, w=760)
    # throw 2
    raw(hide('#nb1', 32.9, 0.1) + tset('#nb2', {'opacity': 1}, 32.95))
    raw(along('nb2', 'np2', 33.07, 1.53, ease='power1.in') + drawglow('nt2', 33.07, 1.53, 'power1.in', 600) + puff('nd2', 34.60))
    F.fx(33.07, 'throw', 0.7); F.fx(34.60, 'thud', 0.6)
    panel(33.0, 35.8, 'THROW 2 · FORWARD', 'Lands a little ahead', 70, 150, w=760)
    # throw 3
    raw(tset('#nb3', {'opacity': 1}, 35.85) + along('nb3', 'np3', 35.94, 0.96, ease='power1.in') + drawglow('nt3', 35.94, 0.96, 'power1.in', 800) + puff('nd3', 36.90))
    F.fx(35.94, 'throw', 0.8); F.fx(36.90, 'thud', 0.6)
    panel(35.85, 37.45, 'THROW 3 · FASTER', 'Lands even farther', 70, 150, w=760)
    # no air
    raw(tto('#atmo', {'opacity': 0, 'duration': 0.8}, 38.54))
    pill(38.54, 39.95, 'NO AIR', 0, 220, kind='red', icon='cross', center=True)
    raw(hide('#nt2g', 38.0, 0.5) + hide('#nt3g', 38.0, 0.5) + hide('#nb2', 38.0, 0.5) + hide('#nb3', 38.0, 0.5))
    # 28,000 km/h + orbit
    raw(tset('#nb4', {'opacity': 1}, 39.9))
    counter(40.02, 42.3, 0, 28000, 41.04, 150, size=170, suf='KM/H', sufsize=66)
    raw(tw('#nburst', {'opacity': 0, 'scale': 0.4, 'transformOrigin': '0px 0px'}, {'opacity': 1, 'scale': 1.4, 'duration': 0.35, 'ease': 'expo.out'}, 40.9) + hide('#nburst', 41.25, 0.3))
    raw(tto(f'#{nid}c', {'scale': 0.72, 'duration': 1.1, 'ease': 'power2.inOut'}, 40.2))
    raw(along('nb4', 'nt4', 41.0, 1.36, 0, 0.82, 'power1.in', trail='nt4'))
    raw(tset('#nt4h', {'strokeDasharray': 3600, 'strokeDashoffset': 3600}, 28.84) + tset('#nt4c', {'strokeDasharray': 3600, 'strokeDashoffset': 3600}, 28.84)
        + tw('#nt4h', {'strokeDashoffset': 3600}, {'strokeDashoffset': 3600 * 0.18, 'duration': 1.36, 'ease': 'power1.in'}, 41.0)
        + tw('#nt4c', {'strokeDashoffset': 3600}, {'strokeDashoffset': 3600 * 0.18, 'duration': 1.36, 'ease': 'power1.in'}, 41.0))
    F.fx(41.0, 'riser', 0.8)
    # AI3 insert
    flash(42.36, 0.25, 'white'); F.fx(42.36, 'whoosh', 0.8)
    video(C + 'AI3.mp4', 42.36, 44.70, ms=0.8, rate=1.0, z=40, amt=0.06, desc='AI3 cricket ball above Earth from space')
    # back: orbit complete, ball+arrows orbit slowly
    raw(tset('#nt4', {'strokeDashoffset': 0}, 44.69) + tset('#nt4h', {'strokeDashoffset': 0}, 44.69) + tset('#nt4c', {'strokeDashoffset': 0}, 44.69) + tset('#nb4', {'opacity': 0}, 44.69))
    raw(tset('#narw', {'opacity': 1}, 44.70))
    raw(along('narw', 'nt4', 44.70, 5.25, 0.93, 1.13, 'none', rotate=True, offset=0).replace('var l=o.p*L', 'var l=(o.p%1)*L'))
    raw(along('narw', 'nt4', 49.95, 5.4, 1.13, 1.95, 'sine.in', rotate=True, offset=0).replace('var l=o.p*L', 'var l=(o.p%1)*L'))
    raw(drawp('#narc', 46.02, 0.6, 'power2.out', 300) + appear('#narh', 46.55, 0.15))
    raw(tto('#narc', {'opacity': 0, 'duration': 0.3}, 49.7) + hide('#narh', 49.7))
    F.add(f'<div id="npan" class="clip abs" {ca(44.75, 49.9, 5)} style="left:70px;top:150px;z-index:58"><div id="npanc" class="glass" style="position:relative;width:940px">'
          f'<div class="t1" style="color:#fff;font-size:44px">FALLING ↓</div><div id="npan2" class="t1" style="color:#FF8A2A;font-size:44px;margin-top:10px">EARTH CURVES AWAY →</div></div></div>',
          tw('#npanc', {'opacity': 0, 'x': 60}, {'opacity': 1, 'x': 0, 'duration': 0.45, 'ease': 'power3.out'}, 44.75)
          + tw('#npan2', {'opacity': 0, 'y': 14}, {'opacity': 1, 'y': 0, 'duration': 0.35}, 46.02) + tto('#npanc', {'opacity': 0, 'duration': 0.22}, 49.68), z=58)
    F.fx(44.75, 'swish', 0.4); F.fx(46.02, 'swish', 0.4)
    pill(47.40, 49.85, 'NEVER HITS THE GROUND', 0, 430, kind='gold', center=True)
    kinetic(51.02, 55.30, 'ORBIT', 210, size=230)
    pill(52.74, 55.30, '= NON-STOP FALLING', 0, 470, kind='', center=True, icon=None)
    pill(54.66, 55.30, 'ALWAYS MISSING', 0, 570, kind='gold', center=True, icon=None)
    flash(55.39, 0.3, 'white'); F.fx(55.39, 'whoosh', 0.8)


# ============================================================ PART 4 — GRAVITY TURN (55.39 – 81.14)
def part4():
    bgmode(55.39, 'A')
    # 4a vector: UP vs SIDEWAYS
    O = (200, 1250)
    vb = (f'<line x1="80" y1="1250" x2="1020" y2="1250" stroke="rgba(255,255,255,.18)" stroke-width="2"/>'
          f'<g transform="translate({O[0]},{O[1]})">{rocket("vrk", 0.9)}</g>'
          + glowpath('vup', f'M{O[0]},{O[1]-70} L{O[0]},990', '#FF7A1A', core=8, glow=22)
          + arrowhead('vuph', O[0], 985, -90, '#FF7A1A', 1.3)
          + f'<text id="vupt" x="{O[0]+30}" y="1010" font-family="RAnton" font-size="64" fill="#FF7A1A" opacity="0">UP</text>'
          + f'<g id="vsw" opacity="0"><line id="vswl" x1="{O[0]+40}" y1="{O[1]}" x2="{O[0]+300}" y2="{O[1]}" stroke="#FFC83D" stroke-width="10" stroke-linecap="round" filter="url(#glow)"/>'
          + f'<g id="vswh" transform="translate({O[0]+300},{O[1]})"><path d="M-30,-22 L10,0 L-30,22 L-20,0 Z" fill="#FFC83D" filter="url(#glow)"/></g></g>'
          + f'<text id="vswt" x="{O[0]+60}" y="1330" font-family="RAnton" font-size="64" fill="#FFC83D" opacity="0">SIDEWAYS</text>'
          + '<text id="v3x" x="900" y="1200" text-anchor="middle" font-family="RAnton" font-size="90" fill="#fff" opacity="0">3×</text>')
    sv = svg(55.39, 58.40, vb, z=20, exit_=0.2)
    raw(tw(f'#{sv}c', {'scale': 1.0}, {'scale': 1.04, 'duration': 3.0, 'ease': 'sine.inOut'}, 55.39))
    raw(drawglow('vup', 55.6, 0.45, 'power3.out', 400) + appear('#vuph', 55.95, 0.15) + appear('#vupt', 55.8, 0.3, y=10))
    raw(appear('#vsw', 56.1, 0.2) + appear('#vswt', 56.2, 0.3, y=10))
    raw(tw('#vswl', {'attr': {'x2': O[0] + 40}}, {'attr': {'x2': O[0] + 300}, 'duration': 0.35, 'ease': 'power3.out'}, 56.1))
    raw(tw('#vswh', {'x': -260}, {'x': 0, 'duration': 0.35, 'ease': 'power3.out'}, 56.1))
    raw(tw('#vswl', {'attr': {'x2': O[0] + 300}}, {'attr': {'x2': O[0] + 790}, 'duration': 0.7, 'ease': 'power3.inOut'}, 57.16))
    raw(tw('#vswh', {'x': 0}, {'x': 490, 'duration': 0.7, 'ease': 'power3.inOut'}, 57.16))
    raw(appear('#v3x', 57.7, 0.3, scale=0.4))
    F.fx(57.16, 'riser', 0.6)
    pill(57.5, 58.35, 'SIDEWAYS SPEED &gt; HEIGHT', 0, 330, kind='gold', center=True, size=36)
    kinetic(55.45, 58.35, 'THE REAL GOAL', 160, size=110, cls='hero white wg', enter='wipe')
    # 4b P3 Artemis photo — first few seconds straight up
    flash(58.40, 0.25, 'white'); F.fx(58.40, 'whoosh', 0.7)
    photo(I + 'P3.jpg', 58.40, 60.62, x=40, y=560, w=1000, h=746, amt=0.07, origin='56% 30%', desc='P3 Artemis I SLS launch photo, framed')
    kinetic(58.91, 60.55, 'FIRST FEW SECONDS', 300, size=110, cls='hero white og', enter='wipe')
    ub = glowpath('aup', 'M603,630 L603,420', '#FFC83D', core=6, glow=18) + arrowhead('auph', 603, 415, -90, '#FFC83D', 1.2)
    svg(58.40, 60.62, ub, z=30, exit_=0.2)
    raw(drawglow('aup', 60.05, 0.35, 'power3.out', 300) + appear('#auph', 60.35, 0.12))
    pill(60.05, 60.6, 'STRAIGHT UP', 0, 1400, kind='gold', center=True)
    # 4c real liftoff — clear the tower
    flash(60.62, 0.25, 'white'); F.fx(60.62, 'rumble', 0.9)
    video(C + 'R_lift.mp4', 60.62, 62.90, ms=0.25, rate=1.0, x=40, y=460, w=1000, h=1000, radius=36, frame=True, enter='pop', bg=C + 'R_lift_bg.mp4', amt=0.06, z=12,
          desc='REAL Falcon 9 daytime liftoff (classified mission)')
    F.real.append(('R_lift (classified 24.75-27.0s)', 60.62, 62.90))
    pill(61.44, 62.85, 'CLEAR THE TOWER', 0, 1520, kind='', center=True)
    # 4d gravity-turn diagram
    t0, t1 = 62.90, 81.14
    GP = 'M200,1172 L200,960 C200,900 206,860 222,822 C300,640 560,450 900,440'
    def box(bid, n, title, sub, x, y, w=440):
        return (f'<div id="{bid}" class="glass" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:20px 26px;opacity:0">'
                f'<div style="display:flex;align-items:center"><span class="badge">{n}</span><span class="t1" style="font-size:36px">{title}</span></div>'
                f'<div id="{bid}s" class="t2" style="font-size:26px;margin-top:10px;color:#cfd8ea">{sub}</div></div>')
    gt_html = (f'<img src="assets/globe/limb_full.png" class="abs" style="left:0;top:0;width:{W}px;height:{H}px">'
               f'<div id="gair" class="abs" style="left:0;top:960px;width:{W}px;height:260px;opacity:0;background:linear-gradient(180deg,rgba(110,180,255,0),rgba(110,180,255,.32))"></div>'
               f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;overflow:visible"><defs>{STD_DEFS}</defs>'
               f'<path id="gp" d="{GP}" fill="none" stroke="rgba(255,200,61,.18)" stroke-width="3" stroke-dasharray="10 10"/>'
               + glowpath('gtr', GP, '#FFC83D', core=5, glow=18)
               + '<path d="M500,995 C510,950 520,920 530,880" fill="none" stroke="#FFC83D" stroke-width="4" marker-end="url(#ahG)" id="gc1" opacity="0"/>'
               + '<path d="M780,800 C900,700 900,420 780,340" fill="none" stroke="#FFC83D" stroke-width="4" marker-end="url(#ahG)" id="gc2" opacity="0"/>'
               + '<g id="gkick" opacity="0"><line x1="0" y1="0" x2="0" y2="-120" stroke="#fff" stroke-width="3" stroke-dasharray="8 8"/>'
               + '<path d="M0,-90 A90,90 0 0,1 20,-88" fill="none" stroke="#FF7A1A" stroke-width="5"/></g>'
               + '<g id="gg" opacity="0"><line x1="0" y1="0" x2="0" y2="70" stroke="#7fd0ff" stroke-width="6" stroke-linecap="round" filter="url(#glow)"/><path d="M-13,62 L0,88 L13,62 Z" fill="#7fd0ff"/>'
               + '<text x="22" y="56" font-family="RInter" font-style="italic" font-weight="800" font-size="40" fill="#7fd0ff">g</text></g>'
               + '<g id="grk" transform="translate(200,1100)">' + rocket('grr', 1.0)
               + '<g id="gflow" opacity="0">' + ''.join(f'<line class="gfl" x1="{dx}" y1="-70" x2="{dx}" y2="120" stroke="#cfe8ff" stroke-width="2" stroke-opacity=".7" stroke-dasharray="26 34"/>' for dx in (-26, -18, 18, 26)) + '</g></g>'
               + '<g id="glevel" opacity="0" transform="translate(880,520)"><rect x="-70" y="-16" width="140" height="32" rx="16" fill="rgba(5,8,15,.7)" stroke="#3BE07A" stroke-width="2"/><circle r="10" fill="#3BE07A"/><line x1="-90" y1="0" x2="-75" y2="0" stroke="#3BE07A" stroke-width="3"/><line x1="75" y1="0" x2="90" y2="0" stroke="#3BE07A" stroke-width="3"/></g>'
               + '</svg>'
               + box('gb1', '1', 'VERTICAL', 'clear the tower + thick air', 290, 1000)
               + box('gb2', '2', 'PITCH KICK', 'a small, deliberate tilt', 330, 760)
               + box('gb3', '3', 'GRAVITY TURN', 'gravity bends the path', 300, 190)
               + '<div id="gairl" class="abs lbl" style="left:760px;top:1100px;color:#9fd2ff;opacity:0;font-size:26px">THICK AIR</div>')
    gt = layer(t0, t1, f'<div id="gcam" class="L" style="transform-origin:40% 55%">{gt_html}</div>', z=11)
    F.note(t0, t1, 'GFX gravity-turn diagram: glowing gold trajectory, rocket riding it, 3 numbered glass step boxes')
    raw(tw(f'#{gt}', {'opacity': 0, 'scale': 1.1}, {'opacity': 1, 'scale': 1, 'duration': 0.5, 'ease': 'power3.out'}, t0))
    raw(tw('#gcam', {'scale': 1.0}, {'scale': 1.05, 'duration': t1 - t0, 'ease': 'sine.inOut'}, t0))
    raw(tset('#gtr', {'strokeDasharray': 1400, 'strokeDashoffset': 1400}, t0) + tset('#gtrh', {'strokeDasharray': 1400, 'strokeDashoffset': 1400}, t0) + tset('#gtrc', {'strokeDasharray': 1400, 'strokeDashoffset': 1400}, t0))
    ext = ("var G=document.getElementById('gg');G.setAttribute('transform','translate('+(pt.x+46).toFixed(1)+','+(pt.y+10).toFixed(1)+')');"
           "['gtrh','gtrc'].forEach(function(k){var e=document.getElementById(k);e.style.strokeDasharray=L+' '+L;e.style.strokeDashoffset=(L-l);});")
    keys = [(62.90, 65.49, 0.00, 0.15, 'power1.in'), (65.49, 68.67, 0.15, 0.27, 'none'), (68.67, 70.23, 0.27, 0.36, 'none'), (70.23, 72.21, 0.36, 0.50, 'none'),
            (72.21, 73.81, 0.50, 0.60, 'none'), (73.81, 75.95, 0.60, 0.72, 'none'), (75.95, 80.00, 0.72, 1.00, 'power1.out')]
    for a, b, p0, p1, e in keys:
        raw(along('grk', 'gp', a, b - a, p0, p1, e, rotate=True, trail='gtr', extra=ext))
    raw(flicker('#grrpl', t0, t1))
    raw(appear('#gb1', 63.0, 0.4, y=30) + appear('#gair', 63.42, 0.6) + appear('#gairl', 63.5, 0.4))
    F.fx(63.0, 'swish', 0.4)
    raw(appear('#gc1', 65.6, 0.3) + appear('#gb2', 67.95, 0.4, y=30))
    F.fx(67.95, 'pop', 0.6)
    raw(tset('#gkick', {'attr': {'transform': 'translate(206,870)'}}, 66.6) + appear('#gkick', 66.71, 0.3) + hide('#gkick', 68.6))
    raw(appear('#gg', 69.39, 0.3) + tw('#gg', {'opacity': 1}, {'opacity': 0.35, 'duration': 0.35, 'yoyo': True, 'repeat': 9, 'ease': 'sine.inOut'}, 69.7) + hide('#gg', 76.3))
    raw(appear('#gc2', 72.5, 0.3) + appear('#gb3', 73.15, 0.4, y=30))
    F.fx(73.15, 'pop', 0.6)
    raw(appear('#gflow', 75.95, 0.3) + tw('.gfl', {'strokeDashoffset': 0}, {'strokeDashoffset': -240, 'duration': 2.4, 'ease': 'none'}, 75.95) + hide('#gflow', 78.3))
    raw(hide('#gb1', 76.3, 0.3) + hide('#gb2', 76.3, 0.3) + hide('#gc1', 76.3) + hide('#gc2', 76.3))
    raw(appear('#glevel', 80.04, 0.35, scale=0.5))
    panel(76.44, 79.95, 'REACHING ORBIT', 'Flying almost level with the ground', 70, 1330, w=760)
    pill(80.04, 81.05, 'PARALLEL TO EARTH', 300, 570, kind='', icon=None)
    # AI4 chase plane
    flash(70.23, 0.25, 'white'); F.fx(70.23, 'whoosh', 0.8)
    video(C + 'AI4.mp4', 70.23, 72.21, ms=0.8, rate=1.0, z=40, amt=0.06, desc='AI4 chase-plane rocket arcing through clouds')
    # R_side proof
    flash(73.81, 0.25, 'white'); F.fx(73.81, 'whoosh', 0.8)
    video(C + 'R_side.mp4', 73.81, 75.95, ms=0.2, rate=1.0, x=40, y=460, w=1000, h=1000, radius=36, frame=True, enter='pop', bg=C + 'R_side_bg.mp4', amt=0.05, z=40,
          desc='REAL tracking camera: Falcon 9 plume arcing sideways (proof of gravity turn)')
    F.real.append(('R_side (california 143.2-145.3s)', 73.81, 75.95))
    br = ''.join(f'<path d="{d}" fill="none" stroke="#FFC83D" stroke-width="6" filter="url(#glow)"/>' for d in
                 ('M300,960 L300,900 L360,900', 'M940,900 L1000,900 L1000,960', 'M1000,1320 L1000,1380 L940,1380', 'M360,1380 L300,1380 L300,1320'))
    br += '<text x="300" y="885" font-family="RInter" font-weight="800" font-size="24" letter-spacing="4" fill="#FFC83D">TRACKING · REAL LAUNCH</text>'
    bid = svg(73.95, 75.95, f'<g id="trb">{br}</g>', z=45, exit_=0.2)
    raw(tw('#trb', {'scale': 1.25, 'opacity': 0, 'transformOrigin': '650px 1140px'}, {'scale': 1, 'opacity': 1, 'duration': 0.35, 'ease': 'power3.out', 'transformOrigin': '650px 1140px'}, 73.95))
    kinetic(74.0, 75.9, 'GRAVITY TURN', 230, size=120, cls='hero white og', enter='wipe')
    panel(74.93, 75.9, 'LESS AIR STRESS', 'Less fuel wasted', 70, 1500, w=620, z=59)
    flash(75.95, 0.25, 'white')
    flash(81.14, 0.35, 'orange'); F.fx(81.14, 'whoosh', 0.8)


# ============================================================ PART 5 — FREE BONUS (81.14 – 101.11)
def part5():
    bgmode(81.14, 'B')
    video(C + 'AI5.mp4', 81.14, 83.50, ms=0.0, rate=1.0, z=12, amt=0.05, desc='AI5 Earth rotating toward India')
    kinetic(81.70, 83.45, 'FREE BONUS', 230, size=150, cls='hero orange og', enter='pop')
    pill(82.0, 83.45, 'FROM EARTH ITSELF', 0, 400, kind='', center=True, icon=None, size=34)
    flash(83.50, 0.3, 'orange'); F.fx(83.50, 'whoosh', 0.7)
    video(C + 'GLOBE_spin.mp4', 83.50, 93.22, ms=0.0, rate=1.0, z=12, amt=0.03, desc='GFX realistic rotating globe (Blue Marble render), W->E')
    R, CX, CY = GM['R'], GM['CX'], GM['CY']
    lat0 = 12
    def latline(lat, l0, l1, n=60):
        P = []
        for k in range(n + 1):
            lo = 82 + l0 + (l1 - l0) * k / n
            x, y, v = proj(lo, lat, 82, lat0, R + 18, CX, CY)
            P.append((float(x), float(y)))
        return P
    a1 = latline(38, -62, 62); a2 = latline(-28, -62, 62)
    eq = GM['eq']
    def ang(P):
        return math.degrees(math.atan2(P[-1][1] - P[-3][1], P[-1][0] - P[-3][0]))
    sx, sy = GM['sriha']
    path = []
    for k in range(40):
        u = k / 39
        lo = 80.23 + u * 38
        la = 13.72 - u * 9
        hx, hy, _ = proj(lo, la, 82, lat0, R, CX, CY)
        dx, dy = hx - CX, hy - CY
        nn = math.hypot(dx, dy) or 1
        h = R * 0.5 * (u ** 0.75)
        path.append((float(hx + dx / nn * h), float(hy + dy / nn * h)))
    ex, ey = path[-1]
    gb = (glowpath('ga1', pts(a1), '#FF7A1A', core=5, glow=18) + arrowhead('ga1h', a1[-1][0], a1[-1][1], ang(a1)) +
          glowpath('ga2', pts(a2), '#FF7A1A', core=5, glow=18) + arrowhead('ga2h', a2[-1][0], a2[-1][1], ang(a2)) +
          '<text id="gwe1" x="70" y="905" font-family="RBebas" font-size="56" letter-spacing="4" fill="#fff" opacity="0">WEST</text>'
          '<text id="gwe2" x="1010" y="905" text-anchor="end" font-family="RBebas" font-size="56" letter-spacing="4" fill="#fff" opacity="0">EAST</text>'
          + glowpath('geq', pts(eq), '#FFC83D', core=4, glow=16)
          + f'<text id="geqt" x="{eq[-1][0]-20}" y="{eq[-1][1]+50}" text-anchor="end" font-family="RInter" font-weight="800" font-size="26" letter-spacing="4" fill="#FFC83D" opacity="0">EQUATOR</text>'
          + f'<g id="gsh" transform="translate({sx},{sy})" opacity="0"><circle r="10" fill="#FF7A1A"/><circle id="gshr" r="10" fill="none" stroke="#FF7A1A" stroke-width="3"/></g>'
          + glowpath('glp', pts(path), '#FF7A1A', core=5, glow=18)
          + f'<g id="glr" transform="translate({sx},{sy})" opacity="0">{rocket("glrr", 0.6)}</g>'
          + f'<path id="glpp" d="{pts(path)}" fill="none" stroke="none"/>')
    gs = svg(83.50, 93.22, gb, z=30, exit_=0.25)
    for k, (p, h) in enumerate((('ga1', 'ga1h'), ('ga2', 'ga2h'))):
        raw(drawglow(p, 83.6 + k * 0.15, 0.9, 'power2.inOut', 1600) + appear(f'#{h}', 84.45 + k * 0.15, 0.15))
    raw(appear('#gwe1', 83.6, 0.3) + appear('#gwe2', 83.9, 0.3))
    F.fx(83.6, 'swish', 0.6)
    raw(hide('#ga1g', 88.3) + hide('#ga2g', 88.3) + hide('#ga1h', 88.3) + hide('#ga2h', 88.3) + hide('#gwe1', 88.3) + hide('#gwe2', 88.3))
    raw(drawglow('geq', 84.32, 0.9, 'power2.inOut', 1600) + appear('#geqt', 84.9, 0.3))
    F.fx(84.32, 'swish', 0.5)
    counter(85.30, 88.55, 0, 1670, 86.80, 170, size=170, suf='KM/H', sufsize=66, unit='SPIN SPEED AT EQUATOR')
    raw(appear('#gsh', 88.67, 0.3, scale=0.2) + tw('#gshr', {'attr': {'r': 10}, 'opacity': 1}, {'attr': {'r': 46}, 'opacity': 0, 'duration': 0.9, 'repeat': 4, 'ease': 'power2.out'}, 88.8))
    raw(tset('#glr', {'opacity': 1}, 89.2) + along('glr', 'glpp', 89.2, 2.8, ease='power1.in', rotate=True, trail='glp',
                                                   extra="['glph','glpc'].forEach(function(k){var e=document.getElementById(k);e.style.strokeDasharray=L+' '+L;e.style.strokeDashoffset=(L-l);});"))
    raw(tset('#glph', {'strokeDasharray': 1200, 'strokeDashoffset': 1200}, 83.5) + tset('#glpc', {'strokeDasharray': 1200, 'strokeDashoffset': 1200}, 83.5) + tset('#glp', {'strokeDasharray': 1200, 'strokeDashoffset': 1200}, 83.5))
    raw(flicker('#glrrpl', 89.2, 93.2))
    F.fx(89.2, 'rumble', 0.6)
    pill(89.83, 92.3, 'EAST →', min(780, int(ex) - 140), int(ey) - 120, kind='', icon=None, size=34)
    pill(92.48, 93.15, '+FREE SPEED', 0, 300, kind='gold', center=True, size=48)
    F.fx(92.48, 'chime', 1.0)
    # India map
    flash(93.22, 0.3, 'orange'); F.fx(93.22, 'whoosh', 0.7)
    coast = [(700, 945), (650, 985), (600, 1030), (565, 1065), (530, 1085), (490, 1110), (463, 1135), (455, 1170), (453, 1210), (450, 1250), (443, 1290), (432, 1330), (418, 1365), (402, 1395)]
    SH = (455, 1206)
    mb = (glowpath('mcoast', pts(coast), '#FF8A2A', core=5, glow=18)
          + glowpath('mbay', f'M{SH[0]},{SH[1]} C560,1190 700,1150 840,1120', '#FF7A1A', core=6, glow=20)
          + arrowhead('mbayh', 840, 1120, -12, '#FF7A1A', 1.1)
          + f'<g id="mpin" transform="translate({SH[0]},{SH[1]})" opacity="0"><circle id="mpr1" r="14" fill="none" stroke="#FF7A1A" stroke-width="3"/><circle id="mpr2" r="14" fill="none" stroke="#FFC83D" stroke-width="2"/>'
          + '<circle r="11" fill="#FF7A1A" filter="url(#glow)"/><circle r="5" fill="#fff"/></g>'
          + f'<line id="mlead" x1="{SH[0]-14}" y1="{SH[1]-12}" x2="330" y2="1090" stroke="#FF7A1A" stroke-width="2.5" opacity="0"/>')
    mhtml = (f'<img src="assets/stills/india.jpg" class="abs" style="left:0;top:0;width:{W}px;height:{H}px;filter:brightness(.62) saturate(.9) contrast(1.05)">'
             f'<div class="L" style="background:radial-gradient(80% 60% at 45% 62%,rgba(0,0,0,0),rgba(10,5,2,.55))"></div>'
             f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;overflow:visible"><defs>{STD_DEFS}</defs>{mb}</svg>')
    ml = layer(93.22, 101.11, f'<div id="mcam" class="L" style="transform-origin:560px 1200px">{mhtml}</div>', z=11)
    F.note(93.22, 101.11, 'GFX India from orbit (AI5 last frame, dimmed), Sriharikota marker, east-coast trace, launch over Bay of Bengal')
    raw(tw('#mcam', {'scale': 1.0}, {'scale': 1.36, 'duration': 2.8, 'ease': 'power2.inOut'}, 93.22) + tw('#mcam', {'scale': 1.36}, {'scale': 1.44, 'duration': 5.1, 'ease': 'none'}, 96.02))
    raw(tset('#mcoast', {'strokeDasharray': 900, 'strokeDashoffset': 900}, 93.22))
    raw(appear('#mpin', 95.06, 0.35, scale=3) + tw('#mpr1', {'attr': {'r': 14}, 'opacity': 1}, {'attr': {'r': 60}, 'opacity': 0, 'duration': 1.1, 'repeat': 5, 'ease': 'power2.out'}, 95.2)
        + tw('#mpr2', {'attr': {'r': 14}, 'opacity': 1}, {'attr': {'r': 60}, 'opacity': 0, 'duration': 1.1, 'repeat': 5, 'ease': 'power2.out'}, 95.75))
    F.fx(95.06, 'drop', 0.8)
    raw(appear('#mlead', 95.3, 0.3))
    pill(95.30, 101.0, 'SRIHARIKOTA', 60, 1010, kind='', icon='dot')
    raw(drawglow('mcoast', 96.61, 1.0, 'power2.inOut', 900))
    F.fx(96.61, 'swish', 0.5)
    raw(drawglow('mbay', 98.17, 1.0, 'power2.out', 600) + appear('#mbayh', 99.1, 0.15))
    F.fx(98.17, 'whoosh', 0.5)
    kinetic(99.31, 101.0, 'BAY OF BENGAL', 1290, x=380, w=680, size=62, cls='bebas white wg', enter='rise', style='letter-spacing:8px')
    pill(100.37, 101.0, 'SAFE OVER SEA', 470, 1430, kind='green', icon='check', size=34)
    pill(100.61, 101.0, 'CITIES', 70, 1290, kind='red', icon='cross', size=30)
    # P6 PSLV photo over the dimmed map
    photo(I + 'P6.jpg', 93.30, 95.75, x=100, y=380, w=880, h=716, z=40, enter='right', blurbg=False, credit='ISRO/PIB', amt=0.06,
          desc='P6 PSLV-C25 Mangalyaan launch, Sriharikota (credit ISRO/PIB)')
    lower3(94.08, 97.4, 'Satish Dhawan Space Centre', 'ISRO', x=70, y=1460)
    flash(101.11, 0.3, 'white'); F.fx(101.11, 'whoosh', 0.7)


# ============================================================ PART 6 — ENDING + LOOP (101.11 – 109.9)
def part6():
    bgmode(101.11, 'A')
    # P4 light-trail long exposure, glowing trace following the arc
    trace = 'M545,1158 C548,950 552,760 551,628 C550,612 541,616 534,651'
    inner = (f'<div id="p4g" class="L" style="transform-origin:540px 850px">'
             f'<div class="vw" style="left:40px;top:520px;width:1000px;height:664px;border-radius:36px"><img src="{I}P4.jpg"></div>'
             f'<div class="oframe" style="left:38px;top:518px;width:1000px;height:664px"></div>'
             f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0;overflow:visible"><defs>{STD_DEFS}</defs>'
             + glowpath('p4t', trace, '#FFB040', core=5, glow=20) + '<circle id="p4d" r="10" fill="#fff" filter="url(#glow)"/>'
             + '<path id="p4p" d="' + trace + '" fill="none" stroke="none"/></svg></div>')
    bgp = f'<div class="L" style="overflow:hidden"><img src="{I}P4.jpg" style="position:absolute;left:-80px;top:-80px;width:{W+160}px;height:{H+160}px;object-fit:cover;filter:blur(38px) brightness(.45) saturate(1.2)"></div>'
    p4 = layer(101.11, 103.03, bgp + inner, z=12, track=3)
    F.note(101.11, 103.03, 'P4 rocket light-trail long exposure, framed, glowing trace along the arc')
    raw(tw('#p4g', {'scale': 0.92, 'opacity': 0}, {'scale': 1.0, 'opacity': 1, 'duration': 0.45, 'ease': 'power3.out'}, 101.11) + tw('#p4g', {'scale': 1.0}, {'scale': 1.06, 'duration': 1.45, 'ease': 'none'}, 101.56))
    raw(drawglow('p4t', 101.35, 1.4, 'power1.inOut', 700) + along('p4d', 'p4p', 101.35, 1.4, ease='power1.inOut') + hide('#p4d', 102.75, 0.2))
    kinetic(101.23, 103.0, 'NEXT TIME YOU WATCH', 250, size=100, cls='hero white wg', enter='wipe')
    # AI1 tilting liftoff with the hook callback
    flash(103.03, 0.25, 'white'); F.fx(103.03, 'whoosh', 0.7)
    video(C + 'AI1.mp4', 103.03, 104.40, ms=2.6, rate=1.3, z=12, amt=0.05, desc='AI1 dusk liftoff, rocket begins to tilt')
    cb = (f'<g id="cbe" opacity="0"><line x1="640" y1="900" x2="640" y2="420" stroke="#FFC83D" stroke-width="5" stroke-dasharray="14 12" filter="url(#glow)"/></g>'
          + glowpath('cba', 'M640,900 C650,700 700,520 860,330', '#FF7A1A', core=6, glow=18) + arrowhead('cbah', 860, 330, -50))
    svg(103.03, 104.40, cb, z=30, exit_=0.15)
    raw(tw('#cbe', {'opacity': 0, 'scaleY': 0, 'transformOrigin': '50% 100%'}, {'opacity': 1, 'scaleY': 1, 'duration': 0.3}, 103.1))
    raw(drawglow('cba', 103.41, 0.5, 'power2.out', 800) + appear('#cbah', 103.85, 0.12))
    pill(103.41, 104.35, 'TILTING', 0, 1500, kind='', center=True)
    # R_rise — NOT LOST.
    flash(104.40, 0.25, 'white'); F.fx(104.40, 'rumble', 0.8)
    video(C + 'R_rise.mp4', 104.40, 106.74, ms=0.1, rate=1.0, x=40, y=460, w=1000, h=1000, radius=36, frame=True, enter='pop', bg=C + 'R_rise_bg.mp4', amt=0.06, z=12,
          desc='REAL Falcon 9 night ascent plume (NROL-87)')
    F.real.append(('R_rise (california 100.6-102.9s)', 104.40, 106.74))
    kinetic(105.32, 106.70, 'NOT LOST.', 220, size=170, cls='hero white', enter='slam', shake=False)
    # AI6 + final text
    flash(106.74, 0.3, 'white'); F.fx(106.74, 'whoosh', 0.6)
    video(C + 'AI6.mp4', 106.74, 109.40, ms=1.2, rate=1.3, z=12, amt=0.07, desc='AI6 long-exposure arc over ocean rising to orbit')
    dim(106.74, 109.40, 0.25, z=13)
    letters(106.80, 109.38, "IT'S LEARNING", 640, size=130, cls='hero white wg', exit_=0.15)
    kinetic(108.30, 109.38, 'TO FALL AROUND EARTH.', 800, size=96, cls='hero orange og', enter='rise', exit_=0.15)
    F.fx(108.30, 'riser', 0.5)
    # loop: match-cut to the exact opening frame (P1, same framing and scale)
    photo(I + 'P1.jpg', 109.40, DUR, x=40, y=200, w=1000, h=1520, z=12, enter='cut', exit_=0, move=None, origin='50.6% 46.6%', desc='LOOP match-cut to opening P1 frame')


def chrome():
    """persistent backgrounds, stars, bokeh, grid, grain, vignette, watermark"""
    r = random.Random(26)
    stars = ''.join(f'<div class="star" style="left:{r.uniform(0,W):.0f}px;top:{r.uniform(0,H):.0f}px;width:{(s:=r.uniform(1.2,3.2)):.1f}px;height:{s:.1f}px;opacity:{r.uniform(.25,.85):.2f}"></div>' for _ in range(120))
    bok = ''.join(f'<div class="bok" id="bk{k}" style="left:{r.uniform(0,W):.0f}px;top:{r.uniform(200,H):.0f}px;width:{(s:=r.uniform(2,6)):.1f}px;height:{s:.1f}px;opacity:{r.uniform(.35,.9):.2f}"></div>' for k in range(40))
    html = (f'<div id="bgA" class="L bgA" style="z-index:1"><div id="stars" class="L">{stars}</div></div>'
            f'<div id="bgB" class="L bgB" style="z-index:2;opacity:0"><div class="L gridB"></div><div id="boks" class="L">{bok}</div></div>')
    js = tw('#stars', {'x': 0, 'y': 0}, {'x': -40, 'y': -90, 'duration': DUR, 'ease': 'none'}, 0)
    for k in range(40):
        js += tw(f'#bk{k}', {'y': 0}, {'y': -r.uniform(150, 420), 'x': r.uniform(-40, 40), 'duration': DUR, 'ease': 'none'}, 0)
    for t, m in F.bg:
        js += tto('#bgA', {'opacity': 1 if m == 'A' else 0, 'duration': 0.3}, t)
        js += tto('#bgB', {'opacity': 1 if m == 'B' else 0, 'duration': 0.3}, t)
    F.add(html, js, z=1)
    F.add('<div id="vig" class="L vig" style="z-index:950"></div><div id="grain" class="L grain" style="z-index:951"></div><div id="wm">Roy Tv 26</div>',
          f"tl.fromTo('#grain',{{backgroundPosition:'0px 0px'}},{{backgroundPosition:'384px 256px',duration:0.2,ease:'steps(6)',repeat:{int(DUR/0.2)}}},0);\n", z=950)


def build():
    part1(); part2(); part3(); part4(); part5(); part6(); chrome()
    body = '\n'.join(h for z, h in sorted(F.html, key=lambda x: x[0]))
    js = ''.join(F.js)
    html = f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<script src="assets/js/gsap.min.js"></script>
<link rel="stylesheet" href="assets/css/fx.css">
</head>
<body>
<div id="root" data-composition-id="rocket" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920">
{body}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
tl.set({{}},{{}},{DUR:.3f});
window.__timelines = window.__timelines || {{}};
window.__timelines["rocket"] = tl;
</script>
</body>
</html>'''
    open('/home/user/hyperframes/rocket/film/index.html', 'w').write(html)
    json.dump({'sfx': F.sfx, 'notes': F.notes, 'real': F.real}, open('/home/user/hyperframes/rocket/film/build_meta.json', 'w'), indent=0)
    print('ok items', len(F.html), 'sfx', len(F.sfx), 'js bytes', len(js))


if __name__ == '__main__':
    build()
