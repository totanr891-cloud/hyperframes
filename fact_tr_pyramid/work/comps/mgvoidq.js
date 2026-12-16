// MG-16 family on background E (science navy): a north-south cutaway of the Great Pyramid with its
// known passages (Grand Gallery, King's and Queen's Chambers). One file, four uses by ID:
//  mg16a  MUON SCAN: fine particle tracks fall through the pyramid; a detector image builds up and a
//         bright patch appears ("saw through it without touching it").
//  mg16   BIG VOID: the camera moves to the Grand Gallery; the void above it glows softly;
//         "30 M OR MORE" on "30", "BIG VOID" on "Big Void".
//  mgsound  soft sound waves pass through the cutaway and return; the void stays dark. No claim.
//  mgvoidq  the void as an open question: "WHAT'S INSIDE?" on "Big Void".
// The void is drawn where the 2017 ScanPyramids study placed it (above the Grand Gallery, >= 30 m);
// its exact shape is unknown, so it is a soft glow, not a hard-edged room.
const MODE =
  ID.indexOf("mg16a") === 0
    ? "scan"
    : ID.indexOf("mgsound") === 0
      ? "sound"
      : ID.indexOf("mgvoidq") === 0
        ? "q"
        : "void";
const HM = 146.6,
  BH = 115.2;
const GAL = [
    [-27, 22.5],
    [14, 42.5],
  ],
  KCB = { x0: 15, x1: 26, y0: 43, y1: 49 };
const VOID = [
  [-20, 41],
  [8, 55],
]; // centre line of the void (approx., >= 30 m long)
const T = {
  dikha: C.dikha ?? 0.09,
  m30: C.m30 ?? 2.59,
  void: C.void ?? 5.33,
  aarpar: C.aarpar ?? 1.7,
  awaaz: C.awaaz ?? 0.28,
  lehron: C.lehron ?? 0.88,
  big: 1.48,
};
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.7,
  setup() {
    // detector hit image (seeded): uniform noise + an excess patch where the void is
    const r = FX.rng(2017),
      hits = [];
    for (let i = 0; i < 2600; i++) {
      let x = r(),
        y = r();
      if (i % 5 === 0) {
        x = 0.55 + (r() - 0.5) * 0.22;
        y = 0.38 + (r() - 0.5) * 0.12;
      }
      hits.push([x, y, r()]);
    }
    const tracks = [];
    for (let i = 0; i < 160; i++)
      tracks.push({
        t0: r() * 3.2,
        x: 300 + r() * 1320,
        a: (r() - 0.5) * 0.5,
        sp: 2400 + r() * 1200,
      });
    return { hits, tracks };
  },
  draw(ctx, t, im, S) {
    // background E
    ctx.fillStyle = "#060a11";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(960, 560, 40, 960, 560, 1100);
    g.addColorStop(0, "rgba(111,211,232,0.12)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    const pr = FX.rng(5);
    ctx.fillStyle = "rgba(160,220,235,0.35)";
    for (let i = 0; i < 140; i++) {
      const x = (pr() * 1920 + t * (6 + pr() * 10)) % 1920,
        y = (pr() * 1080 - t * (3 + pr() * 6) + 1080) % 1080;
      ctx.fillRect(x, y, 1.6, 1.6);
    }
    // camera
    let z = 1,
      fx = 0,
      fy = HM * 0.42;
    if (MODE === "void") {
      const u = FX.ease.inOut(FX.clamp(t / 2.2, 0, 1));
      z = FX.lerp(1, 2.1, u);
      fx = FX.lerp(0, -6, u);
      fy = FX.lerp(HM * 0.42, 46, u);
    }
    if (MODE === "sound" || MODE === "q") {
      z = 2.1 + 0.08 * t;
      fx = -6;
      fy = 46;
    }
    if (MODE === "scan") {
      z = 1 + 0.03 * t;
    }
    const SC = 5.2 * z,
      cx = 960 - fx * SC,
      cy = 560 + fy * SC;
    const P = (x, y) => [cx + x * SC, cy - y * SC];
    // pyramid section: translucent, fine course lines
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(...P(-BH, 0));
    ctx.lineTo(...P(0, HM));
    ctx.lineTo(...P(BH, 0));
    ctx.closePath();
    g = ctx.createLinearGradient(0, P(0, HM)[1], 0, P(0, 0)[1]);
    g.addColorStop(0, "rgba(40,70,90,0.55)");
    g.addColorStop(1, "rgba(20,36,50,0.75)");
    ctx.fillStyle = g;
    ctx.fill();
    ctx.clip();
    ctx.strokeStyle = "rgba(160,220,235,0.07)";
    ctx.lineWidth = 1;
    for (let y = 0; y < HM; y += 2.5) {
      ctx.beginPath();
      ctx.moveTo(...P(-BH, y));
      ctx.lineTo(...P(BH, y));
      ctx.stroke();
    }
    ctx.restore();
    ctx.strokeStyle = "rgba(160,220,235,0.6)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(...P(-BH, 0));
    ctx.lineTo(...P(0, HM));
    ctx.lineTo(...P(BH, 0));
    ctx.closePath();
    ctx.stroke();
    ctx.strokeStyle = "rgba(160,220,235,0.25)";
    ctx.beginPath();
    ctx.moveTo(...P(-BH - 40, 0));
    ctx.lineTo(...P(BH + 40, 0));
    ctx.stroke();
    // passages and chambers
    ctx.lineCap = "round";
    ctx.strokeStyle = "rgba(200,236,245,0.75)";
    const line = (a, b, w) => {
      ctx.lineWidth = w * SC * 0.5 + 1;
      ctx.beginPath();
      ctx.moveTo(...P(...a));
      ctx.lineTo(...P(...b));
      ctx.stroke();
    };
    line([-101.6, 17], [-7.3, -30], 1.2);
    line([-67, 0], [-27, 21.7], 1.2);
    line([-27, 21.7], [0, 21.7], 1.2);
    ctx.strokeStyle = "rgba(232,176,74,0.9)";
    line(GAL[0], GAL[1], 2.4); // Grand Gallery in gold
    ctx.fillStyle = "rgba(200,236,245,0.5)";
    const box = (x0, y0, x1, y1) => {
      const [ax, ay] = P(x0, y1),
        [bx, by] = P(x1, y0);
      ctx.fillRect(ax, ay, bx - ax, by - ay);
    };
    box(KCB.x0, KCB.y0, KCB.x1, KCB.y1);
    box(-4, 21, 4, 27);
    box(-7, -30, 7, -25);
    // the void
    const vc = [(VOID[0][0] + VOID[1][0]) / 2, (VOID[0][1] + VOID[1][1]) / 2],
      [vx, vy] = P(...vc);
    const vlen = Math.hypot(VOID[1][0] - VOID[0][0], VOID[1][1] - VOID[0][1]) * SC,
      vang = -Math.atan2(VOID[1][1] - VOID[0][1], VOID[1][0] - VOID[0][0]);
    let va = 0,
      dark = false;
    if (MODE === "scan") va = 0.55 * FX.ease.out(FX.clamp((t - T.aarpar) / 0.6, 0, 1));
    if (MODE === "void")
      va = FX.ease.out(FX.clamp((t - T.dikha) / 0.8, 0, 1)) * (0.85 + 0.15 * Math.sin(t * 2.4));
    if (MODE === "sound" || MODE === "q") {
      va = 0.5;
      dark = true;
    }
    if (va > 0) {
      ctx.save();
      ctx.translate(vx, vy);
      ctx.rotate(vang);
      if (!dark) {
        ctx.globalCompositeOperation = "screen";
        for (const [k, al] of [
          [1.6, 0.18],
          [1.0, 0.4],
          [0.55, 0.65],
        ]) {
          const gg = ctx.createRadialGradient(0, 0, 1, 0, 0, vlen * 0.5 * k);
          gg.addColorStop(0, `rgba(255,236,190,${al * va})`);
          gg.addColorStop(1, "rgba(232,176,74,0)");
          ctx.fillStyle = gg;
          ctx.save();
          ctx.scale(1, 0.28);
          ctx.beginPath();
          ctx.arc(0, 0, vlen * 0.5 * k, 0, 6.283);
          ctx.fill();
          ctx.restore();
        }
      } else {
        ctx.fillStyle = "rgba(0,0,0,0.92)";
        ctx.save();
        ctx.scale(1, 0.22);
        ctx.beginPath();
        ctx.arc(0, 0, vlen * 0.5, 0, 6.283);
        ctx.fill();
        ctx.restore();
        ctx.strokeStyle = "rgba(160,220,235,0.35)";
        ctx.setLineDash([6, 8]);
        ctx.lineWidth = 2;
        ctx.save();
        ctx.scale(1, 0.22);
        ctx.beginPath();
        ctx.arc(0, 0, vlen * 0.5, 0, 6.283);
        ctx.restore();
        ctx.stroke();
      }
      // length bracket on "30"
      if (MODE === "void") {
        const ba = FX.clamp((t - T.m30 + 0.05) / 0.35, 0, 1);
        if (ba > 0) {
          ctx.globalCompositeOperation = "source-over";
          ctx.globalAlpha = ba;
          ctx.strokeStyle = "#F4EEE2";
          ctx.lineWidth = 2.5;
          const h = vlen / 2,
            yy = -vlen * 0.2;
          ctx.beginPath();
          ctx.moveTo(-h, yy + 12);
          ctx.lineTo(-h, yy);
          ctx.lineTo(-h + 2 * h * FX.ease.out(ba), yy);
          if (ba >= 1) ctx.lineTo(h, yy + 12);
          ctx.stroke();
        }
      }
      ctx.restore();
    }
    // muon tracks + detector image
    if (MODE === "scan") {
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      ctx.lineCap = "round";
      for (const k of S.tracks) {
        const age = t - k.t0;
        if (age < 0 || age > 0.6) continue;
        const y1 = -60 + age * k.sp,
          x1 = k.x + Math.tan(k.a) * (y1 + 60);
        const L = 220,
          x0 = x1 - Math.tan(k.a) * L,
          y0 = y1 - L;
        const gg = ctx.createLinearGradient(x0, y0, x1, y1);
        gg.addColorStop(0, "rgba(111,211,232,0)");
        gg.addColorStop(1, `rgba(190,245,255,${0.85 * (1 - age / 0.6)})`);
        ctx.strokeStyle = gg;
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(x0, y0);
        ctx.lineTo(x1, y1);
        ctx.stroke();
      }
      ctx.restore();
      // detector bar inside (Queen's Chamber level) + image inset at the right
      const [dx0, dy] = P(-12, 21),
        [dx1] = P(12, 21);
      ctx.fillStyle = "#6FD3E8";
      ctx.fillRect(dx0, dy - 3, dx1 - dx0, 6);
      const IX = 1440,
        IY = 640,
        IW = 380,
        IH = 250,
        n = Math.floor(S.hits.length * FX.clamp(t / (DUR - 0.2), 0, 1));
      ctx.fillStyle = "rgba(4,8,14,0.85)";
      ctx.fillRect(IX, IY, IW, IH);
      ctx.strokeStyle = "rgba(111,211,232,0.6)";
      ctx.lineWidth = 1.5;
      ctx.strokeRect(IX, IY, IW, IH);
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      for (let i = 0; i < n; i++) {
        const [hx, hy, b] = S.hits[i];
        ctx.fillStyle = `rgba(150,230,245,${0.25 + 0.4 * b})`;
        ctx.fillRect(IX + hx * IW, IY + hy * IH, 2, 2);
      }
      const pa = FX.clamp((t - T.aarpar) / 0.5, 0, 1);
      if (pa > 0) {
        const gg = ctx.createRadialGradient(
          IX + 0.55 * IW,
          IY + 0.38 * IH,
          2,
          IX + 0.55 * IW,
          IY + 0.38 * IH,
          70,
        );
        gg.addColorStop(0, `rgba(255,236,190,${0.7 * pa})`);
        gg.addColorStop(1, "rgba(232,176,74,0)");
        ctx.fillStyle = gg;
        ctx.fillRect(IX, IY, IW, IH);
      }
      ctx.restore();
      ctx.strokeStyle = "rgba(111,211,232,0.35)";
      ctx.setLineDash([4, 6]);
      ctx.beginPath();
      ctx.moveTo(dx1, dy);
      ctx.lineTo(IX, IY + IH);
      ctx.stroke();
      ctx.setLineDash([]);
    }
    // sound waves from the gallery: out, then back
    if (MODE === "sound") {
      const [sx, sy] = P(-4, 32);
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      for (let k = 0; k < 7; k++) {
        const ph = t - T.awaaz - k * 0.28;
        if (ph < 0) continue;
        const out = ph < 1.0,
          R = out ? ph * 900 : Math.max(0, (2.0 - ph) * 900),
          a = 0.5 * FX.clamp(1 - Math.abs(ph - 1) * 0.6, 0.15, 1);
        if (R <= 4) continue;
        ctx.strokeStyle = out ? `rgba(111,211,232,${a})` : `rgba(232,176,74,${a * 0.8})`;
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.arc(sx, sy, R, 0, 6.283);
        ctx.stroke();
      }
      ctx.restore();
      ctx.fillStyle = "#6FD3E8";
      ctx.beginPath();
      ctx.arc(sx, sy, 7, 0, 6.283);
      ctx.fill();
    }
    if (MODE === "void") {
      Scene.Lbl.draw(
        ctx,
        {
          text: "30 m or more",
          style: "lbl",
          x: 96,
          y: 92,
          t0: T.m30,
          dur: Math.min(2.0, T.void - T.m30 - 0.08),
        },
        t,
      );
      Scene.Lbl.draw(
        ctx,
        {
          text: "Big Void",
          style: "lbl",
          x: 96,
          y: 92,
          t0: T.void,
          dur: Math.min(1.8, DUR - T.void),
        },
        t,
      );
    }
    if (MODE === "q")
      Scene.Lbl.draw(
        ctx,
        { text: "What's inside?", style: "lbl", x: 96, y: 92, t0: T.big, dur: DUR - T.big },
        t,
      );
  },
});
