// kind: map
// MG-BOS: Ankhhaf's bust is in Boston today. From Giza the camera lifts off Egypt, a gold arc
// crosses the Atlantic, and the camera drops onto Boston: place name + US flag on "Boston",
// red pin on the museum on "museum".
const R = MapGL.Rkm;
const GIZA = [31.1342, 29.9792],
  BOS = [-71.0589, 42.3601],
  MFA = [-71.094, 42.3394];
const TB = C.boston ?? 3.07,
  TM = C.museum ?? 3.67;
// arc in [lat, lon] with a northward bulge (reads as a great-circle hop)
const ARC = [];
for (let i = 0; i <= 60; i++) {
  const u = i / 60;
  ARC.push([FX.lerp(GIZA[1], BOS[1], u) + 14 * Math.sin(Math.PI * u), FX.lerp(GIZA[0], BOS[0], u)]);
}
const tArc0 = 0.35,
  tArc1 = Math.max(1.6, TB - 0.45);
const keys = [
  { t: 0, lon: 31.0, lat: 29.6, R: R(1400), rot: 0.0 },
  { t: 1.1, lon: 0.0, lat: 40.0, R: R(9500), rot: 0.02, ease: FX.ease.inOut },
  { t: TB - 0.35, lon: -68.5, lat: 42.0, R: R(1100), rot: 0.0, ease: FX.ease.inOut },
  { t: TB + 0.1, lon: -71.08, lat: 42.35, R: R(70), rot: 0.0, ease: (u) => 1 - Math.pow(1 - u, 3) },
  { t: DUR + 0.2, lon: -71.085, lat: 42.348, R: R(48), rot: -0.01, ease: FX.ease.out },
];
const fadeIO = (t, a, b, f) =>
  FX.clamp(Math.min((t - a) / (f || 0.25), (b - t) / (f || 0.25)), 0, 1);
MapScene.run({
  id: ID,
  dur: DUR,
  local: "boston",
  cam: (t) => MapGL.camAt(keys, t),
  draw(ctx, eng, cam, t, im) {
    // Egypt at the start: Giza dot, place name and the Egyptian flag
    const ea = fadeIO(t, 0.0, 1.0, 0.25);
    if (ea > 0) {
      const [gx, gy] = eng.project(cam, GIZA[0], GIZA[1]);
      ctx.save();
      ctx.globalAlpha = ea;
      ctx.fillStyle = "#fff";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 8;
      ctx.beginPath();
      ctx.arc(gx, gy, 8, 0, 6.283);
      ctx.fill();
      ctx.restore();
      const box = MapGL.label(ctx, gx, gy, "Egypt", ea, { dx: 22, dy: -60 });
      if (box) MapGL.flag(ctx, im.eg, box[0] + box[2] + 14, box[1] + box[3], t, 0.75, ea);
    }
    // the arc
    const u = FX.ease.inOut(FX.clamp((t - tArc0) / (tArc1 - tArc0), 0, 1));
    const aa = 1 - FX.clamp((t - TB - 0.15) / 0.35, 0, 1);
    if (u > 0 && aa > 0) {
      ctx.save();
      ctx.globalAlpha = aa;
      const tip = MapGL.route(ctx, MapGL.polyPx(eng, cam, ARC), u, { w: 10 });
      if (tip && u < 1) {
        const g = ctx.createRadialGradient(tip[0], tip[1], 1, tip[0], tip[1], 26);
        g.addColorStop(0, "rgba(255,248,230,1)");
        g.addColorStop(1, "rgba(232,176,74,0)");
        ctx.fillStyle = g;
        ctx.fillRect(tip[0] - 26, tip[1] - 26, 52, 52);
      }
      ctx.restore();
    }
    // Boston: place name + US flag on the word
    const ba = FX.clamp((t - TB + 0.05) / 0.3, 0, 1);
    if (ba > 0) {
      const [bx, by] = eng.project(cam, BOS[0], BOS[1]);
      ctx.save();
      ctx.globalAlpha = ba;
      ctx.fillStyle = "#fff";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 8;
      ctx.beginPath();
      ctx.arc(bx, by, 8, 0, 6.283);
      ctx.fill();
      ctx.restore();
      const box = MapGL.label(ctx, bx, by, "Boston", ba, { dx: 24, dy: -64, size: 34 });
      if (box) MapGL.flag(ctx, im.us, box[0] + box[2] + 16, box[1] + box[3], t, 0.95, ba);
    }
    // museum pin on the word
    if (t > TM - 0.1) {
      const [mx, my] = eng.project(cam, MFA[0], MFA[1]);
      MapGL.pin(ctx, mx, my, t, 1.0, TM - 0.05);
      MapGL.label(ctx, mx, my, "Museum", FX.clamp((t - TM) / 0.25, 0, 1), { dx: -150, dy: -150 });
    }
  },
});
