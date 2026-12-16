// MG-03: the real pyramid (P3) separated from its sky; a thin measuring line climbs its edge: 146 m
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.5,
  images: { sky: "assets/p1/p3_sky.jpg", pyr: "assets/p1/p3_pyr.png" },
  draw(ctx, t, im) {
    const T = C.m146 ?? 0.68;
    const u = FX.clamp(t / DUR, 0, 1),
      e = FX.ease.inOut(u);
    // image space: 2400 x 1537. Pyramid apex (1289,312), base under the corner (1312,1160)
    const W0 = 2400,
      H0 = 1537;
    const s = ((FX.lerp(1.02, 1.1, e) * 1920) / W0) * 1.18;
    const fx = 1289,
      fy = 760;
    const ox = 960 - fx * s,
      oy = 560 - fy * s - FX.lerp(-12, 18, e);
    // sky plate moves less (parallax)
    const ss = s * 0.96,
      sox = 960 - fx * ss + FX.lerp(10, -10, e),
      soy = 560 - fy * ss;
    ctx.drawImage(im.sky, sox, soy, W0 * ss, H0 * ss);
    // warm haze over the horizon
    let g = ctx.createLinearGradient(0, 300, 0, 1080);
    g.addColorStop(0, "rgba(255,210,150,0)");
    g.addColorStop(0.62, "rgba(255,200,140,0.22)");
    g.addColorStop(1, "rgba(255,190,120,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.drawImage(im.pyr, ox, oy, W0 * s, H0 * s);
    // warm late light over the stone + teal shadows
    g = ctx.createLinearGradient(0, 0, 1920, 1080);
    g.addColorStop(0, "rgba(255,170,90,0.18)");
    g.addColorStop(1, "rgba(20,50,60,0.2)");
    ctx.globalCompositeOperation = "soft-light";
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.globalCompositeOperation = "source-over";
    // measuring line: base -> apex, offset left of the corner edge
    const bx = ox + 1262 * s,
      by = oy + 1168 * s,
      ay = oy + 312 * s;
    const lu = FX.ease.inOut(FX.clamp((t - (T - 0.45)) / 1.0, 0, 1));
    if (lu > 0) {
      const top = FX.lerp(by, ay, lu);
      ctx.save();
      ctx.lineCap = "round";
      ctx.shadowColor = "rgba(232,176,74,0.95)";
      ctx.shadowBlur = 16;
      ctx.strokeStyle = "rgba(232,176,74,0.95)";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(bx - 120, by);
      ctx.lineTo(bx - 120, top);
      ctx.stroke();
      ctx.shadowBlur = 0;
      ctx.strokeStyle = "rgba(255,250,236,0.95)";
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(bx - 120, by);
      ctx.lineTo(bx - 120, top);
      ctx.stroke();
      // ticks every ~10 m
      ctx.strokeStyle = "rgba(255,240,210,0.8)";
      ctx.lineWidth = 1.5;
      for (let k = 0; k <= 14; k++) {
        const yy = FX.lerp(by, ay, k / 14.6);
        if (yy < top) break;
        const L = k % 5 === 0 ? 16 : 8;
        ctx.beginPath();
        ctx.moveTo(bx - 120 - L, yy);
        ctx.lineTo(bx - 120, yy);
        ctx.stroke();
      }
      // end caps
      ctx.strokeStyle = "rgba(255,250,236,0.95)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(bx - 140, by);
      ctx.lineTo(bx - 100, by);
      ctx.stroke();
      if (lu >= 1) {
        ctx.beginPath();
        ctx.moveTo(bx - 140, ay);
        ctx.lineTo(bx - 100, ay);
        ctx.stroke();
      }
      // travelling light at the tip
      g = ctx.createRadialGradient(bx - 120, top, 0, bx - 120, top, 26);
      g.addColorStop(0, "rgba(255,246,220,0.95)");
      g.addColorStop(1, "rgba(255,200,120,0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(bx - 120, top, 26, 0, 6.283);
      ctx.fill();
      ctx.restore();
    }
    Scene.Lbl.draw(
      ctx,
      { text: "146 m", sub: "HEIGHT", style: "num", x: 96, y: 92, t0: T, dur: 1.75 },
      t,
    );
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 11, alpha: 0.35, size: 2, speed: 30 });
  },
});
