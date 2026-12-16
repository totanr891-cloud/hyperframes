// MG-ENDO: background E. A fingertip (soft-lit silhouette) beside the 6 mm endoscope camera for
// scale; the lens lights up. "6 MM" / "CAMERA" on "6".
const T6 = C.mm6 ?? 0.6,
  TC = C.camera ?? 1.78;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.72,
  draw(ctx, t) {
    ctx.fillStyle = "#060a11";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(1100, 560, 30, 1100, 560, 1000);
    g.addColorStop(0, "rgba(111,211,232,0.14)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    const z = 1 + 0.05 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.translate(1100, 560);
    ctx.scale(z, z);
    ctx.translate(-1100, -560);
    // fingertip, coming in from the right (a broad rounded shape with a nail), warm rim light
    const fx = 1980 - 520 * FX.ease.out(FX.clamp(t / 0.6, 0, 1));
    ctx.save();
    ctx.translate(fx, 600);
    g = ctx.createLinearGradient(0, -110, 0, 110);
    g.addColorStop(0, "#c48d6c");
    g.addColorStop(0.5, "#9b6a50");
    g.addColorStop(1, "#5a3a2a");
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.moveTo(900, -105);
    ctx.lineTo(60, -105);
    ctx.quadraticCurveTo(-60, -100, -62, 0);
    ctx.quadraticCurveTo(-60, 100, 60, 105);
    ctx.lineTo(900, 105);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "rgba(240,200,180,0.55)";
    ctx.beginPath();
    ctx.moveTo(150, -104);
    ctx.quadraticCurveTo(-20, -100, -26, -30);
    ctx.quadraticCurveTo(10, -40, 150, -38);
    ctx.closePath();
    ctx.fill(); // nail
    ctx.strokeStyle = "rgba(255,214,170,0.6)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(60, -105);
    ctx.quadraticCurveTo(-60, -100, -62, 0);
    ctx.stroke();
    ctx.restore();
    // the endoscope: a 6 mm cable (to the finger's ~16 mm thickness at this scale: 210 px ~ 16 mm -> 6 mm ~ 79 px)
    const cx = 180 + 1000 * FX.ease.out(FX.clamp((t - 0.15) / 0.7, 0, 1)),
      cy = 600,
      d = 79;
    g = ctx.createLinearGradient(0, cy - d / 2, 0, cy + d / 2);
    g.addColorStop(0, "#3a3f45");
    g.addColorStop(0.3, "#a9b0b6");
    g.addColorStop(0.6, "#4a5056");
    g.addColorStop(1, "#1d2125");
    ctx.fillStyle = g;
    ctx.fillRect(-20, cy - d / 2, cx + 20, d);
    ctx.fillStyle = "#15181b";
    ctx.fillRect(cx - 40, cy - d / 2, 40, d);
    // lens
    const la = FX.clamp((t - TC + 0.1) / 0.3, 0, 1);
    ctx.fillStyle = "#0b0e10";
    ctx.beginPath();
    ctx.ellipse(cx, cy, 10, d / 2 - 4, 0, 0, 6.283);
    ctx.fill();
    if (la > 0) {
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      const gg = ctx.createRadialGradient(cx + 6, cy, 2, cx + 6, cy, 140);
      gg.addColorStop(0, `rgba(220,250,255,${0.9 * la})`);
      gg.addColorStop(1, "rgba(111,211,232,0)");
      ctx.fillStyle = gg;
      ctx.fillRect(cx - 140, cy - 140, 280, 280);
      ctx.restore();
    }
    // scale tick
    const sa = FX.clamp((t - T6 + 0.05) / 0.3, 0, 1);
    if (sa > 0) {
      ctx.save();
      ctx.globalAlpha = sa;
      ctx.strokeStyle = "#F4EEE2";
      ctx.lineWidth = 2.5;
      const x = cx - 160;
      ctx.beginPath();
      ctx.moveTo(x - 12, cy - d / 2);
      ctx.lineTo(x + 12, cy - d / 2);
      ctx.moveTo(x, cy - d / 2);
      ctx.lineTo(x, cy + d / 2);
      ctx.moveTo(x - 12, cy + d / 2);
      ctx.lineTo(x + 12, cy + d / 2);
      ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
    Scene.Lbl.draw(
      ctx,
      { text: "6 mm", sub: "Camera", style: "num", x: 96, y: 92, t0: T6, dur: 1.9 },
      t,
    );
  },
});
