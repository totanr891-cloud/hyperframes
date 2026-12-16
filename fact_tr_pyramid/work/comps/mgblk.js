// 2.3 million blocks multiply into depth, then the weight presses into the ground (6 million tonnes)
const TP = (C.t60 ?? 2.14) - 0.25; // pressing beat starts just before the word
const shadowSprite = () => {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 96;
  const g = c.getContext("2d");
  const r = g.createRadialGradient(128, 48, 4, 128, 48, 120);
  r.addColorStop(0, "rgba(20,10,4,0.75)");
  r.addColorStop(1, "rgba(20,10,4,0)");
  g.fillStyle = r;
  g.save();
  g.scale(1, 0.38);
  g.beginPath();
  g.arc(128, 126, 120, 0, 6.283);
  g.fill();
  g.restore();
  return c;
};
const puff = () => {
  const c = document.createElement("canvas");
  c.width = c.height = 128;
  const g = c.getContext("2d");
  const r = g.createRadialGradient(64, 64, 2, 64, 64, 62);
  r.addColorStop(0, "rgba(226,196,150,0.55)");
  r.addColorStop(0.6, "rgba(210,178,130,0.2)");
  r.addColorStop(1, "rgba(200,170,120,0)");
  g.fillStyle = r;
  g.fillRect(0, 0, 128, 128);
  return c;
};
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.6,
  images: { dunes: "assets/p1/dunes.jpg", blk: "assets/mg12/block.png" },
  setup() {
    const r = FX.rng(5),
      B = [];
    for (let j = 0; j < 34; j++)
      for (let i = -16; i <= 16; i++)
        B.push({ i, j, jit: r() * 0.25, d: r() * 0.12, sh: 0.92 + r() * 0.16 });
    B.sort((a, b) => b.j - a.j);
    return { B, sh: shadowSprite(), pf: puff() };
  },
  draw(ctx, t, im, S) {
    const u = FX.clamp(t / DUR, 0, 1);
    const press = FX.clamp((t - TP) / 0.35, 0, 1),
      pe = FX.ease.out(press);
    const shake = press > 0 && press < 1 ? Math.sin(t * 90) * 5 * (1 - press) : 0;
    // camera: rises and pulls back over the field
    const camH = FX.lerp(2.2, 3.6, FX.ease.inOut(u)),
      hor = FX.lerp(330, 300, u),
      f = 900;
    ctx.save();
    ctx.translate(0, shake);
    // sky + far desert from the real aerial still (upper part only), hazy
    FX.cover(ctx, im.dunes, -20, -60 - u * 30, 1960, 1200, 1.05, 0.5, 0.0);
    let g = ctx.createLinearGradient(0, 0, 0, 1080);
    g.addColorStop(0, "rgba(255,196,130,0.35)");
    g.addColorStop(0.32, "rgba(255,186,120,0.22)");
    g.addColorStop(0.5, "rgba(120,80,40,0.18)");
    g.addColorStop(1, "rgba(40,24,12,0.55)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // blocks on the ground plane, appearing row by row into the distance
    const bw = 1.5,
      sink = pe * 0.08;
    for (const b of S.B) {
      const z = 3.2 + b.j * 1.55 - u * 1.2;
      const ta = 0.05 + b.j * 0.045 + Math.abs(b.i) * 0.006 + b.d;
      const a = FX.clamp((t - ta) / 0.22, 0, 1);
      if (a <= 0 || z <= 0.5) continue;
      const X = b.i * 1.9 + (b.j % 2) * 0.95;
      const sx = 960 + (X * f) / z,
        sy = hor + (camH * f) / z + (1 - FX.ease.out(a)) * -30 * (6 / z);
      const sc = ((bw * f) / z / 358) * b.sh;
      const w = 358 * sc,
        h = 240 * sc * (1 - sink * 0.5);
      if (sx < -w || sx > 1920 + w || sy > 1300) continue;
      ctx.globalAlpha = a * FX.clamp(1.25 - z / 52, 0.15, 1);
      ctx.drawImage(S.sh, sx - w * 0.75, sy - h * 0.22 + sink * 40 * (6 / z), w * 1.5, h * 0.5);
      ctx.drawImage(im.blk, sx - w / 2, sy - h * 0.86 + sink * 40 * (6 / z), w, h);
    }
    ctx.globalAlpha = 1;
    // atmospheric depth haze toward the horizon
    g = ctx.createLinearGradient(0, hor - 60, 0, hor + 260);
    g.addColorStop(0, "rgba(232,200,160,0.55)");
    g.addColorStop(1, "rgba(232,200,160,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, hor - 60, 1920, 320);
    // the press: ground dust bursts out from every base
    if (press > 0) {
      const r = FX.rng(9);
      for (let k = 0; k < 46; k++) {
        const x = r() * 1920,
          y = 520 + r() * 560,
          s0 = 80 + r() * 220;
        const life = FX.clamp((t - TP - r() * 0.15) / 1.2, 0, 1);
        if (life <= 0) continue;
        const s = s0 * (0.4 + life * 1.4),
          al = (1 - life) * 0.8;
        ctx.globalAlpha = al;
        ctx.drawImage(
          S.pf,
          x - s / 2 + (r() - 0.5) * life * 160,
          y - s / 2 - life * 60,
          s,
          s * 0.7,
        );
      }
      ctx.globalAlpha = 1;
      g = ctx.createLinearGradient(0, 600, 0, 1080);
      g.addColorStop(0, "rgba(0,0,0,0)");
      g.addColorStop(1, `rgba(20,10,4,${0.35 * pe})`);
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 1920, 1080);
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 21, alpha: 0.4, size: 2.2, speed: 40 });
  },
});
