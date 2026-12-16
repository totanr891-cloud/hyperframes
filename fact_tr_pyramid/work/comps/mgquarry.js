// kind: map
// MG-QUARRY: the Giza plateau from above. "The ground the pyramid stands on": the plateau warms
// on "zameen"; the quarry zone south of the Great Pyramid glows gold and a dashed line links it
// to the pyramid by "nikla" (came out of it).
const R = MapGL.Rkm;
const KHUFU = [31.1342, 29.9792];
// main quarry area south of Khufu's pyramid (approximate outline, central field)
const Q = [
  [29.9762, 31.1318],
  [29.976, 31.1372],
  [29.9742, 31.1398],
  [29.9722, 31.1392],
  [29.9714, 31.1352],
  [29.9722, 31.1316],
  [29.9742, 31.1302],
];
const TZ = C.zameen ?? 0.73,
  _TN = C.nikla ?? 3.81;
const keys = [
  { t: 0, lon: 31.1345, lat: 29.9765, R: R(5.2), rot: 0.06 },
  { t: DUR + 0.2, lon: 31.135, lat: 29.9758, R: R(3.4), rot: 0.0, ease: FX.ease.inOut },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "giza",
  cam: (t) => MapGL.camAt(keys, t),
  renderOpt: (t) => ({ dim: 0.96 - 0.18 * FX.ease.inOut(FX.clamp((t - 1.6) / 0.8, 0, 1)) }),
  draw(ctx, eng, cam, t, _im) {
    const qa = FX.ease.out(FX.clamp((t - 1.7) / 0.6, 0, 1));
    const px = MapGL.polyPx(eng, cam, Q);
    if (qa > 0) {
      const pulse = 0.85 + 0.15 * Math.sin(t * 5);
      ctx.save();
      ctx.beginPath();
      px.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
      ctx.closePath();
      ctx.globalCompositeOperation = "screen";
      ctx.fillStyle = `rgba(232,176,74,${0.38 * qa * pulse})`;
      ctx.fill();
      ctx.globalCompositeOperation = "source-over";
      ctx.setLineDash([16, 10]);
      ctx.lineDashOffset = -t * 30;
      ctx.strokeStyle = `rgba(255,226,160,${0.95 * qa})`;
      ctx.lineWidth = 4;
      ctx.shadowColor = "rgba(232,176,74,0.9)";
      ctx.shadowBlur = 18;
      ctx.stroke();
      ctx.restore();
      // centroid + place name
      const cx = px.reduce((s, p) => s + p[0], 0) / px.length,
        cy = px.reduce((s, p) => s + p[1], 0) / px.length;
      MapGL.label(ctx, cx, cy, "Quarry", qa, { dx: -60, dy: 70, size: 32 });
      // blocks travel from the quarry to the pyramid (dashed arrow) by "nikla"
      const [kx, ky] = eng.project(cam, KHUFU[0], KHUFU[1]);
      const ua = FX.ease.inOut(FX.clamp((t - 2.4) / 1.2, 0, 1));
      if (ua > 0) {
        ctx.save();
        ctx.setLineDash([2, 14]);
        ctx.lineCap = "round";
        ctx.strokeStyle = "rgba(255,248,230,0.95)";
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.lineTo(FX.lerp(cx, kx, ua), FX.lerp(cy, ky + 40, ua));
        ctx.stroke();
        ctx.restore();
      }
    }
    // Great Pyramid tag
    const [kx, ky] = eng.project(cam, KHUFU[0], KHUFU[1]);
    MapGL.label(ctx, kx, ky, "Great Pyramid", FX.clamp((t - TZ) / 0.3, 0, 1), {
      dx: 70,
      dy: -40,
      size: 32,
    });
  },
});
