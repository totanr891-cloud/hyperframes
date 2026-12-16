// kind: map
// MG-08 DIARY ROUTE: left third papyrus with the day in serif; right two thirds the Tura -> Giza route.
// One continuous scene under the cut-aways: the boat waits at Tura (day 25), leaves (26), sails (27),
// reaches Giza on "Akhet-Khufu", and turns back (28).
const R = MapGL.Rkm;
const TURA = [31.3, 29.94],
  GIZA = [31.1342, 29.9792];
const PATH = [
  [29.94, 31.3],
  [29.944, 31.272],
  [29.952, 31.252],
  [29.966, 31.236],
  [29.982, 31.214],
  [29.99, 31.186],
  [29.988, 31.16],
  [29.979, 31.134],
];
const D = [
  [C.d25 ?? 0.1, 25],
  [C.d26 ?? 5.0, 26],
  [C.d27 ?? 8.4, 27],
  [C.d28 ?? 16.27, 28],
];
const T_GO = (C.d26 ?? 5.0) + 0.15,
  T_ARR = (C.akhet ?? 11.89) - 0.05,
  T_BACK = (C.d28 ?? 16.27) + 0.1;
const keys = [
  { t: 0, lon: 31.152, lat: 29.958, R: R(42), rot: 0.03 },
  { t: 9, lon: 31.15, lat: 29.961, R: R(38), rot: 0.0 },
  { t: DUR + 0.2, lon: 31.146, lat: 29.963, R: R(35), rot: -0.02, ease: (u) => u },
];
const jag = (() => {
  const r = FX.rng(808),
    a = [];
  let v = 0;
  for (let i = 0; i <= 120; i++) {
    v = v * 0.6 + (r() - 0.5) * 14;
    a.push(v);
  }
  return a;
})();
const PW = 610;
function panel(ctx, im, t) {
  // torn papyrus panel with its shadow on the map
  const edge = (i) => PW + jag[i] + Math.sin(i * 0.9) * 3;
  const pathP = () => {
    ctx.beginPath();
    ctx.moveTo(0, -10);
    for (let i = 0; i <= 120; i++) ctx.lineTo(edge(i), -10 + i * 9.2);
    ctx.lineTo(0, 1100);
    ctx.closePath();
  };
  ctx.save();
  ctx.shadowColor = "rgba(0,0,0,0.65)";
  ctx.shadowBlur = 40;
  ctx.shadowOffsetX = 18;
  pathP();
  ctx.fillStyle = "#3a2a18";
  ctx.fill();
  ctx.restore();
  ctx.save();
  pathP();
  ctx.clip();
  ctx.drawImage(im.pap, -30, -10, 700, 1100);
  // lamp light from the top-left, darker toward the edge and bottom
  let g = ctx.createRadialGradient(160, 160, 40, 220, 300, 1100);
  g.addColorStop(0, "rgba(255,210,150,0.10)");
  g.addColorStop(0.6, "rgba(40,22,8,0.18)");
  g.addColorStop(1, "rgba(20,10,4,0.55)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, PW + 40, 1080);
  ctx.globalCompositeOperation = "multiply";
  ctx.fillStyle = "rgba(255,214,160,0.55)";
  ctx.fillRect(0, 0, PW + 40, 1080);
  ctx.globalCompositeOperation = "source-over";
  // fibrous darker rim along the tear
  ctx.globalCompositeOperation = "multiply";
  ctx.lineWidth = 10;
  ctx.strokeStyle = "rgba(120,80,40,0.55)";
  ctx.beginPath();
  for (let i = 0; i <= 120; i++) ctx.lineTo(edge(i) - 4, -10 + i * 9.2);
  ctx.stroke();
  ctx.globalCompositeOperation = "source-over";
  ctx.restore();
  // header
  ctx.save();
  ctx.font = '600 36px "Barlow Condensed"';
  ctx.fillStyle = "rgba(42,24,10,0.92)";
  let x = 96;
  for (const ch of "THE DIARY OF MERER") {
    ctx.fillText(ch, x, 466);
    x += ctx.measureText(ch).width + 2.4;
  }
  ctx.fillStyle = "rgba(48,28,12,0.6)";
  ctx.fillRect(96, 488, 160, 3);
  ctx.restore();
  // day line: each new day is "written" in from the left, the old one lifts away
  let cur = -1;
  for (let i = 0; i < D.length; i++) if (t >= D[i][0] - 0.02) cur = i;
  for (let i = 0; i < D.length; i++) {
    const t0 = D[i][0],
      t1 = i + 1 < D.length ? D[i + 1][0] : 1e9;
    if (t < t0 - 0.02 || t > t1 + 0.2) continue;
    const inn = FX.ease.out(FX.clamp((t - t0 + 0.02) / 0.4, 0, 1)),
      out = FX.clamp((t - t1 + 0.12) / 0.16, 0, 1);
    ctx.save();
    ctx.globalAlpha = 1 - out;
    ctx.translate(0, -out * 34);
    ctx.font = 'italic 500 64px "Cormorant Garamond"';
    const txt = "DAY " + D[i][1];
    let w = 0;
    for (const ch of txt) w += ctx.measureText(ch).width + 6;
    ctx.beginPath();
    ctx.rect(80, 505, 20 + w * inn, 120);
    ctx.clip();
    ctx.fillStyle = "#2b190b";
    ctx.shadowColor = "rgba(255,230,190,0.35)";
    ctx.shadowOffsetY = 1;
    let xx = 96;
    for (const ch of txt) {
      ctx.fillText(ch, xx, 590);
      xx += ctx.measureText(ch).width + 6;
    }
    ctx.restore();
  }
  // tiny tick marks for days elapsed (abstract, not script)
  ctx.save();
  for (let i = 0; i < 4; i++) {
    const on = cur >= i ? 1 : 0.25;
    ctx.fillStyle = `rgba(43,25,11,${0.75 * on})`;
    ctx.fillRect(98 + i * 26, 622, 16, 3);
  }
  ctx.restore();
}
function boatPos(px, t) {
  const u = FX.clamp((t - T_GO) / (T_ARR - T_GO), 0, 1),
    e = FX.ease.inOut(u);
  const back = FX.clamp((t - T_BACK) / 3.0, 0, 1);
  const k = Math.max(0.0001, Math.min(0.9999, e - back * 0.12));
  const pp = MapGL.partial(px, k),
    q = MapGL.partial(px, Math.min(1, k + 0.01));
  const a = pp[pp.length - 1],
    b = q[q.length - 1];
  let ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const turn = FX.ease.inOut(FX.clamp((t - T_BACK + 0.1) / 0.7, 0, 1));
  ang += Math.PI * turn;
  return { x: a[0], y: a[1], ang, k };
}
MapScene.run({
  id: ID,
  dur: DUR,
  local: "giza",
  images: { pap: "assets/p1/pap_panel.jpg" },
  cam: (t) => MapGL.camAt(keys, t),
  renderOpt: () => ({ dim: 0.9 }),
  draw(ctx, eng, cam, t, im) {
    const px = MapGL.polyPx(eng, cam, PATH);
    // planned route: faint dashed gold; travelled part: solid gold with white core
    ctx.save();
    ctx.setLineDash([10, 14]);
    ctx.lineCap = "round";
    ctx.strokeStyle = "rgba(232,176,74,0.55)";
    ctx.lineWidth = 4;
    ctx.beginPath();
    px.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
    ctx.stroke();
    ctx.restore();
    const b = boatPos(px, t);
    if (b.k > 0.002) MapGL.route(ctx, px, b.k, { w: 12 });
    // thick markers + place boxes
    for (const [p, nm, dx] of [
      [TURA, "Tura", 26],
      [GIZA, "Giza", -118],
    ]) {
      const [x, y] = eng.project(cam, p[0], p[1]);
      ctx.save();
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 12;
      ctx.fillStyle = "#fff";
      ctx.beginPath();
      ctx.arc(x, y, 14, 0, 6.283);
      ctx.fill();
      ctx.shadowBlur = 0;
      ctx.fillStyle = "#e8b04a";
      ctx.beginPath();
      ctx.arc(x, y, 7.5, 0, 6.283);
      ctx.fill();
      const ph = (t % 1.8) / 1.8;
      ctx.strokeStyle = `rgba(255,255,255,${0.6 * (1 - ph)})`;
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(x, y, 14 + ph * 26, 0, 6.283);
      ctx.stroke();
      ctx.restore();
      MapGL.label(ctx, x, y, nm, FX.clamp((t - 0.15) / 0.3, 0, 1), { dx, dy: 22, size: 30 });
    }
    // boat (gentle bob while moored)
    const bob = Math.sin(t * 2.2) * 1.5;
    MapGL.boat(ctx, b.x, b.y + bob, b.ang, 1.5);
    // arrival: Akhet-Khufu
    const TA = C.akhet ?? 11.89;
    const [gx, gy] = eng.project(cam, GIZA[0], GIZA[1]);
    Scene.Lbl.draw(
      ctx,
      {
        text: "Akhet-Khufu",
        sub: "Horizon of Khufu",
        style: "lbl",
        x: PW + 80,
        y: 92,
        t0: TA,
        dur: 2.2,
      },
      t,
    );
    if (t > TA - 0.1 && t < TA + 2.4) {
      const k = FX.clamp((t - TA) / 1.2, 0, 1);
      ctx.save();
      ctx.strokeStyle = `rgba(232,176,74,${0.9 * (1 - k)})`;
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(gx, gy, 20 + k * 90, 0, 6.283);
      ctx.stroke();
      ctx.restore();
    }
    panel(ctx, im, t);
  },
});
