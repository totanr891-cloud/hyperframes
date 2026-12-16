// MG-14 THREE THEORIES: the same unfinished pyramid (3/4 view, limestone courses) under a dusk
// sky; three ramp theories swap in on their words: STRAIGHT (one long mud-brick ramp), SPIRAL
// (a ramp band wrapping the faces), INTERNAL (the face turns translucent, a ramp glows inside).
const TS = C.straight ?? 0.11,
  TP = C.spiral ?? 0.97,
  TI = C.internal ?? 2.09;
const AP = [900, 210],
  BL = [330, 900],
  BF = [1080, 980],
  BR = [1620, 860]; // apex, base corners (left, front, right)
const FIN = 0.62; // built fraction of the height (unfinished)
const lerp2 = (a, b, u) => [FX.lerp(a[0], b[0], u), FX.lerp(a[1], b[1], u)];
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.64,
  images: {
    lime: "assets/tex/limestone.jpg",
    bg: "assets/tex/bg_desert_blur.jpg",
    sand: "assets/tex/sand_dry_top.jpg",
  },
  draw(ctx, t, im) {
    ctx.save();
    FX.cover(ctx, im.bg, -20, -40, 1960, 1160, 1.05);
    ctx.restore();
    let g = ctx.createLinearGradient(0, 0, 0, 1080);
    g.addColorStop(0, "rgba(40,30,50,0.35)");
    g.addColorStop(0.6, "rgba(255,170,90,0.12)");
    g.addColorStop(1, "rgba(30,18,8,0.55)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    const z = 1 + 0.03 * t;
    ctx.save();
    ctx.translate(960, 600);
    ctx.scale(z, z);
    ctx.translate(-960, -600);
    // the faces up to the built height (truncated top)
    const tl = lerp2(BL, AP, FIN),
      tf = lerp2(BF, AP, FIN),
      tr = lerp2(BR, AP, FIN);
    const face = (a, b, c, d, tint, _cour) => {
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(...a);
      ctx.lineTo(...b);
      ctx.lineTo(...c);
      ctx.lineTo(...d);
      ctx.closePath();
      ctx.clip();
      FX.cover(ctx, im.lime, 200, 200, 1500, 900, 1);
      ctx.fillStyle = tint;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.strokeStyle = "rgba(40,24,10,0.35)";
      ctx.lineWidth = 1.5;
      for (let k = 1; k < 26; k++) {
        const u = (k / 26) * FIN;
        const _p = lerp2(a, AP, (u / FIN) * 0 + u),
          _q = lerp2(b, AP, u);
        ctx.beginPath();
        ctx.moveTo(...lerp2(a, AP, u));
        ctx.lineTo(...lerp2(b, AP, u));
        ctx.stroke();
      }
      ctx.restore();
    };
    face(BL, BF, tf, tl, "rgba(255,190,120,0.18)"); // lit face
    face(BF, BR, tr, tf, "rgba(30,20,30,0.42)"); // shade face
    // top platform
    ctx.fillStyle = "rgba(220,180,130,0.85)";
    ctx.beginPath();
    ctx.moveTo(...tl);
    ctx.lineTo(...tf);
    ctx.lineTo(...tr);
    ctx.lineTo(tl[0] + tr[0] - tf[0], tl[1] + tr[1] - tf[1]);
    ctx.closePath();
    ctx.fill();
    // ghost of the finished apex
    ctx.save();
    ctx.setLineDash([8, 10]);
    ctx.strokeStyle = "rgba(244,238,226,0.35)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(...tl);
    ctx.lineTo(...AP);
    ctx.lineTo(...tr);
    ctx.moveTo(...tf);
    ctx.lineTo(...AP);
    ctx.stroke();
    ctx.restore();
    // which theory is on screen
    const which = t < TP - 0.05 ? 0 : t < TI - 0.05 ? 1 : 2;
    const t0 = [TS, TP, TI][which],
      k = FX.ease.out(FX.clamp((t - t0 + 0.05) / 0.45, 0, 1));
    const mud = (pts, shade) => {
      ctx.beginPath();
      ctx.moveTo(...pts[0]);
      for (const p of pts.slice(1)) ctx.lineTo(...p);
      ctx.closePath();
      ctx.save();
      ctx.clip();
      FX.cover(ctx, im.sand, 0, 0, 1920, 1080, 1.4);
      ctx.fillStyle = shade;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.restore();
      ctx.strokeStyle = "rgba(255,226,180,0.6)";
      ctx.lineWidth = 2;
      ctx.stroke();
    };
    if (which === 0) {
      // straight ramp: from far in front-left up to the middle of the lit face's top edge
      const top = lerp2(tl, tf, 0.55),
        foot = [top[0] - 820 * k, 1040],
        w = 70;
      mud(
        [
          [foot[0] - w, foot[1]],
          [foot[0] + w, foot[1] + 20],
          [top[0] + w * 0.6, top[1] + 8],
          [top[0] - w * 0.6, top[1] - 4],
        ],
        "rgba(120,80,40,0.35)",
      );
    } else if (which === 1) {
      // spiral: bands across the lit face then the shade face, climbing
      const bands = 4;
      for (let i = 0; i < bands; i++) {
        const u0 = (i / bands) * FIN,
          u1 = ((i + 1) / bands) * FIN,
          kk = FX.clamp(k * bands - i, 0, 1);
        if (kk <= 0) continue;
        const onLit = i % 2 === 0;
        const a0 = lerp2(onLit ? BL : BF, AP, u0),
          b1 = lerp2(onLit ? BF : BR, AP, u1);
        const b = lerp2(a0, b1, kk),
          th = 34;
        mud(
          [a0, b, [b[0], b[1] + th], [a0[0], a0[1] + th]],
          onLit ? "rgba(140,90,44,0.3)" : "rgba(30,20,30,0.45)",
        );
      }
    } else {
      // internal: face turns translucent, a glowing ramp path runs just inside
      ctx.save();
      ctx.globalAlpha = 0.55 * k;
      ctx.fillStyle = "#0c0a10";
      ctx.beginPath();
      ctx.moveTo(...BL);
      ctx.lineTo(...BF);
      ctx.lineTo(...tf);
      ctx.lineTo(...tl);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
      const pts = [];
      for (let i = 0; i <= 6; i++) {
        const u = (i / 6) * FIN * 0.95;
        const s = i % 2 ? 0.88 : 0.12;
        pts.push(lerp2(lerp2(BL, AP, u), lerp2(BF, AP, u), s));
      }
      ctx.save();
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 6;
      ctx.shadowColor = "rgba(232,176,74,0.9)";
      ctx.shadowBlur = 18;
      ctx.setLineDash([22, 12]);
      ctx.lineDashOffset = -t * 40;
      ctx.beginPath();
      let L = 0;
      const seg = [];
      for (let i = 1; i < pts.length; i++) {
        const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
        seg.push(d);
        L += d;
      }
      let left = L * k;
      ctx.moveTo(...pts[0]);
      for (let i = 1; i < pts.length && left > 0; i++) {
        const f = Math.min(1, left / seg[i - 1]);
        ctx.lineTo(...lerp2(pts[i - 1], pts[i], f));
        left -= seg[i - 1];
      }
      ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 14, alpha: 0.4, size: 2, speed: 12 });
    const names = ["Straight", "Spiral", "Internal"];
    Scene.Lbl.draw(
      ctx,
      {
        text: names[which],
        sub: "Theory",
        style: "lbl",
        x: 96,
        y: 92,
        t0: t0,
        dur: which === 2 ? DUR - TI : (which ? TI : TP) - t0 - 0.06,
      },
      t,
    );
  },
});
