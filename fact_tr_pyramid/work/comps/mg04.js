// MG-04: one working day in time-lapse: the sun crosses, shadows sweep, blocks land on the rising pyramid
const T240 = C.d240 ?? 1.24;
const L = (a, b, u) => [FX.lerp(a[0], b[0], u), FX.lerp(a[1], b[1], u)];
const poly = (ctx, P) => {
  ctx.beginPath();
  P.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
  ctx.closePath();
};
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.55,
  images: {
    lime: "assets/p1/lime.jpg",
    dunes: "assets/p1/dunes.jpg",
    blk: "assets/mg12/block.png",
  },
  setup(_im) {
    return { pat: null };
  },
  draw(ctx, t, im, S) {
    if (!S.pat) S.pat = ctx.createPattern(im.lime, "repeat");
    const u = FX.clamp(t / DUR, 0, 1);
    const th = FX.lerp(0.12, 2.95, u); // sun angle: dawn -> dusk
    const alt = Math.sin(th);
    // sky by time of day
    const warm = 1 - alt;
    let g = ctx.createLinearGradient(0, 0, 0, 820);
    g.addColorStop(
      0,
      `rgb(${FX.lerp(70, 40, warm) | 0},${FX.lerp(110, 50, warm) | 0},${FX.lerp(150, 90, warm) | 0})`,
    );
    g.addColorStop(
      0.65,
      `rgb(${FX.lerp(226, 238, warm) | 0},${FX.lerp(200, 140, warm) | 0},${FX.lerp(160, 90, warm) | 0})`,
    );
    g.addColorStop(
      1,
      `rgb(${FX.lerp(240, 250, warm) | 0},${FX.lerp(214, 170, warm) | 0},${FX.lerp(170, 110, warm) | 0})`,
    );
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // sun
    const sx = FX.lerp(60, 1860, (th - 0.12) / 2.83),
      sy = 760 - alt * 560;
    g = ctx.createRadialGradient(sx, sy, 0, sx, sy, 420);
    g.addColorStop(0, "rgba(255,246,220,1)");
    g.addColorStop(0.06, "rgba(255,236,190,0.95)");
    g.addColorStop(0.2, "rgba(255,200,120,0.35)");
    g.addColorStop(1, "rgba(255,170,90,0)");
    ctx.globalCompositeOperation = "screen";
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.globalCompositeOperation = "source-over";
    // desert ground (real sand texture), tinted by the light
    ctx.drawImage(im.dunes, 0, 380, 880, 330, -40, 760, 2000, 340);
    g = ctx.createLinearGradient(0, 760, 0, 1080);
    g.addColorStop(0, `rgba(255,${(190 - warm * 60) | 0},${(130 - warm * 50) | 0},0.35)`);
    g.addColorStop(1, "rgba(30,16,8,0.45)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 760, 1920, 320);
    // pyramid under construction (3/4 view)
    const FL = [560, 900],
      FR = [1210, 935],
      BR = [1560, 842],
      A = [1070, 250];
    const hf = 0.56 + 0.04 * u;
    const FLt = L(FL, A, hf),
      FRt = L(FR, A, hf),
      BRt = L(BR, A, hf),
      BLt = L([900, 812], A, hf);
    // cast shadow on the ground, away from the sun
    const dir = Math.cos(th) > 0 ? 1 : -1,
      len = FX.clamp(0.25 / Math.max(alt, 0.12), 0.3, 2.4);
    ctx.save();
    ctx.globalAlpha = 0.42 * FX.clamp(alt * 2.2, 0.3, 1);
    ctx.fillStyle = "rgb(40,24,14)";
    const tip = [FX.lerp(1070, 1070 + dir * 900 * len, 1), 900 + 40 * len];
    poly(ctx, [FL, FR, BR, tip]);
    ctx.filter = "none";
    ctx.fill();
    ctx.restore();
    const face = (P, light, rows) => {
      ctx.save();
      poly(ctx, P);
      ctx.clip();
      ctx.fillStyle = S.pat;
      ctx.fillRect(0, 0, 1920, 1080);
      // courses and joints
      ctx.strokeStyle = "rgba(60,40,24,0.55)";
      ctx.lineWidth = 1.4;
      for (let k = 1; k < rows; k++) {
        const a = L(P[0], P[3], k / rows),
          b = L(P[1], P[2], k / rows);
        ctx.beginPath();
        ctx.moveTo(a[0], a[1]);
        ctx.lineTo(b[0], b[1]);
        ctx.stroke();
        const n = 26 - k;
        for (let j = 0; j < n; j++) {
          const v = (j + (k % 2) * 0.5) / n;
          const p = L(a, b, v),
            q = L(L(P[0], P[3], (k - 1) / rows), L(P[1], P[2], (k - 1) / rows), v);
          ctx.beginPath();
          ctx.moveTo(p[0], p[1]);
          ctx.lineTo(q[0], q[1]);
          ctx.stroke();
        }
      }
      ctx.fillStyle = `rgba(28,22,24,${(1 - light) * 0.78})`;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.fillStyle = `rgba(255,190,110,${light * 0.16})`;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.restore();
    };
    const lf = FX.clamp(0.3 + 0.75 * Math.max(0, Math.cos(th) * 0.8 + alt * 0.5), 0, 1);
    const lr = FX.clamp(0.3 + 0.75 * Math.max(0, -Math.cos(th) * 0.8 + alt * 0.5), 0, 1);
    face([FL, FR, FRt, FLt], lf, 15);
    face([FR, BR, BRt, FRt], lr, 15);
    // top working platform
    ctx.save();
    poly(ctx, [FLt, FRt, BRt, BLt]);
    ctx.clip();
    ctx.fillStyle = S.pat;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.fillStyle = `rgba(255,214,160,${0.1 + alt * 0.12})`;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.restore();
    // rim light on the sunlit edge
    ctx.save();
    ctx.strokeStyle = `rgba(255,220,160,${0.5 * alt + 0.2})`;
    ctx.lineWidth = 2;
    ctx.beginPath();
    if (dir > 0) {
      ctx.moveTo(FL[0], FL[1]);
      ctx.lineTo(FLt[0], FLt[1]);
    } else {
      ctx.moveTo(BR[0], BR[1]);
      ctx.lineTo(BRt[0], BRt[1]);
    }
    ctx.stroke();
    ctx.restore();
    // blocks landing on the platform, one after another
    const r = FX.rng(3);
    for (let k = 0; k < 26; k++) {
      const ta = 0.08 + k * 0.105,
        a = FX.clamp((t - ta) / 0.22, 0, 1);
      const px = r(),
        py = r();
      if (a <= 0) continue;
      const base = L(L(FLt, FRt, px), L(BLt, BRt, px), py * 0.8 + 0.1);
      const e = FX.ease.out(a),
        w = 46,
        h = 31;
      const y = base[1] - h * 0.8 - (1 - e) * 90;
      ctx.globalAlpha = 0.35 * e;
      ctx.fillStyle = "#2a160a";
      ctx.beginPath();
      ctx.ellipse(base[0], base[1] - 4, w * 0.55, 6, 0, 0, 6.283);
      ctx.fill();
      ctx.globalAlpha = 1;
      ctx.drawImage(im.blk, base[0] - w / 2, y, w, h);
      if (a < 1 && a > 0.75) {
        ctx.globalAlpha = (1 - a) * 3;
        ctx.fillStyle = "rgba(230,200,150,0.6)";
        ctx.beginPath();
        ctx.ellipse(base[0], base[1] - 6, 40, 10, 0, 0, 6.283);
        ctx.fill();
        ctx.globalAlpha = 1;
      }
    }
    ctx.globalAlpha = 1;
    // haze + dust
    g = ctx.createLinearGradient(0, 600, 0, 1000);
    g.addColorStop(0, "rgba(255,210,160,0)");
    g.addColorStop(0.5, `rgba(255,200,140,${0.12 + warm * 0.08})`);
    g.addColorStop(1, "rgba(255,200,140,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 8, alpha: 0.4, speed: 30 });
    Scene.Lbl.draw(
      ctx,
      {
        text: "≈ 240",
        sub: "Blocks a day",
        style: "num",
        x: 96,
        y: 92,
        t0: T240,
        dur: Math.min(1.75, DUR - T240),
      },
      t,
    );
  },
});
