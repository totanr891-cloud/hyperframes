// kind: map
// MG-11 hero: over today's city an ancient Nile branch slowly fills with glowing water up to the
// foot of the Giza plateau; the city dims around it. "KHUFU BRANCH", tiny "reconstruction".
const R = MapGL.Rkm;
// approximate course (reconstruction, after the published core-drilling study): leaves the Nile
// south of Giza and runs north-west to the plateau's foot, then north
const BR = [
  [29.905, 31.252],
  [29.918, 31.226],
  [29.932, 31.2],
  [29.948, 31.176],
  [29.962, 31.156],
  [29.972, 31.146],
  [29.985, 31.143],
  [30.0, 31.146],
  [30.02, 31.152],
  [30.04, 31.16],
];
const HARB = [31.144, 29.9745];
const TK = C.khufu ?? 0.56,
  _TN = C.nadi ?? 1.7;
const keys = [
  { t: 0, lon: 31.185, lat: 29.962, R: R(24), rot: 0.03 },
  { t: DUR + 0.2, lon: 31.172, lat: 29.968, R: R(17), rot: -0.02, ease: (u) => u },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "giza",
  cam: (t) => MapGL.camAt(keys, t),
  renderOpt: (t) => ({ dim: 0.9 - 0.32 * FX.ease.inOut(FX.clamp((t - 0.2) / 1.6, 0, 1)) }),
  draw(ctx, eng, cam, t, _im) {
    const px = MapGL.polyPx(eng, cam, BR);
    const u = FX.ease.inOut(FX.clamp((t - 0.25) / 3.2, 0, 1));
    const pp = MapGL.partial(px, u);
    if (pp.length > 1) {
      ctx.save();
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      const path = () => {
        ctx.beginPath();
        pp.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
      };
      ctx.globalCompositeOperation = "screen";
      path();
      ctx.strokeStyle = "rgba(111,211,232,0.22)";
      ctx.lineWidth = 90;
      ctx.stroke();
      path();
      ctx.strokeStyle = "rgba(111,211,232,0.45)";
      ctx.lineWidth = 44;
      ctx.stroke();
      ctx.globalCompositeOperation = "source-over";
      path();
      ctx.strokeStyle = "rgba(40,120,150,0.9)";
      ctx.lineWidth = 24;
      ctx.stroke();
      path();
      ctx.strokeStyle = "rgba(150,230,245,0.9)";
      ctx.lineWidth = 8;
      ctx.stroke();
      ctx.setLineDash([14, 30]);
      ctx.lineDashOffset = -t * 70;
      path();
      ctx.strokeStyle = "rgba(235,252,255,0.85)";
      ctx.lineWidth = 3;
      ctx.stroke();
      ctx.restore();
      const tip = pp[pp.length - 1];
      if (u < 1) {
        ctx.save();
        const g = ctx.createRadialGradient(tip[0], tip[1], 2, tip[0], tip[1], 40);
        g.addColorStop(0, "rgba(220,250,255,0.9)");
        g.addColorStop(1, "rgba(111,211,232,0)");
        ctx.fillStyle = g;
        ctx.fillRect(tip[0] - 40, tip[1] - 40, 80, 80);
        ctx.restore();
      }
    }
    // plateau foot marker where the water arrives
    const [hx, hy] = eng.project(cam, HARB[0], HARB[1]);
    const ha = FX.clamp((t - 2.6) / 0.4, 0, 1);
    if (ha > 0) {
      ctx.save();
      ctx.globalAlpha = ha;
      ctx.fillStyle = "#fff";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 10;
      ctx.beginPath();
      ctx.arc(hx, hy, 11, 0, 6.283);
      ctx.fill();
      ctx.fillStyle = "#e8b04a";
      ctx.beginPath();
      ctx.arc(hx, hy, 5.5, 0, 6.283);
      ctx.fill();
      ctx.restore();
    }
    Scene.Lbl.draw(
      ctx,
      {
        text: "Khufu Branch",
        sub: "reconstruction",
        style: "lbl",
        x: 96,
        y: 92,
        t0: TK,
        dur: Math.min(3.8, DUR - TK),
        subColor: "#9fdcea",
      },
      t,
    );
  },
});
