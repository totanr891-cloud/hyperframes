// kind: map
// MG-NL: 2014, Amsterdam. From Europe the camera drops onto the Netherlands; "2014" lands on its
// word; Amsterdam gets the red pin, a place name and the Dutch flag on "Amsterdam".
const R = MapGL.Rkm;
const AMS = [4.9041, 52.3676];
const TY = C.y2014 ?? 0.73,
  TA = C.ams ?? 1.61;
const keys = [
  { t: 0, lon: 5.4, lat: 52.0, R: R(420), rot: 0.03 },
  { t: TA, lon: 5.05, lat: 52.3, R: R(250), rot: 0.0, ease: FX.ease.inOut },
  { t: DUR + 0.2, lon: 4.95, lat: 52.33, R: R(200), rot: 0.0, ease: FX.ease.out },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "nl",
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    const [ax, ay] = eng.project(cam, AMS[0], AMS[1]);
    if (t > TA - 0.1) MapGL.pin(ctx, ax, ay, t, 1.0, TA - 0.05);
    const la = FX.clamp((t - TA) / 0.3, 0, 1);
    const box = MapGL.label(ctx, ax, ay, "Amsterdam", la, { dx: 34, dy: -96, size: 34 });
    if (box) MapGL.flag(ctx, im.nl, box[0] + box[2] + 16, box[1] + box[3], t, 0.95, la);
    Scene.Lbl.draw(
      ctx,
      { text: "2014", style: "num", x: 96, y: 92, t0: TY, dur: Math.min(1.8, DUR - TY) },
      t,
    );
  },
});
