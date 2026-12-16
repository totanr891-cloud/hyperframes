// MGANK: Ankhhaf. No photo of the bust was available, so this is a museum-niche title card:
// a spotlight finds an empty plinth label, the name in serif, then the relation.
const TN = C.name ?? 0.74,
  TB = C.bhai ?? 2.02;
Scene.run({
  id: ID,
  dur: DUR,
  images: { lime: "assets/tex/limestone.jpg" },
  vignette: 0.7,
  draw(ctx, t, im) {
    ctx.fillStyle = "#0e0a07";
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.save();
    ctx.globalAlpha = 0.35;
    FX.cover(ctx, im.lime, -30 - t * 6, -20, 2000, 1120, 1);
    ctx.restore();
    ctx.fillStyle = "rgba(14,10,7,0.55)";
    ctx.fillRect(0, 0, 1920, 1080);
    // spotlight cone
    const s = FX.ease.out(FX.clamp(t / 0.7, 0, 1));
    let g = ctx.createRadialGradient(960, 480, 20, 960, 520, 620);
    g.addColorStop(0, `rgba(255,214,160,${0.42 * s})`);
    g.addColorStop(0.5, `rgba(200,140,80,${0.12 * s})`);
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.globalCompositeOperation = "screen";
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.globalCompositeOperation = "source-over";
    // thin gold frame lines (niche)
    ctx.save();
    ctx.globalAlpha = s;
    ctx.strokeStyle = "rgba(232,176,74,0.55)";
    ctx.lineWidth = 2;
    const w = 640 * FX.ease.inOut(FX.clamp(t / 0.9, 0, 1));
    ctx.strokeRect(960 - w / 2, 300, w, 470);
    ctx.restore();
    // name + relation
    const a = FX.clamp((t - TN + 0.05) / 0.45, 0, 1);
    if (a > 0) {
      ctx.save();
      ctx.globalAlpha = a;
      ctx.font = 'italic 500 72px "Cormorant Garamond"';
      ctx.fillStyle = "#E8B04A";
      ctx.shadowColor = "rgba(0,0,0,0.7)";
      ctx.shadowBlur = 16;
      const txt = "ANKHHAF";
      let W = 0;
      for (const ch of txt) W += ctx.measureText(ch).width + 10;
      let x = 960 - W / 2;
      ctx.beginPath();
      ctx.rect(960 - W / 2 - 10, 450, (W + 20) * FX.ease.out(a), 110);
      ctx.clip();
      for (const ch of txt) {
        ctx.fillText(ch, x, 530);
        x += ctx.measureText(ch).width + 10;
      }
      ctx.restore();
    }
    const b = FX.clamp((t - TB + 0.05) / 0.4, 0, 1);
    if (b > 0) {
      ctx.save();
      ctx.globalAlpha = b;
      ctx.font = '600 36px "Barlow Condensed"';
      ctx.fillStyle = "#B9A88A";
      const txt = "KHUFU'S HALF-BROTHER";
      let W = 0;
      for (const ch of txt) W += ctx.measureText(ch).width + 2.8;
      let x = 960 - W / 2;
      for (const ch of txt) {
        ctx.fillText(ch, x, 610 + (1 - b) * 8);
        x += ctx.measureText(ch).width + 2.8;
      }
      ctx.restore();
    }
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 4, alpha: 0.5, size: 2.2, speed: 14 });
  },
});
