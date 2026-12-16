// MG-P22: the Djehutihotep wall drawing (P22, real 19th-c. copy) on background D (tomb stone).
// Spans two windows (AI26 sits in the gap):
//  A  camera moves along the rows; on "172" a light runs along the rows of men ("172 / MEN");
//     a wide look at the colossus; then a push in to the man pouring water, a thin gold ring.
//  B  oil-lamp light on the drawing for "a ritual".
const T172 = C.men172 ?? 2.56,
  TAAGE = C.aage ?? 5.86,
  TMAN = C.aadmi ?? 6.52,
  TPAANI = C.paani ?? 7.14;
const TEXP = C.experts ?? 9.18,
  _TRASM = C.rasm ?? 11.04;
const IW = 2200,
  IH = 1488;
const POUR = [1205, 985];
const ROWS = [
  [1330, 506],
  [1340, 748],
  [1320, 1078],
  [1240, 1364],
]; // start x, y of each row of haulers
const SPLIT = (TPAANI + TEXP) / 2; // window B starts after the gap
const keysA = [
  { t: 0.0, cx: 1760, cy: 640, w: 1250 },
  { t: T172 - 0.1, cx: 1620, cy: 880, w: 1500 },
  { t: T172 + 1.8, cx: 1560, cy: 940, w: 1650 },
  { t: TAAGE - 0.35, cx: 1120, cy: 760, w: 2150 },
  { t: TMAN + 0.2, cx: POUR[0] + 40, cy: POUR[1], w: 900 },
  { t: SPLIT, cx: POUR[0] + 30, cy: POUR[1] + 10, w: 820 },
];
const keysB = [
  { t: SPLIT, cx: 640, cy: 700, w: 1500 },
  { t: DUR + 0.2, cx: 760, cy: 760, w: 1250 },
];
const tileM = (g, img, W, H, tw, th) => {
  for (let y = 0, j = 0; y < H; y += th, j++)
    for (let x = 0, i = 0; x < W; x += tw, i++) {
      g.save();
      g.translate(x + (i % 2 ? tw : 0), y + (j % 2 ? th : 0));
      g.scale(i % 2 ? -1 : 1, j % 2 ? -1 : 1);
      g.drawImage(img, 0, 0, tw, th);
      g.restore();
    }
};
function camAt(keys, t) {
  let i = 0;
  while (i < keys.length - 2 && t > keys[i + 1].t) i++;
  const a = keys[i],
    b = keys[i + 1],
    u = FX.ease.inOut(FX.clamp((t - a.t) / Math.max(0.001, b.t - a.t), 0, 1));
  const w = FX.lerp(a.w, b.w, u),
    h = (w * 1080) / 1920;
  return {
    cx: FX.clamp(FX.lerp(a.cx, b.cx, u), w / 2, IW - w / 2),
    cy: FX.clamp(FX.lerp(a.cy, b.cy, u), h / 2, IH - h / 2),
    w,
  };
}
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.72,
  images: { p: "assets/ph/P22_P22_764.jpg", lime: "assets/tex/limestone.jpg" },
  setup(im) {
    // bake the drawing onto the wall: limestone x drawing (multiply) with warm paint tone
    const c = document.createElement("canvas");
    c.width = IW;
    c.height = IH;
    const g = c.getContext("2d");
    tileM(g, im.lime, IW, IH, 760, 700);
    g.globalCompositeOperation = "multiply";
    g.fillStyle = "rgb(226,200,160)";
    g.fillRect(0, 0, IW, IH);
    // lift the drawing's paper to white-ish so only the lines darken the stone
    const d = document.createElement("canvas");
    d.width = IW;
    d.height = IH;
    const dg = d.getContext("2d");
    dg.filter = "contrast(1.9) brightness(1.18) sepia(0.35)";
    dg.drawImage(im.p, 0, 0, IW, IH);
    dg.filter = "none";
    g.drawImage(d, 0, 0);
    g.globalCompositeOperation = "source-over";
    return { wall: c };
  },
  draw(ctx, t, im, S) {
    const inB = t >= SPLIT;
    const cam = camAt(inB ? keysB : keysA, t);
    const h = (cam.w * 1080) / 1920;
    ctx.fillStyle = "#1a120b";
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.drawImage(S.wall, cam.cx - cam.w / 2, cam.cy - h / 2, cam.w, h, 0, 0, 1920, 1080);
    const toS = (x, y) => [
      ((x - (cam.cx - cam.w / 2)) * 1920) / cam.w,
      ((y - (cam.cy - h / 2)) * 1080) / h,
    ];
    const k = 1920 / cam.w;
    if (!inB) {
      // raking light from the upper left + soft lamp flicker
      let g = ctx.createLinearGradient(0, 0, 1920, 1080);
      g.addColorStop(0, "rgba(255,214,160,0.18)");
      g.addColorStop(1, "rgba(30,16,6,0.35)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 1920, 1080);
      // light runs along the rows of men on "172"
      if (t > T172 - 0.1 && t < TAAGE) {
        ctx.save();
        ctx.globalCompositeOperation = "screen";
        ROWS.forEach(([x0, y], i) => {
          const u = FX.clamp((t - T172 - i * 0.22) / 1.1, 0, 1);
          if (u <= 0) return;
          const fade = 1 - FX.clamp((t - (TAAGE - 0.6)) / 0.5, 0, 1);
          // a comet of warm light running along the row, with a soft trail
          for (let k = 7; k >= 0; k--) {
            const [qx, qy] = toS(FX.lerp(x0, IW, Math.max(0, u - k * 0.05)), y);
            const rr = (150 - k * 10) * (1920 / cam.w),
              al = (k ? 0.2 * (1 - k / 8) : 0.6) * fade;
            const rg = ctx.createRadialGradient(qx, qy, 2, qx, qy, rr);
            rg.addColorStop(0, `rgba(255,236,190,${al})`);
            rg.addColorStop(1, "rgba(232,176,74,0)");
            ctx.fillStyle = rg;
            ctx.fillRect(qx - rr, qy - rr, rr * 2, rr * 2);
          }
        });
        ctx.restore();
      }
      Scene.Lbl.draw(
        ctx,
        { text: "172", sub: "Men", style: "num", x: 96, y: 92, t0: T172, dur: 1.9 },
        t,
      );
      // focus on the pourer: the rest of the wall darkens, thin gold ring
      const fa = FX.ease.inOut(FX.clamp((t - TMAN + 0.2) / 0.5, 0, 1));
      if (fa > 0) {
        const [px, py] = toS(POUR[0], POUR[1]),
          R = 200 * k;
        ctx.save();
        const sg = ctx.createRadialGradient(px, py, R * 0.9, px, py, R * 2.6);
        sg.addColorStop(0, "rgba(10,6,3,0)");
        sg.addColorStop(1, `rgba(10,6,3,${0.55 * fa})`);
        ctx.fillStyle = sg;
        ctx.fillRect(0, 0, 1920, 1080);
        ctx.strokeStyle = `rgba(232,176,74,${0.95 * fa})`;
        ctx.lineWidth = 3;
        ctx.shadowColor = "rgba(232,176,74,0.8)";
        ctx.shadowBlur = 14;
        ctx.beginPath();
        ctx.arc(px, py, R, -Math.PI / 2, -Math.PI / 2 + 6.283 * fa);
        ctx.stroke();
        ctx.restore();
      }
    } else {
      // oil lamp: dark wall, a warm flickering pool drifting over the colossus
      const tb = t - SPLIT;
      ctx.fillStyle = "rgba(12,7,3,0.62)";
      ctx.fillRect(0, 0, 1920, 1080);
      const fl = 0.85 + 0.1 * Math.sin(t * 17) + 0.05 * Math.sin(t * 41 + 1.3);
      const lx = 820 + 160 * Math.sin(tb * 0.6),
        ly = 560 + 40 * Math.cos(tb * 0.8);
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      let g = ctx.createRadialGradient(lx, ly, 20, lx, ly, 760);
      g.addColorStop(0, `rgba(255,190,110,${0.62 * fl})`);
      g.addColorStop(0.45, `rgba(200,120,50,${0.25 * fl})`);
      g.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.restore();
      // the lamp itself at the bottom edge
      const bx = 300,
        by = 1010;
      ctx.save();
      g = ctx.createRadialGradient(bx, by - 40, 2, bx, by - 40, 160);
      g.addColorStop(0, `rgba(255,226,170,${0.9 * fl})`);
      g.addColorStop(1, "rgba(255,150,60,0)");
      ctx.globalCompositeOperation = "screen";
      ctx.fillStyle = g;
      ctx.fillRect(bx - 160, by - 200, 320, 320);
      ctx.restore();
      ctx.save();
      ctx.fillStyle = "#3a2414";
      ctx.beginPath();
      ctx.ellipse(bx, by + 10, 70, 22, 0, 0, 6.283);
      ctx.fill();
      ctx.fillStyle = `rgba(255,214,140,${fl})`;
      ctx.beginPath();
      ctx.moveTo(bx + 50, by - 6);
      ctx.quadraticCurveTo(bx + 62 + 4 * Math.sin(t * 13), by - 40, bx + 56, by - 62);
      ctx.quadraticCurveTo(bx + 46, by - 36, bx + 50, by - 6);
      ctx.fill();
      ctx.restore();
    }
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 22, alpha: 0.45, size: 2.2, speed: 9 });
  },
});
