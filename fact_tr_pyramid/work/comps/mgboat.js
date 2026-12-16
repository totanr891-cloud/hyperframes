// MG-BOAT (spans two windows; AI24 sits in the gap):
//  A  0 .. ~3.97  side view of a cargo boat at the Tura quay; 30 limestone blocks drop in, row by
//     row, the hull settles and the water line climbs. "≈ 30 / BLOCKS A TRIP" on "30".
//  B  ~5.97 .. end  the Giza dock from above-ish: stone fills the quay in rows. "≈ 200 / A MONTH".
const T30 = C.thirty ?? 2.79,
  T200 = C.two00 ?? 6.89,
  TB = (C.month ?? 6.07) - 0.12;
const SPLIT = (T30 + TB) / 2; // anything after this belongs to window B
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.62,
  images: {
    lime: "assets/tex/limestone.jpg",
    wood: "assets/tex/wood.jpg",
    sand: "assets/tex/sand_dry_top.jpg",
  },
  setup(im) {
    const r = FX.rng(3030);
    // one baked block sprite set (limestone, lit from upper left)
    const blk = [];
    for (let k = 0; k < 6; k++) {
      const c = document.createElement("canvas");
      c.width = 96;
      c.height = 64;
      const g = c.getContext("2d");
      g.drawImage(im.lime, r() * 600, r() * 400, 300, 200, 0, 0, 96, 64);
      g.globalCompositeOperation = "multiply";
      g.fillStyle = `rgb(${232 + k * 3},${206 + k * 2},${168})`;
      g.fillRect(0, 0, 96, 64);
      g.globalCompositeOperation = "source-over";
      let lg = g.createLinearGradient(0, 0, 0, 64);
      lg.addColorStop(0, "rgba(255,240,210,0.35)");
      lg.addColorStop(1, "rgba(40,24,10,0.35)");
      g.fillStyle = lg;
      g.fillRect(0, 0, 96, 64);
      g.strokeStyle = "rgba(50,30,14,0.55)";
      g.lineWidth = 2;
      g.strokeRect(1, 1, 94, 62);
      blk.push(c);
    }
    // hull plank texture
    const hull = document.createElement("canvas");
    hull.width = 1300;
    hull.height = 200;
    const hg = hull.getContext("2d");
    hg.drawImage(im.wood, 0, 0, 1300, 200);
    hg.globalCompositeOperation = "multiply";
    hg.fillStyle = "rgb(150,98,62)";
    hg.fillRect(0, 0, 1300, 200);
    hg.globalCompositeOperation = "source-over";
    hg.strokeStyle = "rgba(30,16,8,0.5)";
    hg.lineWidth = 2;
    for (let y = 30; y < 200; y += 34) {
      hg.beginPath();
      hg.moveTo(0, y);
      hg.lineTo(1300, y);
      hg.stroke();
    }
    // load order A: 3 rows x 10, bottom row first, left to right
    const load = [];
    for (let row = 0; row < 3; row++)
      for (let i = 0; i < 10; i++)
        load.push({ row, i, k: Math.floor(r() * 6), d: (r() - 0.5) * 4 });
    // dock order B: rows of blocks on the quay (oblique), front-to-back
    const dock = [];
    for (let row = 0; row < 9; row++)
      for (let i = 0; i < 16; i++) dock.push({ row, i, k: Math.floor(r() * 6), j: r() });
    return { blk, hull, load, dock };
  },
  draw(ctx, t, im, S) {
    if (t < SPLIT) drawA(ctx, t, im, S);
    else drawB(ctx, t, im, S);
    FX.dust(ctx, 1920, 1080, t, { n: 36, seed: 31, alpha: 0.35, size: 2, speed: 10 });
  },
});
function drawA(ctx, t, im, S) {
  // warm morning sky over the east bank, limestone cliffs of Tura behind
  let g = ctx.createLinearGradient(0, 0, 0, 600);
  g.addColorStop(0, "#5c6f78");
  g.addColorStop(0.6, "#c9a77e");
  g.addColorStop(1, "#e6c08a");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 1920, 600);
  g = ctx.createRadialGradient(420, 300, 10, 420, 300, 900);
  g.addColorStop(0, "rgba(255,226,170,0.55)");
  g.addColorStop(1, "rgba(255,200,120,0)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 1920, 700);
  // cliffs (limestone texture, two depths)
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(0, 600);
  for (let x = 0; x <= 1920; x += 30)
    ctx.lineTo(x, 380 - 40 * Math.sin(x * 0.0021 + 1) - 22 * Math.sin(x * 0.009));
  ctx.lineTo(1920, 600);
  ctx.closePath();
  ctx.clip();
  ctx.globalAlpha = 0.85;
  FX.cover(ctx, im.lime, -t * 6, 300, 1980, 340, 1);
  ctx.globalAlpha = 1;
  let cg = ctx.createLinearGradient(0, 300, 0, 600);
  cg.addColorStop(0, "rgba(255,214,160,0.35)");
  cg.addColorStop(0.5, "rgba(190,140,90,0.35)");
  cg.addColorStop(1, "rgba(70,48,30,0.65)");
  ctx.fillStyle = cg;
  ctx.fillRect(0, 300, 1920, 300);
  ctx.globalCompositeOperation = "multiply";
  ctx.fillStyle = "rgb(230,190,140)";
  ctx.fillRect(0, 300, 1920, 300);
  ctx.restore();
  // haze band at the foot of the cliffs
  let hz = ctx.createLinearGradient(0, 470, 0, 600);
  hz.addColorStop(0, "rgba(230,200,160,0)");
  hz.addColorStop(1, "rgba(230,200,160,0.45)");
  ctx.fillStyle = hz;
  ctx.fillRect(0, 470, 1920, 130);
  // quay
  ctx.fillStyle = "#8a6a48";
  ctx.fillRect(0, 590, 1920, 26);
  // water
  g = ctx.createLinearGradient(0, 610, 0, 1080);
  g.addColorStop(0, "#6d6250");
  g.addColorStop(0.35, "#33362f");
  g.addColorStop(1, "#151a1a");
  ctx.fillStyle = g;
  ctx.fillRect(0, 610, 1920, 470);
  // how much has been loaded -> hull sinks (water line climbs)
  const per = (T30 - 0.45) / 30; // last block lands just before "30"
  let landed = 0;
  for (let n = 0; n < 30; n++) if (t > 0.35 + n * per + 0.26) landed++;
  const sink = FX.ease.out(FX.clamp(landed / 30, 0, 1)) * 34;
  const bob = Math.sin(t * 2.1) * 2.2;
  const W0 = 960,
    base = 770 + sink + bob; // deck line
  // hull shape
  const hullPath = () => {
    ctx.beginPath();
    ctx.moveTo(W0 - 640, base - 40);
    ctx.quadraticCurveTo(W0 - 600, base + 120, W0 - 420, base + 140);
    ctx.lineTo(W0 + 420, base + 140);
    ctx.quadraticCurveTo(W0 + 600, base + 120, W0 + 660, base - 50);
    ctx.lineTo(W0 + 640, base);
    ctx.lineTo(W0 - 620, base);
    ctx.closePath();
  };
  // reflection first
  ctx.save();
  ctx.globalAlpha = 0.28;
  ctx.translate(0, 2 * (base + 70));
  ctx.scale(1, -1);
  hullPath();
  ctx.clip();
  ctx.drawImage(S.hull, W0 - 650, base - 50, 1310, 200);
  ctx.restore();
  // cargo
  for (let n = 0; n < S.load.length; n++) {
    const b = S.load[n],
      t0 = 0.35 + n * per;
    if (t < t0) continue;
    const u = FX.clamp((t - t0) / 0.26, 0, 1),
      e = u * u; // falls in, lands hard
    const x = W0 - 520 + b.i * 104 + b.d,
      y = base - 66 - b.row * 66;
    const yy = FX.lerp(y - 220, y, e);
    ctx.save();
    ctx.globalAlpha = FX.clamp(u * 3, 0, 1);
    ctx.shadowColor = "rgba(0,0,0,0.45)";
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 4;
    ctx.drawImage(S.blk[b.k], x, yy, 100, 64);
    ctx.restore();
    if (u >= 1 && t - t0 - 0.26 < 0.2) {
      // landing puff
      const p = (t - t0 - 0.26) / 0.2;
      ctx.save();
      ctx.globalAlpha = 0.35 * (1 - p);
      ctx.fillStyle = "#e9d6b4";
      ctx.beginPath();
      ctx.ellipse(x + 50, y + 64, 40 + 50 * p, 8 + 6 * p, 0, 0, 6.283);
      ctx.fill();
      ctx.restore();
    }
  }
  // hull (over the lowest part of the cargo)
  ctx.save();
  hullPath();
  ctx.clip();
  ctx.drawImage(S.hull, W0 - 650, base - 50, 1310, 200);
  g = ctx.createLinearGradient(0, base - 50, 0, base + 150);
  g.addColorStop(0, "rgba(255,220,170,0.25)");
  g.addColorStop(1, "rgba(0,0,0,0.55)");
  ctx.fillStyle = g;
  ctx.fillRect(0, base - 60, 1920, 220);
  ctx.restore();
  ctx.strokeStyle = "rgba(255,226,180,0.55)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(W0 - 630, base - 1);
  ctx.lineTo(W0 + 640, base - 1);
  ctx.stroke();
  // water in front of the hull: water line climbing
  const wl = 860;
  ctx.save();
  g = ctx.createLinearGradient(0, wl, 0, 1080);
  g.addColorStop(0, "rgba(40,44,38,0.86)");
  g.addColorStop(1, "rgba(14,18,18,0.97)");
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.moveTo(0, wl);
  for (let x = 0; x <= 1920; x += 24)
    ctx.lineTo(x, wl + 3 * Math.sin(x * 0.02 + t * 3) + 2 * Math.sin(x * 0.05 - t * 2));
  ctx.lineTo(1920, 1080);
  ctx.lineTo(0, 1080);
  ctx.fill();
  // glints
  ctx.globalCompositeOperation = "screen";
  const r = FX.rng(77);
  for (let i = 0; i < 90; i++) {
    const x = r() * 1920,
      y = wl + 10 + r() * 200,
      a = 0.25 * (0.5 + 0.5 * Math.sin(t * 4 + i));
    ctx.fillStyle = `rgba(255,220,170,${a})`;
    ctx.fillRect(x + Math.sin(t + i) * 6, y, 18 + r() * 30, 2);
  }
  ctx.restore();
  // water-line marker on the hull: a thin cyan tick that rises with the load
  const ma = FX.clamp((t - 0.8) / 0.3, 0, 1);
  if (ma > 0) {
    const mx = W0 + 560,
      my = wl;
    ctx.save();
    ctx.globalAlpha = ma;
    ctx.strokeStyle = "#6FD3E8";
    ctx.lineWidth = 3;
    ctx.shadowColor = "rgba(111,211,232,0.8)";
    ctx.shadowBlur = 10;
    ctx.beginPath();
    ctx.moveTo(mx - 50, my);
    ctx.lineTo(mx + 50, my);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(mx + 50, my);
    ctx.lineTo(mx + 50, base + 140 - 6);
    ctx.stroke();
    ctx.restore();
  }
  Scene.Lbl.draw(
    ctx,
    {
      text: "≈ 30",
      sub: "Blocks a trip",
      style: "num",
      x: 96,
      y: 92,
      t0: T30,
      dur: Math.min(1.75, SPLIT - T30 - 0.05),
    },
    t,
  );
}
function drawB(ctx, t, im, S) {
  const tb = t - TB; // local time inside window B
  // quay at Giza: oblique top view of the paved dock, water strip at the bottom
  // late-afternoon sky band and the plateau edge, then the paved quay in perspective
  let sk = ctx.createLinearGradient(0, 0, 0, 300);
  sk.addColorStop(0, "#6c7a80");
  sk.addColorStop(1, "#e2bb86");
  ctx.fillStyle = sk;
  ctx.fillRect(0, 0, 1920, 300);
  ctx.fillStyle = "#b08a5e";
  ctx.beginPath();
  ctx.moveTo(0, 300);
  for (let x = 0; x <= 1920; x += 40) ctx.lineTo(x, 262 - 14 * Math.sin(x * 0.003 + 0.5));
  ctx.lineTo(1920, 300);
  ctx.fill();
  ctx.save();
  ctx.beginPath();
  ctx.rect(0, 280, 1920, 600);
  ctx.clip();
  ctx.globalAlpha = 0.9;
  FX.cover(ctx, im.lime, -30 - tb * 8, 260, 1980, 640, 1);
  ctx.restore();
  let pv = ctx.createLinearGradient(0, 280, 0, 880);
  pv.addColorStop(0, "rgba(214,176,128,0.55)");
  pv.addColorStop(1, "rgba(92,64,40,0.55)");
  ctx.fillStyle = pv;
  ctx.fillRect(0, 280, 1920, 600);
  ctx.save();
  ctx.strokeStyle = "rgba(60,38,20,0.35)";
  ctx.lineWidth = 2;
  for (let k = -12; k <= 12; k++) {
    ctx.beginPath();
    ctx.moveTo(960 + k * 40, 280);
    ctx.lineTo(960 + k * 160, 880);
    ctx.stroke();
  }
  for (let j = 0; j < 14; j++) {
    const y = 280 + 600 * Math.pow(j / 13, 1.6);
    ctx.beginPath();
    ctx.moveTo(0, y);
    ctx.lineTo(1920, y);
    ctx.stroke();
  }
  ctx.restore();
  let g = ctx.createLinearGradient(0, 860, 0, 1080);
  g.addColorStop(0, "#3b3a30");
  g.addColorStop(1, "#141a1a");
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.moveTo(0, 880);
  for (let x = 0; x <= 1920; x += 40) ctx.lineTo(x, 880 + 4 * Math.sin(x * 0.01 + tb * 2));
  ctx.lineTo(1920, 1080);
  ctx.lineTo(0, 1080);
  ctx.fill();
  ctx.fillStyle = "rgba(255,226,180,0.4)";
  ctx.fillRect(0, 870, 1920, 3);
  // rows of stone fill the quay from the water's edge backwards (perspective rows)
  const total = S.dock.length,
    dur = Math.max(0.6, T200 - TB - 0.1);
  const shown = Math.floor(total * FX.ease.out(FX.clamp(tb / dur, 0, 1)));
  for (let n = 0; n < shown; n++) {
    const b = S.dock[n];
    const row = b.row,
      depth = 1 - row / 9; // front row is row 0
    const sc = 0.62 + 0.5 * depth,
      y = 840 - (1 - depth) * 560,
      x0 = 960 - 8 * 104 * sc;
    const x = x0 + b.i * 104 * sc;
    const age = tb - (n / total) * dur;
    const a = FX.clamp(age / 0.18, 0, 1);
    ctx.save();
    ctx.globalAlpha = a;
    ctx.shadowColor = "rgba(0,0,0,0.4)";
    ctx.shadowBlur = 8 * sc;
    ctx.shadowOffsetY = 5 * sc;
    ctx.drawImage(S.blk[b.k], x, y - 54 * sc - (1 - a) * 18, 98 * sc, 60 * sc);
    ctx.restore();
  }
  // warm side light + haze toward the back
  g = ctx.createLinearGradient(0, 0, 0, 500);
  g.addColorStop(0, "rgba(255,214,160,0.35)");
  g.addColorStop(1, "rgba(255,214,160,0)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 1920, 500);
  Scene.Lbl.draw(
    ctx,
    {
      text: "≈ 200",
      sub: "A month",
      style: "num",
      x: 96,
      y: 92,
      t0: T200,
      dur: Math.min(1.75, DUR - T200),
    },
    t,
  );
}
