// MG-GRANITE: hard cut to a huge granite block in darkness. A raking light slides across its face
// and finds the crystals; slow push in. "UP TO 80 / TONNES" on "80".
const T80 = C.t80 ?? 2.07;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.78,
  images: { gr: "assets/tex/granite_proc.jpg" },
  setup(im) {
    // three faces baked from the granite texture, each with its own base light
    const face = (w, h, sx, sy, tint) => {
      const c = document.createElement("canvas");
      c.width = w;
      c.height = h;
      const g = c.getContext("2d");
      g.drawImage(
        im.gr,
        sx,
        sy,
        Math.min(im.gr.width - sx, w),
        Math.min(im.gr.height - sy, h),
        0,
        0,
        w,
        h,
      );
      g.globalCompositeOperation = "multiply";
      g.fillStyle = tint;
      g.fillRect(0, 0, w, h);
      g.globalCompositeOperation = "source-over";
      // chisel/saw marks: faint horizontal bands
      const r = FX.rng(w + h);
      for (let y = 0; y < h; y += 18 + r() * 30) {
        g.fillStyle = `rgba(0,0,0,${0.05 + r() * 0.06})`;
        g.fillRect(0, y, w, 2 + r() * 3);
      }
      return c;
    };
    return {
      front: face(1100, 520, 0, 0, "rgb(176,150,142)"),
      top: face(1100, 300, 200, 420, "rgb(206,182,170)"),
      side: face(360, 520, 900, 100, "rgb(96,80,76)"),
    };
  },
  draw(ctx, t, im, S) {
    // darkness with a faint warm floor
    ctx.fillStyle = "#070505";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(900, 900, 20, 900, 900, 900);
    g.addColorStop(0, "rgba(90,60,40,0.35)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    const z = 1.0 + 0.07 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.translate(900, 600);
    ctx.scale(z, z);
    ctx.translate(-900, -600);
    // geometry: front face, top face receding up-right, side face on the right
    const fx = 300,
      fy = 420,
      fw = 1100,
      fh = 520,
      dx = 300,
      dy = -170;
    // contact shadow
    g = ctx.createRadialGradient(
      fx + fw / 2 + 120,
      fy + fh + 10,
      10,
      fx + fw / 2 + 120,
      fy + fh + 10,
      900,
    );
    g.addColorStop(0, "rgba(0,0,0,0.85)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, fy + fh - 60, 1920, 300);
    // top face (affine: x along width, y along depth)
    ctx.save();
    ctx.save();
    ctx.transform(fw / S.top.width, 0, dx / S.top.height, dy / S.top.height, fx, fy);
    ctx.drawImage(S.top, 0, 0);
    ctx.restore();
    // side face
    ctx.save();
    ctx.transform(dx / S.side.width, dy / S.side.width, 0, fh / S.side.height, fx + fw, fy);
    ctx.drawImage(S.side, 0, 0);
    ctx.restore();
    // front face
    ctx.drawImage(S.front, fx, fy, fw, fh);
    ctx.restore();
    // raking light: a warm band sweeping left to right across the front and top
    const sx = FX.lerp(
      fx - 500,
      fx + fw + 300,
      FX.ease.inOut(FX.clamp((t - 0.1) / (DUR - 0.2), 0, 1)),
    );
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(fx, fy);
    ctx.lineTo(fx + dx, fy + dy);
    ctx.lineTo(fx + fw + dx, fy + dy);
    ctx.lineTo(fx + fw + dx, fy + fh + dy);
    ctx.lineTo(fx + fw, fy + fh);
    ctx.lineTo(fx, fy + fh);
    ctx.closePath();
    ctx.clip();
    ctx.globalCompositeOperation = "screen";
    g = ctx.createLinearGradient(sx - 420, 0, sx + 420, 0);
    g.addColorStop(0, "rgba(255,170,100,0)");
    g.addColorStop(0.5, "rgba(255,190,130,0.5)");
    g.addColorStop(1, "rgba(255,170,100,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // crystal sparkle near the light
    const r = FX.rng(808);
    for (let i = 0; i < 260; i++) {
      const x = fx + r() * (fw + dx),
        y = fy + dy + r() * (fh - dy),
        d = Math.abs(x - sx);
      if (d > 380) continue;
      const a = (1 - d / 380) * (0.5 + 0.5 * Math.sin(t * 9 + i * 1.7));
      ctx.fillStyle = `rgba(255,240,220,${0.8 * a})`;
      ctx.fillRect(x, y, 2.2, 2.2);
    }
    ctx.restore();
    // edge highlights
    ctx.save();
    ctx.strokeStyle = "rgba(255,214,170,0.45)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(fx, fy);
    ctx.lineTo(fx + fw, fy);
    ctx.lineTo(fx + fw + dx, fy + dy);
    ctx.stroke();
    ctx.restore();
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 70, seed: 80, alpha: 0.55, size: 2.4, speed: 10 });
    Scene.Lbl.draw(
      ctx,
      {
        text: "UP TO 80",
        sub: "Tonnes",
        style: "num",
        x: 96,
        y: 92,
        t0: T80,
        dur: Math.min(1.8, DUR - T80),
      },
      t,
    );
  },
});
