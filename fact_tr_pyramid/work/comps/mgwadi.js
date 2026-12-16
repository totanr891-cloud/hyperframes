// kind: map
// Wadi al-Jarf: zoom into the Red Sea coast, thick pin, flag; date then place name on their words
const R = MapGL.Rkm;
const WADI = [32.648, 28.888];
const TD = C.date ?? 0.1,
  TW = C.wadi ?? 1.9;
const keys = [
  { t: 0, lon: 32.2, lat: 29.0, R: R(520), rot: -0.03 },
  { t: 1.75, lon: WADI[0] - 0.02, lat: WADI[1] + 0.01, R: R(60), rot: 0.0, ease: FX.ease.inOut },
  {
    t: DUR + 0.1,
    lon: WADI[0] - 0.01,
    lat: WADI[1] + 0.004,
    R: R(34),
    rot: 0.02,
    ease: FX.ease.out,
  },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "wadi",
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    const [x, y] = eng.project(cam, WADI[0], WADI[1]);
    MapGL.pin(ctx, x, y, t, 1.0, 1.45);
    const a = FX.clamp((t - TW) / 0.25, 0, 1);
    if (a > 0) {
      const box = MapGL.label(ctx, x, y, "Wadi al-Jarf", a, { dx: 36, dy: -90, size: 28 });
      if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 14, box[1] + box[3] + 4, t, 0.6, a);
    }
    const ca = FX.clamp((t - 0.3) / 0.4, 0, 1) * FX.clamp((TW - t) / 0.4, 0, 1);
    if (ca > 0) {
      const [sx, sy] = eng.project(cam, 32.95, 28.6);
      ctx.save();
      ctx.globalAlpha = ca * 0.9;
      ctx.font = '500 26px "Barlow Condensed"';
      ctx.fillStyle = "#dff6fb";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 10;
      let xx = sx;
      for (const ch of "RED SEA") {
        ctx.fillText(ch, xx, sy);
        xx += 22;
      }
      ctx.restore();
    }
    Scene.Lbl.draw(
      ctx,
      {
        text: "12 March 2013",
        sub: "Egypt",
        style: "lbl",
        x: 96,
        y: 92,
        t0: TD,
        dur: Math.min(1.75, TW - TD - 0.05),
      },
      t,
    );
  },
});
