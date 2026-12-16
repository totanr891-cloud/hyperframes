// PYR-BEAM: close cutaway of the King's Chamber ceiling: nine granite beams over the chamber and
// the stacked relieving chambers above, set in limestone. On "25" the beams start to glow
// red-orange one by one; by "80" the whole stack burns. "25–80 / TONNES".
const T25 = C.t25 ?? 1.22,
  T80 = C.t80 ?? 1.94;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.72,
  images: { lime: "assets/tex/limestone.jpg", gr: "assets/tex/granite_proc.jpg" },
  setup(im) {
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
    const r = FX.rng(25);
    // limestone masonry around
    const c = document.createElement("canvas");
    c.width = 1920;
    c.height = 1080;
    const g = c.getContext("2d");
    tileM(g, im.lime, 1920, 1080, 550, 630);
    g.globalCompositeOperation = "multiply";
    g.fillStyle = "rgb(150,112,80)";
    g.fillRect(0, 0, 1920, 1080);
    g.globalCompositeOperation = "source-over";
    g.strokeStyle = "rgba(30,18,8,0.45)";
    g.lineWidth = 2;
    for (let y = 0; y < 1080; y += 64) {
      g.beginPath();
      g.moveTo(0, y);
      g.lineTo(1920, y);
      g.stroke();
      for (let x = (y / 64) % 2 ? 0 : 70; x < 1920; x += 140) {
        g.beginPath();
        g.moveTo(x, y);
        g.lineTo(x, y + 64);
        g.stroke();
      }
    }
    // beams: rows of granite beams; row 0 = chamber ceiling (9 beams)
    const beams = [];
    const X0 = 420,
      X1 = 1500,
      rows = [
        [820, 46],
        [690, 42],
        [570, 40],
        [455, 38],
        [345, 36],
      ];
    rows.forEach(([y, h], ri) => {
      const n = 9,
        w = (X1 - X0) / n;
      for (let i = 0; i < n; i++)
        beams.push({ ri, x: X0 + i * w + 2, y, w: w - 4, h, sx: r() * 1000, sy: r() * 600 });
    });
    // bake each beam's granite
    const tex = document.createElement("canvas");
    tex.width = 1920;
    tex.height = 1080;
    const tg = tex.getContext("2d");
    beams.forEach((b) => {
      tg.drawImage(im.gr, b.sx, b.sy, b.w * 1.4, b.h * 1.4, b.x, b.y, b.w, b.h);
    });
    tg.globalCompositeOperation = "source-atop";
    const lg = tg.createLinearGradient(0, 300, 0, 900);
    lg.addColorStop(0, "rgba(255,220,190,0.15)");
    lg.addColorStop(1, "rgba(0,0,0,0.25)");
    tg.fillStyle = lg;
    tg.fillRect(0, 0, 1920, 1080);
    return { wall: c, beams, tex, X0, X1 };
  },
  draw(ctx, t, im, S) {
    const z = 1 + 0.05 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.translate(960, 600);
    ctx.scale(z, z);
    ctx.translate(-960, -600);
    ctx.drawImage(S.wall, 0, 0);
    // relieving chambers (dark gaps) and the chamber itself
    ctx.fillStyle = "rgba(14,9,5,0.92)";
    [
      [690 + 42, 820],
      [570 + 40, 690],
      [455 + 38, 570],
      [345 + 36, 455],
    ].forEach(([a, b]) => ctx.fillRect(S.X0, a, S.X1 - S.X0, b - a));
    ctx.fillRect(S.X0, 866, S.X1 - S.X0, 260);
    // gabled limestone roof on top
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(S.X0 - 40, 345);
    ctx.lineTo(960, 170);
    ctx.lineTo(S.X1 + 40, 345);
    ctx.closePath();
    ctx.fillStyle = "rgba(120,86,56,0.9)";
    ctx.fill();
    ctx.strokeStyle = "rgba(255,220,170,0.4)";
    ctx.lineWidth = 3;
    ctx.stroke();
    ctx.restore();
    ctx.drawImage(S.tex, 0, 0);
    // granite sarcophagus in the chamber, lit softly
    ctx.fillStyle = "#3a2a28";
    ctx.fillRect(1180, 960, 210, 80);
    ctx.fillStyle = "rgba(255,220,180,0.15)";
    ctx.fillRect(1180, 960, 210, 6);
    // glow: beams light from the ceiling row upward, between "25" and "80"
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    S.beams.forEach((b, i) => {
      const order = b.ri * 9 + (b.ri % 2 ? 8 - (i % 9) : i % 9);
      const t0 = T25 - 0.05 + (order / 45) * (T80 - T25 + 0.2);
      const a = FX.clamp((t - t0) / 0.25, 0, 1);
      if (a <= 0) return;
      const fl = 0.85 + 0.15 * Math.sin(t * 6 + i);
      ctx.fillStyle = `rgba(255,96,30,${0.55 * a * fl})`;
      ctx.fillRect(b.x, b.y, b.w, b.h);
      ctx.shadowColor = `rgba(255,120,40,${0.9 * a})`;
      ctx.shadowBlur = 26;
      ctx.fillStyle = `rgba(255,170,90,${0.35 * a})`;
      ctx.fillRect(b.x + 3, b.y + 3, b.w - 6, b.h - 6);
      ctx.shadowBlur = 0;
    });
    ctx.restore();
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 25, alpha: 0.45, size: 2.2, speed: 10 });
    Scene.Lbl.draw(
      ctx,
      {
        text: "25 – 80",
        sub: "Tonnes",
        style: "num",
        x: 96,
        y: 92,
        t0: T25,
        dur: Math.min(1.85, DUR - T25),
      },
      t,
    );
  },
});
