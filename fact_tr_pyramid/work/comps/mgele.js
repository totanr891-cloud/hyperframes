// MG-ELE: a scale balance on background A (ember dark). One granite beam on the left pan tips the
// balance; thirteen elephants drop onto the right pan one by one until it levels on "13".
// On "ek hi patthar" (one single stone) the beam is outlined in gold.
// (No elephant photo was supplied/licensed, so the elephants are drawn silhouettes, not photos.)
const T13 = C.ele13 ?? 1.38,
  TEK = C.ek ?? 2.3;
function elephant(ctx, x, y, s, shade) {
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(s, s);
  const g = ctx.createLinearGradient(0, -60, 0, 10);
  g.addColorStop(0, shade ? "#8d8780" : "#7d7770");
  g.addColorStop(1, "#3c3834");
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.ellipse(-6, -34, 40, 24, 0, 0, 6.283);
  ctx.fill(); // body
  ctx.fillRect(-38, -26, 11, 28);
  ctx.fillRect(-22, -24, 11, 26);
  ctx.fillRect(10, -24, 11, 26);
  ctx.fillRect(22, -26, 11, 28); // legs
  ctx.beginPath();
  ctx.ellipse(36, -44, 17, 16, 0, 0, 6.283);
  ctx.fill(); // head
  ctx.beginPath();
  ctx.moveTo(48, -42);
  ctx.quadraticCurveTo(62, -26, 56, -2);
  ctx.lineTo(49, -2);
  ctx.quadraticCurveTo(53, -24, 42, -34);
  ctx.fill(); // trunk
  ctx.fillStyle = "rgba(40,36,32,0.55)";
  ctx.beginPath();
  ctx.ellipse(28, -44, 11, 15, -0.2, 0, 6.283);
  ctx.fill(); // ear
  ctx.strokeStyle = "#4a4540";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(-45, -40);
  ctx.quadraticCurveTo(-52, -30, -50, -18);
  ctx.stroke(); // tail
  ctx.strokeStyle = "rgba(255,214,160,0.45)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.ellipse(-6, -34, 40, 24, 0, Math.PI * 1.1, Math.PI * 1.75);
  ctx.stroke(); // rim light
  ctx.restore();
}
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.7,
  images: { gr: "assets/tex/granite_proc.jpg" },
  draw(ctx, t, im) {
    // background A: ember dark, warm light from the left, faint grid
    ctx.fillStyle = "#120c08";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(300, 380, 20, 300, 380, 1300);
    g.addColorStop(0, "rgba(150,80,30,0.45)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.strokeStyle = "rgba(232,176,74,0.05)";
    ctx.lineWidth = 1;
    for (let x = 0; x < 1920; x += 80) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, 1080);
      ctx.stroke();
    }
    for (let y = 0; y < 1080; y += 80) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(1920, y);
      ctx.stroke();
    }
    // number of elephants on the pan, and the balance angle
    const per = (T13 - 0.55) / 13;
    let n = 0;
    for (let i = 0; i < 13; i++) if (t > 0.45 + i * per) n++;
    const tip = 0.2 * FX.ease.out(FX.clamp(t / 0.4, 0, 1));
    let ang = -tip * (1 - n / 13);
    if (t > T13) ang = 0.012 * Math.sin((t - T13) * 9) * Math.exp(-(t - T13) * 3);
    const PX = 960,
      PY = 380,
      ARM = 600;
    // stand
    ctx.fillStyle = "#3b2a1a";
    ctx.fillRect(PX - 14, PY, 28, 600);
    ctx.fillRect(PX - 180, 960, 360, 26);
    g = ctx.createLinearGradient(PX - 14, 0, PX + 14, 0);
    g.addColorStop(0, "rgba(255,210,150,0.35)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(PX - 14, PY, 28, 600);
    // beam
    const ex = Math.cos(ang) * ARM,
      ey = Math.sin(ang) * ARM;
    const L = [PX - ex, PY - ey],
      Rr = [PX + ex, PY + ey];
    ctx.strokeStyle = "#c89a5a";
    ctx.lineWidth = 12;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(...L);
    ctx.lineTo(...Rr);
    ctx.stroke();
    ctx.fillStyle = "#e8b04a";
    ctx.beginPath();
    ctx.arc(PX, PY, 18, 0, 6.283);
    ctx.fill();
    // pans hang straight down
    const pan = ([x, y], drawLoad) => {
      const py = y + 260;
      ctx.strokeStyle = "rgba(220,190,140,0.8)";
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x - 210, py);
      ctx.moveTo(x, y);
      ctx.lineTo(x + 210, py);
      ctx.stroke();
      drawLoad(x, py);
      g = ctx.createLinearGradient(0, py, 0, py + 22);
      g.addColorStop(0, "#d9a960");
      g.addColorStop(1, "#6b4a24");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.ellipse(x, py + 6, 240, 18, 0, 0, 6.283);
      ctx.fill();
    };
    pan(L, (x, py) => {
      const a = FX.clamp(t / 0.3, 0, 1),
        dy = (1 - FX.ease.out(a)) * -120;
      ctx.save();
      ctx.globalAlpha = a;
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 20;
      ctx.drawImage(im.gr, 100, 200, 800, 160, x - 200, py - 74 + dy, 400, 76);
      ctx.shadowBlur = 0;
      g = ctx.createLinearGradient(0, py - 74, 0, py);
      g.addColorStop(0, "rgba(255,220,190,0.25)");
      g.addColorStop(1, "rgba(0,0,0,0.3)");
      ctx.fillStyle = g;
      ctx.fillRect(x - 200, py - 74 + dy, 400, 76);
      const ga = FX.clamp((t - TEK + 0.05) / 0.3, 0, 1);
      if (ga > 0) {
        ctx.strokeStyle = `rgba(232,176,74,${ga})`;
        ctx.lineWidth = 3;
        ctx.shadowColor = "rgba(232,176,74,0.9)";
        ctx.shadowBlur = 16;
        ctx.strokeRect(x - 204, py - 78, 408, 84);
      }
      ctx.restore();
    });
    pan(Rr, (x, py) => {
      const slots = [];
      [
        [5, 0],
        [4, 1],
        [3, 2],
        [1, 3],
      ].forEach(([k, row]) => {
        for (let i = 0; i < k; i++) slots.push([x + (i - (k - 1) / 2) * 82, py - 4 - row * 50]);
      });
      for (let i = 0; i < n; i++) {
        const t0 = 0.45 + i * per,
          a = FX.clamp((t - t0) / 0.18, 0, 1),
          dy = (1 - a * a) * -90;
        ctx.save();
        ctx.globalAlpha = Math.min(1, a * 2);
        elephant(ctx, slots[i][0], slots[i][1] + dy, 0.92, i % 2);
        ctx.restore();
      }
    });
    FX.dust(ctx, 1920, 1080, t, { n: 50, seed: 13, alpha: 0.5, size: 2.2, speed: 12 });
    Scene.Lbl.draw(
      ctx,
      {
        text: "≈ 13",
        sub: "Elephants",
        style: "num",
        x: 96,
        y: 92,
        t0: T13,
        dur: Math.min(1.8, DUR - T13),
      },
      t,
    );
  },
});
