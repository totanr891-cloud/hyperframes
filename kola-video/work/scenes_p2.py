# PART 2 — WHY THEY DUG
SCENES = []
A = SCENES.append

# 2.1 "1960s का time। America और Soviet Union… space में… rockets, satellites, Moon। लेकिन एक दूसरी race… ऊपर नहीं… नीचे।"
A(dict(id="s201", css="""
#s201-top { position:absolute; left:0; top:0; width:1920px; height:538px; overflow:hidden; }
#s201-bot { position:absolute; left:0; top:542px; width:1920px; height:538px; overflow:hidden;
  background: linear-gradient(#3e3a36 0%, #2b2522 45%, #24150f 80%, #4a1d0d 100%); }
#s201-div { position:absolute; left:0; top:537px; width:1920px; height:5px; background:linear-gradient(90deg, transparent, #ffc857, transparent); box-shadow:0 0 18px #f2b33d; }
""", html="""
<div id="@top">
  <div id="@k1" class="k-kb"><img src="assets/img/rocket_soyuz.jpg" alt="" style="object-position:50% 40%"></div>
  <div id="@k2" class="k-kb" style="opacity:0"><img src="assets/img/rocket_saturn.jpg" alt="" style="object-position:50% 30%"></div>
</div>
<div id="@bot">
  <div class="k-grid" style="opacity:0.4"></div>
  <svg width="1920" height="538" viewBox="0 0 1920 538" style="position:absolute;left:0;top:0">
    <defs><filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="538"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    <line x1="0" y1="6" x2="1920" y2="6" stroke="#58d36a" stroke-width="4" filter="url(#s201-g)"/>
    <line id="@drill" x1="960" y1="6" x2="960" y2="6" stroke="#ffc857" stroke-width="6" stroke-linecap="round" filter="url(#s201-g)"/>
    <circle id="@tip" cx="960" cy="6" r="10" fill="#fff" filter="url(#s201-g)"/>
  </svg>
</div>
<div id="@div"></div>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0;bottom:auto;top:450px"><div class="y">1960s</div><div class="d">USA vs USSR</div></div>
<div id="@up" class="k-pill" style="left:120px;top:90px;opacity:0">Space race ↑</div>
<div id="@dn" class="k-pill" style="left:120px;top:900px;opacity:0">The race down ↓</div>
""", js="""
KOLA.kenBurns(tl, $("k1"), 0, 7, { s1: 1.1, y1: -20 });
tl.fromTo($("tp"), { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.6, ease: "expo.out" }, 0.2);
KOLA.textOut(tl, $("tp"), S.c("space", 4.6) - 0.3);
KOLA.textIn(tl, $("up"), S.c("space", 4.6));
const tr = S.c("rockets", 6.6);
KOLA.show(tl, $("k2"), tr, { dur: 0.6 });
KOLA.kenBurns(tl, $("k2"), tr, S.dur - tr + 0.6, { s1: 1.12, y1: -40 });
const td = S.c("down", 11.0);
tl.fromTo($("drill"), { attr: { y2: 6 } }, { attr: { y2: 500 }, duration: 2.6, ease: "power2.inOut" }, S.c("second", 8.5));
tl.fromTo($("tip"), { attr: { cy: 6 } }, { attr: { cy: 500 }, duration: 2.6, ease: "power2.inOut" }, S.c("second", 8.5));
KOLA.textIn(tl, $("dn"), td);
tl.to($("up"), { opacity: 0.35, duration: 0.5 }, td);
"""))

# 2.2 "America ने Project Mohole… 1966 में पैसा ख़त्म, project बंद।"
A(dict(id="s202", css="""
#s202-stamp { position:absolute; left:1060px; top:360px; transform-origin:50% 50%; padding:18px 34px; border:6px solid rgba(232,69,44,0.92);
  border-radius:10px; font-family:var(--display); font-size:92px; letter-spacing:0.08em; color:rgba(232,69,44,0.95);
  text-shadow:0 0 18px rgba(232,69,44,0.5); box-shadow:0 0 24px rgba(232,69,44,0.35); white-space:nowrap; background:rgba(10,4,4,0.35); }
""", html="""
<div class="k-kb"><img src="assets/img/bg/cuss_side.jpg" alt=""></div>
<div id="@f1" class="k-pframe cool" style="left:200px;top:130px;width:1080px;height:700px"><div id="@k1" class="k-kb"><img src="assets/img/cuss_side.jpg" alt=""></div><div id="@sw1" class="k-sweep"></div></div>
<div id="@f2" class="k-pframe cool" style="left:820px;top:200px;width:900px;height:640px;opacity:0"><div id="@k2" class="k-kb"><img src="assets/img/cuss_aerial.jpg" alt="" style="object-position:55% 50%"></div></div>
<div id="@f3" class="k-pframe cool" style="left:240px;top:170px;width:760px;height:700px;opacity:0"><div id="@k3" class="k-kb"><img src="assets/img/mohole_model.jpg" alt=""></div></div>
<div class="k-vignette"></div>
<div id="@lt" class="k-lt" style="opacity:0"><div class="bar" id="@bar"></div><div class="a">Project Mohole • USA</div><div class="b">Pacific Ocean, 1961</div></div>
<div id="@stamp" style="opacity:0">Cancelled • 1966</div>
""", js="""
KOLA.frameIn(tl, $("f1"), 0.1, $("sw1"));
KOLA.kenBurns(tl, $("k1"), 0, 4, { s1: 1.1 });
tl.set($("lt"), { opacity: 1 }, 0.5);
tl.fromTo($("bar"), { scaleY: 0 }, { scaleY: 1, duration: 0.5, ease: "expo.out" }, 0.5);
KOLA.textIn(tl, $("lt").querySelector(".a"), 0.6, "wipe", 0.7);
KOLA.textIn(tl, $("lt").querySelector(".b"), 0.9);
const t2 = S.c("plan", 2.4);
KOLA.frameIn(tl, $("f2"), t2);
KOLA.kenBurns(tl, $("k2"), t2, 3.5, { s1: 1.1 });
tl.to($("f1"), { opacity: 0.0, x: -60, duration: 0.8, ease: "power2.inOut" }, t2 + 0.4);
const t3 = S.c("model", t2 + 2.2);
KOLA.frameIn(tl, $("f3"), t3);
KOLA.kenBurns(tl, $("k3"), t3, 3, { s1: 1.08 });
tl.to($("f2"), { opacity: 0.25, duration: 0.6 }, t3 + 0.3);
KOLA.textOut(tl, $("lt"), S.c("c1966", 5.6) - 0.2);
tl.fromTo($("stamp"), { opacity: 0, scale: 1.25, rotation: -8, filter: "blur(8px)" }, { opacity: 1, scale: 1, rotation: -8, filter: "blur(0px)", duration: 0.7, ease: "expo.out" }, S.c("c1966", 5.6));
tl.to([$("f2"), $("f3")], { filter: "grayscale(1) brightness(0.6)", duration: 0.8 }, S.c("c1966", 5.6) + 0.2);
"""))

# 2.3 "अब Soviet Union की बारी थी।"
A(dict(id="s203", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="2.6" src="assets/clips/ai06_tower.mp4" muted playsinline></video>
<div id="@cold" class="k-fill" style="background:rgba(40,90,160,0.38);mix-blend-mode:color"></div>
<div id="@warm" class="k-fill" style="background:rgba(242,150,40,0.45);mix-blend-mode:color;opacity:0"></div>
<div class="k-vignette"></div>
<div id="@t" class="k-h gold" style="position:absolute;left:120px;top:860px;opacity:0">Now it was the USSR's turn</div>
""", js="""
tl.fromTo($("v"), { scale: 1.0 }, { scale: 1.08, duration: 2.8, ease: "sine.inOut" }, 0);
tl.to($("cold"), { opacity: 0, duration: 1.2, ease: "power2.inOut" }, 0.4);
tl.fromTo($("warm"), { opacity: 0 }, { opacity: 1, duration: 1.2, ease: "power2.inOut" }, 0.4);
KOLA.textIn(tl, $("t"), 0.35, "wipe", 0.7);
"""))

# 2.4 "Earth का centre हमसे 6,371 किलोमीटर नीचे है।"
A(dict(id="s204", css="""
#s204-earth { position:absolute; left:110px; top:90px; width:900px; height:900px; }
#s204-earth img { width:100%; height:100%; object-fit:contain; -webkit-mask-image:radial-gradient(circle closest-side, #000 97%, transparent 100%); mask-image:radial-gradient(circle closest-side, #000 97%, transparent 100%); }
""", html="""
<div class="k-bg-navy"></div><canvas id="@stars" class="k-canvas"></canvas>
<div id="@earth"><img src="assets/img/earth_cutaway.jpg" alt=""></div>
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
  <defs><filter id="@g" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <line id="@rad" x1="560" y1="185" x2="560" y2="185" stroke="#fff" stroke-width="4" stroke-dasharray="12 8" filter="url(#s204-g)"/>
  <circle id="@c" cx="560" cy="185" r="9" fill="#ffc857" filter="url(#s204-g)"/>
  <g id="@lab" font-family="Barlow Condensed" font-weight="700" font-size="30" letter-spacing="2" fill="#dfe6ee" opacity="0">
    <line x1="455" y1="330" x2="1060" y2="330" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/><text x="1075" y="340">CRUST</text>
    <line x1="600" y1="420" x2="1060" y2="420" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/><text x="1075" y="430">MANTLE</text>
    <line x1="590" y1="520" x2="1060" y2="520" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/><text x="1075" y="530">OUTER CORE</text>
    <line x1="580" y1="600" x2="1060" y2="600" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/><text x="1075" y="610">INNER CORE</text>
  </g>
</svg>
<div class="k-vignette"></div>
<div id="@stat" class="k-stat" style="left:1240px;top:690px;width:600px;opacity:0"><div class="n gold" id="@n">0 KM</div><div class="s">down to Earth's centre</div></div>
""", js="""
tl.fromTo($("earth"), { scale: 0.9, rotation: -4, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: 1.2, ease: "expo.out" }, 0);
tl.to($("earth"), { scale: 1.05, duration: S.dur, ease: "none" }, 1.2);
tl.fromTo($("lab"), { opacity: 0 }, { opacity: 1, duration: 0.6 }, 0.8);
const tn = S.c("num", 3.2);
tl.fromTo($("rad"), { attr: { y2: 185 } }, { attr: { y2: 560 }, duration: 1.4, ease: "power2.inOut" }, tn - 1.0);
tl.fromTo($("c"), { attr: { cy: 185 } }, { attr: { cy: 560 }, duration: 1.4, ease: "power2.inOut" }, tn - 1.0);
tl.fromTo($("stat"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, tn - 1.0);
KOLA.counter(tl, $("n"), 0, 6371, tn - 1.0, 1.4, (v) => KOLA.fmt(v) + " KM", "power2.inOut");
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("stars"), { count: 90, color: [220, 230, 255], rise: 0, drift: 2, size: [0.6, 1.8], alpha: 0.8 }));
"""))

# 2.5 "…Moon की surface के बारे में ज़्यादा पता था, अपने पैरों के 10 किलोमीटर नीचे के बारे में कम।"
A(dict(id="s205", css="""
#s205-moon { position:absolute; left:250px; top:240px; width:560px; height:560px; border-radius:50%;
  background: radial-gradient(circle at 38% 34%, #f4f1ea 0%, #cfcac0 35%, #8d887f 70%, #3b3935 100%);
  box-shadow: 0 0 80px rgba(220,230,255,0.25), inset -40px -50px 80px rgba(0,0,0,0.55); overflow:hidden; }
#s205-moon i { position:absolute; border-radius:50%; background: radial-gradient(circle at 40% 40%, rgba(0,0,0,0.22), rgba(255,255,255,0.08)); }
#s205-block { position:absolute; left:1110px; top:240px; width:560px; height:560px; border-radius:24px; overflow:hidden;
  background: linear-gradient(#1b1a1c, #0b0a0c); box-shadow: 0 0 0 1.5px rgba(242,179,61,0.4), 0 30px 80px rgba(0,0,0,0.7); }
#s205-qm { position:absolute; left:0; top:80px; width:560px; text-align:center; font-family:var(--display); font-size:360px; color:rgba(242,179,61,0.85);
  text-shadow:0 0 40px rgba(242,179,61,0.55); line-height:1; }
#s205-div { position:absolute; left:958px; top:200px; width:4px; height:640px; background:linear-gradient(transparent, rgba(255,255,255,0.7), transparent); box-shadow:0 0 14px rgba(255,255,255,0.4); }
""", html="""
<div class="k-bg-navy"></div><canvas id="@stars" class="k-canvas"></canvas>
<div id="@moon"><i style="left:120px;top:140px;width:90px;height:90px"></i><i style="left:300px;top:90px;width:60px;height:60px"></i><i style="left:330px;top:300px;width:130px;height:130px"></i><i style="left:150px;top:360px;width:70px;height:70px"></i><i style="left:420px;top:200px;width:40px;height:40px"></i></div>
<div id="@div"></div>
<div id="@block"><div class="k-grid" style="opacity:0.6"></div><div id="@qm">?</div></div>
<div class="k-vignette"></div>
<div id="@l1" class="k-label" style="position:absolute;left:250px;top:830px;width:560px;text-align:center;opacity:0">Moon • 384,400 km away</div>
<div id="@l2" class="k-label" style="position:absolute;left:1110px;top:830px;width:560px;text-align:center;opacity:0;color:#ffc857">10 km below us = unknown</div>
""", js="""
tl.fromTo($("moon"), { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.9, ease: "expo.out" }, 0.1);
tl.to($("moon"), { rotation: 6, duration: S.dur, ease: "none" }, 0);
KOLA.textIn(tl, $("l1"), S.c("moon", 2.2));
tl.fromTo($("div"), { scaleY: 0 }, { scaleY: 1, duration: 0.6, ease: "expo.out" }, 0.4);
const tb = S.c("ten", 4.6);
tl.fromTo($("block"), { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.9, ease: "expo.out" }, tb - 0.6);
tl.fromTo($("qm"), { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, tb);
KOLA.textIn(tl, $("l2"), tb + 0.3);
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("stars"), { count: 90, color: [220, 230, 255], rise: 0, drift: 2, size: [0.6, 1.8], alpha: 0.8 }));
"""))

# 2.6 "उनके पास सिर्फ़ theories थीं। Seismic waves से अंदाज़ा…"
A(dict(id="s206", html="""
<div class="k-bg-navy"></div>
<canvas id="@cv" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@t1" class="k-h" style="position:absolute;left:120px;top:100px;opacity:0">Only theories</div>
<div id="@t2" class="k-pill cyan" style="left:120px;top:200px;opacity:0">Seismic waves</div>
""", js="""
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
const layers = [[330, "#55606c"], [520, "#3f3b40"], [720, "#3a2722"], [900, "#5a2312"], [1080, "#7a2a10"]];
const src = { x: 360, y: 300 };
function draw(t) {
  ctx.clearRect(0, 0, 1920, 1080);
  let y0 = 300;
  for (const [y1, col] of layers) {
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, col); g.addColorStop(1, "#141014");
    ctx.fillStyle = g; ctx.globalAlpha = 0.85; ctx.beginPath(); ctx.moveTo(0, y0);
    for (let x = 0; x <= 1920; x += 40) ctx.lineTo(x, y0 + Math.sin(x * 0.004 + y0) * 14);
    ctx.lineTo(1920, y1); ctx.lineTo(0, y1); ctx.closePath(); ctx.fill();
    ctx.globalAlpha = 1; ctx.strokeStyle = "rgba(255,255,255,0.18)"; ctx.lineWidth = 2; ctx.beginPath();
    for (let x = 0; x <= 1920; x += 40) { const yy = y0 + Math.sin(x * 0.004 + y0) * 14; x ? ctx.lineTo(x, yy) : ctx.moveTo(x, yy); }
    ctx.stroke(); y0 = y1;
  }
  ctx.fillStyle = "#58d36a"; ctx.fillRect(0, 296, 1920, 4);
  // ray paths that bend at boundaries (refraction), drawn progressively
  const tt = Math.max(0, t - 0.8);
  for (let k = 0; k < 5; k++) {
    const ang = 0.35 + k * 0.17, prog = Math.min(1, tt / 3.2 - k * 0.08);
    if (prog <= 0) continue;
    const pts = [[src.x, src.y]]; let x = src.x, y = src.y, a = ang;
    for (const [yb] of layers) { const dy = yb - y; x += dy / Math.tan(a); y = yb; pts.push([x, y]); a = Math.max(0.12, a - 0.11); if (x > 1900) break; }
    let total = 0; for (let i = 1; i < pts.length; i++) total += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    let rem = total * prog;
    ctx.strokeStyle = "rgba(95,211,243,0.9)"; ctx.lineWidth = 3; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 14;
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length && rem > 0; i++) {
      const L = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); const f = Math.min(1, rem / L);
      ctx.lineTo(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f); rem -= L;
    }
    ctx.stroke(); ctx.shadowBlur = 0;
  }
  // wave rings from the source
  for (let r = 0; r < 4; r++) {
    const rad = ((t * 160 + r * 120) % 480);
    ctx.strokeStyle = `rgba(95,211,243,${0.5 * (1 - rad / 480)})`; ctx.lineWidth = 2; ctx.beginPath();
    ctx.arc(src.x, src.y, rad, 0.1, Math.PI - 0.1); ctx.stroke();
  }
  ctx.fillStyle = "#fff"; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 20; ctx.beginPath(); ctx.arc(src.x, src.y, 10, 0, 6.28); ctx.fill(); ctx.shadowBlur = 0;
}
KOLA.drive(tl, S.dur + 0.5, draw);
KOLA.textIn(tl, $("t1"), 0.2, "wipe", 0.7);
KOLA.textIn(tl, $("t2"), S.c("seismic", 1.6));
"""))

# 2.7 "Plan simple था। सीधा नीचे खोदो… Target? 15,000 मीटर।"
A(dict(id="s207", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.4"></div>
<canvas id="@dust" class="k-canvas"></canvas>
<div id="@dc" class="k-fill"></div>
<div class="k-vignette"></div>
<div id="@t1" class="k-h" style="position:absolute;left:860px;top:300px;opacity:0">Dig straight down</div>
<div id="@t2" class="k-sub" style="position:absolute;left:860px;top:400px;opacity:0">…and see what is really there</div>
<div id="@tg" class="k-pill" style="left:860px;top:640px;opacity:0">Target 15,000 m</div>
""", js="""
const dc = KOLA.depthColumn($("dc"), { maxKm: 16, tickStep: 3 });
KOLA.textIn(tl, $("t1"), S.c("dig", 1.1), "wipe", 0.7);
KOLA.textIn(tl, $("t2"), S.c("see", 2.4));
dc.showArrows(tl, S.c("dig", 1.1));
dc.goTo(tl, 4, S.c("dig", 1.1), 3.2, "power1.inOut");
const tt = S.c("target", 4.6);
const mk = dc.marker(15, "#ffc857", true, "15,000 m", "right");
tl.fromTo(mk, { opacity: 0 }, { opacity: 1, duration: 0.6 }, tt);
KOLA.textOut(tl, [$("t1"), $("t2")], tt - 0.3);
KOLA.textIn(tl, $("tg"), tt + 0.1);
tl.to($("tg"), { y: -260, duration: 0.01 }, 0);
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("dust"), { count: 45, color: [190, 215, 255], rise: 10, alpha: 0.35 }));
"""))

# 2.8 "24 May 1970 को, Arctic की ठंड में, पहली बार drill… Earth ने उनकी एक-एक theory तोड़ दी।"
A(dict(id="s208", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="2.8" src="assets/clips/ai05_crew.mp4" muted playsinline></video>
<div id="@ph" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/tower_1974.jpg" alt=""></div>
  <div id="@f" class="k-pframe" style="left:260px;top:120px;width:1400px;height:780px"><div id="@k" class="k-kb"><img src="assets/img/tower_1974.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
</div>
<div id="@end" class="k-fill" style="opacity:0"><video id="@v2" class="clip k-media" data-start="5.2" data-hf-media-start-basis="local" data-duration="3" src="assets/clips/ai03_crust.mp4" muted playsinline></video><video id="@v3" class="clip k-media" data-start="8.2" data-hf-media-start-basis="local" data-duration="2.2" src="assets/clips/ai03_crust_glow.mp4" muted playsinline></video><div class="k-fill" style="background:rgba(5,8,15,0.45)"></div></div>
<canvas id="@snow" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y">24 MAY 1970</div></div>
<div id="@theory" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:470px;opacity:0;font-size:84px">Earth broke every theory</div>
""", js="""
tl.fromTo($("v"), { scale: 1 }, { scale: 1.08, duration: 3, ease: "sine.inOut" }, 0);
tl.fromTo($("tp"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: "expo.out" }, 0.2);
const tph = 2.6;
KOLA.show(tl, $("ph"), tph, { dur: 0.4 });
KOLA.frameIn(tl, $("f"), tph, $("sw"));
KOLA.kenBurns(tl, $("k"), tph, 3.2, { s1: 1.1 });
KOLA.textOut(tl, $("tp"), 5.0);
KOLA.show(tl, $("end"), 5.2, { zoom: true });
KOLA.question(tl, $("theory"), S.c("theory", 7.8), 2);
KOLA.drive(tl, S.dur + 0.5, KOLA.snow($("snow"), { count: 100, alpha: 0.5 }));
"""))
