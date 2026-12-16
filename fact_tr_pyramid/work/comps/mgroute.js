// kind: map
// quick hook beat: a gold route draws from the Tura quarries toward Giza, boat at its tip
const R = MapGL.Rkm;
const TURA = [31.3, 29.94],
  GIZA = [31.1342, 29.9792];
const PATH = [
  [29.94, 31.3],
  [29.944, 31.272],
  [29.952, 31.252],
  [29.966, 31.236],
  [29.982, 31.214],
  [29.99, 31.186],
  [29.988, 31.16],
  [29.979, 31.134],
];
const keys = [
  { t: 0, lon: 31.235, lat: 29.955, R: R(46), rot: 0.05 },
  { t: DUR + 0.05, lon: 31.205, lat: 29.962, R: R(36), rot: 0.02, ease: (u) => u },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "giza",
  cam: (t) => MapGL.camAt(keys, t),
  renderOpt: () => ({ dim: 0.92 }),
  draw(ctx, eng, cam, t, _im) {
    const px = MapGL.polyPx(eng, cam, PATH);
    const u = FX.ease.inOut(FX.clamp((t - 0.05) / (DUR - 0.15), 0, 1));
    const tip = MapGL.route(ctx, px, u, { w: 12 });
    for (const [p, a] of [
      [TURA, 0],
      [GIZA, 0.8],
    ]) {
      const [x, y] = eng.project(cam, p[0], p[1]);
      const al = FX.clamp((t - a) / 0.2, 0, 1);
      ctx.save();
      ctx.globalAlpha = al;
      ctx.fillStyle = "#fff";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 10;
      ctx.beginPath();
      ctx.arc(x, y, 9, 0, 6.283);
      ctx.fill();
      ctx.fillStyle = "#e8b04a";
      ctx.beginPath();
      ctx.arc(x, y, 4.5, 0, 6.283);
      ctx.fill();
      ctx.restore();
    }
    if (tip) MapGL.boat(ctx, tip[0], tip[1], tip[2], 1.3);
  },
});
