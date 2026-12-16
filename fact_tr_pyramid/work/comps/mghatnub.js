// kind: map
// MG-HATNUB: short map hit. "2018" on its word; the camera drops onto the Hatnub quarry in the
// desert south-east of Amarna; thick red pin + place name + Egyptian flag on "Hatnub".
const R = MapGL.Rkm;
const HAT = [31.0, 27.55];
const TY = C.y2018 ?? 0.09,
  TH = C.hatnub ?? 1.27;
const keys = [
  { t: 0, lon: 31.0, lat: 27.9, R: R(520), rot: 0.02 },
  { t: TH, lon: 30.98, lat: 27.6, R: R(70), rot: 0.0, ease: FX.ease.inOut },
  { t: DUR + 0.2, lon: 30.99, lat: 27.58, R: R(52), rot: 0.0, ease: FX.ease.out },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "hatnub",
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    MapGL.river(ctx, MapGL.polyPx(eng, cam, window.__NILE.main), t, { alpha: 0.6, w: 5 });
    const [hx, hy] = eng.project(cam, HAT[0], HAT[1]);
    if (t > TH - 0.25) MapGL.pin(ctx, hx, hy, t, 1.15, TH - 0.2);
    const la = FX.clamp((t - TH + 0.1) / 0.3, 0, 1);
    const box = MapGL.label(ctx, hx, hy, "Hatnub", la, { dx: 40, dy: -110, size: 34 });
    if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 16, box[1] + box[3], t, 0.9, la);
    Scene.Lbl.draw(
      ctx,
      { text: "2018", style: "num", x: 96, y: 92, t0: TY, dur: Math.min(1.7, DUR - TY) },
      t,
    );
  },
});
