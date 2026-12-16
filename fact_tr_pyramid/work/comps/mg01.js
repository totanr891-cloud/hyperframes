// MG-01 v2: torn papyrus shards drift in from depth and lock into one sheet under oil-lamp light
const P = {
  W: 1180,
  H: 760,
  pieces: [
    { k: 0, x: 13, y: 12, w: 429, h: 416, cx: 221.30337165109546, cy: 205.80612747034604 },
    { k: 1, x: 351, y: 0, w: 454, h: 369, cx: 573.3568219135025, cy: 148.61248440600156 },
    { k: 2, x: 706, y: 0, w: 444, h: 395, cx: 916.8886135690776, cy: 215.61127867903548 },
    { k: 3, x: 891, y: 257, w: 276, h: 395, cx: 1057.225557153862, cy: 475.9932011495921 },
    { k: 4, x: 586, y: 242, w: 371, h: 434, cx: 785.5641787616725, cy: 449.36935966712883 },
    { k: 5, x: 261, y: 255, w: 399, h: 455, cx: 469.0741941439903, cy: 476.4525765709763 },
    { k: 6, x: 33, y: 337, w: 356, h: 398, cx: 156.80092733394596, cy: 574.5236588873279 },
    { k: 7, x: 366, y: 444, w: 454, h: 274, cx: 609.7848824587261, cy: 611.5932015564205 },
    { k: 8, x: 754, y: 480, w: 406, h: 234, cx: 973.0947574037646, cy: 647.1212193400836 },
  ],
};
const imgs = { wall: "assets/tex/limestone.jpg", shd: "assets/p1/sheet_shadow.png" };
for (const p of P.pieces) {
  imgs["p" + p.k] = `assets/p1/pc${p.k}.png`;
  imgs["b" + p.k] = `assets/p1/pc${p.k}_b.png`;
}
const tint = (src, col) => {
  const c = document.createElement("canvas");
  c.width = src.width;
  c.height = src.height;
  const g = c.getContext("2d");
  g.drawImage(src, 0, 0);
  g.globalCompositeOperation = "source-in";
  g.fillStyle = col;
  g.fillRect(0, 0, c.width, c.height);
  return c;
};
const SC = 1.04,
  OX = 960 - (P.W * SC) / 2,
  OY = 455 - (P.H * SC) / 2;
Scene.run({
  id: ID,
  dur: DUR,
  images: imgs,
  vignette: 0.66,
  setup(im) {
    const r = FX.rng(17),
      F = [];
    P.pieces.forEach((p, i) => {
      const ex = OX + (p.x + p.w / 2) * SC,
        ey = OY + (p.y + p.h / 2) * SC;
      const dx = ex - 960,
        dy = ey - 500,
        n = Math.hypot(dx, dy) + 1e-3;
      F.push({
        p,
        ex,
        ey,
        ux: dx / n,
        uy: dy / n,
        push: 380 + r() * 320,
        sr: (r() - 0.5) * 0.9,
        sz: 1.9 + r() * 0.9,
        t0: 0.0 + i * 0.075 + r() * 0.06,
        td: 1.25 + r() * 0.3,
        ph: r() * 6.28,
        lift: r() * 40,
        sh: tint(im["b" + p.k], "#000"),
      });
    });
    F.sort((a, b) => b.t0 - a.t0);
    const off = document.createElement("canvas");
    off.width = 1920;
    off.height = 1080;
    return { F, off, octx: off.getContext("2d") };
  },
  draw(ctx, t, im, S) {
    const fl =
      0.88 + 0.07 * Math.sin(t * 12.7) + 0.04 * Math.sin(t * 7.1 + 1.2) + 0.03 * Math.sin(t * 23.3);
    ctx.fillStyle = "#100a05";
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.save();
    ctx.globalAlpha = 0.5;
    FX.cover(ctx, im.wall, -60 - t * 8, -30, 2040, 1140, 1.0);
    ctx.restore();
    ctx.fillStyle = "rgba(16,9,4,0.6)";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(360, 860, 30, 360, 860, 1500);
    g.addColorStop(0, `rgba(255,168,78,${0.4 * fl})`);
    g.addColorStop(0.4, `rgba(210,110,44,${0.13 * fl})`);
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.globalCompositeOperation = "screen";
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.globalCompositeOperation = "source-over";
    const cam = 1.0 + 0.06 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    const done = FX.clamp((t - 1.55) / 0.5, 0, 1);
    // whole-sheet contact shadow once assembled
    ctx.save();
    ctx.translate(960, 500);
    ctx.scale(cam, cam);
    ctx.translate(-960, -500);
    ctx.globalAlpha = 0.55 * done;
    ctx.drawImage(im.shd, OX + 26, OY + 34, P.W * SC, P.H * SC);
    ctx.restore();
    // shards into an offscreen layer (so light and sweep only touch papyrus)
    const o = S.octx;
    o.setTransform(1, 0, 0, 1, 0, 0);
    o.clearRect(0, 0, 1920, 1080);
    o.translate(960, 500);
    o.scale(cam, cam);
    o.translate(-960, -500);
    for (const f of S.F) {
      const u = FX.clamp((t - f.t0) / f.td, 0, 1),
        e = FX.ease.out3 ? FX.ease.out3(u) : 1 - Math.pow(1 - u, 3);
      const z = FX.lerp(f.sz, 1, e);
      const x = f.ex + f.ux * f.push * (1 - e) + Math.sin(t * 1.4 + f.ph) * 5 * (1 - e);
      const y = f.ey + f.uy * f.push * 0.7 * (1 - e) - f.lift * (1 - e);
      const rot = f.sr * (1 - e);
      const px = 960 + (x - 960) * (1 + (z - 1) * 0.35),
        py = 500 + (y - 500) * (1 + (z - 1) * 0.35);
      const w = f.p.w * SC * z,
        h = f.p.h * SC * z;
      const blur = FX.clamp((z - 1.08) / 0.8, 0, 1);
      // cast shadow on the wall, further away while the shard is close to camera
      const sd = 14 + (z - 1) * 70;
      ctx.save();
      ctx.translate(960, 500);
      ctx.scale(cam, cam);
      ctx.translate(-960, -500);
      ctx.translate(px + sd, py + sd * 1.2);
      ctx.rotate(rot);
      ctx.globalAlpha = (0.5 - 0.25 * blur) * (1 - done);
      ctx.drawImage(f.sh, (-w / 2) * 1.06, (-h / 2) * 1.06, w * 1.12, h * 1.12);
      ctx.restore();
      o.save();
      o.translate(px, py);
      o.rotate(rot);
      if (blur > 0.02) {
        o.globalAlpha = blur;
        o.drawImage(im["b" + f.p.k], -w / 2, -h / 2, w, h);
      }
      o.globalAlpha = 1 - blur;
      o.drawImage(im["p" + f.p.k], -w / 2, -h / 2, w, h);
      o.restore();
    }
    o.setTransform(1, 0, 0, 1, 0, 0);
    // lamp light falloff + warm/teal grade, only on papyrus
    o.globalCompositeOperation = "source-atop";
    g = o.createRadialGradient(420, 840, 60, 420, 840, 1600);
    g.addColorStop(0, `rgba(255,190,110,${0.1 * fl})`);
    g.addColorStop(0.55, "rgba(40,22,10,0.10)");
    g.addColorStop(1, "rgba(12,8,6,0.55)");
    o.fillStyle = g;
    o.fillRect(0, 0, 1920, 1080);
    const sw = FX.clamp((t - 1.75) / 1.2, 0, 1);
    if (sw > 0 && sw < 1) {
      const sx = FX.lerp(200, 1800, FX.ease.inOut(sw));
      g = o.createLinearGradient(sx - 260, 0, sx + 260, 120);
      g.addColorStop(0, "rgba(255,226,170,0)");
      g.addColorStop(0.5, "rgba(255,230,180,0.20)");
      g.addColorStop(1, "rgba(255,226,170,0)");
      o.globalCompositeOperation = "lighter";
      o.fillStyle = g;
      o.fillRect(0, 0, 1920, 1080);
    }
    o.globalCompositeOperation = "source-over";
    ctx.drawImage(S.off, 0, 0);
    g = ctx.createLinearGradient(0, 1080, 1920, 0);
    g.addColorStop(0, `rgba(255,150,60,${0.12 * fl})`);
    g.addColorStop(0.6, "rgba(0,0,0,0)");
    g.addColorStop(1, "rgba(20,40,50,0.16)");
    ctx.globalCompositeOperation = "soft-light";
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.globalCompositeOperation = "source-over";
    FX.dust(ctx, 1920, 1080, t, { n: 55, seed: 3, alpha: 0.5, size: 2.2, speed: 20 });
  },
});
