// kind: map
const R = MapGL.Rkm;
const CU = { egypt: C.egypt ?? 0.46, cairo: C.cairo ?? 1.42, giza: C.giza ?? 2.8 };
const GIZA = [31.1342, 29.9792],
  CAIRO = [31.2357, 30.0444];
const g0 = CU.giza - 0.08;
const keys = [
  { t: 0.0, lon: 16, lat: 12, R: R(40000), rot: 0.14 },
  {
    t: CU.egypt + 0.16,
    lon: 30.6,
    lat: 27.0,
    R: R(3300),
    rot: 0.06,
    ease: (u) => 1 - Math.pow(1 - u, 2.2),
  },
  { t: CU.cairo + 0.13, lon: 31.1, lat: 29.6, R: R(900), rot: 0.03, ease: FX.ease.inOut },
  {
    t: g0,
    lon: GIZA[0] + 0.01,
    lat: GIZA[1] + 0.004,
    R: R(46),
    rot: 0.0,
    ease: (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2),
  },
  {
    t: DUR + 0.1,
    lon: GIZA[0] + 0.004,
    lat: GIZA[1] + 0.002,
    R: R(35),
    rot: -0.012,
    ease: FX.ease.out,
  },
];
const fadeIO = (t, a, b, f) =>
  FX.clamp(Math.min((t - a) / (f || 0.25), (b - t) / (f || 0.25)), 0, 1);
MapScene.run({
  id: ID,
  dur: DUR,
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    const na = fadeIO(t, 0.7, CU.giza - 0.25, 0.3) * 0.85;
    if (na > 0)
      for (const k of ["main", "rosetta", "damietta"])
        MapGL.river(ctx, MapGL.polyPx(eng, cam, window.__NILE[k]), t, { alpha: na, w: 4 });
    const ea = fadeIO(t, CU.egypt, CU.cairo + 0.33, 0.22);
    if (ea > 0) {
      const [x, y] = eng.project(cam, 29.6, 26.6);
      const box = MapGL.label(ctx, x, y, "Egypt", ea, { align: "center", dy: -20, size: 28 });
      if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 14, box[1] + box[3] + 6, t, 0.75, ea);
    }
    const ca = fadeIO(t, CU.cairo, CU.giza - 0.35, 0.2);
    if (ca > 0) {
      const [x, y] = eng.project(cam, CAIRO[0], CAIRO[1]);
      ctx.save();
      ctx.globalAlpha = ca;
      ctx.fillStyle = "#fff";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 8;
      ctx.beginPath();
      ctx.arc(x, y, 7, 0, 6.283);
      ctx.fill();
      ctx.restore();
      MapGL.label(ctx, x, y, "Cairo", ca, { dx: 16, dy: -38, size: 30 });
    }
    const [gx, gy] = eng.project(cam, GIZA[0], GIZA[1]);
    MapGL.pin(ctx, gx, gy, t, 1.0, CU.giza - 0.05);
    const ga = FX.clamp((t - CU.giza) / 0.25, 0, 1);
    if (ga > 0) {
      const box = MapGL.label(ctx, gx, gy, "Giza", ga, { dx: 34, dy: -86, size: 28 });
      if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 14, box[1] + box[3] + 4, t, 0.6, ga);
    }
  },
});
