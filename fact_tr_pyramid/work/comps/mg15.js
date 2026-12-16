// MG-15 70 PERCENT (hero) / MG-15B: the complete pyramid in 3/4 view at dusk. A plane of light
// rises from the base and stops at one third of the height. Stone below glows gold, above goes
// cool. Geometry: volume below h/3 = 1 - (2/3)^3 = 70.4%; h/3 = 146.6/3 = 48.9 m.
// mg15:  "70% / OF THE STONE" on "70"; a height ruler marks "1/3" on "tihai".
// mg15b: same scene, the camera eases toward the plane; "BELOW ≈ 49 M" on "50".
const B = ID.indexOf("mg15b") === 0;
const T70 = C.p70 ?? 2.8,
  T3 = (C.tihai ?? 5.32) - 0.14,
  T50 = C.m50 ?? 1.4;
const AP = [940, 150],
  BL = [300, 860],
  BF = [1010, 990],
  BR = [1640, 840];
const BB = [BL[0] + BR[0] - BF[0], BL[1] + BR[1] - BF[1]];
const H3 = 1 / 3;
const lerp2 = (a, b, u) => [FX.lerp(a[0], b[0], u), FX.lerp(a[1], b[1], u)];
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.66,
  images: { lime: "assets/tex/limestone.jpg", bg: "assets/tex/bg_desert_blur.jpg" },
  draw(ctx, t, im) {
    ctx.fillStyle = "#0d0a0c";
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.save();
    ctx.globalAlpha = 0.55;
    FX.cover(ctx, im.bg, -20, -40, 1960, 1160, 1.05);
    ctx.restore();
    let g = ctx.createLinearGradient(0, 0, 0, 1080);
    g.addColorStop(0, "rgba(14,18,30,0.75)");
    g.addColorStop(0.7, "rgba(60,36,20,0.35)");
    g.addColorStop(1, "rgba(10,6,4,0.8)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // camera
    const push = B
      ? 1.06 + 0.1 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1))
      : 1 + 0.06 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    const fy = B ? 760 : 600;
    ctx.save();
    ctx.translate(960, fy);
    ctx.scale(push, push);
    ctx.translate(-960, fy === 600 ? -600 : -760);
    // plane height (fraction of the height): rises to 1/3 and stops just before "70"
    const ph = B ? H3 : H3 * FX.ease.inOut(FX.clamp((t - 0.35) / (T70 - 0.55), 0, 1));
    const on = B ? 1 : FX.clamp((t - 0.3) / 0.3, 0, 1);
    const glow = B ? 1 : FX.ease.out(FX.clamp((t - T70 + 0.3) / 0.6, 0, 1));
    const face = (a, b, tint) => {
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(...a);
      ctx.lineTo(...b);
      ctx.lineTo(...AP);
      ctx.closePath();
      ctx.clip();
      FX.cover(ctx, im.lime, 100, 0, 1700, 1080, 1);
      ctx.fillStyle = tint;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.strokeStyle = "rgba(30,18,8,0.3)";
      ctx.lineWidth = 1.4;
      for (let k = 1; k < 40; k++) {
        const u = k / 40;
        ctx.beginPath();
        ctx.moveTo(...lerp2(a, AP, u));
        ctx.lineTo(...lerp2(b, AP, u));
        ctx.stroke();
      }
      // below the plane: warm gold; above: cool
      const pa = lerp2(a, AP, ph),
        pb = lerp2(b, AP, ph);
      ctx.beginPath();
      ctx.moveTo(...a);
      ctx.lineTo(...b);
      ctx.lineTo(...pb);
      ctx.lineTo(...pa);
      ctx.closePath();
      ctx.save();
      ctx.globalCompositeOperation = "multiply";
      ctx.fillStyle = `rgba(255,170,60,${0.75 * glow})`;
      ctx.fill();
      ctx.globalCompositeOperation = "screen";
      ctx.fillStyle = `rgba(232,150,40,${0.35 * glow})`;
      ctx.fill();
      ctx.restore();
      ctx.beginPath();
      ctx.moveTo(...pa);
      ctx.lineTo(...pb);
      ctx.lineTo(...AP);
      ctx.closePath();
      ctx.save();
      ctx.globalCompositeOperation = "multiply";
      ctx.fillStyle = `rgba(120,150,200,${0.6 * glow})`;
      ctx.fill();
      ctx.restore();
      ctx.restore();
    };
    face(BL, BF, "rgba(255,190,120,0.12)");
    face(BF, BR, "rgba(20,16,30,0.42)");
    // the light plane: the horizontal section at height ph, extended as a glowing sheet
    if (on > 0) {
      const q = [lerp2(BL, AP, ph), lerp2(BF, AP, ph), lerp2(BR, AP, ph), lerp2(BB, AP, ph)];
      const cx = (q[0][0] + q[2][0]) / 2,
        cy = (q[1][1] + q[3][1]) / 2,
        ex = 1.5;
      const sheet = q.map((p) => [cx + (p[0] - cx) * ex, cy + (p[1] - cy) * ex]);
      ctx.save();
      ctx.globalAlpha = on;
      ctx.beginPath();
      sheet.forEach((p, i) => (i ? ctx.lineTo(...p) : ctx.moveTo(...p)));
      ctx.closePath();
      const sg = ctx.createRadialGradient(cx, cy, 20, cx, cy, 760);
      sg.addColorStop(0, "rgba(255,220,150,0.32)");
      sg.addColorStop(1, "rgba(255,200,120,0)");
      ctx.globalCompositeOperation = "screen";
      ctx.fillStyle = sg;
      ctx.fill();
      ctx.globalCompositeOperation = "source-over";
      ctx.beginPath();
      q.forEach((p, i) => (i ? ctx.lineTo(...p) : ctx.moveTo(...p)));
      ctx.closePath();
      ctx.strokeStyle = "rgba(255,236,190,0.95)";
      ctx.lineWidth = 3;
      ctx.shadowColor = "rgba(255,200,120,0.9)";
      ctx.shadowBlur = 20;
      ctx.stroke();
      ctx.restore();
    }
    // height ruler on the right
    const RX = 1760,
      y0 = (BF[1] + BB[1]) / 2,
      yA = AP[1],
      y3 = FX.lerp(y0, yA, H3);
    const ra = B ? 1 : FX.clamp((t - 1.0) / 0.4, 0, 1);
    if (ra > 0) {
      ctx.save();
      ctx.globalAlpha = ra;
      ctx.strokeStyle = "rgba(244,238,226,0.6)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(RX, y0);
      ctx.lineTo(RX, yA);
      ctx.stroke();
      for (const y of [y0, yA]) {
        ctx.beginPath();
        ctx.moveTo(RX - 14, y);
        ctx.lineTo(RX + 14, y);
        ctx.stroke();
      }
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(RX, y0);
      ctx.lineTo(RX, FX.lerp(y0, yA, ph));
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(RX - 22, y3);
      ctx.lineTo(RX + 22, y3);
      ctx.stroke();
      const la = B ? 1 : FX.clamp((t - T3) / 0.3, 0, 1);
      if (la > 0) {
        ctx.globalAlpha = ra * la;
        ctx.font = '600 34px "Barlow Condensed"';
        ctx.fillStyle = "#E8B04A";
        ctx.textAlign = "right";
        ctx.shadowColor = "rgba(0,0,0,0.8)";
        ctx.shadowBlur = 10;
        ctx.fillText("1/3", RX - 30, y3 + 12);
      }
      ctx.restore();
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 60, seed: 15, alpha: 0.45, size: 2.2, speed: 10 });
    if (!B)
      Scene.Lbl.draw(
        ctx,
        { text: "70%", sub: "Of the stone", style: "num", x: 96, y: 92, t0: T70, dur: 2.0 },
        t,
      );
    else
      Scene.Lbl.draw(
        ctx,
        {
          text: "Below ≈ 49 m",
          style: "lbl",
          x: 96,
          y: 92,
          t0: T50,
          dur: Math.min(1.8, DUR - T50),
        },
        t,
      );
  },
});
