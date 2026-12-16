// kind: map
// MG-COMPASS (spans two windows; a drone shot sits in the gap): a top view of the Great Pyramid
// from real satellite imagery with its 230 m base square laid over a compass.
//  A  the sides light on "north", "south", "east", "west" with N/S/E/W marks.
//  B  the error, magnified: true north vs. the pyramid's side, the tiny angle drawn opened up;
//     "< 0.1° / MAGNIFIED" on "1 degree".
const R = MapGL.Rkm;
const K = [31.13417, 29.97917]; // centre of the base
const HALF = 115.15,
  DLAT = HALF / 111320,
  DLON = HALF / (111320 * Math.cos((K[1] * Math.PI) / 180));
const SQ = [
  [K[1] + DLAT, K[0] - DLON],
  [K[1] + DLAT, K[0] + DLON],
  [K[1] - DLAT, K[0] + DLON],
  [K[1] - DLAT, K[0] - DLON],
]; // NW, NE, SE, SW
const TN = C.north ?? 0.69,
  TS = C.south ?? 1.35,
  TE = C.east ?? 1.77,
  TW = C.west ?? 2.19,
  TD = (C.degree ?? 5.59) - 0.22;
const SPLIT = 4.0; // inside the gap
const keys = [
  { t: 0, lon: K[0], lat: K[1], R: R(1.9), rot: 0.05 },
  { t: SPLIT, lon: K[0], lat: K[1], R: R(1.6), rot: 0.0, ease: FX.ease.inOut },
  { t: SPLIT + 0.01, lon: K[0] + DLON * 0.35, lat: K[1] + DLAT * 0.2, R: R(1.15), rot: 0.0 },
  {
    t: DUR + 0.2,
    lon: K[0] + DLON * 0.4,
    lat: K[1] + DLAT * 0.2,
    R: R(1.0),
    rot: 0.0,
    ease: FX.ease.out,
  },
];
MapScene.run({
  id: ID,
  dur: DUR,
  local: "giza",
  cam: (t) => MapGL.camAt(keys, t),
  renderOpt: (t) => ({ dim: t < SPLIT ? 0.8 : 0.5 }),
  draw(ctx, eng, cam, t, _im) {
    const px = MapGL.polyPx(eng, cam, SQ);
    const c = [(px[0][0] + px[2][0]) / 2, (px[0][1] + px[2][1]) / 2];
    if (t < SPLIT) {
      // compass rose under the square
      const ra = FX.ease.out(FX.clamp(t / 0.5, 0, 1)),
        RR = Math.hypot(px[0][0] - c[0], px[0][1] - c[1]) * 1.35;
      ctx.save();
      ctx.globalAlpha = ra;
      ctx.translate(c[0], c[1]);
      ctx.rotate(-(cam.rot || 0));
      ctx.strokeStyle = "rgba(244,238,226,0.55)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(0, 0, RR, 0, 6.283);
      ctx.stroke();
      for (let k = 0; k < 72; k++) {
        const a = (k / 72) * 6.283,
          l = k % 18 === 0 ? 26 : k % 6 === 0 ? 14 : 7;
        ctx.beginPath();
        ctx.moveTo(Math.sin(a) * RR, -Math.cos(a) * RR);
        ctx.lineTo(Math.sin(a) * (RR - l), -Math.cos(a) * (RR - l));
        ctx.stroke();
      }
      ctx.restore();
      // square + sides lighting on their words: N = NW-NE, S = SW-SE, E = NE-SE, W = NW-SW
      ctx.save();
      ctx.strokeStyle = "rgba(244,238,226,0.5)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      px.forEach((p, i) => (i ? ctx.lineTo(...p) : ctx.moveTo(...p)));
      ctx.closePath();
      ctx.stroke();
      ctx.restore();
      const sides = [
        [TN, 0, 1, "N", [0, -1]],
        [TS, 3, 2, "S", [0, 1]],
        [TE, 1, 2, "E", [1, 0]],
        [TW, 0, 3, "W", [-1, 0]],
      ];
      for (const [t0, a, b, L, d] of sides) {
        const k = FX.ease.out(FX.clamp((t - t0 + 0.05) / 0.3, 0, 1));
        if (k <= 0) continue;
        const pa = px[a],
          pb = px[b],
          m = [(pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2];
        ctx.save();
        ctx.strokeStyle = "#E8B04A";
        ctx.lineWidth = 7;
        ctx.shadowColor = "rgba(232,176,74,0.9)";
        ctx.shadowBlur = 18;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(FX.lerp(m[0], pa[0], k), FX.lerp(m[1], pa[1], k));
        ctx.lineTo(FX.lerp(m[0], pb[0], k), FX.lerp(m[1], pb[1], k));
        ctx.stroke();
        ctx.restore();
        const RR2 = Math.hypot(px[0][0] - c[0], px[0][1] - c[1]) * 1.35 + 46;
        ctx.save();
        ctx.globalAlpha = k;
        ctx.font = '600 52px "Barlow Condensed"';
        ctx.fillStyle = "#F4EEE2";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.shadowColor = "rgba(0,0,0,0.8)";
        ctx.shadowBlur = 12;
        const rot = -(cam.rot || 0),
          dx = d[0] * Math.cos(rot) - d[1] * Math.sin(rot),
          dy = d[0] * Math.sin(rot) + d[1] * Math.cos(rot);
        ctx.fillText(L, c[0] + dx * RR2, c[1] + dy * RR2);
        ctx.restore();
      }
    } else {
      // B: the north side vs. true north, magnified
      const p0 = px[0],
        _p1 = px[1];
      const ba = FX.ease.out(FX.clamp((t - SPLIT - 0.75) / 0.5, 0, 1));
      // true east-west line (dashed white) and the side line opened by an exaggerated angle (gold)
      const ang = -0.06 * ba; // drawn ~3.4° so the eye can see it; the real error is under 0.1°
      ctx.save();
      ctx.lineCap = "round";
      ctx.setLineDash([14, 12]);
      ctx.strokeStyle = "rgba(244,238,226,0.85)";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(p0[0] - 200, p0[1]);
      ctx.lineTo(p0[0] + 1700, p0[1]);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 6;
      ctx.shadowColor = "rgba(232,176,74,0.9)";
      ctx.shadowBlur = 16;
      ctx.beginPath();
      ctx.moveTo(p0[0], p0[1]);
      ctx.lineTo(p0[0] + 1700 * Math.cos(ang), p0[1] + 1700 * Math.sin(ang));
      ctx.stroke();
      ctx.shadowBlur = 0;
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = "#F4EEE2";
      ctx.beginPath();
      ctx.arc(p0[0], p0[1], 700, ang, 0);
      ctx.stroke();
      ctx.fillStyle = "#fff";
      ctx.beginPath();
      ctx.arc(p0[0], p0[1], 8, 0, 6.283);
      ctx.fill();
      ctx.restore();
      Scene.Lbl.draw(
        ctx,
        {
          text: "< 0.1°",
          sub: "Magnified",
          style: "num",
          x: 96,
          y: 92,
          t0: TD,
          dur: Math.min(2.0, DUR - TD),
        },
        t,
      );
    }
  },
});
