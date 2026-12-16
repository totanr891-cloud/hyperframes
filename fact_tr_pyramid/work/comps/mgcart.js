// MG-CART: "marks with King Khufu's name were found there". Raking lamp light sweeps a quarry
// wall; a gold graphic cartouche frame (the royal name ring, drawn as a graphic, no invented
// signs inside) draws on; "KHUFU'S NAME" / "AT HATNUB".
const TN = C.nishan ?? 1.92,
  TK = C.khufu ?? 0.9;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.75,
  images: { lime: "assets/tex/limestone.jpg" },
  draw(ctx, t, im) {
    ctx.save();
    FX.cover(ctx, im.lime, -60 + t * 10, -40, 2040, 1160, 1.08);
    ctx.restore();
    ctx.fillStyle = "rgba(30,18,8,0.55)";
    ctx.fillRect(0, 0, 1920, 1080);
    // raking light from the left, sweeping
    const lx = FX.lerp(-300, 1300, FX.ease.inOut(FX.clamp(t / DUR, 0, 1)));
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    const g = ctx.createRadialGradient(lx, 520, 40, lx, 520, 900);
    g.addColorStop(0, "rgba(255,190,110,0.55)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.restore();
    // cartouche frame: rounded ring + tie bar, drawn on from the bottom, gold, clearly graphic
    const u = FX.ease.inOut(FX.clamp((t - TK + 0.1) / 0.9, 0, 1));
    if (u > 0) {
      const cx = 1180,
        cy = 540,
        w = 250,
        h = 560,
        r = w / 2;
      ctx.save();
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 7;
      ctx.shadowColor = "rgba(232,176,74,0.85)";
      ctx.shadowBlur = 22;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.roundRect(cx - w / 2, cy - h / 2, w, h, r);
      const per = 2 * (h - w) + Math.PI * w;
      ctx.setLineDash([per * u, per]);
      ctx.stroke();
      ctx.setLineDash([]);
      const ba = FX.clamp((u - 0.8) / 0.2, 0, 1);
      if (ba > 0) {
        ctx.globalAlpha = ba;
        ctx.beginPath();
        ctx.moveTo(cx - w / 2 - 20, cy + h / 2 + 24);
        ctx.lineTo(cx + w / 2 + 20, cy + h / 2 + 24);
        ctx.stroke();
      }
      ctx.restore();
    }
    FX.dust(ctx, 1920, 1080, t, { n: 60, seed: 9, alpha: 0.5, size: 2.2, speed: 10 });
    Scene.Lbl.draw(
      ctx,
      {
        text: "Khufu's name",
        sub: "At Hatnub",
        style: "lbl",
        x: 96,
        y: 92,
        t0: TN - 0.4,
        dur: Math.min(2, DUR - TN + 0.4),
      },
      t,
    );
  },
});
