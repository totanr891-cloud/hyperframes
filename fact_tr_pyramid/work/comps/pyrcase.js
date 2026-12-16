// PYRCASE (≈1.3 s): small cutaway of the pyramid. Stepped limestone core in warm shadow; only the
// thin white outer casing layer lights up and glows on "safed" (white).
const TS = C.safed ?? 0.27;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.7,
  images: { lime: "assets/tex/limestone.jpg", bg: "assets/tex/bg_desert_blur.jpg" },
  setup(im) {
    // baked core: stepped courses filled with limestone, darkened
    const c = document.createElement("canvas");
    c.width = 1920;
    c.height = 1080;
    const g = c.getContext("2d");
    const ax = 960,
      ay = 250,
      bx0 = 380,
      bx1 = 1540,
      by = 860,
      inset = 26;
    g.save();
    g.beginPath();
    g.moveTo(ax, ay + inset * 1.6);
    g.lineTo(bx1 - inset, by);
    g.lineTo(bx0 + inset, by);
    g.closePath();
    g.clip();
    g.drawImage(im.lime, 0, 0, 1920, 1080);
    g.globalCompositeOperation = "multiply";
    g.fillStyle = "rgb(170,128,88)";
    g.fillRect(0, 0, 1920, 1080);
    g.globalCompositeOperation = "source-over";
    // course lines and staggered joints
    const r = FX.rng(555);
    for (let y = by; y > ay; y -= 30) {
      g.fillStyle = "rgba(40,22,10,0.45)";
      g.fillRect(0, y, 1920, 2);
      for (let x = 300 + r() * 60; x < 1640; x += 70 + r() * 60) g.fillRect(x, y - 30, 2, 30);
    }
    const lg = g.createLinearGradient(0, ay, 0, by);
    lg.addColorStop(0, "rgba(255,220,170,0.15)");
    lg.addColorStop(1, "rgba(20,10,4,0.45)");
    g.fillStyle = lg;
    g.fillRect(0, 0, 1920, 1080);
    g.restore();
    return { core: c, geo: { ax, ay, bx0, bx1, by, inset } };
  },
  draw(ctx, t, im, S) {
    ctx.save();
    ctx.globalAlpha = 0.5;
    FX.cover(ctx, im.bg, -20, -10, 1960, 1100, 1.05);
    ctx.restore();
    ctx.fillStyle = "rgba(14,10,7,0.72)";
    ctx.fillRect(0, 0, 1920, 1080);
    const z = 1.0 + 0.05 * FX.ease.out(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.translate(960, 560);
    ctx.scale(z, z);
    ctx.translate(-960, -560);
    const { ax, ay, bx0, bx1, by, inset } = S.geo;
    // ground line
    ctx.fillStyle = "rgba(120,90,60,0.5)";
    ctx.fillRect(160, by, 1600, 3);
    ctx.drawImage(S.core, 0, 0);
    // the casing band (outer triangle minus inner triangle)
    const band = () => {
      ctx.beginPath();
      ctx.moveTo(ax, ay);
      ctx.lineTo(bx1, by);
      ctx.lineTo(bx0, by);
      ctx.closePath();
      ctx.moveTo(ax, ay + inset * 1.6);
      ctx.lineTo(bx0 + inset, by);
      ctx.lineTo(bx1 - inset, by);
      ctx.closePath();
    };
    const a = FX.ease.out(FX.clamp((t - TS + 0.05) / 0.35, 0, 1));
    ctx.save();
    band();
    ctx.fillStyle = `rgba(${Math.round(150 + 105 * a)},${Math.round(130 + 120 * a)},${Math.round(110 + 132 * a)},1)`;
    ctx.fill("evenodd");
    ctx.restore();
    if (a > 0) {
      // glow: soft blurred copies, then a sweeping highlight along the faces
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      for (const [b, al] of [
        [34, 0.35],
        [14, 0.5],
      ]) {
        ctx.shadowColor = `rgba(255,246,226,${al * a})`;
        ctx.shadowBlur = b;
        band();
        ctx.fillStyle = `rgba(255,250,236,${0.4 * a})`;
        ctx.fill("evenodd");
      }
      const sx = FX.lerp(bx0 - 200, bx1 + 200, FX.clamp((t - TS) / 0.8, 0, 1));
      const sg = ctx.createLinearGradient(sx - 160, 0, sx + 160, 0);
      sg.addColorStop(0, "rgba(255,255,255,0)");
      sg.addColorStop(0.5, `rgba(255,255,255,${0.7 * a})`);
      sg.addColorStop(1, "rgba(255,255,255,0)");
      ctx.shadowColor = "transparent";
      band();
      ctx.fillStyle = sg;
      ctx.fill("evenodd");
      ctx.restore();
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 55, alpha: 0.4, size: 2, speed: 12 });
  },
});
