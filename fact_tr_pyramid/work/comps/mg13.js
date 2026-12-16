// MG-13 ROPE AND POST: side cutaway of the Hatnub ramp. The haulers walk DOWN the stairs, the rope
// bends around a wooden post at the top, and the sledge with its block climbs UP the ramp.
// The rope shows tension (bright, taut, twisted strands moving) and the wood creases at the post.
const TPULL = C.khinchte ?? 0.44,
  TUP = C.upar ?? 2.14;
const ANG = Math.atan(0.2);
const A = [180, 930],
  B = [1580, 930 - 1400 * 0.2]; // ramp line (20%)
const POST = [1690, 560];
const along = (u, off) => [
  FX.lerp(A[0], B[0], u) - Math.sin(ANG) * (off || 0),
  FX.lerp(A[1], B[1], u) - Math.cos(ANG) * (off || 0),
];
function man(ctx, x, y, ph, lean) {
  // a hauler walking down the stairs, leaning into the rope over his shoulder
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(lean);
  const sw = Math.sin(ph) * 0.42,
    body = "#22160d";
  ctx.lineCap = "round";
  ctx.strokeStyle = body;
  // legs (tapered: thigh then shin)
  for (const s of [sw, -sw]) {
    const kx = Math.sin(s) * 22,
      ky = -38;
    ctx.lineWidth = 13;
    ctx.beginPath();
    ctx.moveTo(0, -72);
    ctx.lineTo(kx, ky);
    ctx.stroke();
    ctx.lineWidth = 10;
    ctx.beginPath();
    ctx.moveTo(kx, ky);
    ctx.lineTo(kx + Math.sin(s) * 10 - 4, -2);
    ctx.stroke();
  }
  // torso
  ctx.fillStyle = body;
  ctx.beginPath();
  ctx.moveTo(-11, -72);
  ctx.lineTo(-15, -128);
  ctx.quadraticCurveTo(0, -138, 15, -128);
  ctx.lineTo(11, -72);
  ctx.closePath();
  ctx.fill();
  // kilt
  ctx.fillStyle = "rgba(236,222,196,0.92)";
  ctx.beginPath();
  ctx.moveTo(-13, -84);
  ctx.lineTo(14, -84);
  ctx.lineTo(18, -58);
  ctx.lineTo(-16, -60);
  ctx.closePath();
  ctx.fill();
  // head + arms gripping the rope at the shoulder
  ctx.fillStyle = body;
  ctx.beginPath();
  ctx.arc(2, -150, 13, 0, 6.283);
  ctx.fill();
  ctx.lineWidth = 8;
  ctx.beginPath();
  ctx.moveTo(10, -124);
  ctx.lineTo(26, -110);
  ctx.lineTo(20, -128);
  ctx.stroke();
  // rim light from the low sun (right)
  ctx.strokeStyle = "rgba(255,206,150,0.55)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(15, -128);
  ctx.lineTo(11, -74);
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(2, -150, 13, -1.2, 0.6);
  ctx.stroke();
  ctx.restore();
}
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.66,
  images: {
    lime: "assets/tex/limestone.jpg",
    wood: "assets/tex/wood.jpg",
    bg: "assets/tex/bg_desert_blur.jpg",
  },
  draw(ctx, t, im) {
    ctx.save();
    FX.cover(ctx, im.bg, -20, -30, 1960, 1140, 1.05);
    ctx.restore();
    ctx.fillStyle = "rgba(20,12,6,0.35)";
    ctx.fillRect(0, 0, 1920, 1080);
    // rock mass under the ramp (cut face)
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(0, 1080);
    ctx.lineTo(0, A[1]);
    ctx.lineTo(...A);
    ctx.lineTo(...B);
    ctx.lineTo(1920, B[1]);
    ctx.lineTo(1920, 1080);
    ctx.closePath();
    ctx.clip();
    FX.cover(ctx, im.lime, 0, 500, 1920, 600, 1);
    ctx.globalCompositeOperation = "multiply";
    ctx.fillStyle = "rgb(196,146,96)";
    ctx.fillRect(0, 500, 1920, 600);
    ctx.globalCompositeOperation = "source-over";
    ctx.strokeStyle = "rgba(40,22,10,0.35)";
    ctx.lineWidth = 2;
    for (let y = 640; y < 1080; y += 46) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(1920, y);
      ctx.stroke();
    }
    ctx.restore();
    // stairs behind the ramp (one step every 50 px along)
    ctx.strokeStyle = "rgba(255,226,180,0.35)";
    ctx.lineWidth = 2;
    for (let u = 0; u < 1; u += 0.036) {
      const [x, y] = along(u, 34),
        [x2, y2] = along(u + 0.036, 34);
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x2, y);
      ctx.lineTo(x2, y2);
      ctx.stroke();
    }
    ctx.strokeStyle = "rgba(255,226,180,0.7)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(...A);
    ctx.lineTo(...B);
    ctx.stroke();
    // post in its hole, top of the ramp
    ctx.fillStyle = "rgba(14,8,4,0.9)";
    ctx.fillRect(POST[0] - 36, B[1] - 4, 72, 90);
    ctx.save();
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 18;
    FX.coverClip(ctx, im.wood, POST[0] - 28, POST[1] - 90, 56, B[1] + 80 - (POST[1] - 90), 1);
    ctx.restore();
    {
      const pg = ctx.createLinearGradient(POST[0] - 28, 0, POST[0] + 28, 0);
      pg.addColorStop(0, "rgba(255,220,170,0.35)");
      pg.addColorStop(0.5, "rgba(255,220,170,0)");
      pg.addColorStop(1, "rgba(0,0,0,0.45)");
      ctx.fillStyle = pg;
      ctx.fillRect(POST[0] - 28, POST[1] - 90, 56, B[1] + 80 - (POST[1] - 90));
    }
    const tens = FX.clamp((t - TPULL + 0.1) / 0.4, 0, 1);
    const su = 0.12 + 0.24 * FX.ease.inOut(FX.clamp((t - TPULL) / (DUR - TPULL), 0, 1));
    const [sx, sy] = along(su);
    const walk = FX.clamp((t - TPULL) / (DUR - TPULL), 0, 1) * 0.14;
    const men = [];
    for (let i = 0; i < 5; i++) men.push(0.93 - i * 0.07 - walk);
    men.forEach((u, i) => {
      const [x, y] = along(u, 34);
      man(ctx, x, y, t * 7 + i * 1.3, -0.32);
    });
    ctx.save();
    ctx.translate(sx, sy);
    ctx.rotate(-ANG);
    FX.coverClip(ctx, im.wood, -150, -26, 300, 26, 1);
    ctx.fillStyle = "rgba(0,0,0,0.25)";
    ctx.fillRect(-150, -26, 300, 26);
    ctx.shadowColor = "rgba(0,0,0,0.5)";
    ctx.shadowBlur = 16;
    FX.coverClip(ctx, im.lime, -120, -186, 240, 160, 1);
    ctx.shadowBlur = 0;
    let g = ctx.createLinearGradient(0, -186, 0, -26);
    g.addColorStop(0, "rgba(255,230,190,0.3)");
    g.addColorStop(1, "rgba(0,0,0,0.3)");
    ctx.fillStyle = g;
    ctx.fillRect(-120, -186, 240, 160);
    ctx.restore();
    // haulers walking down the stairs from the post
    // rope: sledge -> post (wrap) -> men
    const ropeFrom = along(su + 0.11, 60),
      wrapA = [POST[0] - 16, POST[1] + 30],
      wrapB = [POST[0] - 16, POST[1] + 62];
    const lastMan = along(men[men.length - 1], 34 + 112);
    const rope = (pts, w, col) => {
      ctx.beginPath();
      ctx.moveTo(...pts[0]);
      for (let i = 1; i < pts.length; i++) ctx.lineTo(...pts[i]);
      ctx.strokeStyle = col;
      ctx.lineWidth = w;
      ctx.stroke();
    };
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    const r1 = [ropeFrom, wrapB],
      r2 = [wrapA, along(men[0], 34 + 112), lastMan];
    for (const pts of [r1, r2]) {
      rope(pts, 10, "#5b4228");
      rope(
        pts,
        6,
        `rgb(${Math.round(170 + 60 * tens)},${Math.round(130 + 40 * tens)},${Math.round(80 + 20 * tens)})`,
      );
      ctx.save();
      ctx.setLineDash([6, 8]);
      ctx.lineDashOffset = -t * 60 * tens;
      rope(pts, 6, "rgba(60,38,18,0.6)");
      ctx.restore();
    }
    // wrap around the post (front half visible)
    ctx.strokeStyle = "#c9a26a";
    ctx.lineWidth = 7;
    ctx.beginPath();
    ctx.ellipse(POST[0], POST[1] + 46, 24, 16, 0, -0.3, Math.PI + 0.3);
    ctx.stroke();
    // wood creases + tension glow at the post
    if (tens > 0) {
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      const gg = ctx.createRadialGradient(POST[0], POST[1] + 46, 2, POST[0], POST[1] + 46, 90);
      gg.addColorStop(0, `rgba(255,140,60,${0.55 * tens})`);
      gg.addColorStop(1, "rgba(255,120,40,0)");
      ctx.fillStyle = gg;
      ctx.fillRect(POST[0] - 90, POST[1] - 44, 180, 180);
      ctx.restore();
      ctx.strokeStyle = `rgba(30,16,6,${0.8 * tens})`;
      ctx.lineWidth = 2;
      for (let k = 0; k < 5; k++) {
        const y = POST[1] + 22 + k * 12;
        ctx.beginPath();
        ctx.moveTo(POST[0] - 20, y);
        ctx.quadraticCurveTo(POST[0] - 8, y + 4 + Math.sin(t * 20 + k) * 1.5, POST[0] - 2, y + 1);
        ctx.stroke();
      }
    }
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 13, alpha: 0.4, size: 2, speed: 10 });
    // direction hints: small arrows (no text)
    const da = FX.clamp((t - TUP + 0.1) / 0.3, 0, 1);
    if (da > 0) {
      ctx.save();
      ctx.globalAlpha = da;
      ctx.strokeStyle = "#E8B04A";
      ctx.fillStyle = "#E8B04A";
      ctx.lineWidth = 4;
      const [ax, ay] = along(su + 0.02, 230),
        [bx, by] = along(su + 0.12, 230);
      ctx.beginPath();
      ctx.moveTo(ax, ay);
      ctx.lineTo(bx, by);
      ctx.stroke();
      ctx.translate(bx, by);
      ctx.rotate(-ANG);
      ctx.beginPath();
      ctx.moveTo(14, 0);
      ctx.lineTo(-8, -10);
      ctx.lineTo(-8, 10);
      ctx.fill();
      ctx.restore();
    }
  },
});
