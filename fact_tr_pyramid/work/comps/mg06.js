// MG-06: an excavation seen from above. Papyrus pieces surface from the sand, shed it, and lift
// toward the camera; more and more appear into the depth (1,000+ found within a month).
const HZ = -400,
  K = 1500,
  NP = 9;
const imgs = { dig: "assets/p2/dig.jpg" };
for (let k = 0; k < NP; k++) {
  imgs["p" + k] = `assets/p1/pc${k}.png`;
  imgs["b" + k] = `assets/p1/pc${k}_b.png`;
}
const TM = C.p1000 ?? 3.29;
const proj = (X, Z) => [960 + ((X * K) / Z) * 0.62, HZ + K / Z];
Scene.run({
  id: ID,
  dur: DUR,
  images: imgs,
  vignette: 0.62,
  setup(im) {
    const r = FX.rng(616),
      P = [];
    // jittered grid so pieces never pile up on one another
    const add = (n, z0, z1, first, tA, tB) => {
      for (let i = 0; i < n; i++) {
        const Z = z0 + (z1 - z0) * Math.pow(r(), 0.85),
          X = (r() - 0.5) * 3.4 * Z;
        P.push({
          X,
          Z,
          k: Math.floor(r() * NP),
          sz: (first ? 0.15 : 0.1) + r() * 0.07,
          rot: r() * 6.28,
          spin: (r() - 0.5) * 0.25,
          t0: tA + r() * (tB - tA),
          lift: first ? 0.1 + r() * 0.12 : 0.03 + r() * 0.06,
          tilt: 0.35 + r() * 0.35,
          ph: r() * 6.28,
        });
      }
    };
    add(9, 1.05, 1.5, true, 0.0, 0.9);
    add(16, 1.2, 2.2, true, 0.5, 2.4);
    add(45, 1.6, 3.6, false, 0.9, 2.8);
    add(520, 1.15, 4.4, false, TM - 0.3, TM + 1.5);
    P.sort((a, b) => b.Z - a.Z);
    const bake = (src, col, a) => {
      const c = document.createElement("canvas");
      c.width = src.width;
      c.height = src.height;
      const g = c.getContext("2d");
      g.drawImage(src, 0, 0);
      g.globalCompositeOperation = "source-atop";
      g.globalAlpha = a;
      g.fillStyle = col;
      g.fillRect(0, 0, c.width, c.height);
      return c;
    };
    const V = [];
    for (let k = 0; k < NP; k++)
      V.push({
        s: im["p" + k],
        b: im["b" + k],
        sh: bake(im["b" + k], "#1a0f06", 1),
        sand: bake(im["p" + k], "#c99a62", 1),
      });
    return { P, V };
  },
  draw(ctx, t, im, S) {
    const push = 1 + t * 0.028;
    ctx.save();
    ctx.translate(960, 540);
    ctx.scale(push, push);
    ctx.translate(-960, -540);
    ctx.drawImage(im.dig, 0, 0);
    for (const p of S.P) {
      const u = FX.clamp((t - p.t0) / 1.0, 0, 1);
      if (u <= 0) continue;
      const e = FX.ease.inOut(u);
      const [gx, gy] = proj(p.X, p.Z);
      if (gx < -200 || gx > 2120 || gy < -150) continue;
      const sc = (K / p.Z) * 0.62,
        w = p.sz * sc,
        img = S.V[p.k].s,
        h = (w * img.height) / img.width;
      const lift = (p.lift * e + Math.sin(t * 1.5 + p.ph) * 0.006 * e) * sc;
      const squash = FX.lerp(0.52, 0.52 + p.tilt * 0.6, e);
      const far = FX.clamp((p.Z - 2.6) / 1.6, 0, 1);
      // shadow cast down-right by the low sun; detaches as it lifts
      ctx.save();
      ctx.translate(gx + lift * 0.55 + 4, gy + lift * 0.35 + 3);
      ctx.rotate(p.rot + p.spin * t);
      ctx.scale(1, 0.52);
      ctx.globalAlpha = 0.5 * FX.clamp(u * 2, 0, 1) * (1 - e * 0.35);
      ctx.drawImage(S.V[p.k].sh, -w * 0.53, -h * 0.53, w * 1.06, h * 1.06);
      ctx.restore();
      // the piece
      ctx.save();
      ctx.translate(gx, gy - lift);
      ctx.rotate(p.rot + p.spin * t);
      ctx.scale(1, squash);
      const a = FX.clamp(u * 2.2, 0, 1);
      ctx.globalAlpha = a * far;
      ctx.drawImage(S.V[p.k].b, -w / 2, -h / 2, w, h);
      ctx.globalAlpha = a * (1 - far);
      ctx.drawImage(img, -w / 2, -h / 2, w, h);
      // still dusted with sand at first, it falls away as the piece rises
      const dusty = 1 - FX.clamp((u - 0.15) / 0.7, 0, 1);
      if (dusty > 0) {
        ctx.globalAlpha = dusty * 0.85 * a;
        ctx.drawImage(S.V[p.k].sand, -w / 2, -h / 2, w, h);
      }
      ctx.restore();
      // grains pouring off the edges
      if (u > 0.1 && u < 0.95 && p.Z < 2.6) {
        const r = FX.rng(Math.floor(p.ph * 997));
        ctx.save();
        ctx.fillStyle = "rgba(205,160,104,0.9)";
        for (let k = 0; k < 12; k++) {
          const fx = (r() - 0.5) * w * 0.9,
            f = (t * 1.9 + r()) % 1;
          ctx.globalAlpha = (1 - u) * (1 - f) * 0.9;
          ctx.fillRect(gx + fx, gy - lift + f * lift, 2, 3);
        }
        ctx.restore();
      }
    }
    ctx.restore();
    // low warm sun from the top-left, cool teal shadows bottom-right
    let g = ctx.createLinearGradient(0, 0, 1920, 1080);
    g.addColorStop(0, "rgba(255,196,120,0.22)");
    g.addColorStop(0.55, "rgba(0,0,0,0)");
    g.addColorStop(1, "rgba(18,40,48,0.32)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    g = ctx.createLinearGradient(0, 0, 0, 380);
    g.addColorStop(0, "rgba(40,26,14,0.45)");
    g.addColorStop(1, "rgba(40,26,14,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 380);
    FX.dust(ctx, 1920, 1080, t, { n: 60, seed: 6, alpha: 0.45, size: 2.4, speed: 26 });
  },
});
