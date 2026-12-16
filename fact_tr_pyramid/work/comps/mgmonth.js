// MG-MONTH: the diary's months. A papyrus-toned strip of the twelve months; "JULY" lights on its
// word, the lit span runs to "NOVEMBER" on its word while cyan flood water rises under it.
const TJ = C.july ?? 1.66,
  TN = C.nov ?? 2.56;
const M = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.66,
  images: { pap: "assets/p1/pap_panel.jpg" },
  draw(ctx, t, im) {
    // dark lamp-lit desk with the papyrus panel
    ctx.fillStyle = "#120d09";
    ctx.fillRect(0, 0, 1920, 1080);
    let g = ctx.createRadialGradient(960, 520, 40, 960, 540, 1100);
    g.addColorStop(0, "rgba(120,80,40,0.55)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    const zoom = 1 + t * 0.012;
    ctx.save();
    ctx.translate(960, 540);
    ctx.scale(zoom, zoom);
    ctx.translate(-960, -540);
    ctx.save();
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 40;
    ctx.shadowOffsetY = 16;
    ctx.drawImage(im.pap, 160, 300, 1600, 480);
    ctx.restore();
    g = ctx.createLinearGradient(0, 300, 0, 780);
    g.addColorStop(0, "rgba(255,230,190,0.18)");
    g.addColorStop(1, "rgba(40,20,8,0.25)");
    ctx.fillStyle = g;
    ctx.fillRect(160, 300, 1600, 480);
    // month grid
    const x0 = 230,
      cw = 1460 / 12,
      yTxt = 520;
    const iJ = 6,
      iN = 10;
    const ja = FX.clamp((t - TJ + 0.05) / 0.3, 0, 1);
    const span = ja > 0 ? FX.ease.inOut(FX.clamp((t - TJ) / Math.max(0.3, TN - TJ), 0, 1)) : 0;
    const litTo = iJ + span * (iN - iJ); // fractional month index of the moving edge
    // flood water rising under the lit span (water = cyan)
    if (ja > 0) {
      const xa = x0 + iJ * cw,
        xb = x0 + (litTo + 1) * cw;
      const lvl = 130 * FX.ease.out(FX.clamp((t - TJ) / 0.9, 0, 1));
      ctx.save();
      ctx.beginPath();
      ctx.rect(xa, 300, xb - xa, 480);
      ctx.clip();
      g = ctx.createLinearGradient(0, 760 - lvl, 0, 780);
      g.addColorStop(0, "rgba(111,211,232,0.75)");
      g.addColorStop(1, "rgba(40,110,140,0.85)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.moveTo(xa, 780);
      for (let x = xa; x <= xb + 10; x += 12)
        ctx.lineTo(x, 760 - lvl + 4 * Math.sin(x * 0.03 - t * 5));
      ctx.lineTo(xb + 10, 780);
      ctx.fill();
      ctx.strokeStyle = "rgba(220,250,255,0.9)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      for (let x = xa; x <= xb + 10; x += 12)
        (x === xa ? ctx.moveTo : ctx.lineTo).call(
          ctx,
          x,
          760 - lvl + 4 * Math.sin(x * 0.03 - t * 5),
        );
      ctx.stroke();
      ctx.restore();
      // bracket over the span
      ctx.save();
      ctx.globalAlpha = ja;
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(xa + 8, 440);
      ctx.lineTo(xa + 8, 425);
      ctx.lineTo(xb - 8, 425);
      ctx.lineTo(xb - 8, 440);
      ctx.stroke();
      ctx.restore();
    }
    ctx.textAlign = "center";
    ctx.textBaseline = "alphabetic";
    for (let i = 0; i < 12; i++) {
      const cx = x0 + (i + 0.5) * cw;
      const lit = ja > 0 && i >= iJ && i <= litTo + 0.001;
      const key = (i === iJ && ja > 0) || (i === iN && t >= TN - 0.05);
      ctx.font = key ? '600 66px "Barlow Condensed"' : '600 46px "Barlow Condensed"';
      ctx.fillStyle = key ? "#2a1608" : lit ? "rgba(42,22,8,0.92)" : "rgba(60,36,16,0.42)";
      ctx.fillText(M[i], cx, yTxt + (key ? 8 : 0));
      ctx.fillStyle = "rgba(60,36,16,0.25)";
      ctx.fillRect(x0 + i * cw, 560, 1, 160);
    }
    ctx.restore();
    // corner label: the two words
    Scene.Lbl.draw(
      ctx,
      { text: "July – November", style: "lbl", x: 96, y: 92, t0: TJ, dur: DUR - TJ },
      t,
    );
  },
});
