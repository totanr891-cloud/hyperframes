// kind: map
// MG-09: close satellite view over Giza. Today's Nile glows cyan; a thick measuring line runs from it
// to the harbour site at the foot of the plateau: > 7 km.
const R = MapGL.Rkm;
const NILE = [
  [29.8019, 31.2953],
  [29.8187, 31.2942],
  [29.8356, 31.2938],
  [29.8524, 31.2931],
  [29.8692, 31.2901],
  [29.886, 31.2864],
  [29.9029, 31.2839],
  [29.9197, 31.2819],
  [29.9365, 31.2771],
  [29.9533, 31.2678],
  [29.967, 31.245],
  [29.9804, 31.2224],
  [29.9953, 31.223],
  [30.0103, 31.2215],
  [30.0252, 31.2213],
  [30.0401, 31.2254],
  [30.0551, 31.2225],
  [30.07, 31.224],
  [30.0849, 31.2292],
  [30.0998, 31.2357],
];
const HARB = [31.142, 29.976],
  NPT = [31.229, 29.976];
const TN = C.nile ?? 2.05,
  TH = C.harbour ?? 3.0,
  TK = C.km7 ?? 4.09;
const keys = [
  { t: 0, lon: 31.19, lat: 29.99, R: R(26), rot: 0.04 },
  { t: 2.4, lon: 31.186, lat: 29.982, R: R(17), rot: 0.0 },
  { t: DUR + 0.2, lon: 31.183, lat: 29.978, R: R(14.5), rot: -0.02, ease: (u) => u },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "giza",
  cam: (t) => MapGL.camAt(keys, t),
  renderOpt: (_t) => ({ dim: 0.86 }),
  draw(ctx, eng, cam, t, _im) {
    // today's Nile: cyan glow builds along the river on "Nile"
    const npx = MapGL.polyPx(eng, cam, NILE);
    const nu = FX.ease.inOut(FX.clamp((t - TN + 0.4) / 1.0, 0, 1));
    if (nu > 0) MapGL.river(ctx, MapGL.partial(npx, nu), t, { w: 10, alpha: 0.95 });
    const [hx, hy] = eng.project(cam, HARB[0], HARB[1]);
    const [nx, ny] = eng.project(cam, NPT[0], NPT[1]);
    // harbour site pin + white place box
    MapGL.pin(ctx, hx, hy, t, 1.0, TH - 0.15);
    const ha = FX.clamp((t - TH) / 0.25, 0, 1);
    if (ha > 0) MapGL.label(ctx, hx, hy, "Harbour site", ha, { dx: -230, dy: -96, size: 30 });
    // thick measuring line with end ticks, drawn from the harbour to the river
    const mu = FX.ease.inOut(FX.clamp((t - TH - 0.1) / 0.95, 0, 1));
    if (mu > 0) {
      const ex = FX.lerp(hx, nx, mu),
        ey = FX.lerp(hy, ny, mu),
        a = Math.atan2(ny - hy, nx - hx);
      ctx.save();
      ctx.lineCap = "butt";
      ctx.shadowColor = "rgba(0,0,0,0.55)";
      ctx.shadowBlur = 10;
      ctx.strokeStyle = "rgba(244,238,226,0.98)";
      ctx.lineWidth = 7;
      ctx.beginPath();
      ctx.moveTo(hx, hy);
      ctx.lineTo(ex, ey);
      ctx.stroke();
      ctx.shadowBlur = 0;
      ctx.setLineDash([2, 22]);
      ctx.strokeStyle = "rgba(20,20,20,0.6)";
      ctx.lineWidth = 7;
      ctx.beginPath();
      ctx.moveTo(hx, hy);
      ctx.lineTo(ex, ey);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.strokeStyle = "rgba(244,238,226,0.98)";
      ctx.lineWidth = 5;
      for (const [x, y, on] of [
        [hx, hy, 1],
        [ex, ey, mu >= 1 ? 1 : 0],
      ])
        if (on) {
          ctx.beginPath();
          ctx.moveTo(x - Math.sin(a) * 22, y + Math.cos(a) * 22);
          ctx.lineTo(x + Math.sin(a) * 22, y - Math.cos(a) * 22);
          ctx.stroke();
        }
      ctx.restore();
    }
    const _mx = (hx + nx) / 2,
      _my = (hy + ny) / 2;
    Scene.Lbl.draw(
      ctx,
      { text: "> 7 km", style: "num", x: 96, y: 92, t0: TK, dur: Math.min(1.9, DUR - TK) },
      t,
    );
  },
});
