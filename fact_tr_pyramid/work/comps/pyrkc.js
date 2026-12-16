// PYR-KC: schematic north-south cutaway of the Great Pyramid on a desert-dusk background.
// Passages are drawn in; the camera dives to the King's Chamber, which lights up on its words.
// Proportions follow the published sections (simplified; not to exact scale inside).
const TK = C.kc ?? 1.54;
const HM = 146.6,
  BH = 115.2; // height, half base (m)
const KC = { x0: 15, x1: 26, y0: 43, y1: 49 }; // chamber box (m), simplified
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.6,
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
    // bake the section at 8 px / m: 1840 x 1200 px around the pyramid (+ underground)
    const S = 8,
      W = Math.round(BH * 2 * S) + 80,
      H = Math.round((HM + 40) * S);
    const c = document.createElement("canvas");
    c.width = W;
    c.height = H;
    const g = c.getContext("2d");
    const P = (x, y) => [W / 2 + x * S, H - 40 * S - y * S];
    // ground
    g.fillStyle = "#3a2a1c";
    g.fillRect(0, P(0, 0)[1], W, 40 * S);
    g.save();
    g.globalAlpha = 0.18;
    g.drawImage(im.lime, 0, P(0, 0)[1], W, 40 * S);
    g.restore();
    // pyramid body
    g.save();
    g.beginPath();
    g.moveTo(...P(-BH, 0));
    g.lineTo(...P(0, HM));
    g.lineTo(...P(BH, 0));
    g.closePath();
    g.clip();
    tileM(g, im.lime, W, H, 550, 630);
    g.globalCompositeOperation = "multiply";
    g.fillStyle = "rgb(214,170,120)";
    g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = "source-over";
    g.fillStyle = "rgba(60,36,18,0.28)";
    for (let y = 0; y < HM; y += 2.6) g.fillRect(0, P(0, y)[1], W, 1.4);
    const lg = g.createLinearGradient(...P(-BH, HM), ...P(BH, 0));
    lg.addColorStop(0, "rgba(255,226,180,0.25)");
    lg.addColorStop(1, "rgba(30,16,6,0.35)");
    g.fillStyle = lg;
    g.fillRect(0, 0, W, H);
    g.restore();
    return { sec: c, S, W, H, P };
  },
  draw(ctx, t, im, D) {
    ctx.save();
    ctx.globalAlpha = 0.9;
    FX.cover(ctx, im.bg, -20, -10, 1960, 1100, 1.05);
    ctx.restore();
    let g = ctx.createLinearGradient(0, 0, 0, 1080);
    g.addColorStop(0, "rgba(30,20,30,0.35)");
    g.addColorStop(0.7, "rgba(120,70,30,0.15)");
    g.addColorStop(1, "rgba(20,12,6,0.6)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // camera: whole pyramid -> dive to the chamber
    const u = FX.ease.inOut(FX.clamp((t - 0.25) / (TK - 0.1), 0, 1));
    const z = FX.lerp(0.5, 3.3, u * u * (3 - 2 * u)),
      fx = FX.lerp(0, (KC.x0 + KC.x1) / 2, u),
      fy = FX.lerp(HM * 0.42, (KC.y0 + KC.y1) / 2, u);
    const [cx, cy] = D.P(fx, fy);
    ctx.save();
    ctx.translate(960, 560);
    ctx.scale(z, z);
    ctx.translate(-cx, -cy);
    ctx.drawImage(D.sec, 0, 0);
    const P = D.P,
      S = D.S;
    // passages: draw-on dark channels with a thin light edge
    const draw = (pts, w, t0, t1) => {
      const k = FX.clamp((t - t0) / (t1 - t0), 0, 1);
      if (k <= 0) return;
      const px = pts.map((p) => P(p[0], p[1]));
      let L = 0;
      const seg = [];
      for (let i = 1; i < px.length; i++) {
        const d = Math.hypot(px[i][0] - px[i - 1][0], px[i][1] - px[i - 1][1]);
        seg.push(d);
        L += d;
      }
      let left = L * k;
      ctx.beginPath();
      ctx.moveTo(px[0][0], px[0][1]);
      for (let i = 1; i < px.length && left > 0; i++) {
        const f = Math.min(1, left / seg[i - 1]);
        ctx.lineTo(FX.lerp(px[i - 1][0], px[i][0], f), FX.lerp(px[i - 1][1], px[i][1], f));
        left -= seg[i - 1];
      }
      ctx.lineCap = "butt";
      ctx.lineJoin = "round";
      ctx.strokeStyle = "rgba(255,230,190,0.55)";
      ctx.lineWidth = (w + 0.8) * S;
      ctx.stroke();
      ctx.strokeStyle = "#1a1008";
      ctx.lineWidth = w * S;
      ctx.stroke();
    };
    draw(
      [
        [-101.6, 17],
        [-7.3, -30],
        [7, -30],
      ],
      1.2,
      0.0,
      0.55,
    ); // descending passage + pit
    draw(
      [
        [-67, 0],
        [-27, 21.7],
      ],
      1.2,
      0.25,
      0.65,
    ); // ascending passage
    draw(
      [
        [-27, 21.7],
        [0, 21.7],
      ],
      1.2,
      0.45,
      0.75,
    ); // to the Queen's Chamber
    draw(
      [
        [-27, 22.5],
        [14, 42.5],
      ],
      2.4,
      0.5,
      0.95,
    ); // Grand Gallery
    draw(
      [
        [14, 45],
        [KC.x0, 45],
      ],
      1.1,
      0.85,
      0.95,
    );
    // chambers
    const box = (x0, y0, x1, y1, a) => {
      const [ax, ay] = P(x0, y1),
        [bx, by] = P(x1, y0);
      ctx.fillStyle = `rgba(22,14,8,${a})`;
      ctx.fillRect(ax, ay, bx - ax, by - ay);
      return [ax, ay, bx - ax, by - ay];
    };
    const ca = FX.clamp(t / 0.6, 0, 1);
    box(-4, 21, 4, 27, ca);
    box(-7, -30, 7, -25, ca);
    // King's Chamber + relieving chambers above
    for (let k = 0; k < 5; k++)
      box(KC.x0, KC.y1 + 1.2 + k * 3.6, KC.x1, KC.y1 + 1.2 + k * 3.6 + 1.6, ca * 0.9);
    const r = box(KC.x0, KC.y0, KC.x1, KC.y1, ca);
    // glow on the words "King's Chamber"
    const ga = FX.ease.out(FX.clamp((t - TK + 0.15) / 0.35, 0, 1));
    if (ga > 0) {
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      const gg = ctx.createRadialGradient(
        r[0] + r[2] / 2,
        r[1] + r[3] / 2,
        2,
        r[0] + r[2] / 2,
        r[1] + r[3] / 2,
        16 * S,
      );
      gg.addColorStop(0, `rgba(255,214,140,${0.9 * ga})`);
      gg.addColorStop(1, "rgba(232,176,74,0)");
      ctx.fillStyle = gg;
      ctx.fillRect(r[0] - 16 * S, r[1] - 16 * S, r[2] + 32 * S, r[3] + 32 * S);
      ctx.restore();
      ctx.strokeStyle = `rgba(232,176,74,${ga})`;
      ctx.lineWidth = (2 / z) * 1.5;
      ctx.strokeRect(r[0], r[1], r[2], r[3]);
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 12, alpha: 0.4, size: 2, speed: 12 });
    Scene.Lbl.draw(
      ctx,
      { text: "King's Chamber", style: "lbl", x: 96, y: 92, t0: TK, dur: Math.min(1.8, DUR - TK) },
      t,
    );
  },
});
