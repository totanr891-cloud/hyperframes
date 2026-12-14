# PART 5 — HEAT & THE END
SCENES = []
A = SCENES.append

# 5.1 "वो चीज़ थी… गर्मी।"
A(dict(id="s501", html="""
<div class="k-bg-ember"></div><div class="k-grid" style="opacity:0.5"></div>
<canvas id="@emb" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@heat" class="k-h ember" style="position:absolute;left:0;width:1920px;text-align:center;top:440px;opacity:0;font-size:150px;letter-spacing:0.2em">Heat</div>
""", js="""
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("emb"), { count: 110, color: [255, 140, 60], rise: 55, drift: 24, size: [1, 3.6], alpha: 0.9 }));
const th = S.c("heat", 1.5);
tl.fromTo($("heat"), { opacity: 0, scale: 0.86, filter: "blur(20px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 1.0, ease: "expo.out" }, th);
tl.to($("heat"), { scale: 1.05, duration: 2, ease: "none" }, th + 1);
"""))

# 5.2 "अंदाज़ा था… 100 डिग्री… असल में मिला? 180 डिग्री… लगभग double।"
A(dict(id="s502", html="""
<div class="k-bg-ember"></div><div class="k-grid" style="opacity:0.45"></div>
<canvas id="@emb" class="k-canvas"></canvas>
<div id="@dc" class="k-fill"></div>
<div id="@g" class="k-fill"></div>
<div class="k-vignette"></div>
<div class="k-label" style="position:absolute;left:1180px;top:150px;width:260px;text-align:center;color:#ffd2b0">Temperature</div>
<div id="@exp" class="k-label" style="position:absolute;left:870px;top:0;opacity:0;color:#5fd3f3">Expected 100 °C</div>
<div id="@stat" class="k-stat" style="left:1450px;top:280px;width:420px;opacity:0"><div class="n hot" id="@n">100 °C</div><div class="s" id="@sub">at 12 km</div></div>
""", js="""
const dc = KOLA.depthColumn($("dc"), {});
dc.set(12.0); dc.showLabel(tl, 0.1);
tl.to(dc.heat, { attr: { fill: "rgba(255,110,40,0.35)" }, duration: 3 }, 0.5);
const g = KOLA.gauge($("g"), { x: 1250, y: 210, w: 120, h: 700 });
const v = (c) => c / 200;   // gauge scale 0..200 °C
const yExp = g.yAt(v(100));
const mark = KOLA.svg("g", { opacity: 0 }, g.svg);
KOLA.svg("line", { x1: 1230, y1: yExp, x2: 1390, y2: yExp, stroke: "#5fd3f3", "stroke-width": 4, "stroke-dasharray": "12 8" }, mark);
tl.set($("exp"), { top: yExp - 22 }, 0);
const te = S.c("n100", 3.6);
g.fillTo(tl, v(100), te - 1.4, 1.4, "power2.inOut");
tl.fromTo(mark, { opacity: 0 }, { opacity: 1, duration: 0.4 }, te);
KOLA.textIn(tl, $("exp"), te);
tl.fromTo($("stat"), { opacity: 0 }, { opacity: 1, duration: 0.4 }, te);
const t180 = S.c("n180", 8.6);
const p = { c: 100 };
g.fillTo(tl, v(180), t180 - 1.2, 1.2, "power3.inOut");
tl.fromTo(p, { c: 100 }, { c: 180, duration: 1.2, ease: "power3.inOut", onUpdate: () => { $("n").textContent = Math.round(p.c) + " °C"; } }, t180 - 1.2);
tl.fromTo($("stat"), { scale: 1 }, { scale: 1.12, duration: 0.4, ease: "expo.out" }, t180);
const td = S.c("double", 10.9);
tl.to($("sub"), { opacity: 0, duration: 0.2 }, td - 0.2);
KOLA.drive(tl, S.dur + 0.5, (t) => { $("sub").textContent = t >= td - 0.05 ? "almost double" : "at 12 km"; });
tl.to($("sub"), { opacity: 1, color: "#ffc857", duration: 0.4 }, td);
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("emb"), { count: 70, color: [255, 140, 60], rise: 40, alpha: 0.7 }));
"""))

# 5.3 "इस गर्मी में चट्टान… plastic की तरह नरम… hole की दीवारें… अंदर खिसकने लगतीं। Hole ख़ुद को बंद करने लगता।"
A(dict(id="s503", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai04_hot.mp4" muted playsinline></video>
<div id="@gfx" class="k-fill" style="opacity:0">
  <div class="k-bg-ember"></div>
  <canvas id="@cv" class="k-canvas"></canvas>
</div>
<div class="k-vignette"></div>
<div id="@t" class="k-h ember" style="position:absolute;left:120px;top:110px;opacity:0;font-size:68px">Rock flows like plastic</div>
<div id="@t2" class="k-sub" style="position:absolute;left:120px;top:200px;opacity:0">the hole starts closing itself</div>
""", js="""
tl.fromTo($("v"), { scale: 1 }, { scale: 1.12, duration: 3, ease: "sine.inOut" }, 0);
KOLA.textIn(tl, $("t"), S.c("plastic", 2.7), "wipe", 0.7);
const tg = 2.9;
KOLA.show(tl, $("gfx"), tg, { dur: 0.5 });
const st = { close: 0 };
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
KOLA.drive(tl, S.dur + 0.5, (t) => {
  ctx.clearRect(0, 0, 1920, 1080);
  const cx = 1160, top = 120, bot = 1000, w0 = 150;
  for (const side of [-1, 1]) {
    const g = ctx.createLinearGradient(cx + side * 700, 0, cx, 0);
    g.addColorStop(0, "#2a140c"); g.addColorStop(0.6, "#7a2a10"); g.addColorStop(1, "#ff7a2f");
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(cx + side * 760, top); ctx.lineTo(cx + side * w0, top);
    for (let y = top; y <= bot; y += 10) {
      const k = Math.sin(((y - top) / (bot - top)) * Math.PI);
      const bulge = st.close * 120 * k * (0.85 + 0.15 * Math.sin(y * 0.03 + t * 1.5));
      ctx.lineTo(cx + side * (w0 - bulge), y);
    }
    ctx.lineTo(cx + side * 760, bot); ctx.closePath(); ctx.fill();
    // glowing wall edge
    ctx.strokeStyle = "rgba(255,170,90,0.9)"; ctx.lineWidth = 4; ctx.shadowColor = "#ff7a2f"; ctx.shadowBlur = 24;
    ctx.beginPath();
    for (let y = top; y <= bot; y += 10) {
      const k = Math.sin(((y - top) / (bot - top)) * Math.PI);
      const bulge = st.close * 120 * k * (0.85 + 0.15 * Math.sin(y * 0.03 + t * 1.5));
      y === top ? ctx.moveTo(cx + side * (w0 - bulge), y) : ctx.lineTo(cx + side * (w0 - bulge), y);
    }
    ctx.stroke(); ctx.shadowBlur = 0;
  }
  // inward arrows
  ctx.strokeStyle = `rgba(255,220,180,${st.close > 0 ? 0.9 : 0})`; ctx.lineWidth = 4;
  for (const side of [-1, 1]) for (const y of [360, 560, 760]) {
    const x = cx + side * (330 - st.close * 60);
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - side * 70, y); ctx.moveTo(x - side * 50, y - 16); ctx.lineTo(x - side * 72, y); ctx.lineTo(x - side * 50, y + 16); ctx.stroke();
  }
});
tl.fromTo(st, { close: 0 }, { close: 1, duration: 4.5, ease: "power1.inOut" }, S.c("walls", 7.3) - 0.6);
KOLA.textIn(tl, $("t2"), S.c("closing", 10.8));
"""))

# 5.4 "फिर भी, 1989 में… 12,262 मीटर। इंसान की बनाई हुई सबसे गहरी जगह। आज तक।"
A(dict(id="s504", html="""
<div class="k-bg-navy"></div>
<div id="@warm" class="k-fill" style="background:radial-gradient(70% 70% at 30% 85%, rgba(242,179,61,0.25), transparent)"></div>
<div class="k-grid" style="opacity:0.35"></div>
<canvas id="@dust" class="k-canvas"></canvas>
<div id="@dc" class="k-fill"></div>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y">1989</div></div>
<div id="@stat" class="k-stat" style="left:760px;top:360px;width:1000px;opacity:0;overflow:hidden;padding:10px"><div class="n gold" id="@n">12,000 m</div><div class="s">deepest point made by humans • still today</div><div id="@sw" class="k-sweep"></div></div>
""", js="""
const dc = KOLA.depthColumn($("dc"), {});
dc.set(12.0); dc.showLabel(tl, 0);
tl.fromTo($("tp"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, S.c("y1989", 0.7));
const tn = S.c("num", 3.7);
dc.goTo(tl, 12.262, tn - 1.2, 1.4, "power2.inOut");
tl.fromTo($("stat"), { opacity: 0 }, { opacity: 1, duration: 0.4 }, tn - 1.2);
KOLA.counter(tl, $("n"), 12000, 12262, tn - 1.2, 1.4, (v) => KOLA.fmt(v) + " m", "power2.inOut");
tl.fromTo(dc.dot, { attr: { r: 11 } }, { attr: { r: 20 }, duration: 0.6, ease: "expo.out" }, tn + 0.2);
tl.fromTo($("sw"), { x: "-150%" }, { x: "500%", duration: 1.4, ease: "power2.inOut" }, tn + 0.3);
tl.fromTo($("warm"), { opacity: 0 }, { opacity: 1, duration: 1.2 }, tn);
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("dust"), { count: 50, color: [255, 210, 140], rise: 14, alpha: 0.45 }));
"""))

# 5.5 "लेकिन 15,000 मीटर? वहाँ गर्मी और भी ज़्यादा होती। Machines जवाब दे रही थीं।"
A(dict(id="s505", html="""
<div class="k-bg-ember"></div><div class="k-grid" style="opacity:0.35"></div>
<div id="@warn" class="k-fill" style="opacity:0;background:radial-gradient(80% 70% at 70% 60%, rgba(232,69,44,0.35), transparent 70%)"></div>
<div id="@dc" class="k-fill"></div>
<div id="@g" class="k-fill"></div>
<div class="k-vignette"></div>
<div id="@q" class="k-h" style="position:absolute;left:760px;top:250px;opacity:0">15,000 m?</div>
<div id="@m" class="k-pill red" style="left:760px;top:380px;opacity:0">Machines were failing</div>
""", js="""
const dc = KOLA.depthColumn($("dc"), { maxKm: 16, tickStep: 3 });
dc.set(12.262);
const mk = dc.marker(15, "#ffc857", true, "", "right");
tl.fromTo(mk, { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.2);
KOLA.textIn(tl, $("q"), S.c("q15", 0.6));
// target line flickers and fades
[0, 0.18, 0.3, 0.5, 0.62].forEach((d, i) => tl.to(mk, { opacity: i % 2 ? 1 : 0.15, duration: 0.08 }, S.c("hotter", 2.4) + d));
tl.to(mk, { opacity: 0, duration: 0.8 }, S.c("hotter", 2.4) + 0.8);
const g = KOLA.gauge($("g"), { x: 1500, y: 200, w: 110, h: 680, stops: [["0", "#ffd84a"], ["0.5", "#ff7a2f"], ["1", "#e8452c"]] });
g.fillTo(tl, 0.9, 0.2, 2.5, "power2.inOut");
g.fillTo(tl, 1.0, S.c("hotter", 2.4), 1.2, "power2.inOut");
tl.fromTo($("warn"), { opacity: 0 }, { opacity: 1, duration: 0.5, yoyo: true, repeat: 3 }, S.c("machines", 4.3));
KOLA.textIn(tl, $("m"), S.c("machines", 4.3));
"""))

# 5.6 "और ऊपर ज़मीन पर… एक और बड़ा तूफ़ान… 1991 में Soviet Union ही टूट गया। पैसा ख़त्म।"
A(dict(id="s506", html="""
<div style="position:absolute;inset:0;background:#03060c"></div>
<div id="@map" class="k-fill" data-layout-allow-overflow></div>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y">1991</div><div class="d">USSR breaks apart</div></div>
<div id="@money" class="k-pill red" style="left:120px;top:110px;opacity:0">Funding gone</div>
<div id="@ref" class="k-fill" style="opacity:0">
  <div id="@f" class="k-pframe" style="left:1300px;top:120px;width:500px;height:370px"><div id="@k" class="k-kb"><img src="assets/img/ussr_map.jpg" alt=""></div></div>
</div>
""", js="""
const m = KOLA.map($("map"), { lon: 75, lat: 55, scale: 700 });
tl.fromTo(m.gUssr, { attr: { opacity: 0 } }, { attr: { opacity: 1 }, duration: 0.8, onUpdate: m.render }, 0.3);
m.to(tl, { lon: 70, lat: 52, scale: 760 }, 0, S.dur, "sine.inOut");
const tb = S.c("broke", 3.0);
tl.fromTo($("tp"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, tb - 0.8);
m.to(tl, { ussrBorder: 1 }, tb - 0.2, 0.6, "power2.out");
m.to(tl, { split: 1 }, tb, 1.4, "power3.out");
KOLA.textIn(tl, $("money"), S.c("money", 3.9));
KOLA.frameIn(tl, $("f"), 1.0);
tl.fromTo($("ref"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.0);
KOLA.kenBurns(tl, $("k"), 1.0, S.dur, { s1: 1.08 });
"""))

# 5.7 "1992 में… drilling रोकी गई… 1995 में project हमेशा के लिए बंद। 2008 तक पूरी site वीरान…"
A(dict(id="s507", html="""
<div id="@b1" class="k-fill"><div id="@k1" class="k-kb"><img src="assets/img/tower_1974.jpg" alt="" style="filter:saturate(0.5) brightness(0.7)"></div></div>
<div id="@b2" class="k-fill" style="opacity:0"><div id="@k2" class="k-kb"><img src="assets/img/ruins_close.jpg" alt="" style="filter:saturate(0.45) brightness(0.6) contrast(1.1)"></div></div>
<div id="@b3" class="k-fill" style="opacity:0"><video id="@v" class="clip k-media" data-start="5.6" data-hf-media-start-basis="local" data-duration="3" src="assets/clips/ai01_tundra_b.mp4" muted playsinline></video></div>
<canvas id="@snow" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@tp" class="k-tpill" style="opacity:0"><div class="y" id="@yr">1992</div><div class="d" id="@d">Drilling stopped</div></div>
""", js="""
KOLA.kenBurns(tl, $("k1"), 0, 3.4, { s1: 1.1 });
tl.fromTo($("tp"), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, 0.1);
const t95 = S.c("y1995", 5.4), t08 = S.c("y2008", 8.4);
const steps = [[0, "1992", "Drilling stopped"], [S.c("last", 3.3), "1992", "One last attempt"], [t95, "1995", "Project closed"], [t08, "2008", "Site abandoned"]];
KOLA.drive(tl, S.dur + 0.5, (tt) => {
  let s = steps[0]; for (const x of steps) if (tt >= x[0]) s = x;
  $("yr").textContent = s[1]; $("d").textContent = s[2];
});
steps.slice(1).forEach(([t]) => tl.fromTo($("tp"), { scale: 1.06 }, { scale: 1, duration: 0.4, ease: "expo.out" }, t));
KOLA.show(tl, $("b2"), Math.min(3.0, t95 - 1.6), { dur: 0.7 });
KOLA.kenBurns(tl, $("k2"), Math.min(3.0, t95 - 1.6), 4, { s1: 1.1, x1: 30 });
KOLA.show(tl, $("b3"), 5.6, { dur: 0.6 });
KOLA.drive(tl, S.dur + 0.5, KOLA.snow($("snow"), { count: 130, alpha: 0.55 }));
"""))

# 5.8 "और हाँ… internet पर… चीख़ने की आवाज़ें… नरक का दरवाज़ा… ये सिर्फ़ एक myth है। सच इससे कहीं ज़्यादा हैरान करने वाला है।"
A(dict(id="s508", html="""
<video id="@v" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai04_descend.mp4" muted playsinline></video>
<div id="@fog" class="k-fill" style="background:radial-gradient(ellipse at 50% 50%, rgba(30,36,48,0.35), rgba(5,8,14,0.92) 75%)"></div>
<div id="@dark" class="k-fill" style="opacity:0"><div class="k-bg-navy"></div></div>
<canvas id="@wave" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@rumor" class="k-sub" style="position:absolute;left:0;width:1920px;text-align:center;top:300px;opacity:0">“Screams recorded from below”</div>
<div id="@myth" class="k-pill red" style="left:842px;top:500px;opacity:0;font-size:44px">Myth</div>
<div id="@truth" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:640px;opacity:0">The truth is stranger</div>
""", js="""
tl.fromTo($("v"), { scale: 1.08, filter: "blur(3px)" }, { scale: 1.2, filter: "blur(5px)", duration: 3.2, ease: "none" }, 0);
KOLA.show(tl, $("dark"), 2.9, { dur: 0.6 });
const st = { amp: 0 };
const cv = $("wave"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
KOLA.drive(tl, S.dur + 0.5, (t) => {
  ctx.clearRect(0, 0, 1920, 1080); if (st.amp <= 0.01) return;
  ctx.strokeStyle = `rgba(200,210,225,${0.75 * st.amp})`; ctx.lineWidth = 3; ctx.shadowColor = "#9aa7b8"; ctx.shadowBlur = 12;
  ctx.beginPath();
  for (let x = 160; x <= 1760; x += 6) {
    const env = Math.sin(((x - 160) / 1600) * Math.PI);
    const y = 440 + env * st.amp * (Math.sin(x * 0.045 + t * 9) * 50 + Math.sin(x * 0.11 - t * 14) * 22 + Math.sin(x * 0.013 + t * 3) * 30);
    x === 160 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
  }
  ctx.stroke(); ctx.shadowBlur = 0;
});
const ts = S.c("screams", 3.2);
tl.fromTo(st, { amp: 0 }, { amp: 1, duration: 1.0, ease: "power2.out" }, ts - 0.6);
KOLA.textIn(tl, $("rumor"), ts);
const tm = S.c("myth", 11.8);
tl.to(st, { amp: 0, duration: 1.0, ease: "power2.inOut" }, tm);
tl.to($("rumor"), { opacity: 0.35, duration: 0.6 }, tm);
tl.fromTo($("myth"), { opacity: 0, scale: 1.2, filter: "blur(10px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, tm);
KOLA.textIn(tl, $("truth"), S.c("truth", 12.6), "wipe", 0.9);
"""))
