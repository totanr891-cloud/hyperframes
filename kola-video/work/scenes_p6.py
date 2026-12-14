# PART 6 — PERSPECTIVE & OUTRO
SCENES = []
A = SCENES.append

# 6.1 "12 km सुनने में बहुत लगता है… Earth के radius का सिर्फ़ 0.2 percent।"
A(dict(id="s601", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.3"></div>
<canvas id="@cv" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@stat" class="k-stat" style="left:1180px;top:380px;width:640px;opacity:0"><div class="n cyan" id="@n">0.2%</div><div class="s">of Earth's radius</div></div>
<div id="@lab" class="k-pill" style="left:1180px;top:250px;opacity:0">12 km</div>
""", js="""
const st = { cut: 0, zoom: 0, mark: 0 };
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
KOLA.drive(tl, S.dur + 0.5, (t) => {
  ctx.clearRect(0, 0, 1920, 1080);
  const cx = 620, cy = 560, R = 420;
  const layers = [[1, "#3a2a22"], [0.995, "#7a3b1c"], [0.55, "#d4612a"], [0.19, "#ffcf6a"]];
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.3 + t * 0.01);
  // ocean/land shell
  const g = ctx.createRadialGradient(-120, -140, 40, 0, 0, R);
  g.addColorStop(0, "#2f6fa0"); g.addColorStop(1, "#0b2240");
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R, 0, Math.PI * 2); ctx.fill();
  // cutaway wedge
  const a = st.cut * Math.PI * 0.5;
  for (const [f, c] of layers) {
    ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R * f, -a, 0); ctx.closePath(); ctx.fill();
  }
  ctx.restore();
  // thin crust line at surface + tiny 12 km notch (0.2% of R ≈ 0.8 px)
  ctx.strokeStyle = `rgba(95,211,243,${st.mark})`; ctx.lineWidth = 3; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 18;
  ctx.beginPath(); ctx.arc(cx, cy, R + 6, -1.2, -0.2); ctx.stroke(); ctx.shadowBlur = 0;
  const px = cx + Math.cos(-0.7) * (R + 6), py = cy + Math.sin(-0.7) * (R + 6);
  ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(1160, 278); ctx.stroke();
});
tl.fromTo(st, { cut: 0 }, { cut: 1, duration: 1.6, ease: "power3.inOut" }, 0.3);
tl.fromTo(st, { mark: 0 }, { mark: 1, duration: 0.6 }, S.c("km12", 1.6));
KOLA.textIn(tl, $("lab"), S.c("km12", 1.6));
const tp = S.c("pct", 6.3);
tl.fromTo($("stat"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, tp - 0.6);
KOLA.counter(tl, $("n"), 0, 0.2, tp - 0.6, 0.9, (v) => v.toFixed(1) + "%", "power2.out");
"""))

# 6.2 "अगर Earth एक apple होती… तो हम उसके छिलके तक भी नहीं पहुँचे।"
A(dict(id="s602", html="""
<div class="k-bg-navy"></div>
<canvas id="@cv" class="k-canvas"></canvas>
<div class="k-vignette"></div>
<div id="@t" class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:880px;opacity:0">Not even through the skin</div>
""", js="""
const st = { cut: 0, zoom: 0 };
const cv = $("cv"); cv.width = 1920; cv.height = 1080; const ctx = cv.getContext("2d");
KOLA.drive(tl, S.dur + 0.5, (t) => {
  ctx.clearRect(0, 0, 1920, 1080);
  const s = 1 + st.zoom * 1.6;
  ctx.save(); ctx.translate(960, 470 + st.zoom * 200); ctx.scale(s, s);
  const R = 300;
  // apple body
  const g = ctx.createRadialGradient(-90, -110, 30, 0, 0, R * 1.1);
  g.addColorStop(0, "#e85b4a"); g.addColorStop(0.6, "#a3221c"); g.addColorStop(1, "#4a0c0a");
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.moveTo(0, -R * 0.78);
  ctx.bezierCurveTo(R * 0.55, -R * 1.05, R * 1.08, -R * 0.55, R * 0.98, R * 0.1);
  ctx.bezierCurveTo(R * 0.9, R * 0.75, R * 0.4, R * 1.0, 0, R * 0.88);
  ctx.bezierCurveTo(-R * 0.4, R * 1.0, -R * 0.9, R * 0.75, -R * 0.98, R * 0.1);
  ctx.bezierCurveTo(-R * 1.08, -R * 0.55, -R * 0.55, -R * 1.05, 0, -R * 0.78);
  ctx.fill();
  // stem + leaf
  ctx.strokeStyle = "#5a3a1a"; ctx.lineWidth = 12; ctx.lineCap = "round";
  ctx.beginPath(); ctx.moveTo(0, -R * 0.76); ctx.quadraticCurveTo(10, -R * 1.05, 34, -R * 1.18); ctx.stroke();
  ctx.fillStyle = "#4d8a3a"; ctx.beginPath(); ctx.ellipse(90, -R * 1.08, 70, 28, -0.4, 0, Math.PI * 2); ctx.fill();
  // cut slice showing flesh + skin line
  if (st.cut > 0) {
    ctx.globalAlpha = st.cut;
    ctx.fillStyle = "#f6e7b8"; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R * 0.95, -0.25, 0.45); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = "#b3251d"; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(0, 0, R * 0.95, -0.25, 0.45); ctx.stroke();
    // Kola notch: hair-thin cyan tick, smaller than the skin
    ctx.strokeStyle = "#5fd3f3"; ctx.lineWidth = 1.2; ctx.shadowColor = "#5fd3f3"; ctx.shadowBlur = 10;
    const ax = Math.cos(0.1) * R * 0.95, ay = Math.sin(0.1) * R * 0.95;
    ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ax - Math.cos(0.1) * 1.5, ay - Math.sin(0.1) * 1.5); ctx.stroke();
    ctx.beginPath(); ctx.arc(ax, ay, 8, 0, Math.PI * 2); ctx.stroke();
    ctx.shadowBlur = 0; ctx.globalAlpha = 1;
  }
  ctx.restore();
});
tl.fromTo(cv, { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.1);
tl.fromTo(st, { cut: 0 }, { cut: 1, duration: 0.6 }, 1.0);
tl.fromTo(st, { zoom: 0 }, { zoom: 1, duration: 2.2, ease: "power2.inOut" }, 1.4);
KOLA.textIn(tl, $("t"), S.c("skin", 2.9), "wipe", 0.8);
"""))

# 6.3 "Kola ने crust का भी… 35 km… सिर्फ़ एक-तिहाई।"
A(dict(id="s603", html="""
<div class="k-bg-navy"></div><div class="k-grid" style="opacity:0.3"></div>
<svg id="@svg" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0"></svg>
<div class="k-vignette"></div>
<div id="@h" class="k-h" style="position:absolute;left:1000px;top:330px;opacity:0;font-size:70px">Only <span style="color:#ffc857">1/3</span> of the crust</div>
<div id="@s" class="k-sub" style="position:absolute;left:1000px;top:430px;opacity:0">continental crust ≈ 35 km thick</div>
""", js="""
const svg = $("svg");
const X = 400, W = 360, T = 120, H = 840, kmPx = H / 35;
const defs = KOLA.svg("defs", {}, svg);
const lg = KOLA.svg("linearGradient", { id: "s603g", x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
[["0", "#6e5a4a"], ["0.5", "#4a3628"], ["1", "#2a1a12"]].forEach(([o, c]) => KOLA.svg("stop", { offset: o, "stop-color": c }, lg));
const col = KOLA.svg("rect", { x: X, y: T, width: W, height: 0, fill: "url(#s603g)", rx: 10, stroke: "rgba(255,255,255,0.3)" }, svg);
const ticks = KOLA.svg("g", { opacity: 0 }, svg);
for (let k = 0; k <= 35; k += 5) {
  const y = T + k * kmPx;
  KOLA.svg("line", { x1: X - 24, y1: y, x2: X, y2: y, stroke: "rgba(255,255,255,0.5)", "stroke-width": 2 }, ticks);
  const tx = KOLA.svg("text", { x: X - 36, y: y + 10, fill: "#c8d3e0", "font-family": "Barlow Condensed", "font-size": 30, "text-anchor": "end" }, ticks);
  tx.textContent = k + " km";
}
const kola = KOLA.svg("rect", { x: X + W / 2 - 14, y: T, width: 28, height: 0, fill: "#5fd3f3", rx: 6 }, svg);
const kolaLab = KOLA.svg("text", { x: X + W + 30, y: T + 12.262 * kmPx + 12, fill: "#5fd3f3", "font-family": "Barlow Condensed", "font-weight": 700, "font-size": 38, opacity: 0 }, svg);
kolaLab.textContent = "KOLA 12.3 km";
const moho = KOLA.svg("text", { x: X + W + 30, y: T + H - 6, fill: "#ffc857", "font-family": "Barlow Condensed", "font-weight": 700, "font-size": 34, opacity: 0 }, svg);
moho.textContent = "MANTLE BEGINS ▸ 35 km";
const p = { h: 0, k: 0 };
tl.fromTo(p, { h: 0 }, { h: H, duration: 1.4, ease: "power3.inOut", onUpdate: () => col.setAttribute("height", p.h) }, 0.2);
tl.fromTo(ticks, { opacity: 0 }, { opacity: 1, duration: 0.6 }, 0.8);
tl.fromTo(moho, { opacity: 0 }, { opacity: 1, duration: 0.5 }, S.c("km35", 1.5));
KOLA.textIn(tl, $("s"), S.c("km35", 1.5));
tl.fromTo(p, { k: 0 }, { k: 12.262 * kmPx, duration: 2.0, ease: "power2.inOut", onUpdate: () => kola.setAttribute("height", p.k) }, S.c("years", 3.4));
tl.fromTo(kolaLab, { opacity: 0 }, { opacity: 1, duration: 0.5 }, S.c("years", 3.4) + 1.6);
KOLA.textIn(tl, $("h"), S.c("third", 6.4), "wipe", 0.8);
"""))

# 6.4 "Qatar में 12,289 m लंबा well… लेकिन तिरछा… सीधा सिर्फ़ 1,387 m। China 10,000 m+…"
A(dict(id="s604", html="""
<div class="k-bg-navy"></div>
<div id="@ph" class="k-fill"><div id="@pf" class="k-pframe cool" style="left:1180px;top:110px;width:620px;height:400px"><div id="@pk" class="k-kb"><img src="assets/img/qatar.jpg" alt=""></div></div></div>
<svg id="@svg" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0"></svg>
<div class="k-vignette"></div>
<div id="@q" class="k-lt" style="left:120px;top:110px;opacity:0"><div class="bar"></div><div class="a">Qatar • Al Shaheen</div><div class="b">longest well</div></div>
<div id="@s1" class="k-stat" style="left:1180px;top:560px;width:640px;opacity:0"><div class="n cyan" id="@n1">12,289 m</div><div class="s">long — but slanted</div></div>
<div id="@s2" class="k-stat" style="left:1180px;top:780px;width:640px;opacity:0"><div class="n gold" style="font-size:96px">1,387 m</div><div class="s">straight down</div></div>
<div id="@cn" class="k-fill" style="opacity:0"><div class="k-bg-navy"></div></div>
<div id="@cnt" class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:180px;opacity:0">China • <span style="color:#ffc857">10,000 m+</span></div>
<div id="@cns" class="k-sub" style="position:absolute;left:0;width:1920px;text-align:center;top:280px;opacity:0">still shallower than Kola</div>
<svg id="@bars" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;opacity:0"></svg>
""", js="""
const svg = $("svg");
const SX = 160, SY = 300; // surface
KOLA.svg("line", { x1: 80, y1: SY, x2: 1100, y2: SY, stroke: "#7ea65a", "stroke-width": 4 }, svg);
KOLA.svg("rect", { x: 80, y: SY, width: 1020, height: 680, fill: "rgba(90,60,40,0.35)" }, svg);
const path = KOLA.svg("path", { d: `M${SX},${SY} C ${SX + 20},${SY + 60} ${SX + 160},${SY + 76} 840,${SY + 77}`, fill: "none", stroke: "#5fd3f3", "stroke-width": 8, "stroke-linecap": "round" }, svg);
const L = 760; path.setAttribute("stroke-dasharray", L); path.setAttribute("stroke-dashoffset", L);
const dv = KOLA.svg("line", { x1: 840, y1: SY, x2: 840, y2: SY + 77, stroke: "#ffc857", "stroke-width": 4, "stroke-dasharray": "12 8", opacity: 0 }, svg);
// kola comparison
const kv = KOLA.svg("line", { x1: 120, y1: SY, x2: 120, y2: SY, stroke: "rgba(255,255,255,0.7)", "stroke-width": 4 }, svg);
const kt = KOLA.svg("text", { x: 135, y: 960, fill: "#fff", "font-family": "Barlow Condensed", "font-size": 30, opacity: 0 }, svg);
kt.textContent = "Kola ▸ 12,262 m deep";
KOLA.textIn(tl, $("q"), 0.2);
KOLA.frameIn(tl, $("pf"), 0.3);
KOLA.kenBurns(tl, $("pk"), 0.3, 8, { s1: 1.1 });
const tn = S.c("n12289", 2.86);
tl.to(path, { attr: { "stroke-dashoffset": 0 }, duration: 2.2, ease: "power2.inOut" }, tn - 0.8);
tl.fromTo($("s1"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, tn - 0.4);
KOLA.counter(tl, $("n1"), 0, 12289, tn - 0.4, 1.0, (v) => KOLA.fmt(v) + " m", "power2.out");
const td = S.c("n1387", 7.3);
tl.fromTo(dv, { opacity: 0 }, { opacity: 1, duration: 0.4 }, td - 0.6);
tl.fromTo($("s2"), { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, td - 0.4);
tl.to(kv, { attr: { y2: 980 }, duration: 1.0, ease: "power2.inOut" }, td + 0.2);
tl.fromTo(kt, { opacity: 0 }, { opacity: 1, duration: 0.4 }, td + 0.8);
// China card
const tc = S.c("china", 8.78);
KOLA.show(tl, $("cn"), tc - 0.2, { dur: 0.5 });
KOLA.textIn(tl, $("cnt"), tc + 0.2);
const bars = $("bars");
tl.fromTo(bars, { opacity: 0 }, { opacity: 1, duration: 0.3 }, tc + 0.2);
const data = [["CHINA", 10000, "#c8d3e0"], ["KOLA", 12262, "#ffc857"]];
data.forEach(([n, v, c], i) => {
  const y = 470 + i * 180, w = (v / 12262) * 1200;
  const r = KOLA.svg("rect", { x: 520, y, width: 0, height: 110, rx: 14, fill: c }, bars);
  const t1 = KOLA.svg("text", { x: 490, y: y + 72, fill: "#fff", "font-family": "Bebas Neue", "font-size": 64, "text-anchor": "end" }, bars); t1.textContent = n;
  const t2 = KOLA.svg("text", { x: 540, y: y + 76, fill: "#0b1220", "font-family": "Bebas Neue", "font-size": 62, opacity: 0 }, bars); t2.textContent = KOLA.fmt(v) + " m";
  tl.to(r, { attr: { width: w }, duration: 1.0, ease: "power3.out" }, tc + 0.5 + i * 0.35);
  tl.to(t2, { opacity: 1, duration: 0.3 }, tc + 1.2 + i * 0.35);
});
KOLA.textIn(tl, $("cns"), tc + 1.6);
"""))

# 6.5 "सीधा नीचे… record आज भी Kola के पास… रूस के जंगल में… एक rusty ढक्कन।"
A(dict(id="s605", html="""
<div id="@b1" class="k-fill"><div class="k-bg-navy"></div></div>
<svg id="@bars" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0"></svg>
<div id="@h" class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:120px;opacity:0;font-size:92px">Still #1</div>
<div id="@ph" class="k-fill" style="opacity:0">
  <img src="assets/img/bg/cap_water.jpg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  <div id="@f" class="k-pframe" style="left:360px;top:110px;width:1200px;height:800px"><div id="@k" class="k-kb"><img src="assets/img/cap_debris.jpg" alt=""></div><div id="@sw" class="k-sweep"></div></div>
</div>
<div class="k-vignette"></div>
<div id="@lt" class="k-lt" style="left:120px;top:930px;opacity:0"><div class="bar"></div><div class="a">Kola Peninsula, Russia</div><div class="b">a rusty welded cap</div></div>
""", js="""
const bars = $("bars");
const data = [["KOLA SG-3 • 1989", 12262, "#ffc857"], ["KTB GERMANY • 1994", 9101, "#8fa3b8"], ["BERTHA ROGERS • 1974", 9583, "#8fa3b8"]].sort((a, b) => b[1] - a[1]);
data.forEach(([n, v, c], i) => {
  const y = 300 + i * 170, w = (v / 12262) * 1000;
  const lab = KOLA.svg("text", { x: 560, y: y + 70, fill: "#fff", "font-family": "Barlow Condensed", "font-weight": 700, "font-size": 40, "text-anchor": "end", opacity: 0 }, bars); lab.textContent = n;
  const r = KOLA.svg("rect", { x: 590, y, width: 0, height: 100, rx: 14, fill: c }, bars);
  const vt = KOLA.svg("text", { x: 600 + w, y: y + 72, fill: c, "font-family": "Bebas Neue", "font-size": 60, opacity: 0 }, bars); vt.textContent = KOLA.fmt(v) + " m";
  tl.to(lab, { opacity: 1, duration: 0.3 }, 0.3 + i * 0.25);
  tl.to(r, { attr: { width: w }, duration: 1.0, ease: "power3.out" }, 0.3 + i * 0.25);
  tl.to(vt, { opacity: 1, duration: 0.3 }, 1.0 + i * 0.25);
});
KOLA.question(tl, $("h"), S.c("record", 3.0), 2);
const tp = S.c("forest", 5.0);
KOLA.show(tl, $("ph"), tp - 0.3, { zoom: true, dur: 0.7 });
KOLA.frameIn(tl, $("f"), tp - 0.3, $("sw"));
KOLA.kenBurns(tl, $("k"), tp - 0.3, S.dur - tp + 0.8, { s1: 1.14, x1: 0, y1: -10 });
tl.to($("h"), { opacity: 0, duration: 0.3 }, tp - 0.3);
KOLA.textIn(tl, $("lt"), tp + 0.4);
"""))

# 6.6 "हम Mars तक robots भेज चुके हैं… spacecraft solar system से बाहर…"
A(dict(id="s606", html="""
<div class="k-bg-navy"></div>
<canvas id="@stars" class="k-canvas"></canvas>
<div id="@a" class="k-fill"><img src="assets/img/bg/mars_rover.jpg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.6"><div class="k-pframe" style="left:300px;top:120px;width:1320px;height:760px"><div id="@ka" class="k-kb"><img src="assets/img/mars_rover.jpg" alt=""></div></div></div>
<div id="@b" class="k-fill" style="opacity:0"><img src="assets/img/bg/voyager.jpg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0.6"><div class="k-pframe cool" style="left:300px;top:120px;width:1320px;height:760px"><div id="@kb" class="k-kb"><img src="assets/img/voyager.jpg" alt=""></div></div></div>
<div class="k-vignette"></div>
<div id="@p1" class="k-pill" style="left:300px;top:920px;opacity:0">Mars • robots</div>
<div id="@p2" class="k-pill cyan" style="left:300px;top:920px;opacity:0">Beyond the solar system</div>
""", js="""
KOLA.drive(tl, S.dur + 0.5, KOLA.particles($("stars"), { count: 140, color: [220, 235, 255], rise: 0, drift: 6, size: [0.6, 2.0], alpha: 0.7, seed: 5 }));
tl.fromTo($("a"), { scale: 1.06 }, { scale: 1, duration: 0.8, ease: "expo.out" }, 0);
KOLA.kenBurns(tl, $("ka"), 0, 3, { s1: 1.1 });
KOLA.textIn(tl, $("p1"), 0.4);
const tb = S.c("craft", 2.4);
KOLA.show(tl, $("b"), tb - 0.3, { zoom: true, dur: 0.6 });
tl.to($("p1"), { opacity: 0, duration: 0.3 }, tb - 0.3);
KOLA.kenBurns(tl, $("kb"), tb - 0.3, S.dur - tb + 0.8, { s1: 1.12, x1: 30 });
KOLA.textIn(tl, $("p2"), tb + 0.1);
"""))

# 6.7 "लेकिन अपने ही पैरों के नीचे… 12 km… आज तक कोई नहीं पहुँचा।"
A(dict(id="s607", html="""
<video id="@v1" class="clip k-media" data-start="0" data-duration="3" src="assets/clips/ai02_cap_b.mp4" muted playsinline></video>
<div id="@w2" class="k-fill" style="opacity:0"><video id="@v2" class="clip k-media" data-start="2.6" data-hf-media-start-basis="local" data-duration="3" src="assets/clips/ai14_aerial.mp4" muted playsinline></video></div>
<div id="@dark" class="k-fill" style="background:linear-gradient(180deg, rgba(3,6,12,0.1), rgba(3,6,12,0.75))"></div>
<div class="k-vignette"></div>
<div id="@t1" data-layout-allow-occlusion class="k-h" style="position:absolute;left:0;width:1920px;text-align:center;top:420px;opacity:0;font-size:120px">12 km.</div>
<div id="@t2" data-layout-allow-occlusion class="k-h gold" style="position:absolute;left:0;width:1920px;text-align:center;top:570px;opacity:0;font-size:72px">No one has gone deeper.</div>
""", js="""
tl.fromTo($("v1"), { scale: 1 }, { scale: 1.18, duration: 3, ease: "power1.in" }, 0);
KOLA.show(tl, $("w2"), 2.6, { dur: 0.6 });
tl.fromTo($("v2"), { scale: 1.1 }, { scale: 1.0, duration: 3.4, ease: "sine.out" }, 2.6);
const t1 = S.c("km12", 1.9);
KOLA.textIn(tl, $("t1"), t1);
KOLA.textIn(tl, $("t2"), S.c("noone", 3.7), "wipe", 1.0);
"""))
