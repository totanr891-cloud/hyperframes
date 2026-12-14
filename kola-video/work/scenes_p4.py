# PART 4 — WHAT THEY FOUND
SCENES = []
A = SCENES.append

# 4.1 "अब आता है सबसे interesting हिस्सा। नीचे मिला क्या?"
A(dict(id="s401", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai03_crust_glow.mp4" muted playsinline></video>
<div class="k-fill" style="background:radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0.1) 25%, rgba(0,0,0,0.85) 100%)"></div>
<div id="@after" class="k-fill" style="opacity:0"><div class="k-bg-navy"></div></div>
<div id="@q" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:470px;opacity:0;font-size:88px">What was down there?</div>
""", js="""
tl.fromTo($("v"), { scale: 1 }, { scale: 1.12, duration: 3.1, ease: "sine.inOut" }, 0);
KOLA.question(tl, $("q"), S.c("q", 2.3), 1.8);
KOLA.show(tl, $("after"), 2.95, { dur: 0.3 });
"""))

# 4.2 "पहला झटका… 7 किलोमीटर नीचे granite ख़त्म… basalt… लेकिन drill 7… 8… 9… basalt कहीं नहीं मिला।"
A(dict(id="s402", css="""
#s402-split { position:absolute; left:820px; top:270px; width:1000px; height:420px; }
.s402-half { position:absolute; top:0; width:480px; height:420px; border-radius:20px; padding:36px; }
#s402-exp { left:0; border:2px dashed rgba(95,211,243,0.85); background:rgba(10,30,50,0.55); }
#s402-fnd { left:520px; border:2px solid rgba(242,179,61,0.9); background:rgba(40,25,8,0.55); box-shadow:0 0 30px rgba(242,179,61,0.25); }
.s402-cap { font-family:var(--cond); font-weight:700; font-size:34px; letter-spacing:0.12em; color:#9aa7b8; }
.s402-big { font-family:var(--display); font-size:92px; letter-spacing:0.06em; margin-top:10px; white-space:nowrap; }
#s402-strike { position:absolute; left:30px; top:150px; width:420px; height:7px; background:#e8452c; box-shadow:0 0 16px #e8452c; transform-origin:0 50%; border-radius:4px; }
#s402-swatch1, #s402-swatch2 { position:absolute; left:36px; bottom:36px; width:408px; height:130px; border-radius:12px; background-size:cover; background-position:center; }
""", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.35"></div>
<div id="@dc" class="k-fill"></div>
<div id="@shock" class="k-pill red" style="left:820px;top:110px;opacity:0">Shock #1</div>
<div id="@split" style="opacity:0">
  <div id="@exp" class="s402-half"><div class="s402-cap">Expected</div><div class="s402-big" style="color:#bfefff;text-shadow:0 0 20px rgba(95,211,243,0.6)">Basalt</div>
    <div id="@swatch1" style="background:linear-gradient(135deg,#2c3036,#1a1c20);"></div><div id="@strike"></div></div>
  <div id="@fnd" class="s402-half" style="opacity:0"><div class="s402-cap">Found</div><div class="s402-big" style="color:#ffc857;text-shadow:0 0 20px rgba(242,179,61,0.6)">Granite</div>
    <div id="@swatch2" style="background-image:url(assets/img/granite2.jpg)"></div></div>
</div>
<div id="@seis" class="k-sub" style="position:absolute;left:820px;top:720px;opacity:0">Seismic data said so</div>
<div class="k-vignette"></div>
""", js="""
const dc = KOLA.depthColumn($("dc"), {});
dc.set(0); dc.showLabel(tl, 0.2);
KOLA.textIn(tl, $("shock"), 0.15);
const t7 = S.c("seven", 3.2);
const mk = dc.marker(7, "#5fd3f3", true, "", "right");
tl.fromTo(mk, { opacity: 0 }, { opacity: 1, duration: 0.5 }, t7);
dc.goTo(tl, 6.6, 0.4, t7, "power2.inOut");
tl.fromTo($("split"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8, ease: "expo.out" }, S.c("basalt", 5.6));
KOLA.textIn(tl, $("seis"), S.c("seismic", 7.8));
KOLA.textOut(tl, $("seis"), S.c("past7", 9.8));
// drill passes 7 … 8 … 9 km
dc.goTo(tl, 7.3, S.c("past7", 9.8), 1.0);
dc.goTo(tl, 8.0, S.c("eight", 12.0), 0.5);
dc.goTo(tl, 9.0, S.c("nine", 12.6), 0.5);
const tn = S.c("nobasalt", 13.7);
tl.fromTo($("strike"), { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.inOut" }, tn);
tl.to($("exp"), { opacity: 0.45, duration: 0.6 }, tn + 0.4);
tl.fromTo($("fnd"), { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.7, ease: "expo.out" }, tn + 0.5);
"""))

# 4.3 "Granite ही granite। और वो भी टूटा हुआ, दरारों से भरा… गर्मी और pressure से बदला हुआ granite था।"
A(dict(id="s403", css="""
#s403-cr { position:absolute; left:0; top:0; }
""", html="""
<div class="k-kb"><img src="assets/img/bg/granite1.jpg" alt=""></div>
<div id="@f" class="k-pframe" style="left:200px;top:130px;width:1520px;height:760px"><div id="@k" class="k-kb"><img src="assets/img/granite1.jpg" alt=""></div><div id="@sw" class="k-sweep"></div>
  <svg id="@cr" width="1520" height="760" viewBox="0 0 1520 760">
    <defs><filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1520" height="760"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    <g fill="none" stroke="#ff9a3c" stroke-width="3.5" stroke-linecap="round" filter="url(#s403-g)">
      <path class="s403-c" d="M120 80 L240 190 L230 300 L360 420 L400 560 L520 700"/>
      <path class="s403-c" d="M240 190 L380 210 L470 160"/>
      <path class="s403-c" d="M760 40 L720 200 L800 330 L760 470 L860 640 L840 740"/>
      <path class="s403-c" d="M800 330 L960 360 L1080 300 L1240 340"/>
      <path class="s403-c" d="M1400 90 L1300 260 L1350 420 L1250 560 L1300 720"/>
      <path class="s403-c" d="M360 420 L520 440 L620 380"/>
    </g>
  </svg>
</div>
<div class="k-vignette"></div>
<div id="@t1" class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:930px;opacity:0;font-size:60px">Cracked, changed by heat &amp; pressure</div>
<div id="@t0" class="k-pill" style="left:120px;top:60px;opacity:0">Granite all the way down</div>
""", js="""
KOLA.frameIn(tl, $("f"), 0, $("sw"));
KOLA.kenBurns(tl, $("k"), 0, S.dur + 0.5, { s1: 1.1 });
KOLA.textIn(tl, $("t0"), 0.2);
const cs = document.querySelectorAll(".s403-c");
const tc = S.c("cracked", 1.6);
cs.forEach((p, i) => {
  const L = p.getTotalLength(); p.setAttribute("stroke-dasharray", L);
  tl.fromTo(p, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: 1.2, ease: "power2.inOut" }, tc + i * 0.25);
});
KOLA.textIn(tl, $("t1"), S.c("heat", 6.5), "wipe", 0.8);
"""))

# 4.4 "दूसरा झटका… पानी। 3 से 6 किलोमीटर नीचे, solid चट्टान के बीच, पानी मिला…"
A(dict(id="s404", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="2.8" src="assets/clips/ai10_water.mp4" muted playsinline></video>
<div id="@shock" class="k-pill red" style="left:120px;top:110px;opacity:0">Shock #2 • Water</div>
<div id="@col" class="k-fill" style="opacity:0">
  <div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.35"></div>
  <canvas id="@drops" class="k-canvas"></canvas>
  <div id="@dc" class="k-fill"></div>
</div>
<div class="k-vignette"></div>
<div id="@lab" class="k-pill cyan" style="left:820px;top:0;opacity:0">Water • 3–6 km</div>
<div id="@t" class="k-sub" style="position:absolute;left:820px;top:0;opacity:0">inside solid rock — so deep?</div>
""", js="""
tl.fromTo($("v"), { scale: 1 }, { scale: 1.1, duration: 3, ease: "sine.inOut" }, 0);
KOLA.textIn(tl, $("shock"), 0.6);
const tc = 2.6;
KOLA.show(tl, $("col"), tc, { dur: 0.5 });
KOLA.textOut(tl, $("shock"), tc);
const dc = KOLA.depthColumn($("dc"), {});
dc.set(0);
const band = dc.band(3, 6, "rgba(95,211,243,0.55)");
band.setAttribute("filter", `url(#${dc.uid}f)`);
const tb = S.c("km36", 2.4);
tl.fromTo(band, { opacity: 0 }, { opacity: 1, duration: 0.8, ease: "power2.out" }, Math.max(tb, tc + 0.2));
dc.goTo(tl, 6, tc, 1.4);
const ym = (dc.yFor(3) + dc.yFor(6)) / 2;
tl.set($("lab"), { top: ym - 70 }, 0); tl.set($("t"), { top: ym + 10 }, 0);
KOLA.textIn(tl, $("lab"), Math.max(tb, tc + 0.2) + 0.2);
KOLA.textIn(tl, $("t"), S.c("deep", 6.3));
// droplets drifting inside the band
const cv = $("drops"); const ctx = (cv.width = 1920, cv.height = 1080, cv.getContext("2d"));
const r = KOLA.rng(5); const ds = Array.from({ length: 26 }, () => ({ x: dc.X + 20 + r() * (dc.WID - 40), y: dc.yFor(3) + r() * (dc.yFor(6) - dc.yFor(3)), p: r() * 6 }));
KOLA.drive(tl, S.dur + 0.5, (t) => {
  ctx.clearRect(0, 0, 1920, 1080); if (t < tc) return;
  for (const d of ds) { const a = 0.5 + 0.5 * Math.sin(t * 2 + d.p); ctx.fillStyle = `rgba(200,245,255,${0.7 * a})`; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.arc(d.x + Math.sin(t + d.p) * 4, d.y + Math.cos(t * 0.8 + d.p) * 4, 3, 0, 6.28); ctx.fill(); }
  ctx.shadowBlur = 0;
});
"""))

# 4.5 "इतने भयंकर pressure ने… hydrogen और oxygen को निचोड़ दिया… मज़बूत चट्टान ने… क़ैद कर दिया।"
A(dict(id="s405", html="""
<div class="k-bg-navy"></div>
<canvas id="@cv" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@t1" class="k-label" style="position:absolute;left:0;width:1920px;text-align:center;top:90px;opacity:0;color:#bfefff">Pressure squeezes out H + O</div>
<div id="@t2" class="k-label" style="position:absolute;left:0;width:1920px;text-align:center;top:180px;opacity:0;color:#ffc857">Trapped by solid rock</div>
""", js="""
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
const r = KOLA.rng(21);
const atoms = Array.from({ length: 90 }, (_, i) => ({ x: 640 + r() * 640, y: 640 + r() * 300, h: i % 3 !== 0, p: r() * 6.28, tx: 700 + r() * 520, ty: 470 + r() * 70 }));
const st = { press: 0, rise: 0, cap: 0 };
function draw(t) {
  ctx.clearRect(0, 0, 1920, 1080);
  // cap rock layer (solid) on top
  const capY = 400;
  const g1 = ctx.createLinearGradient(0, capY - 120, 0, capY);
  g1.addColorStop(0, "#3d3f45"); g1.addColorStop(1, "#24252a");
  ctx.globalAlpha = 0.3 + 0.7 * st.cap; ctx.fillStyle = g1; ctx.fillRect(560, capY - 120, 800, 120);
  ctx.strokeStyle = "rgba(255,255,255,0.10)"; ctx.lineWidth = 2;
  for (let k = 0; k < 5; k++) { ctx.beginPath(); for (let x = 560; x <= 1360; x += 20) { const y = capY - 100 + k * 22 + Math.sin(x * 0.02 + k) * 5; x === 560 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke(); }
  ctx.strokeStyle = "rgba(242,179,61,0.8)"; ctx.lineWidth = 3; ctx.strokeRect(560, capY - 120, 800, 120);
  ctx.font = "700 32px 'Barlow Condensed'"; ctx.fillStyle = "rgba(255,255,255,0.8)"; ctx.textAlign = "center"; ctx.fillText("SOLID ROCK", 960, capY - 48);
  ctx.globalAlpha = 1;
  // mineral crystal block (faceted)
  const sq = st.press * 30;
  ctx.save(); ctx.translate(960, 790); ctx.scale(1 - st.press * 0.05, 1 - st.press * 0.07);
  const grd = ctx.createLinearGradient(-340, -200, 340, 200); grd.addColorStop(0, "#4a5a72"); grd.addColorStop(0.5, "#2c3646"); grd.addColorStop(1, "#1a2030");
  ctx.fillStyle = grd; ctx.beginPath(); ctx.moveTo(-340, -150); ctx.lineTo(-180, -200); ctx.lineTo(260, -190); ctx.lineTo(340, -60); ctx.lineTo(300, 180); ctx.lineTo(-250, 200); ctx.lineTo(-340, 60); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = "rgba(170,210,255,0.35)"; ctx.lineWidth = 2; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-180, -200); ctx.lineTo(-60, 40); ctx.lineTo(300, 180); ctx.moveTo(-60, 40); ctx.lineTo(-250, 200); ctx.moveTo(-60, 40); ctx.lineTo(260, -190); ctx.stroke();
  ctx.restore();
  // pressure arrows from both sides
  ctx.strokeStyle = `rgba(255,122,47,${st.press})`; ctx.fillStyle = ctx.strokeStyle; ctx.lineWidth = 6; ctx.shadowColor = "#ff7a2f"; ctx.shadowBlur = 14;
  for (const s of [-1, 1]) for (const dy of [-80, 40, 160]) {
    const x0 = 960 + s * (560 - sq * 2 + Math.sin(t * 4) * 6), x1 = 960 + s * (400 - sq);
    ctx.beginPath(); ctx.moveTo(x0, 790 + dy); ctx.lineTo(x1, 790 + dy); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x1, 790 + dy - 16); ctx.lineTo(x1 - s * 26, 790 + dy); ctx.lineTo(x1, 790 + dy + 16); ctx.fill();
  }
  ctx.shadowBlur = 0;
  // atoms: inside block -> rise -> gather into droplets under the cap
  for (const a of atoms) {
    const jit = Math.sin(t * 3 + a.p) * 6 * (1 - st.rise);
    const x = a.x + (a.tx - a.x) * st.rise + jit, y = a.y + (a.ty - a.y) * st.rise + Math.cos(t * 2.4 + a.p) * 5;
    ctx.fillStyle = a.h ? "rgba(255,255,255,0.95)" : "rgba(95,211,243,0.95)";
    ctx.shadowColor = a.h ? "#fff" : "#5fd3f3"; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.arc(x, y, a.h ? 5 : 8, 0, 6.28); ctx.fill();
  }
  ctx.shadowBlur = 0;
  // water pooling under the cap
  if (st.rise > 0.7) {
    const k = (st.rise - 0.7) / 0.3;
    ctx.fillStyle = `rgba(95,211,243,${0.35 * k})`; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 30;
    ctx.beginPath(); ctx.ellipse(960, 505, 300 * k, 40 * k, 0, 0, 6.28); ctx.fill(); ctx.shadowBlur = 0;
  }
  // labels inside
  ctx.font = "700 30px 'Barlow Condensed'"; ctx.fillStyle = "rgba(255,255,255,0.75)"; ctx.textAlign = "center";
  ctx.fillText("MINERALS", 960, 1030);
}
KOLA.drive(tl, S.dur + 0.5, draw);
tl.fromTo(st, { press: 0 }, { press: 1, duration: 1.2, ease: "power2.inOut" }, 0.3);
const ts = S.c("squeeze", 2.8);
tl.fromTo(st, { rise: 0 }, { rise: 1, duration: 3.5, ease: "power2.inOut" }, ts - 1.2);
KOLA.textIn(tl, $("t1"), S.c("hydrogen", 2.8));
const tc = S.c("cap", 5.5);
tl.fromTo(st, { cap: 0 }, { cap: 1, duration: 0.8 }, tc - 0.4);
KOLA.textIn(tl, $("t2"), tc);
"""))

# 4.6 "जब mud ऊपर आता, तो वो उबलता हुआ दिखता… hydrogen gas भरी हुई थी।"
A(dict(id="s406", css="""
#s406-beaker { position:absolute; left:1180px; top:240px; width:420px; height:600px; }
""", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai08_mud.mp4" muted playsinline></video>
<div id="@gfx" class="k-fill" style="opacity:0">
  <div class="k-bg-navy"></div>
  <canvas id="@cv" class="k-canvas"></canvas>
</div>
<div class="k-vignette"></div>
<div id="@shock" class="k-pill red" style="left:120px;top:110px;opacity:0">Shock #3 • Boiling mud?</div>
<div id="@not" class="k-h" style="position:absolute;left:220px;top:420px;opacity:0;font-size:68px">Not from heat…</div>
<div id="@h2" class="k-pill cyan" style="left:220px;top:540px;opacity:0">Hydrogen gas</div>
""", js="""
tl.fromTo($("v"), { scale: 1.05 }, { scale: 1.14, duration: 3, ease: "sine.inOut" }, 0);
KOLA.textIn(tl, $("shock"), 0.4);
const tg = S.c("notheat", 3.4);
KOLA.show(tl, $("gfx"), Math.min(2.9, tg - 0.3), { dur: 0.5 });
KOLA.textOut(tl, $("shock"), Math.min(2.9, tg - 0.3));
KOLA.textIn(tl, $("not"), tg, "wipe", 0.7);
KOLA.textIn(tl, $("h2"), S.c("hydrogen", 5.6));
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
const r = KOLA.rng(33);
const bubbles = Array.from({ length: 60 }, () => ({ x: 1210 + r() * 360, s: 3 + r() * 9, v: 60 + r() * 120, p: r() * 10 }));
KOLA.drive(tl, S.dur + 0.5, (t) => {
  ctx.clearRect(0, 0, 1920, 1080);
  // glass beaker
  const L = 1180, T = 240, W = 420, H = 600;
  ctx.strokeStyle = "rgba(220,240,255,0.7)"; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(L, T); ctx.lineTo(L, T + H - 30); ctx.quadraticCurveTo(L, T + H, L + 30, T + H); ctx.lineTo(L + W - 30, T + H); ctx.quadraticCurveTo(L + W, T + H, L + W, T + H - 30); ctx.lineTo(L + W, T); ctx.stroke();
  // mud
  const mt = T + 170;
  const g = ctx.createLinearGradient(0, mt, 0, T + H); g.addColorStop(0, "#6b6a66"); g.addColorStop(1, "#3a3936");
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(L + 4, mt);
  for (let x = 0; x <= W - 8; x += 20) ctx.lineTo(L + 4 + x, mt + Math.sin(x * 0.05 + t * 5) * 5);
  ctx.lineTo(L + W - 4, T + H - 4); ctx.lineTo(L + 4, T + H - 4); ctx.closePath(); ctx.fill();
  // bubbles
  for (const b of bubbles) {
    const span = T + H - mt; const y = T + H - 10 - ((t * b.v + b.p * 40) % span);
    ctx.strokeStyle = "rgba(160,240,255,0.95)"; ctx.fillStyle = "rgba(95,211,243,0.25)"; ctx.lineWidth = 2; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.arc(b.x + Math.sin(t * 3 + b.p) * 5, y, b.s, 0, 6.28); ctx.fill(); ctx.stroke();
  }
  // escaping gas above
  for (let i = 0; i < 14; i++) { const y = mt - ((t * 90 + i * 37) % 170); ctx.fillStyle = `rgba(95,211,243,${0.5 * (y - T) / 170})`; ctx.beginPath(); ctx.arc(1220 + ((i * 53) % 340), y, 4, 0, 6.28); ctx.fill(); }
  ctx.shadowBlur = 0;
});
"""))

# 4.7 "और चौथा… 6 किलोमीटर नीचे… fossils… plankton… 24 अलग species… चट्टान के अंदर दबे हुए थे।"
A(dict(id="s407", html="""
<div id="@pre" class="k-fill"><div class="k-bg-navy"></div></div>
<video id="@v" class="clip k-media" data-start="0.9" data-hf-media-start-basis="local" data-duration="3" src="assets/clips/ai09_fossil.mp4" muted playsinline></video>
<div id="@ph" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/fossil_foram1.jpg" alt=""></div>
  <div id="@f1" class="k-pframe cool" style="left:880px;top:130px;width:900px;height:560px"><div id="@k1" class="k-kb"><img src="assets/img/fossil_foram1.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
  <div id="@f2" class="k-pframe cool" style="left:880px;top:130px;width:900px;height:560px;opacity:0"><div id="@k2" class="k-kb"><img src="assets/img/fossil_sem1.jpg" alt=""></div></div>
  <div id="@f3" class="k-pframe cool" style="left:880px;top:130px;width:900px;height:560px;opacity:0"><div id="@k3" class="k-kb"><img src="assets/img/fossil_foram2.jpg" alt=""></div></div>
  <div id="@dcw" class="k-fill"></div>
</div>
<div class="k-vignette"></div>
<div id="@shock" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:470px;opacity:0;font-size:84px">Shock #4</div>
<div id="@stat" class="k-stat" style="left:880px;top:740px;width:900px;opacity:0"><div class="n gold">24 SPECIES</div><div class="s">microfossils of ocean plankton</div></div>
""", js="""
KOLA.question(tl, $("shock"), 0.05, 0.6);
KOLA.textOut(tl, $("shock"), 0.85);
tl.fromTo($("v"), { scale: 1.0 }, { scale: 1.12, duration: 3, ease: "sine.inOut" }, 0.9);
const tp = 3.7;
KOLA.show(tl, $("ph"), tp, { dur: 0.4 });
const dc = KOLA.depthColumn($("dcw"), {});
dc.set(0); dc.goTo(tl, 6, tp, 1.0, "power3.out"); dc.showLabel(tl, tp + 0.8);
KOLA.frameIn(tl, $("f1"), tp, $("sw"));
KOLA.kenBurns(tl, $("k1"), tp, 2.4, { s1: 1.1 });
const t24 = S.c("n24", 8.7);
tl.fromTo($("f2"), { opacity: 0 }, { opacity: 1, duration: 0.5 }, t24 - 0.6);
KOLA.kenBurns(tl, $("k2"), t24 - 0.6, 3, { s1: 1.12 });
KOLA.textIn(tl, $("stat"), t24);
tl.fromTo($("f3"), { opacity: 0 }, { opacity: 1, duration: 0.5 }, S.c("pressed", 13.3));
KOLA.kenBurns(tl, $("k3"), S.c("pressed", 13.3), 3, { s1: 1.1 });
"""))

# 4.8 "…bottom पर… 2.7 billion साल पुरानी… Earth की उम्र का लगभग आधा।"
A(dict(id="s408", css="""
#s408-bar { position:absolute; left:360px; top:880px; width:1200px; height:26px; border-radius:13px; background:rgba(255,255,255,0.1); overflow:hidden; box-shadow: inset 0 0 0 1.5px rgba(255,255,255,0.25); }
#s408-fill { position:absolute; left:0; top:0; height:100%; width:100%; transform-origin:0 50%; background:linear-gradient(90deg,#b67812,#ffc857); box-shadow:0 0 20px rgba(242,179,61,0.7); }
#s408-half { position:absolute; left:1078px; top:852px; width:28px; height:82px; border-left:3px solid #fff; }
""", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="2.6" src="assets/clips/ai13_cores.mp4" muted playsinline></video>
<div id="@ph" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/cores_box2.jpg" alt=""></div>
  <div id="@f" class="k-pframe" style="left:420px;top:90px;width:1080px;height:480px"><div id="@k" class="k-kb"><img src="assets/img/cores_box2.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
</div>
<div class="k-vignette"></div>
<div id="@stat" class="k-stat" style="left:0;width:1920px;top:615px;opacity:0"><div class="n gold" style="font-size:120px">2.7 BILLION YEARS</div><div class="s">about half of Earth's age</div></div>
<div id="@barw" style="opacity:0"><div id="@bar"><div id="@fill"></div></div><div id="@half"></div>
  <div class="k-label" style="position:absolute;left:360px;top:920px;font-size:28px;color:#9aa7b8">Earth formed • 4.5 bn</div>
  <div class="k-label" style="position:absolute;left:1360px;top:920px;font-size:28px;color:#9aa7b8">Today</div></div>
""", js="""
tl.fromTo($("v"), { scale: 1 }, { scale: 1.1, duration: 2.8, ease: "sine.inOut" }, 0);
KOLA.show(tl, $("ph"), 2.2, { dur: 0.45 });
KOLA.frameIn(tl, $("f"), 2.2, $("sw"));
KOLA.kenBurns(tl, $("k"), 2.2, S.dur, { s1: 1.08 });
const tn = S.c("n27", 2.3);
tl.fromTo($("stat"), { opacity: 0, scale: 1.1, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.8, ease: "expo.out" }, tn);
const th = S.c("half", 4.8);
tl.fromTo($("barw"), { opacity: 0 }, { opacity: 1, duration: 0.4 }, th - 0.3);
tl.fromTo($("fill"), { scaleX: 0 }, { scaleX: 0.6, duration: 1.2, ease: "power3.inOut" }, th - 0.2);
tl.fromTo($("half"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, th + 0.6);
"""))

# 4.9 "लेकिन इन सब discoveries के बीच… एक चीज़ ऐसी थी जो किसी ने expect नहीं की थी। और वही इस project का end बन गई।"
A(dict(id="s409", html="""
<div id="@cold" class="k-bg-navy"></div>
<div id="@warm" class="k-bg-ember" style="opacity:0"></div>
<div id="@grid" class="k-grid" style="opacity:0"></div>
<canvas id="@emb" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@t" class="k-h ember" style="position:absolute;left:0;width:1920px;text-align:center;top:470px;opacity:0;font-size:80px">The one thing no one expected</div>
<div id="@t2" class="k-sub" style="position:absolute;left:0;width:1920px;text-align:center;top:580px;opacity:0">…and it ended the project</div>
""", js="""
tl.fromTo($("warm"), { opacity: 0 }, { opacity: 1, duration: 3, ease: "power2.inOut" }, 0.4);
tl.fromTo($("grid"), { opacity: 0 }, { opacity: 0.5, duration: 2 }, 1);
const em = KOLA.particles($("emb"), { count: 90, color: [255, 140, 60], rise: 45, drift: 20, size: [1, 3.4], alpha: 0.85 });
const st = { a: 0 };
tl.fromTo(st, { a: 0 }, { a: 1, duration: 2.5 }, 0.5);
KOLA.drive(tl, S.dur + 0.5, (t) => { em(t); $("emb").style.opacity = st.a; });
KOLA.textIn(tl, $("t"), S.c("thing", 2.0), "blur", 0.9);
KOLA.textIn(tl, $("t2"), S.c("end", 4.8));
"""))
