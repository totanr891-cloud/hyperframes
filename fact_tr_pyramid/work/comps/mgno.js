// no iron tools / no cranes / no engines: each word turns to sand and blows away
const WORDS = [
  ["No iron tools", C.iron ?? 0.1],
  ["No cranes", C.crane ?? 1.7],
  ["No engines", C.engine ?? 2.7],
];
const grain = () => {
  const c = document.createElement("canvas");
  c.width = c.height = 8;
  const g = c.getContext("2d");
  const r = g.createRadialGradient(4, 4, 0, 4, 4, 4);
  r.addColorStop(0, "rgba(240,214,170,1)");
  r.addColorStop(1, "rgba(240,214,170,0)");
  g.fillStyle = r;
  g.fillRect(0, 0, 8, 8);
  return c;
};
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.55,
  images: { dunes: "assets/p1/dunes.jpg" },
  setup() {
    const P = WORDS.map(([w], k) => {
      const c = document.createElement("canvas");
      c.width = 1200;
      c.height = 120;
      const g = c.getContext("2d");
      g.font = '500 44px "Barlow Condensed"';
      g.fillStyle = "#fff";
      g.textBaseline = "middle";
      const txt = w.toUpperCase();
      let wsum = 0;
      const ws = txt.split("").map((ch) => {
        const m = g.measureText(ch).width;
        wsum += m + 3.5;
        return m;
      });
      let x = (1200 - wsum) / 2;
      txt.split("").forEach((ch, i) => {
        g.fillText(ch, x, 60);
        x += ws[i] + 3.5;
      });
      const d = g.getImageData(0, 0, 1200, 120).data;
      const pts = [];
      const r = FX.rng(31 + k);
      for (let y = 0; y < 120; y += 2)
        for (let xx = 0; xx < 1200; xx += 2)
          if (d[(y * 1200 + xx) * 4 + 3] > 120)
            pts.push({
              x: xx,
              y,
              vx: 120 + r() * 320,
              vy: -40 + r() * 90,
              del: (xx / 1200) * 0.32 + r() * 0.1,
              s: 1.6 + r() * 2.2,
            });
      return { c, pts, w: wsum };
    });
    return { P, gr: grain() };
  },
  draw(ctx, t, im, S) {
    const u = t / DUR;
    FX.cover(ctx, im.dunes, -60 + u * 40, -40, 2040, 1160, 1.08, 0.5, 0.55);
    let g = ctx.createLinearGradient(0, 0, 0, 1080);
    g.addColorStop(0, "rgba(255,170,90,0.28)");
    g.addColorStop(0.5, "rgba(80,50,24,0.15)");
    g.addColorStop(1, "rgba(20,12,6,0.6)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // blowing sand near the ground
    FX.dust(ctx, 1920, 1080, t, {
      n: 90,
      seed: 5,
      color: "240,214,170",
      alpha: 0.35,
      size: 1.6,
      speed: 160,
    });
    WORDS.forEach(([_w, t0], k) => {
      const next = k < 2 ? WORDS[k + 1][1] : DUR + 0.3;
      const tin = t - t0,
        dis0 = Math.min(0.62, (next - t0) * 0.45);
      if (tin < 0 || t > next + 0.05) return;
      const P = S.P[k],
        ox = 960 - 600,
        oy = 600 - 60;
      const rv = FX.ease.out(FX.clamp(tin / 0.35, 0, 1));
      const dt = tin - dis0;
      if (dt < 0) {
        ctx.save();
        ctx.beginPath();
        ctx.rect(ox + 600 - P.w / 2 - 30, oy, (P.w + 60) * rv, 120);
        ctx.clip();
        ctx.shadowColor = "rgba(0,0,0,0.6)";
        ctx.shadowBlur = 18;
        ctx.globalAlpha = rv;
        ctx.drawImage(P.c, ox + (1 - rv) * -14, oy);
        ctx.restore();
        ctx.save();
        ctx.globalAlpha = rv;
        ctx.fillStyle = "rgba(232,176,74,0.95)";
        ctx.fillRect(960 - P.w / 2 - 22, oy + 36, 2, 48);
        ctx.restore();
      } else {
        for (const p of P.pts) {
          const q = dt - p.del;
          if (q < 0) {
            ctx.globalAlpha = 1;
            ctx.drawImage(S.gr, ox + p.x - 1.5, oy + p.y - 1.5, 3.2, 3.2);
            continue;
          }
          const life = q / 0.9;
          if (life > 1) continue;
          const x = ox + p.x + p.vx * q + 40 * q * q,
            y = oy + p.y + p.vy * q + 160 * q * q;
          ctx.globalAlpha = (1 - life) * 0.9;
          ctx.drawImage(S.gr, x - p.s, y - p.s, p.s * 2, p.s * 2);
        }
        ctx.globalAlpha = 1;
      }
    });
  },
});
