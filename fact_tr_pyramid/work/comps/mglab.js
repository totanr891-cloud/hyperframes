// MG-LAB: background E (science navy). A lab tray of sand with a model sledge and a spring gauge;
// fine particles, soft cyan glow. Lower-third "UNIVERSITY OF AMSTERDAM / 2014" (continues the NL hit).
const TT = C.test ?? 0.91;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.7,
  images: { sand: "assets/tex/sand_grains.jpg", wood: "assets/tex/wood.jpg" },
  draw(ctx, t, im) {
    ctx.fillStyle = "#070b12";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(1100, 520, 40, 1100, 520, 1000);
    g.addColorStop(0, "rgba(111,211,232,0.18)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.strokeStyle = "rgba(111,211,232,0.06)";
    ctx.lineWidth = 1;
    for (let x = 0; x < 1920; x += 60) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, 1080);
      ctx.stroke();
    }
    const z = 1 + 0.04 * t;
    ctx.save();
    ctx.translate(1100, 640);
    ctx.scale(z, z);
    ctx.translate(-1100, -640);
    // tray (perspective box) with sand
    const tx0 = 560,
      tx1 = 1640,
      ty = 640,
      d = 120;
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(tx0, ty);
    ctx.lineTo(tx1, ty);
    ctx.lineTo(tx1 - 70, ty - d);
    ctx.lineTo(tx0 + 70, ty - d);
    ctx.closePath();
    ctx.clip();
    FX.cover(ctx, im.sand, tx0, ty - d, tx1 - tx0, d, 1);
    ctx.fillStyle = "rgba(60,40,20,0.25)";
    ctx.fillRect(tx0, ty - d, tx1 - tx0, d);
    ctx.restore();
    ctx.fillStyle = "#1b2430";
    ctx.fillRect(tx0, ty, tx1 - tx0, 70);
    ctx.strokeStyle = "rgba(111,211,232,0.5)";
    ctx.lineWidth = 2;
    ctx.strokeRect(tx0, ty, tx1 - tx0, 70);
    // model sledge moving a little on "test"
    const sx = 860 + 90 * FX.ease.inOut(FX.clamp((t - TT + 0.2) / 0.8, 0, 1));
    ctx.save();
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 16;
    FX.coverClip(ctx, im.wood, sx - 120, ty - 92, 240, 30, 1);
    ctx.restore();
    ctx.fillStyle = "#cbb79a";
    ctx.fillRect(sx - 90, ty - 160, 180, 70);
    ctx.fillStyle = "rgba(255,255,255,0.18)";
    ctx.fillRect(sx - 90, ty - 160, 180, 6);
    // cord to the gauge
    const gx = 1500,
      gy = ty - 120;
    ctx.strokeStyle = "rgba(230,240,245,0.85)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(sx + 120, ty - 80);
    ctx.lineTo(gx - 60, gy);
    ctx.stroke();
    ctx.fillStyle = "#c9d3da";
    ctx.fillRect(gx - 60, gy - 14, 180, 28);
    ctx.fillStyle = "#6FD3E8";
    ctx.fillRect(gx - 50, gy - 6, 60 + 40 * Math.sin(t * 3) * 0.2, 12);
    ctx.restore();
    // floating particles
    const r = FX.rng(7);
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    for (let i = 0; i < 90; i++) {
      const x = (r() * 1920 + t * (10 + r() * 20)) % 1920,
        y = r() * 1080 + Math.sin(t + i) * 8;
      ctx.fillStyle = `rgba(111,211,232,${0.15 + r() * 0.3})`;
      ctx.fillRect(x, y, 2, 2);
    }
    ctx.restore();
    Scene.Lbl.draw(
      ctx,
      {
        text: "University of Amsterdam",
        sub: "2014",
        style: "lbl",
        x: 96,
        y: 92,
        t0: 0.02,
        dur: DUR,
      },
      t,
    );
  },
});
