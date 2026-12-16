// MG-ENDPAP: "the king's pyramid story is told to us by HIS (Merer's) diary": the torn papyrus
// shards drift together into one sheet, the sheet's fibres become the Nile seen from above.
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
const TD = C.diary ?? 2.24;
const imgs = { nile: "assets/p6/nile_top.jpg", lime: "assets/tex/limestone.jpg" };
for (const p of P.pieces) imgs["p" + p.k] = `assets/p1/pc${p.k}.png`;
const SC = 1.08,
  OX = 960 - (P.W * SC) / 2,
  OY = 540 - (P.H * SC) / 2;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.7,
  images: imgs,
  setup() {
    const r = FX.rng(1228);
    return {
      f: P.pieces.map((p) => ({
        p,
        dx: (r() - 0.5) * 900,
        dy: (r() - 0.5) * 520,
        rot: (r() - 0.5) * 0.7,
        d: r() * 0.35,
      })),
    };
  },
  draw(ctx, t, im, S) {
    // warm dark desk
    ctx.fillStyle = "#120c08";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(960, 520, 40, 960, 540, 1100);
    g.addColorStop(0, "rgba(130,84,40,0.5)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // the Nile rises out of the sheet
    const nk = FX.ease.inOut(FX.clamp((t - (TD - 0.9)) / 1.1, 0, 1));
    const zoom = 1 + 0.18 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.translate(960, 540);
    ctx.scale(zoom, zoom);
    ctx.translate(-960, -540);
    for (const f of S.f) {
      const u = FX.ease.inOut(FX.clamp((t - f.d) / 1.4, 0, 1));
      const p = f.p,
        w = p.w * SC,
        h = p.h * SC;
      const x = OX + (p.x + p.w / 2) * SC + f.dx * (1 - u),
        y = OY + (p.y + p.h / 2) * SC + f.dy * (1 - u);
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(f.rot * (1 - u));
      ctx.shadowColor = "rgba(0,0,0,0.55)";
      ctx.shadowBlur = 30 * (1 - u) + 10;
      ctx.shadowOffsetY = 12 * (1 - u) + 4;
      ctx.drawImage(im["p" + p.k], -w / 2, -h / 2, w, h);
      ctx.restore();
    }
    if (nk > 0) {
      // the river image, masked to the sheet first, then opening to full frame
      ctx.save();
      ctx.globalAlpha = nk;
      const ex = FX.lerp(0, 1, FX.clamp((nk - 0.45) / 0.55, 0, 1));
      const rx = FX.lerp(OX, -40, ex),
        ry = FX.lerp(OY, -40, ex),
        rw = FX.lerp(P.W * SC, 2000, ex),
        rh = FX.lerp(P.H * SC, 1160, ex);
      ctx.beginPath();
      ctx.rect(rx, ry, rw, rh);
      ctx.clip();
      FX.cover(ctx, im.nile, -40, -40, 2000, 1160, 1.0 + 0.06 * nk);
      // papyrus fibre feel stays faintly on top
      ctx.globalCompositeOperation = "multiply";
      ctx.globalAlpha = 0.35 * nk * (1 - ex * 0.6);
      for (const f of S.f) {
        const p = f.p;
        ctx.drawImage(im["p" + p.k], OX + p.x * SC, OY + p.y * SC, p.w * SC, p.h * SC);
      }
      ctx.restore();
      // the river line glows in cyan as it appears
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      ctx.globalAlpha = 0.25 * nk;
      ctx.fillStyle = "rgba(111,211,232,0.25)";
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.restore();
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 28, alpha: 0.45, size: 2.2, speed: 9 });
  },
});
