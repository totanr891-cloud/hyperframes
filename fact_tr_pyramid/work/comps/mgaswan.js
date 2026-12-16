// kind: map
// MG-ASWAN: the camera glides south down the Nile to Aswan (pin + place name + Egyptian flag on
// "Aswan"), then pulls out while a thick gold route runs north along the river to Giza with the
// boat at its tip. "≈ 800 km" on "800".
const R = MapGL.Rkm;
const GIZA = [31.1342, 29.9792],
  ASWAN = [32.9, 24.09];
const TA = C.aswan ?? 0.94,
  TK = C.km800 ?? 2.26;
// route: the Nile's own course from Aswan north to the Giza latitude, then the last hop west
const ROUTE = [];
const M = window.__NILE.main;
for (let i = 0; i < M.length; i += 4) {
  if (M[i][0] > 29.96) break;
  if (M[i][0] >= 24.08) ROUTE.push(M[i]);
}
ROUTE.push([29.976, 31.2], [GIZA[1], GIZA[0]]);
const keys = [
  { t: 0, lon: 31.3, lat: 29.6, R: R(420), rot: 0.0 },
  { t: TA + 0.05, lon: 32.85, lat: 24.6, R: R(360), rot: 0.0, ease: FX.ease.inOut },
  { t: TK + 0.1, lon: 32.0, lat: 27.0, R: R(1250), rot: 0.0, ease: FX.ease.inOut },
  { t: DUR + 0.2, lon: 31.95, lat: 27.1, R: R(1330), rot: 0.0, ease: FX.ease.out },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "aswan",
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    MapGL.river(ctx, MapGL.polyPx(eng, cam, M), t, { alpha: 0.75, w: 5 });
    // Giza marker (always there, so the route has a goal)
    const [gx, gy] = eng.project(cam, GIZA[0], GIZA[1]);
    ctx.save();
    ctx.fillStyle = "#fff";
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 8;
    ctx.beginPath();
    ctx.arc(gx, gy, 8, 0, 6.283);
    ctx.fill();
    ctx.restore();
    MapGL.label(ctx, gx, gy, "Giza", FX.clamp((t - TA - 0.6) / 0.3, 0, 1), { dx: 20, dy: -56 });
    // route north, drawn after the pin lands
    const u = FX.ease.inOut(FX.clamp((t - TA - 0.25) / (DUR - TA - 0.55), 0, 1));
    const tip = u > 0 ? MapGL.route(ctx, MapGL.polyPx(eng, cam, ROUTE), u, { w: 13 }) : null;
    if (tip) MapGL.boat(ctx, tip[0], tip[1], tip[2], 1.1);
    // Aswan pin + name + flag on the word
    const [ax, ay] = eng.project(cam, ASWAN[0], ASWAN[1]);
    if (t > TA - 0.1) MapGL.pin(ctx, ax, ay, t, 1.0, TA - 0.05);
    const la = FX.clamp((t - TA) / 0.3, 0, 1);
    const box = MapGL.label(ctx, ax, ay, "Aswan", la, { dx: 34, dy: -96, size: 34 });
    if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 16, box[1] + box[3], t, 0.9, la);
    Scene.Lbl.draw(
      ctx,
      { text: "≈ 800 km", style: "num", x: 96, y: 92, t0: TK, dur: Math.min(1.9, DUR - TK) },
      t,
    );
  },
});
