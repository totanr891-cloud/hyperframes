// MG-TOMBS: the workers' tombs (respectful, no remains shown). A small cutaway: low mud-brick and
// stone tomb chapels on the sand at dusk; below the surface, shafts lead to small chambers with
// pottery jars beside them. "WORKERS' TOMBS" / "BUILDERS OF THE PYRAMID".
const TK = C.kabrein ?? 0.11,
  TB = C.banane ?? 1.53;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.68,
  images: {
    sand: "assets/tex/sand_grains.jpg",
    lime: "assets/tex/limestone.jpg",
    bg: "assets/tex/bg_desert_blur.jpg",
  },
  draw(ctx, t, im) {
    const GY = 470;
    ctx.save();
    FX.cover(ctx, im.bg, -20, -60, 1960, 700, 1.0);
    ctx.restore();
    let g = ctx.createLinearGradient(0, 0, 0, GY);
    g.addColorStop(0, "rgba(30,24,44,0.55)");
    g.addColorStop(1, "rgba(255,150,80,0.22)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, GY);
    // distant pyramid silhouette on the horizon (the reason they are here)
    ctx.fillStyle = "rgba(60,40,30,0.75)";
    ctx.beginPath();
    ctx.moveTo(1240, GY);
    ctx.lineTo(1480, GY - 230);
    ctx.lineTo(1720, GY);
    ctx.fill();
    // cutaway ground
    const z = 1 + 0.035 * t;
    ctx.save();
    ctx.translate(960, 640);
    ctx.scale(z, z);
    ctx.translate(-960, -640);
    ctx.save();
    ctx.beginPath();
    ctx.rect(0, GY, 1920, 700);
    ctx.clip();
    FX.cover(ctx, im.sand, 0, GY, 1920, 620, 1);
    g = ctx.createLinearGradient(0, GY, 0, 1080);
    g.addColorStop(0, "rgba(180,130,80,0.45)");
    g.addColorStop(1, "rgba(40,24,12,0.8)");
    ctx.fillStyle = g;
    ctx.fillRect(0, GY, 1920, 620);
    ctx.restore();
    ctx.fillStyle = "rgba(255,226,180,0.7)";
    ctx.fillRect(0, GY - 1, 1920, 2);
    // three tombs: chapel on top, shaft, chamber, jars
    const tombs = [
      [420, 0.0],
      [900, 0.18],
      [1380, 0.36],
    ];
    tombs.forEach(([x, d], i) => {
      const a = FX.clamp((t - TK - d) / 0.5, 0, 1);
      if (a <= 0) return;
      ctx.save();
      ctx.globalAlpha = a;
      // chapel (mud brick + limestone)
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(x - 130, GY);
      ctx.lineTo(x - 110, GY - 120);
      ctx.lineTo(x + 110, GY - 120);
      ctx.lineTo(x + 130, GY);
      ctx.closePath();
      ctx.clip();
      FX.cover(ctx, im.lime, x - 140, GY - 130, 280, 140, 1);
      ctx.fillStyle = "rgba(150,100,60,0.35)";
      ctx.fillRect(x - 140, GY - 130, 280, 140);
      ctx.strokeStyle = "rgba(40,22,10,0.4)";
      ctx.lineWidth = 1.5;
      for (let y = GY - 112; y < GY; y += 16) {
        ctx.beginPath();
        ctx.moveTo(x - 140, y);
        ctx.lineTo(x + 140, y);
        ctx.stroke();
      }
      ctx.restore();
      ctx.fillStyle = "rgba(20,12,6,0.85)";
      ctx.fillRect(x - 16, GY - 70, 32, 70); // false door niche
      // shaft and chamber
      const sd = 160 + 60 * (i % 2),
        cw = 200;
      ctx.fillStyle = "rgba(14,9,5,0.88)";
      ctx.fillRect(x - 28, GY, 56, sd);
      ctx.fillRect(x - 28, GY + sd, cw, 110);
      ctx.strokeStyle = "rgba(232,176,74,0.55)";
      ctx.lineWidth = 2;
      ctx.strokeRect(x - 28, GY, 56, sd);
      ctx.strokeRect(x - 28, GY + sd, cw, 110);
      // pottery jars beside, lit warmly
      for (let j = 0; j < 3; j++) {
        const jx = x + 50 + j * 42,
          jy = GY + sd + 104,
          h = 54 - j * 6;
        const jg = ctx.createLinearGradient(jx - 14, 0, jx + 14, 0);
        jg.addColorStop(0, "#5a2e18");
        jg.addColorStop(0.4, "#b86a3a");
        jg.addColorStop(1, "#40200f");
        ctx.fillStyle = jg;
        ctx.beginPath();
        ctx.moveTo(jx - 6, jy - h);
        ctx.quadraticCurveTo(jx - 22, jy - h * 0.6, jx - 8, jy);
        ctx.lineTo(jx + 8, jy);
        ctx.quadraticCurveTo(jx + 22, jy - h * 0.6, jx + 6, jy - h);
        ctx.closePath();
        ctx.fill();
        ctx.fillStyle = "#2c160b";
        ctx.fillRect(jx - 7, jy - h - 4, 14, 5);
      }
      const lg = ctx.createRadialGradient(x + 90, GY + sd + 70, 4, x + 90, GY + sd + 70, 150);
      lg.addColorStop(0, "rgba(255,180,100,0.28)");
      lg.addColorStop(1, "rgba(255,150,60,0)");
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      ctx.fillStyle = lg;
      ctx.fillRect(x - 60, GY + sd - 80, 300, 300);
      ctx.restore();
      ctx.restore();
    });
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 16, alpha: 0.4, size: 2, speed: 9 });
    Scene.Lbl.draw(
      ctx,
      { text: "Workers' tombs", style: "lbl", x: 96, y: 92, t0: TK, dur: TB - TK - 0.08 },
      t,
    );
    Scene.Lbl.draw(
      ctx,
      {
        text: "The builders",
        sub: "Of the pyramid",
        style: "lbl",
        x: 96,
        y: 92,
        t0: TB,
        dur: Math.min(1.6, DUR - TB),
      },
      t,
    );
  },
});
