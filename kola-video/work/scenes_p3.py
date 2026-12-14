# PART 3 — HOW THEY DRILLED + THE ACCIDENT
SCENES = []
A = SCENES.append

BLUEPRINT_BG = """
<div style="position:absolute;inset:0;background:radial-gradient(110% 90% at 50% 40%, #0f2340 0%, #0a1830 45%, #050b16 100%)"></div>
<div class="k-grid" style="opacity:0.7;background-size:60px 60px;background-image:linear-gradient(rgba(95,211,243,0.07) 1px, transparent 1px),linear-gradient(90deg, rgba(95,211,243,0.07) 1px, transparent 1px)"></div>
"""

# 3.1 "अब सवाल ये था… 12 किलोमीटर नीचे drill करोगे कैसे?"
A(dict(id="s301", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai06_tower_b.mp4" muted playsinline></video>
<div id="@dk" class="k-fill" style="background:radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0.2) 20%, rgba(0,0,0,0.9) 100%)"></div>
<div id="@after" class="k-fill" style="opacity:0"><div class="k-bg-navy"></div></div>
<div id="@q" class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:470px;opacity:0;font-size:80px">How do you drill 12 km down?</div>
""", js="""
tl.fromTo($("v"), { scale: 1 }, { scale: 1.12, duration: 3.2, ease: "power1.in" }, 0);
KOLA.question(tl, $("q"), S.c("how", 1.0), 2.4);
KOLA.show(tl, $("after"), 2.95, { dur: 0.3 });
"""))

CUT_SVG = """
<svg id="@svg" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
  <defs>
    <filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <linearGradient id="@rock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(95,211,243,0.10)"/><stop offset="1" stop-color="rgba(95,211,243,0.02)"/></linearGradient>
  </defs>
  <!-- ground + rock -->
  <rect x="0" y="300" width="1920" height="780" fill="url(#@rock)"/>
  <line x1="0" y1="300" x2="1920" y2="300" stroke="#8fe3ff" stroke-width="2.5" filter="url(#@g)"/>
  <!-- rig -->
  <g stroke="#bfefff" stroke-width="2.5" fill="none" filter="url(#@g)">
    <path d="M900 300 L940 90 L980 90 L1020 300"/><path d="M915 220 L1005 220 M925 160 L995 160 M940 90 L1005 220 M980 90 L915 220"/>
    <rect x="860" y="280" width="200" height="20"/>
  </g>
  <!-- hole walls -->
  <line x1="930" y1="300" x2="930" y2="1040" stroke="rgba(143,227,255,0.45)" stroke-width="2" stroke-dasharray="10 8"/>
  <line x1="990" y1="300" x2="990" y2="1040" stroke="rgba(143,227,255,0.45)" stroke-width="2" stroke-dasharray="10 8"/>
  <!-- pipe -->
  <rect id="@pipe" x="948" y="120" width="24" height="880" rx="4" fill="rgba(95,211,243,0.18)" stroke="#5fd3f3" stroke-width="2.5" filter="url(#@g)"/>
  <g id="@marks" stroke="#5fd3f3" stroke-width="2.5"></g>
  <!-- bit -->
  <path id="@bit" d="M940 1000 L980 1000 L972 1030 L960 1042 L948 1030 Z" fill="rgba(255,122,47,0.4)" stroke="#ff7a2f" stroke-width="2.5" filter="url(#@g)"/>
</svg>
"""

# 3.2 "Normal drilling में पूरा pipe घूमता है… रस्सी की तरह ऐंठने लगता है। टूट जाता है।"
A(dict(id="s302", html=BLUEPRINT_BG + CUT_SVG + """
<canvas id="@cv" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@t1" class="k-label" style="position:absolute;left:120px;top:110px;opacity:0;color:#bfefff">Normal drilling: the whole pipe spins</div>
<div id="@t2" class="k-h red" style="position:absolute;left:1120px;top:620px;opacity:0;font-size:68px">Pipe twists &amp; breaks</div>
""", js="""
// rotation marks running along the pipe (a spinning look), then the pipe twists (helix) and turns red
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
const st = { twist: 0, red: 0, brk: 0 };
function draw(t) {
  ctx.clearRect(0, 0, 1920, 1080);
  const n = 22;
  for (let i = 0; i < n; i++) {
    const y = 140 + i * 40;
    const ph = t * 6 + i * (0.25 + st.twist * 1.6);
    const off = Math.sin(ph) * 11;
    const wob = Math.sin(i * 0.5 + t * 3) * st.twist * 10;
    if (st.brk > 0 && i === 15) continue;
    const r = Math.round(95 + (232 - 95) * st.red), g = Math.round(211 + (69 - 211) * st.red), b = Math.round(243 + (44 - 243) * st.red);
    ctx.strokeStyle = `rgba(${r},${g},${b},0.95)`; ctx.lineWidth = 3; ctx.shadowColor = `rgb(${r},${g},${b})`; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.moveTo(948 + wob, y + off * 0.3 + (i > 15 ? st.brk * 30 : 0)); ctx.lineTo(972 + wob, y - off * 0.3 + (i > 15 ? st.brk * 30 : 0)); ctx.stroke();
  }
  // rotation arrows at the top
  ctx.shadowBlur = 12; ctx.strokeStyle = "#ffc857"; ctx.lineWidth = 3;
  const a0 = t * 4;
  ctx.beginPath(); ctx.ellipse(960, 135, 46, 14, 0, a0, a0 + 4.2); ctx.stroke();
  ctx.shadowBlur = 0;
}
KOLA.drive(tl, S.dur + 0.5, draw);
KOLA.textIn(tl, $("t1"), 0.3, "wipe", 0.7);
const tw = S.c("twist", 6.0);
tl.fromTo(st, { twist: 0 }, { twist: 1, duration: 1.6, ease: "power2.in" }, tw - 1.0);
tl.fromTo($("pipe"), { attr: { stroke: "#5fd3f3" } }, { attr: { stroke: "#e8452c" }, duration: 1.2 }, tw);
tl.fromTo(st, { red: 0 }, { red: 1, duration: 1.2 }, tw);
const tb = S.c("break", 8.0);
tl.fromTo(st, { brk: 0 }, { brk: 1, duration: 0.6, ease: "power3.out" }, tb);
tl.fromTo($("bit"), { y: 0 }, { y: 30, duration: 0.6, ease: "power3.out" }, tb);
KOLA.textIn(tl, $("t2"), tb - 0.2, "wipe", 0.6);
"""))

# 3.3 "तो Soviet engineers ने एक चालाक तरीक़ा… Pipe घूमेगा ही नहीं। …mud… turbine…"
A(dict(id="s303", html=BLUEPRINT_BG + CUT_SVG + """
<canvas id="@cv" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@t0" class="k-label" style="position:absolute;left:120px;top:110px;opacity:0;color:#bfefff">Soviet solution: the turbodrill</div>
<div id="@c1" class="k-callout" style="left:1080px;top:380px;opacity:0"><div class="a">Pipe stays still</div><div class="b">only the bit spins</div></div>
<div id="@c2" class="k-pill cyan" style="left:1080px;top:200px;opacity:0">Mud pumped down</div>
<div id="@c3" class="k-pill" style="left:1080px;top:880px;opacity:0">Turbine</div>
<div id="@zoomw" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/turbodrill_museum.jpg" alt=""></div>
  <div id="@f" class="k-pframe cool" style="left:1080px;top:160px;width:640px;height:760px"><div id="@k" class="k-kb"><img src="assets/img/turbodrill_museum.jpg" alt=""></div></div>
</div>
""", js="""
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
const st = { mud: 0, turb: 0 };
function draw(t) {
  ctx.clearRect(0, 0, 1920, 1080);
  // mud arrows flowing down inside the pipe
  if (st.mud > 0) {
    ctx.strokeStyle = `rgba(95,211,243,${0.9 * st.mud})`; ctx.lineWidth = 3; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 12;
    for (let i = 0; i < 12; i++) {
      const y = 140 + ((t * 220 + i * 75) % 840);
      ctx.beginPath(); ctx.moveTo(952, y - 10); ctx.lineTo(960, y); ctx.lineTo(968, y - 10); ctx.stroke();
    }
    // returning mud outside the pipe (going up)
    ctx.strokeStyle = `rgba(150,170,180,${0.6 * st.mud})`; ctx.shadowBlur = 0;
    for (let i = 0; i < 10; i++) {
      const y = 1000 - ((t * 150 + i * 90) % 700);
      for (const x of [940, 980]) { ctx.beginPath(); ctx.moveTo(x - 5, y + 6); ctx.lineTo(x, y); ctx.lineTo(x + 5, y + 6); ctx.stroke(); }
    }
  }
  // turbine: spinning blades just above the bit
  if (st.turb > 0) {
    const cy = 970, a = t * 9;
    ctx.save(); ctx.translate(960, cy); ctx.shadowColor = "#ff7a2f"; ctx.shadowBlur = 18 * st.turb;
    ctx.strokeStyle = `rgba(255,122,47,${st.turb})`; ctx.lineWidth = 3;
    for (let k = 0; k < 4; k++) { const ang = a + k * Math.PI / 2; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ang) * 26, Math.sin(ang) * 8); ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(0, 0, 28, 9, 0, 0, 6.28); ctx.stroke();
    ctx.restore();
    // bit spin marks
    ctx.strokeStyle = `rgba(255,200,120,${st.turb})`; ctx.lineWidth = 2.5;
    for (let k = 0; k < 3; k++) { const x = 950 + ((t * 60 + k * 8) % 22); ctx.beginPath(); ctx.moveTo(x, 1004); ctx.lineTo(x, 1026); ctx.stroke(); }
  }
  ctx.shadowBlur = 0;
}
KOLA.drive(tl, S.dur + 0.5, draw);
KOLA.textIn(tl, $("t0"), 0.3, "wipe", 0.7);
const tstill = S.c("still", 2.7);
KOLA.textIn(tl, $("c1"), tstill);
tl.fromTo($("pipe"), { attr: { "stroke-width": 2.5 } }, { attr: { "stroke-width": 4.5 }, duration: 0.4, yoyo: true, repeat: 1 }, tstill);
const tm = S.c("mud", 4.5);
tl.fromTo(st, { mud: 0 }, { mud: 1, duration: 0.8 }, tm);
KOLA.textIn(tl, $("c2"), tm + 0.2);
const tt = S.c("turbine", 10.6);
tl.fromTo(st, { turb: 0 }, { turb: 1, duration: 0.8 }, tt);
KOLA.textIn(tl, $("c3"), tt + 0.2);
tl.to($("c1"), { y: 0, duration: 0.01 }, 0);
const tz = S.c("museum", 13.0);
KOLA.show(tl, $("zoomw"), tz, { dur: 0.5 });
KOLA.frameIn(tl, $("f"), tz);
KOLA.kenBurns(tl, $("k"), tz, S.dur - tz + 0.6, { s1: 1.1, y1: 10 });
"""))

# 3.3b "…और सिर्फ़ drill bit घूमता।"  AI_07 macro + drill bit photo
A(dict(id="s304", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="2.5" src="assets/clips/ai07_bit.mp4" muted playsinline></video>
<div id="@ph" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/drillbit.jpg" alt=""></div>
  <div id="@f" class="k-pframe" style="left:300px;top:170px;width:1320px;height:740px"><div id="@k" class="k-kb"><img src="assets/img/drillbit.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
</div>
<div class="k-vignette"></div>
<div id="@t" class="k-pill" style="left:120px;top:110px;opacity:0">Only the bit spins</div>
""", js="""
tl.fromTo($("v"), { scale: 1.05 }, { scale: 1.14, duration: 2.6, ease: "sine.inOut" }, 0);
KOLA.textIn(tl, $("t"), 0.3);
KOLA.show(tl, $("ph"), 2.2, { dur: 0.35 });
KOLA.frameIn(tl, $("f"), 2.2, $("sw"));
KOLA.kenBurns(tl, $("k"), 2.2, 2.5, { s1: 1.08 });
"""))

# 3.4 "लेकिन एक problem थी। जब भी bit घिस जाता… हर बार घंटों का काम।"
A(dict(id="s305", css="""
#s305-loop { position:absolute; left:1080px; top:200px; width:720px; height:620px; }
""", html=BLUEPRINT_BG + """
<div id="@v1w" class="k-fill"><video id="@v1" class="clip k-media" data-start="0" data-duration="2.6" src="assets/clips/stk_tongs.mp4" muted playsinline></video></div>
<div id="@gfx" class="k-fill" style="opacity:0">
  <svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
    <defs><filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    <line x1="120" y1="300" x2="1020" y2="300" stroke="#8fe3ff" stroke-width="2.5" filter="url(#s305-g)"/>
    <g id="@stack"></g>
    <g id="@rack"></g>
  </svg>
  <div id="@step" class="k-label" style="position:absolute;left:150px;top:150px;color:#ffc857">Pipe out…</div>
</div>
<div id="@v2w" class="k-fill" style="opacity:0"><video id="@v2" class="clip k-media" data-start="6.2" data-hf-media-start-basis="local" data-duration="2.6" src="assets/clips/stk_pipe_lift.mp4" muted playsinline></video></div>
<div class="k-vignette"></div>
<div id="@hrs" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:860px;opacity:0;font-size:70px">Hours for every bit change</div>
""", js="""
tl.fromTo($("v1w"), { scale: 1.02 }, { scale: 1.1, duration: 2.8, ease: "sine.inOut" }, 0);
KOLA.show(tl, $("gfx"), 2.4, { dur: 0.4 });
// pipe sections stacked in the hole, lifted out one by one onto a rack
const NS = "http://www.w3.org/2000/svg";
const stack = $("stack"), rack = $("rack");
const secs = [];
for (let i = 0; i < 7; i++) {
  const r = document.createElementNS(NS, "rect");
  r.setAttribute("x", 548); r.setAttribute("y", 320 + i * 100); r.setAttribute("width", 24); r.setAttribute("height", 92); r.setAttribute("rx", 3);
  r.setAttribute("fill", "rgba(95,211,243,0.2)"); r.setAttribute("stroke", "#5fd3f3"); r.setAttribute("stroke-width", 2.5);
  stack.appendChild(r); secs.push(r);
}
const bit = document.createElementNS(NS, "path");
bit.setAttribute("d", "M540 1020 L580 1020 L572 1046 L560 1056 L548 1046 Z"); bit.setAttribute("fill", "rgba(255,122,47,0.45)"); bit.setAttribute("stroke", "#ff7a2f"); bit.setAttribute("stroke-width", 2.5);
stack.appendChild(bit);
const t0 = 2.7, per = 0.45;
secs.forEach((r, i) => {
  const t = t0 + i * per;
  tl.to(r, { attr: { x: 700 + i * 40, y: 160 }, rotation: 0, duration: per * 0.9, ease: "power2.inOut" }, t);
  tl.to(stack, { y: 100 * (i + 1) * 0 }, t);
});
tl.to(bit, { y: -720, duration: 0.6, ease: "power2.inOut" }, t0 + 7 * per);
tl.to(bit, { opacity: 0, duration: 0.2 }, t0 + 7 * per + 0.6);
tl.call(() => {}, null, 0);
const steps = [[t0, "Pipe out…"], [t0 + 7 * per + 0.2, "Bit change…"], [t0 + 7 * per + 1.0, "Pipe in…"]];
const stepEl = $("step");
// keep text right when seeking backwards
KOLA.drive(tl, S.dur + 0.5, (tt) => {
  let s = steps[0][1]; for (const [t, txt] of steps) if (tt >= t) s = txt; stepEl.textContent = s;
});
KOLA.show(tl, $("v2w"), 6.2, { dur: 0.4 });
tl.fromTo($("v2w"), { scale: 1.0 }, { scale: 1.08, duration: 2.8, ease: "sine.inOut" }, 6.2);
KOLA.textIn(tl, $("hrs"), S.c("hours", 9.3), "wipe", 0.6);
"""))

# 3.5 "फिर भी वो रुके नहीं। 6 June 1979… Bertha Rogers… 9,583 मीटर… Kola अब दुनिया का सबसे गहरा hole था।"
A(dict(id="s306", css="""
.s306-bar { position:absolute; bottom:200px; width:220px; border-radius:14px 14px 0 0; transform-origin:50% 100%; }
#s306-b1 { left:520px; height:532px; background:linear-gradient(#8b95a3, #4b525c); }
#s306-b2 { left:900px; height:600px; background:linear-gradient(#ffd56a, #f2b33d 60%, #b67812); box-shadow:0 0 40px rgba(242,179,61,0.55); }
.s306-v { position:absolute; width:400px; text-align:center; font-family:var(--display); font-size:72px; letter-spacing:0.04em; color:#fff; white-space:nowrap; text-shadow:0 4px 20px rgba(0,0,0,0.8); }
.s306-l { position:absolute; width:440px; text-align:center; font-family:var(--cond); font-weight:700; font-size:30px; letter-spacing:0.08em; color:#c9d3df; text-transform:uppercase; white-space:nowrap; }
""", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.35"></div>
<div style="position:absolute;left:360px;top:880px;width:1000px;height:3px;background:rgba(255,255,255,0.35)"></div>
<div id="@b1" class="s306-bar"></div>
<div id="@b2" class="s306-bar"></div>
<div id="@v1" class="s306-v" style="left:430px;top:440px;opacity:0">9,583 m</div>
<div id="@v2" class="s306-v" style="left:810px;top:180px;opacity:0;color:#ffc857"><span id="@n2">0</span> m</div>
<div class="s306-l" style="left:410px;top:900px">Bertha Rogers, USA</div>
<div class="s306-l" style="left:790px;top:900px;color:#ffc857">Kola SG-3 • 1979</div>
<div id="@stw" class="k-fill" style="opacity:0">
  <div id="@f" class="k-pframe" style="left:1360px;top:150px;width:420px;height:560px"><div id="@k" class="k-kb"><img src="assets/img/stamp.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
</div>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0;bottom:auto;top:60px"><div class="y">6 JUNE 1979</div></div>
<div id="@deep" class="k-pill" style="left:1340px;top:760px;opacity:0">World's deepest hole</div>
""", js="""
const td = S.c("date", 1.5);
tl.fromTo($("tp"), { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.6, ease: "expo.out" }, td);
const tb = S.c("bertha", 3.5);
tl.fromTo($("b1"), { scaleY: 0 }, { scaleY: 1, duration: 1.0, ease: "expo.out" }, tb);
KOLA.textIn(tl, $("v1"), S.c("n9583", tb + 2.0));
const tk = S.c("n9583", tb + 2.0) + 0.6;
tl.fromTo($("b2"), { scaleY: 0 }, { scaleY: 1, duration: 1.6, ease: "power3.inOut" }, tk);
tl.fromTo($("v2"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, tk);
tl.fromTo($("v2"), { y: 640 }, { y: 0, duration: 1.6, ease: "power3.inOut" }, tk);
KOLA.counter(tl, $("n2"), 0, 9584, tk, 1.6, (v) => (v >= 9583.5 ? "9,583+" : KOLA.fmt(Math.min(v, 9583))), "power3.inOut");
const tw = S.c("deepest", 9.3);
KOLA.frameIn(tl, $("f"), tw - 0.6, $("sw"));
tl.fromTo($("stw"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, tw - 0.6);
KOLA.kenBurns(tl, $("k"), tw - 0.6, 4, { s1: 1.08 });
KOLA.textIn(tl, $("deep"), tw);
"""))

# 3.6 "1983 आते-आते drill 12,000 मीटर पार कर चुका था।"
A(dict(id="s307", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.4"></div><canvas id="@dust" class="k-canvas"></canvas>
<div id="@dc" class="k-fill"></div>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y">1983</div></div>
<div id="@st" class="k-stat" style="left:820px;top:380px;width:800px;opacity:0"><div class="n gold" id="@n">9,583 m</div><div class="s">passed 12 km</div></div>
""", js="""
const dc = KOLA.depthColumn($("dc"), {});
dc.set(9.583);
dc.showLabel(tl, 0);
tl.fromTo($("tp"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, 0.1);
tl.fromTo($("st"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.3);
dc.showArrows(tl, 0.4);
dc.goTo(tl, 12.0, 0.6, S.c("n12000", 2.6) - 0.4, "power2.inOut");
KOLA.counter(tl, $("n"), 9583, 12000, 0.6, S.c("n12000", 2.6) - 0.4, KOLA.fmt, "power2.inOut");
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("dust"), { count: 40, color: [190, 215, 255], rise: 10, alpha: 0.35 }));
"""))

# 3.7 "और फिर… 1984 में वो हुआ… 27 September 1984… 5 किलोमीटर लंबा हिस्सा टूट गया… फँसा रह गया।"
A(dict(id="s308", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.35"></div>
<div id="@red" class="k-fill" style="opacity:0;background:radial-gradient(90% 80% at 30% 60%, rgba(160,25,15,0.45), rgba(40,5,5,0.2) 60%, transparent)"></div>
<div id="@dc" class="k-fill"></div>
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
  <defs><filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <g id="@pipe" opacity="0">
    <rect id="@p1" x="417" y="150" width="16" height="0" fill="#c9d3df"/>
    <rect id="@p2" x="417" y="0" width="16" height="0" fill="#ff7a2f" filter="url(#s308-g)"/>
  </g>
  <path id="@crack" d="M405 0 l10 -6 l8 8 l9 -7 l10 6" stroke="#fff" stroke-width="3" fill="none" filter="url(#s308-g)" opacity="0"/>
</svg>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y" id="@yr">1984</div></div>
<div id="@date" class="k-h red" style="position:absolute;left:820px;top:300px;opacity:0;font-size:110px">27 Sept 1984</div>
<div id="@lost" class="k-h" style="position:absolute;left:820px;top:450px;opacity:0">5 km of pipe lost</div>
<div id="@stuck" class="k-sub" style="position:absolute;left:820px;top:540px;opacity:0">stuck in the hole — forever</div>
""", js="""
const dc = KOLA.depthColumn($("dc"), {});
dc.set(12.0); dc.showLabel(tl, 0);
const y = dc.yFor;
// pipe string from surface to ~12 km; lower 5 km section snaps
const top = y(0), mid = y(7.0), bot = y(12.0);
$("p1").setAttribute("y", top); $("p1").setAttribute("height", mid - top);
$("p2").setAttribute("y", mid); $("p2").setAttribute("height", bot - mid);
$("p1").setAttribute("x", dc.cx - 8); $("p2").setAttribute("x", dc.cx - 8);
$("crack").setAttribute("transform", `translate(${dc.cx - 28 - 405 + 10} ${mid})`);
tl.fromTo($("pipe"), { opacity: 0 }, { opacity: 1, duration: 0.6 }, 0.3);
KOLA.textIn(tl, $("tp"), 0.3);
tl.fromTo($("red"), { opacity: 0 }, { opacity: 1, duration: 3, ease: "power1.inOut" }, S.c("fear", 2.5));
KOLA.textOut(tl, $("tp"), S.c("date", 4.9) - 0.3);
tl.fromTo($("date"), { opacity: 0, scale: 1.08, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.8, ease: "expo.out" }, S.c("date", 4.9));
const ts = S.c("snap", 8.4);
tl.fromTo($("crack"), { opacity: 0 }, { opacity: 1, duration: 0.15 }, ts);
tl.to($("crack"), { opacity: 0, duration: 0.6 }, ts + 0.8);
tl.to($("p2"), { y: 40, duration: 1.2, ease: "power2.in" }, ts + 0.15);
tl.to($("p2"), { attr: { fill: "#8a2a14" }, duration: 1.6 }, ts + 1.2);
tl.to($("date"), { y: -40, scale: 0.8, duration: 0.6, ease: "power2.inOut" }, ts - 0.3);
KOLA.textIn(tl, $("lost"), ts + 0.2, "wipe", 0.7);
KOLA.textIn(tl, $("stuck"), S.c("stuck", 11.6));
tl.to(dc.label, { opacity: 0, duration: 0.3 }, ts);
"""))

# 3.8 "सालों की मेहनत… एक पल में ख़त्म। उन्हें 7,000 मीटर से दोबारा, एक नया रास्ता खोदना पड़ा।"
A(dict(id="s309", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.35"></div>
<div id="@dc" class="k-fill"></div>
<svg id="@svg" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
  <defs><filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <path id="@br" fill="none" stroke="#ffc857" stroke-width="5" stroke-linecap="round" filter="url(#s309-g)"/>
  <circle id="@dot" r="10" fill="#fff" filter="url(#s309-g)" opacity="0"/>
</svg>
<div class="k-vignette"></div>
<div id="@t0" class="k-sub" style="position:absolute;left:820px;top:240px;opacity:0">Years of work — gone in a moment</div>
<div id="@t1" class="k-pill" style="left:820px;top:520px;opacity:0">Restart from 7,000 m</div>
""", js="""
const dc = KOLA.depthColumn($("dc"), {});
dc.set(12.0);
tl.to(dc.hole, { attr: { stroke: "#6a7280" }, opacity: 0.6, duration: 1.0 }, 0.3);
tl.to(dc.dot, { opacity: 0, duration: 0.6 }, 0.3);
KOLA.textIn(tl, $("t0"), 0.4);
const y7 = dc.yFor(7), y12 = dc.yFor(11.5), cx = dc.cx;
const d = `M${cx} ${y7} C ${cx + 10} ${y7 + 120}, ${cx + 70} ${y7 + 220}, ${cx + 78} ${y12}`;
const br = $("br"); br.setAttribute("d", d);
const L = br.getTotalLength();
br.setAttribute("stroke-dasharray", L); br.setAttribute("stroke-dashoffset", L);
const tr = S.c("restart", 2.6);
const mk = dc.marker(7, "#ffc857", true, "", "right");
tl.fromTo(mk, { opacity: 0 }, { opacity: 1, duration: 0.5 }, tr - 0.3);
tl.fromTo(br, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: 2.6, ease: "power2.inOut" }, tr);
const pd = { p: 0 };
tl.fromTo($("dot"), { opacity: 0 }, { opacity: 1, duration: 0.2 }, tr);
tl.fromTo(pd, { p: 0 }, { p: 1, duration: 2.6, ease: "power2.inOut", onUpdate: () => { const pt = br.getPointAtLength(L * pd.p); $("dot").setAttribute("cx", pt.x); $("dot").setAttribute("cy", pt.y); } }, tr);
KOLA.textIn(tl, $("t1"), tr + 0.2);
tl.set($("t1"), { top: y7 - 36 }, 0);
"""))
