// MG-DUST: "nobody knows yet". Black space, dust only, no text.
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.8,
  draw(ctx, t) {
    ctx.fillStyle = "#050404";
    ctx.fillRect(0, 0, 1920, 1080);
    const g = ctx.createRadialGradient(1300, 300, 10, 1300, 300, 900);
    g.addColorStop(0, "rgba(255,200,140,0.07)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    FX.dust(ctx, 1920, 1080, t, { n: 140, seed: 77, alpha: 0.65, size: 2.6, speed: 8 });
  },
});
