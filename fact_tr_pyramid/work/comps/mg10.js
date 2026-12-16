// MG-10 CORE DRILL: cross-section under today's Giza streets (street, sand, dark river mud, clay).
// Five steel tubes go down on "drill" and come back up with layered cores.
const TD = C.drill ?? 1.44,
  TC = C.cores ?? 3.5;
const LAY = [
  // name, top y, colour a, colour b
  ["street", 300, "#3a3a3c", "#2a2a2c"],
  ["sand", 352, "#c99a5e", "#b8864c"],
  ["mud", 560, "#3b3024", "#2a2219"],
  ["clay", 760, "#6b5040", "#584033"],
];
Scene.run({
  id: ID,
  dur: DUR,
  images: { grain: "assets/tex/sand_grains.jpg" },
  vignette: 0.55,
  setup(im) {
    // pre-render the section: textured strata with wavy boundaries and pebbles
    const c = document.createElement("canvas");
    c.width = 1920;
    c.height = 1080;
    const g = c.getContext("2d");
    const r = FX.rng(10);
    const edge = (y0, k) => (x) =>
      y0 + Math.sin(x * 0.006 + k) * 10 + Math.sin(x * 0.021 + k * 2) * 4;
    for (let i = 0; i < LAY.length; i++) {
      const [, y0, ca, cb] = LAY[i],
        e0 = edge(y0, i * 1.7),
        y1 = i + 1 < LAY.length ? LAY[i + 1][1] : 1100,
        e1 = i + 1 < LAY.length ? edge(y1, (i + 1) * 1.7) : () => 1100;
      g.save();
      g.beginPath();
      g.moveTo(0, e0(0));
      for (let x = 0; x <= 1920; x += 20) g.lineTo(x, e0(x));
      for (let x = 1920; x >= 0; x -= 20) g.lineTo(x, e1(x));
      g.closePath();
      g.clip();
      const lg = g.createLinearGradient(0, y0, 0, y1);
      lg.addColorStop(0, ca);
      lg.addColorStop(1, cb);
      g.fillStyle = lg;
      g.fillRect(0, 0, 1920, 1100);
      g.globalAlpha = i === 0 ? 0.15 : 0.35;
      g.globalCompositeOperation = "overlay";
      for (let x = 0; x < 1920; x += im.grain.width)
        for (let y = y0 - 20; y < y1 + 20; y += im.grain.height) g.drawImage(im.grain, x, y);
      g.globalCompositeOperation = "source-over";
      g.globalAlpha = 1;
      for (let k = 0; k < (i === 1 ? 260 : i === 3 ? 120 : 60); k++) {
        g.fillStyle = `rgba(${i === 2 ? "20,16,10" : "250,230,200"},${0.1 + r() * 0.2})`;
        g.beginPath();
        g.ellipse(r() * 1920, y0 + r() * (y1 - y0), 1 + r() * 4, 1 + r() * 3, r() * 3, 0, 6.283);
        g.fill();
      }
      if (i === 2) {
        g.strokeStyle = "rgba(0,0,0,0.25)";
        g.lineWidth = 1.5;
        for (let k = 0; k < 14; k++) {
          const yy = y0 + 20 + k * 14;
          g.beginPath();
          for (let x = 0; x <= 1920; x += 30) g.lineTo(x, yy + Math.sin(x * 0.01 + k) * 3);
          g.stroke();
        }
      }
      g.restore();
    }
    // street surface: lane markings, kerb
    g.fillStyle = "rgba(240,230,200,0.6)";
    for (let x = 40; x < 1920; x += 160) g.fillRect(x, 320, 80, 5);
    return { sec: c };
  },
  draw(ctx, t, im, S) {
    // sky/city strip above ground
    let g = ctx.createLinearGradient(0, 0, 0, 300);
    g.addColorStop(0, "#2a3038");
    g.addColorStop(1, "#8a7a68");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 300);
    const r = FX.rng(5);
    ctx.fillStyle = "rgba(30,28,30,0.9)";
    for (let x = -20; x < 1940; ) {
      const w = 60 + r() * 120,
        h = 60 + r() * 170;
      ctx.fillRect(x, 300 - h, w - 6, h);
      x += w;
    }
    ctx.fillStyle = "rgba(255,200,120,0.35)";
    for (let k = 0; k < 120; k++) ctx.fillRect(r() * 1920, 300 - r() * 200, 4, 5);
    const cam = 1 + t * 0.012;
    ctx.save();
    ctx.translate(960, 560);
    ctx.scale(cam, cam);
    ctx.translate(-960, -560);
    ctx.drawImage(S.sec, 0, 0);
    // layer tags (small, on the right)
    ctx.font = '600 34px "Barlow Condensed"';
    ctx.shadowColor = "rgba(0,0,0,0.7)";
    ctx.shadowBlur = 10;
    [
      ["SAND", 450],
      ["RIVER MUD", 650],
      ["CLAY", 860],
    ].forEach(([s, y], i) => {
      const a = FX.clamp((t - 0.3 - i * 0.2) / 0.4, 0, 1);
      ctx.globalAlpha = a * 0.9;
      ctx.fillStyle = "#F4EEE2";
      let x = 1690;
      for (const ch of s) {
        ctx.fillText(ch, x, y);
        x += ctx.measureText(ch).width + 2.6;
      }
    });
    ctx.globalAlpha = 1;
    ctx.shadowColor = "transparent";
    // five tubes
    for (let i = 0; i < 5; i++) {
      const x = 600 + i * 240,
        t0 = TD + i * 0.12;
      const down = FX.ease.inOut(FX.clamp((t - t0) / 1.1, 0, 1)),
        up = FX.ease.inOut(FX.clamp((t - (TC - 0.9) - i * 0.06) / 0.8, 0, 1));
      const depth = 620 * down,
        lift = 400 * up;
      const top = 300 - 60 - lift,
        bot = 300 + depth - lift;
      if (down <= 0) continue;
      // drilled hole stays dark after the tube leaves
      ctx.fillStyle = "rgba(10,8,6,0.55)";
      ctx.fillRect(x - 17, 300, 34, depth);
      // tube: brushed steel
      g = ctx.createLinearGradient(x - 18, 0, x + 18, 0);
      g.addColorStop(0, "#4b5056");
      g.addColorStop(0.35, "#d9dde0");
      g.addColorStop(0.6, "#8a9096");
      g.addColorStop(1, "#30343a");
      ctx.fillStyle = g;
      ctx.fillRect(x - 18, top, 36, bot - top);
      // core sample visible through a window once lifted
      if (up > 0.6) {
        const k = FX.clamp((up - 0.6) / 0.4, 0, 1),
          cy0 = bot - 600,
          segs = [
            ["#c99a5e", 0.0, 0.33],
            ["#3b3024", 0.33, 0.66],
            ["#6b5040", 0.66, 1],
          ];
        ctx.save();
        ctx.globalAlpha = k;
        for (const [col, a, b] of segs) {
          ctx.fillStyle = col;
          ctx.fillRect(x - 11, cy0 + a * 600, 22, (b - a) * 600 * 0.98);
        }
        ctx.restore();
      }
      ctx.fillStyle = "#e8b04a";
      ctx.fillRect(x - 22, bot - 8, 44, 8);
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 30, seed: 2, alpha: 0.3, size: 2, speed: 12 });
  },
});
