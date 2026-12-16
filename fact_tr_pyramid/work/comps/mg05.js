// kind: map
// MG-05: from Giza a fast glide south-east to the Red Sea coast, gold line, 200 km
const R = MapGL.Rkm;
const _GIZA = [31.1342, 29.9792],
  CAIRO = [31.2357, 30.0444],
  WADI = [32.66, 28.89];
const ROUTE = [
  [29.979, 31.134],
  [29.9, 31.45],
  [29.72, 31.85],
  [29.45, 32.2],
  [29.15, 32.47],
  [28.89, 32.66],
];
const T200 = C.km200 ?? 1.2;
const keys = [
  { t: 0, lon: 31.25, lat: 29.95, R: R(260), rot: 0.0 },
  { t: DUR + 0.1, lon: 32.05, lat: 29.35, R: R(420), rot: -0.03, ease: FX.ease.inOut },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "wadi",
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    for (const k of ["main", "rosetta", "damietta"])
      MapGL.river(ctx, MapGL.polyPx(eng, cam, window.__NILE[k]), t, { alpha: 0.6, w: 4 });
    const u = FX.ease.inOut(FX.clamp((t - 0.15) / (DUR - 0.45), 0, 1));
    const px = MapGL.polyPx(eng, cam, ROUTE);
    const tip = MapGL.route(ctx, px, u, { w: 12 });
    const [cx, cy] = eng.project(cam, CAIRO[0], CAIRO[1]);
    ctx.save();
    ctx.fillStyle = "#fff";
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 8;
    ctx.beginPath();
    ctx.arc(cx, cy, 7, 0, 6.283);
    ctx.fill();
    ctx.restore();
    const ca = FX.clamp(Math.min(t / 0.25, (1.5 - t) / 0.3), 0, 1);
    const box = MapGL.label(ctx, cx, cy, "Cairo", ca, { dx: -175, dy: -50, size: 30 });
    if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 12, box[1] + box[3], t, 0.6, ca);
    // Red Sea name on the water
    const [rx, ry] = eng.project(cam, 33.15, 28.1);
    const ra = FX.clamp((t - 0.5) / 0.4, 0, 1) * 0.9;
    ctx.save();
    ctx.globalAlpha = ra;
    ctx.font = '500 26px "Barlow Condensed"';
    ctx.fillStyle = "#dff6fb";
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 10;
    ctx.textAlign = "center";
    let xx = rx - 70;
    for (const ch of "RED SEA") {
      ctx.fillText(ch, xx, ry);
      xx += 22;
    }
    ctx.restore();
    // distance on the line, on the word
    const mid = MapGL.partial(px, 0.5);
    const _m = mid[mid.length - 1];
    Scene.Lbl.draw(
      ctx,
      { text: "200 km", style: "num", x: 96, y: 92, t0: T200, dur: Math.min(1.7, DUR - T200) },
      t,
    );
    if (tip) MapGL.boat(ctx, tip[0], tip[1], tip[2], 1.1);
    const [wx, wy] = eng.project(cam, WADI[0], WADI[1]);
    MapGL.pin(ctx, wx, wy, t, 0.9, DUR - 0.5);
  },
});
