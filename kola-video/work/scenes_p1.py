# PART 1 — HOOK.  "@" in html becomes "<sceneid>-" (unique ids).
SCENES = []
A = SCENES.append

# 1.1  "रूस के एक वीरान कोने में…"  AI_01 drone + ruins PhotoFrame + LabelPill
A(dict(id="s101", html="""
<div id="@vw" class="k-fill"><video id="@v1" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai01_tundra.mp4" muted playsinline></video></div>
<div id="@ph" class="k-fill" style="opacity:0">
  <div id="@bgk" class="k-kb"><img src="assets/img/bg/ruins_close.jpg" alt=""></div>
  <div id="@fr" class="k-pframe" style="left:310px;top:150px;width:1300px;height:780px"><div id="@kb" class="k-kb"><img src="assets/img/ruins_close.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
</div>
<canvas id="@snow" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@pill" class="k-pill" style="left:120px;top:110px;opacity:0">Russia • Arctic Circle</div>
""", js="""
tl.fromTo($("vw"), { scale: 1.0 }, { scale: 1.12, duration: 3.2, ease: "sine.inOut" }, 0);
KOLA.textIn(tl, $("pill"), S.c("pill", 0.5));
KOLA.show(tl, $("ph"), 2.75, { dur: 0.35 });
KOLA.frameIn(tl, $("fr"), 2.8, $("sw"));
KOLA.kenBurns(tl, $("kb"), 2.8, 3);
KOLA.kenBurns(tl, $("bgk"), 2.8, 3, { s1: 1.12 });
KOLA.drive(tl, S.dur + 0.5, KOLA.snow($("snow"), { count: 110 }));
"""))

# 1.2  "…ढक्कन पड़ा है। Size? बस 23 सेंटीमीटर। एक प्लेट जितना।"
A(dict(id="s102", css="""
#s102-ruler { position:absolute; left:0; top:0; }
""", html="""
<div id="@vw" class="k-fill"><video id="@v1" class="clip k-media" data-start="0" data-duration="2.6" src="assets/clips/ai02_cap.mp4" muted playsinline></video></div>
<div id="@ph" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/cap_water.jpg" alt=""></div>
  <div id="@fr" class="k-pframe" style="left:160px;top:130px;width:1020px;height:820px"><div id="@kb" class="k-kb"><img src="assets/img/cap_water.jpg" alt="" style="object-position:50% 50%"></div><div id="@sw" class="k-sweep"></div></div>
  <svg id="@ruler" width="1920" height="1080" viewBox="0 0 1920 1080">
    <defs><filter id="@gl" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
    <g id="@rl" filter="url(#s102-gl)">
      <line id="@line" x1="440" y1="588" x2="890" y2="588" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
      <line id="@e1" x1="440" y1="564" x2="440" y2="612" stroke="#fff" stroke-width="4"/>
      <line id="@e2" x1="890" y1="564" x2="890" y2="612" stroke="#fff" stroke-width="4"/>
    </g>
  </svg>
</div>
<div class="k-vignette"></div>
<div id="@stat" class="k-stat" style="left:1240px;top:390px;width:560px;opacity:0"><div class="n gold">23 CM</div><div class="s">about the size of a plate</div></div>
""", js="""
tl.fromTo($("vw"), { scale: 1.0 }, { scale: 1.1, duration: 2.8, ease: "sine.inOut" }, 0);
const tp = S.c("photo", 2.4);
KOLA.show(tl, $("ph"), tp, { dur: 0.4 });
KOLA.frameIn(tl, $("fr"), tp, $("sw"));
KOLA.kenBurns(tl, $("kb"), tp, S.dur - tp + 0.6, { s0: 1.0, s1: 1.04, x1: 0, y1: 0 });
const t23 = S.c("n23", tp + 0.6);
tl.fromTo($("line"), { attr: { x2: 440 } }, { attr: { x2: 890 }, duration: 0.7, ease: "power3.inOut" }, t23 - 0.4);
tl.fromTo([$("e1"), $("e2")], { opacity: 0 }, { opacity: 1, duration: 0.3, stagger: 0.35 }, t23 - 0.45);
KOLA.textIn(tl, $("stat"), t23);
"""))

# 1.3  "लेकिन इस ढक्कन के नीचे… 12,262 मीटर गहरा… Earth का सबसे गहरा point।"
A(dict(id="s103", css="""
#s103-big { position:absolute; left:0; width:1920px; top:380px; text-align:center; }
""", html="""
<div id="@capz" class="k-fill"><div id="@capk" class="k-kb"><img src="assets/img/cap_water.jpg" alt=""></div></div>
<div id="@vw" class="k-fill" style="opacity:0"><video id="@v1" class="clip k-media" data-start="0.45" data-hf-media-start-basis="local" data-duration="2.55" src="assets/clips/ai04_descend.mp4" muted playsinline></video></div>
<div id="@col" class="k-fill" style="opacity:0">
  <div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.5"></div>
  <canvas id="@dust" class="k-canvas"></canvas>
  <div id="@dc" class="k-fill"></div>
</div>
<div class="k-vignette"></div>
<div id="@big" class="k-stat"><div class="n gold" id="@num">0 m</div></div>
<div id="@deep" class="k-h gold" style="left:720px;top:640px;position:absolute;opacity:0;font-size:64px">Deepest point ever made by humans</div>
""", js="""
// dive through the cap
tl.fromTo($("capk"), { scale: 1.1 }, { scale: 5.5, duration: 0.75, ease: "power3.in" }, 0);
tl.fromTo($("capz"), { filter: "blur(0px)" }, { filter: "blur(18px)", duration: 0.7, ease: "power3.in" }, 0);
tl.to($("capz"), { opacity: 0, duration: 0.25 }, 0.55);
tl.fromTo($("vw"), { opacity: 0, scale: 1.25, filter: "blur(16px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, 0.45);
// counter races to 12,262 exactly on the spoken number
const tn = S.c("num", 2.4);
tl.fromTo($("big"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.6);
KOLA.counter(tl, $("num"), 0, 12262, 0.7, tn - 0.7, (v) => KOLA.fmt(v) + " m", "power2.in");
tl.fromTo($("big"), { scale: 1 }, { scale: 1.12, duration: 0.35, ease: "expo.out" }, tn);
// depth column takes over
const tc = Math.max(tn + 0.5, 3.0);
KOLA.show(tl, $("col"), tc, { dur: 0.6 });
const dc = KOLA.depthColumn($("dc"), {});
dc.set(0);
dc.goTo(tl, 12.262, tc, 1.2, "power3.out");
dc.showLabel(tl, tc + 1.1);
tl.to($("big"), { x: 260, y: -120, scale: 0.95, duration: 0.9, ease: "power3.inOut" }, tc);
KOLA.textIn(tl, $("deep"), S.c("deepest", tc + 1.6), "wipe", 0.9);
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("dust"), { count: 50, color: [190, 215, 255], rise: 10, alpha: 0.4 }));
"""))

# 1.4  "कितना गहरा? Mount Everest को उल्टा करके…3 किलोमीटर से ज़्यादा ख़ाली जगह"
A(dict(id="s104", css="""
#s104-rock { position:absolute; left:0; top:200px; width:1920px; height:880px;
  background: linear-gradient(#4a4f57 0%, #383b42 30%, #2a2729 60%, #2a1c17 82%, #5a2310 100%); }
#s104-shaft { position:absolute; left:700px; top:200px; width:520px; height:820px; background: linear-gradient(#0a0d14, #07090e);
  box-shadow: inset 0 0 40px rgba(0,0,0,0.9), 0 0 0 2px rgba(255,255,255,0.12); }
#s104-ever { position:absolute; left:700px; top:200px; width:520px; height:526px; transform-origin: 50% 0%; }
#s104-ever img { width:100%; height:100%; object-fit: fill; transform: scaleY(-1); filter: drop-shadow(0 0 18px rgba(255,255,255,0.25)); }
#s104-gap { position:absolute; left:700px; top:726px; width:520px; height:202px; opacity:0;
  background: linear-gradient(rgba(95,211,243,0.12), rgba(95,211,243,0.35)); box-shadow: 0 0 40px rgba(95,211,243,0.45), inset 0 0 30px rgba(95,211,243,0.5);
  border-top: 2px dashed rgba(95,211,243,0.9); border-bottom: 2px solid rgba(242,179,61,0.9); }
#s104-ground { position:absolute; left:0; top:197px; width:1920px; height:5px; background:#58d36a; box-shadow:0 0 16px #58d36a; }
""", html="""
<div class="k-bg-navy"></div>
<div id="@rock"></div>
<div class="k-grid" style="opacity:0.35"></div>
<div id="@shaft"></div>
<div id="@ground"></div>
<div id="@ticks" class="k-fill"></div>
<div id="@ever"><img src="assets/img/everest_cut.png" alt=""></div>
<div id="@gap"></div>
<div class="k-vignette"></div>
<div id="@q" class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:470px;opacity:0;font-size:84px">How deep?</div>
<div id="@le" class="k-label" style="position:absolute;left:1260px;top:700px;opacity:0;color:#b9c2cc">Everest  8,849 m</div>
<div id="@lk" class="k-label" style="position:absolute;left:1260px;top:906px;opacity:0;color:#ffc857">Kola  12,262 m</div>
<div id="@empty" class="k-pill cyan" style="left:1260px;top:790px;opacity:0">+3 km still empty</div>
""", js="""
// depth ticks (scale: 820 px = 12.262 km incl. a little margin -> 0.0665 km/px)
const ppk = 728 / 12.262;   // 12,262 m lands at y = 928
const tk = $("ticks");
for (let km = 0; km <= 12; km += 2) {
  const y = 200 + km * ppk;
  const d = document.createElement("div");
  d.style.cssText = `position:absolute;left:560px;top:${y - 16}px;width:120px;text-align:right;font:600 30px 'Barlow Condensed';color:#c9d3df;letter-spacing:1px`;
  d.textContent = km + " km";
  const l = document.createElement("div");
  l.style.cssText = `position:absolute;left:688px;top:${y}px;width:12px;height:2px;background:rgba(255,255,255,0.7)`;
  tk.appendChild(d); tk.appendChild(l);
}
const tq = 0.15;
KOLA.question(tl, $("q"), tq, 1.0);
KOLA.textOut(tl, $("q"), S.c("everest", 1.5) - 0.3);
tl.fromTo([$("rock"), $("shaft"), $("ticks"), $("ground")], { opacity: 0 }, { opacity: 1, duration: 0.6 }, 0.2);
tl.set([$("rock"), $("shaft"), $("ticks"), $("ground")], { opacity: 0.25 }, 0.21);
tl.to([$("rock"), $("shaft"), $("ticks"), $("ground")], { opacity: 1, duration: 0.6 }, S.c("everest", 1.5) - 0.3);
// Everest appears upright above the ground (flipped about its top edge), then turns over into the hole
const te = S.c("everest", 1.5);
const h = 8.849 * ppk;
tl.set($("ever"), { height: h }, 0);
tl.fromTo($("ever"), { opacity: 0, scaleY: -0.55, scaleX: 0.75 }, { opacity: 1, duration: 0.6, ease: "power2.out" }, te);
tl.to($("ever"), { scaleY: 1, scaleX: 1, duration: 1.4, ease: "power3.inOut" }, S.c("ulta", te + 1.0));
KOLA.textIn(tl, $("le"), S.c("ulta", te + 1.0) + 1.3);
tl.set($("le"), { top: 200 + h - 22 }, 0);
// remaining gap glows cyan
const tg = S.c("empty", te + 3);
tl.set($("gap"), { top: 200 + h, height: (12.262 - 8.849) * ppk }, 0);
tl.fromTo($("gap"), { opacity: 0 }, { opacity: 1, duration: 0.8, ease: "power2.out" }, tg - 0.4);
KOLA.textIn(tl, $("empty"), tg);
tl.set($("empty"), { top: 200 + h + ((12.262 - 8.849) * ppk) / 2 - 34 }, 0);
KOLA.textIn(tl, $("lk"), tg + 0.5);
tl.set($("lk"), { top: 200 + 12.262 * ppk + 6 }, 0);
"""))

# 1.5  "और सबसे अजीब बात? 19 साल लगे… सब कुछ रोक दिया। Machines छोड़ दीं। Building को खंडहर…"
A(dict(id="s105", html="""
<div class="k-bg-navy"></div>
<div id="@k0" class="k-kb" style="opacity:0.35"><img src="assets/img/bg/tower_1974.jpg" alt=""></div>
<canvas id="@dust" class="k-canvas"></canvas>
<div id="@yrs" class="k-stat" style="left:0;width:1920px;top:330px;opacity:0"><div class="n gold">19 YEARS</div><div class="s">1970 → 1989</div></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y" id="@yr">1970</div></div>
<div id="@b1" class="k-fill" style="opacity:0">
  <div class="k-kb"><img src="assets/img/bg/building_yellow.jpg" alt=""></div>
  <div id="@f1" class="k-pframe" style="left:260px;top:140px;width:1400px;height:800px"><div id="@k1" class="k-kb"><img src="assets/img/building_yellow.jpg" alt="" style="filter:saturate(0.55) brightness(0.8)"></div></div>
</div>
<div id="@b2" class="k-fill" style="opacity:0">
  <div id="@k2" class="k-kb"><img src="assets/img/ruins_wide.jpg" alt="" style="filter:saturate(0.6) brightness(0.62) contrast(1.1)"></div>
</div>
<canvas id="@snow" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@stop" class="k-pill red" style="left:120px;top:110px;opacity:0">Drilling stopped</div>
""", js="""
const t19 = S.c("n19", 2.5);
KOLA.kenBurns(tl, $("k0"), 0, 5, { s1: 1.12 });
tl.fromTo($("tp"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: "expo.out" }, 0.3);
const yr = { v: 1970 };
tl.fromTo(yr, { v: 1970 }, { v: 1989, duration: Math.max(1, t19 - 0.4), ease: "power2.inOut", onUpdate: () => { $("yr").textContent = Math.round(yr.v); } }, 0.4);
KOLA.textIn(tl, $("yrs"), t19);
const ts = S.c("stop", 4.3);
KOLA.textOut(tl, [$("yrs"), $("tp")], ts - 0.3);
KOLA.show(tl, $("b1"), ts, { zoom: true });
KOLA.frameIn(tl, $("f1"), ts);
KOLA.kenBurns(tl, $("k1"), ts, 3.5, { s1: 1.1 });
KOLA.textIn(tl, $("stop"), ts + 0.4);
const tr = S.c("ruins", ts + 3);
KOLA.show(tl, $("b2"), tr, { dur: 0.7 });
KOLA.kenBurns(tl, $("k2"), tr, S.dur - tr + 0.6, { s1: 1.1, x1: -40 });
KOLA.textOut(tl, $("stop"), tr);
const drawD = KOLA.particles($("dust"), { count: 40, color: [255, 200, 120], rise: 12, alpha: 0.35 });
const drawS = KOLA.snow($("snow"), { count: 90, alpha: 0.45 });
KOLA.drive(tl, S.dur + 0.5, (t) => { drawD(t); drawS(t); });
"""))

# 1.6  "…weld करके हमेशा के लिए seal कर दिया।"
A(dict(id="s106", css="""
#s106-glow { position:absolute; left:0; top:0; }
""", html="""
<div id="@k" class="k-kb"><img src="assets/img/cap_debris.jpg" alt="" style="filter:brightness(0.75) contrast(1.1)"></div>
<svg id="@glow" width="1920" height="1080" viewBox="0 0 1920 1080">
  <defs><filter id="@bl" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <ellipse id="@ring" cx="660" cy="810" rx="190" ry="150" fill="none" stroke="#ff8a2f" stroke-width="7" filter="url(#s106-bl)" stroke-dasharray="1200" stroke-dashoffset="1200" opacity="0.95"/>
  <circle id="@spark" cx="660" cy="660" r="9" fill="#fff6d8" filter="url(#s106-bl)" opacity="0"/>
</svg>
<div class="k-vignette"></div>
<div id="@t" class="k-h" style="position:absolute;left:1080px;top:300px;opacity:0">Sealed forever</div>
""", js="""
// cap_debris is cropped to the cap: keep it in frame while pushing in
tl.fromTo($("k"), { scale: 1.05, x: 0, y: 0 }, { scale: 1.22, x: 120, y: -90, duration: S.dur + 0.6, ease: "sine.inOut" }, 0);
const tw = S.c("weld", 0.6);
const ring = $("ring");
const len = 1080;
tl.fromTo(ring, { attr: { "stroke-dashoffset": len } }, { attr: { "stroke-dashoffset": 0 }, duration: 1.6, ease: "power1.inOut" }, tw);
tl.fromTo($("spark"), { opacity: 0 }, { opacity: 1, duration: 0.1 }, tw);
const sp = { a: 0 };
tl.fromTo(sp, { a: 0 }, { a: 1, duration: 1.6, ease: "power1.inOut", onUpdate: () => {
  const ang = -Math.PI / 2 + sp.a * Math.PI * 2;
  $("spark").setAttribute("cx", 660 + 190 * Math.cos(ang)); $("spark").setAttribute("cy", 810 + 150 * Math.sin(ang));
} }, tw);
tl.to($("spark"), { opacity: 0, duration: 0.3 }, tw + 1.6);
tl.to(ring, { opacity: 0.0, attr: { stroke: "#5a2a14" }, duration: 1.2, ease: "power2.inOut" }, tw + 1.8);
KOLA.textIn(tl, $("t"), S.c("seal", tw + 1.0), "wipe", 0.8);
"""))

# 1.7  "क्यों? नीचे ऐसा क्या मिला…"
A(dict(id="s107", html="""
<div id="@bgw" class="k-fill"><div class="k-kb"><img src="assets/img/bg/cap_water.jpg" alt="" style="filter:brightness(0.6)"></div></div>
<div class="k-bg-navy" style="opacity:0.7"></div>
<canvas id="@dust" class="k-canvas"></canvas>
<div class="k-vignette" style="background:radial-gradient(ellipse at 50% 50%, transparent 30%, rgba(0,0,0,0.92) 100%)"></div>
<div id="@why" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:380px;opacity:0;font-size:96px">Why?</div>
<div id="@q" class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:520px;opacity:0;font-size:80px">What did they find?</div>
""", js="""
tl.fromTo($("bgw"), { scale: 1 }, { scale: 1.12, duration: S.dur + 0.5, ease: "none" }, 0);
KOLA.question(tl, $("why"), 0.05, 1.2);
KOLA.question(tl, $("q"), S.c("find", 1.2), 3);
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("dust"), { count: 40, color: [255, 210, 140], rise: 8, alpha: 0.35 }));
"""))

# 1.8  "ये जगह है Kola Peninsula… Arctic Circle… Norway border… SG-3।"
A(dict(id="s108", html="""
<div style="position:absolute;inset:0;background:#03060c"></div>
<div id="@map" class="k-fill" data-layout-allow-overflow></div>
<div class="k-vignette"></div>
<div id="@lt" class="k-lt" style="opacity:0"><div class="bar" id="@bar"></div><div class="a">Kola Superdeep Borehole</div><div class="b">Pechengsky District, Murmansk, Russia</div></div>
<div id="@ac" class="k-label" style="position:absolute;left:1240px;top:220px;opacity:0;color:#8fe3ff">Arctic Circle</div>
""", js="""
const m = KOLA.map($("map"), {
  lon: 10, lat: 25, scale: 430,
  labels: [
    { text: "NORWAY", at: [13.5, 65.5] }, { text: "SWEDEN", at: [16, 62.5] }, { text: "FINLAND", at: [26.5, 63.2] },
    { text: "RUSSIA", at: [37, 64.5] }, { text: "SG-3", at: [30.6, 69.9], size: 34 },
  ],
});
// globe -> Europe -> Scandinavia/Russia -> Kola
m.to(tl, { lon: 20, lat: 55, scale: 1100 }, 0.2, 2.2, "power2.inOut");
m.to(tl, { lon: 28, lat: 66.5, scale: 3600 }, 2.4, 2.4, "power2.inOut");
m.to(tl, { lon: 31, lat: 68.8, scale: 9000 }, S.c("arctic", 4.0) + 1.6, 2.6, "power2.inOut");
tl.fromTo(m.gArctic, { opacity: 0 }, { opacity: 1, duration: 0.6 }, S.c("arctic", 4.0));
KOLA.textIn(tl, $("ac"), S.c("arctic", 4.0) + 0.2);
KOLA.textOut(tl, $("ac"), S.c("norway", 5.6) + 1.5);
tl.fromTo(m.gNor, { opacity: 0 }, { opacity: 1, duration: 0.6 }, S.c("norway", 5.6));
[0, 1, 2, 3].forEach((i, k) => m.showLabel(tl, i, 2.6 + k * 0.15));
tl.to(m.labels.slice(0, 4).map((l) => l.g), { opacity: 0, duration: 0.4 }, S.c("sg3", 7.5) - 0.4);
m.pin(tl, S.c("norway", 5.6) + 1.0, 4);
m.showLabel(tl, 4, S.c("sg3", 7.5));
tl.fromTo($("lt"), { opacity: 0 }, { opacity: 1, duration: 0.01 }, S.c("sg3", 7.5) + 0.6);
tl.fromTo($("bar"), { scaleY: 0 }, { scaleY: 1, duration: 0.5, ease: "expo.out" }, S.c("sg3", 7.5) + 0.6);
KOLA.textIn(tl, $("lt").querySelector(".a"), S.c("sg3", 7.5) + 0.75, "wipe", 0.7);
KOLA.textIn(tl, $("lt").querySelector(".b"), S.c("sg3", 7.5) + 1.05, "blur");
"""))
