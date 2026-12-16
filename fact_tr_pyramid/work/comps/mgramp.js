// MG-RAMP: the Hatnub ramp (after the 2018 find): a steep central ramp between two stairways,
// with rows of post holes. The camera climbs the ramp; on "khambon" (posts) the post holes light
// up one by one; on "chadhai" a slope line is drawn at the real angle (20% = 11.3°), "> 20% / SLOPE".
const TK = C.khambe ?? 2.19,
  TC = (C.seedhi ?? 0.11) + 2.9,
  TP = C.p20 ?? 3.41;
const VX = 960,
  VY = 140; // vanishing point
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.66,
  images: { lime: "assets/tex/limestone.jpg", bg: "assets/tex/bg_desert_blur.jpg" },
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
    const c = document.createElement("canvas");
    c.width = 1920;
    c.height = 1080;
    const g = c.getContext("2d");
    tileM(g, im.lime, 1920, 1080, 550, 630);
    g.globalCompositeOperation = "multiply";
    g.fillStyle = "rgb(214,174,128)";
    g.fillRect(0, 0, 1920, 1080);
    return { rock: c };
  },
  draw(ctx, t, im, S) {
    // sky + cliff
    ctx.save();
    FX.cover(ctx, im.bg, -20, -60, 1960, 700, 1.0);
    ctx.restore();
    ctx.fillStyle = "rgba(255,200,140,0.15)";
    ctx.fillRect(0, 0, 1920, 400);
    // ground plane in perspective (rock texture); stretch so it reads as receding
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(0, 1080);
    ctx.lineTo(0, 330);
    ctx.quadraticCurveTo(960, 60, 1920, 330);
    ctx.lineTo(1920, 1080);
    ctx.clip();
    ctx.drawImage(S.rock, 0, 90, 1920, 990);
    let g = ctx.createLinearGradient(0, 120, 0, 1080);
    g.addColorStop(0, "rgba(255,226,180,0.35)");
    g.addColorStop(1, "rgba(40,24,10,0.35)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 100, 1920, 980);
    ctx.restore();
    // perspective helper: lateral x (-1..1 of a 1000 px half-width at the bottom) and depth d (0 near .. 1 far)
    const P = (x, d) => {
      const k = 1 / (1 + 1.6 * Math.max(0, d));
      const y = VY + (1080 - VY) * k;
      return [VX + x * 1000 * k, y];
    };
    const climb = 0.5 * FX.ease.inOut(FX.clamp(t / (DUR - 0.3), 0, 1)); // camera moves up the ramp
    const strip = (x0, x1, col) => {
      ctx.beginPath();
      const a = P(x0, 0),
        b = P(x1, 0),
        c = P(x1, 60),
        d = P(x0, 60);
      ctx.moveTo(...a);
      ctx.lineTo(...b);
      ctx.lineTo(...c);
      ctx.lineTo(...d);
      ctx.closePath();
      ctx.fillStyle = col;
      ctx.fill();
    };
    strip(-0.32, 0.32, "rgba(150,112,72,0.55)"); // ramp bed
    strip(-0.62, -0.34, "rgba(120,90,58,0.55)");
    strip(0.34, 0.62, "rgba(120,90,58,0.55)"); // stairs
    // ramp edges
    ctx.strokeStyle = "rgba(255,226,180,0.55)";
    ctx.lineWidth = 2;
    for (const x of [-0.62, -0.34, -0.32, 0.32, 0.34, 0.62]) {
      ctx.beginPath();
      ctx.moveTo(...P(x, 0));
      ctx.lineTo(...P(x, 60));
      ctx.stroke();
    }
    // stair treads + post holes scroll toward the camera as it climbs
    const holes = [];
    for (let k = 0; k < 40; k++) {
      const d = k * 0.16 - climb * 2;
      if (d < 0 || d > 6) continue;
      const a = FX.clamp(1 - d / 6, 0, 1);
      ctx.strokeStyle = `rgba(40,24,10,${0.5 * a})`;
      ctx.lineWidth = Math.max(1, 3 * a);
      for (const [x0, x1] of [
        [-0.62, -0.34],
        [0.34, 0.62],
      ]) {
        ctx.beginPath();
        ctx.moveTo(...P(x0, d));
        ctx.lineTo(...P(x1, d));
        ctx.stroke();
      }
      if (k % 3 === 1) {
        holes.push([-0.48, d, k]);
        holes.push([0.48, d, k]);
      }
    }
    holes.forEach(([x, d, _k], _i) => {
      const [hx, hy] = P(x, d),
        s = Math.max(0.02, (hy - VY) / (1080 - VY));
      const lt = TK - 0.1 + (d / 6) * 0.8 + (x > 0 ? 0.05 : 0),
        la = FX.clamp((t - lt) / 0.2, 0, 1);
      ctx.fillStyle = "rgba(18,10,4,0.85)";
      ctx.beginPath();
      ctx.ellipse(hx, hy, 34 * s, 13 * s, 0, 0, 6.283);
      ctx.fill();
      if (la > 0) {
        ctx.save();
        ctx.globalCompositeOperation = "screen";
        const gg = ctx.createRadialGradient(hx, hy, 1, hx, hy, 70 * s);
        gg.addColorStop(0, `rgba(255,214,140,${0.9 * la})`);
        gg.addColorStop(1, "rgba(232,176,74,0)");
        ctx.fillStyle = gg;
        ctx.fillRect(hx - 70 * s, hy - 70 * s, 140 * s, 140 * s);
        ctx.restore();
        ctx.strokeStyle = `rgba(232,176,74,${la})`;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.ellipse(hx, hy, 34 * s, 13 * s, 0, 0, 6.283);
        ctx.stroke();
      }
    });
    // slope line at the real angle (20% grade = 11.31°), drawn left to right in a side inset
    const sa = FX.clamp((t - TC + 0.1) / 0.5, 0, 1);
    if (sa > 0) {
      const x0 = 1180,
        y0 = 900,
        L = 600,
        ang = Math.atan(0.2);
      ctx.save();
      ctx.globalAlpha = Math.min(1, sa * 1.5);
      ctx.fillStyle = "rgba(12,8,5,0.55)";
      ctx.fillRect(x0 - 50, y0 - 210, L + 120, 260);
      ctx.strokeStyle = "rgba(244,238,226,0.6)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(x0, y0);
      ctx.lineTo(x0 + L, y0);
      ctx.stroke();
      const u = FX.ease.out(sa);
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 8;
      ctx.shadowColor = "rgba(232,176,74,0.8)";
      ctx.shadowBlur = 14;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(x0, y0);
      ctx.lineTo(x0 + L * u * Math.cos(ang), y0 - L * u * Math.sin(ang));
      ctx.stroke();
      ctx.shadowBlur = 0;
      ctx.lineWidth = 2;
      ctx.strokeStyle = "rgba(244,238,226,0.9)";
      ctx.beginPath();
      ctx.arc(x0, y0, 150, -ang * u, 0);
      ctx.stroke();
      ctx.restore();
    }
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 20, alpha: 0.45, size: 2.2, speed: 12 });
    Scene.Lbl.draw(
      ctx,
      {
        text: "> 20%",
        sub: "Slope",
        style: "num",
        x: 96,
        y: 92,
        t0: TP,
        dur: Math.min(1.8, DUR - TP),
      },
      t,
    );
  },
});
