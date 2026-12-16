// MG-END: calm end scene. The pyramid at dawn (the film's pyramid plate), a small comment mark on
// "Comment", the "Fact TR" wordmark on "Fact TR", an elegant subscribe button on "subscribe".
// Silent. The film ends within a second after the voice.
const TC = C.comment ?? 0.11,
  TF = C.fact ?? 2.75,
  TS = C.subscribe ?? 3.63;
Scene.run({
  id: ID,
  dur: DUR,
  vignette: 0.6,
  images: { sky: "assets/p1/p3_sky.jpg", pyr: "assets/p1/p3_pyr.png" },
  draw(ctx, t, im) {
    const z = 1.04 + 0.04 * FX.ease.inOut(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.translate(960, 560);
    ctx.scale(z, z);
    ctx.translate(-960, -560);
    FX.cover(ctx, im.sky, 0, 0, 1920, 1080, 1);
    FX.cover(ctx, im.pyr, 0, 0, 1920, 1080, 1);
    ctx.restore();
    // dawn grade: cool top, warm horizon, slow sunrise bloom
    let g = ctx.createLinearGradient(0, 0, 0, 1080);
    g.addColorStop(0, "rgba(30,40,70,0.35)");
    g.addColorStop(0.6, "rgba(255,170,100,0.10)");
    g.addColorStop(1, "rgba(20,12,8,0.45)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    const sb = FX.ease.out(FX.clamp(t / DUR, 0, 1));
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    g = ctx.createRadialGradient(1500, 640, 10, 1500, 640, 900);
    g.addColorStop(0, `rgba(255,200,130,${0.25 + 0.2 * sb})`);
    g.addColorStop(1, "rgba(255,160,80,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.restore();
    // comment mark (small speech bubble) top-left
    const ca = FX.clamp((t - TC) / 0.4, 0, 1) * (1 - FX.clamp((t - TF + 0.3) / 0.4, 0, 1));
    if (ca > 0) {
      ctx.save();
      ctx.globalAlpha = ca;
      ctx.strokeStyle = "#F4EEE2";
      ctx.lineWidth = 3;
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 10;
      ctx.beginPath();
      ctx.roundRect(110, 100, 74, 52, 12);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(130, 152);
      ctx.lineTo(124, 170);
      ctx.lineTo(146, 152);
      ctx.stroke();
      ctx.font = '600 40px "Barlow Condensed"';
      ctx.fillStyle = "#F4EEE2";
      let x = 204;
      for (const ch of "COMMENT") {
        ctx.fillText(ch, x, 142);
        x += ctx.measureText(ch).width + 2.4;
      }
      ctx.restore();
    }
    // wordmark + subscribe, centred low
    const fa = FX.ease.out(FX.clamp((t - TF + 0.05) / 0.5, 0, 1));
    if (fa > 0) {
      ctx.save();
      ctx.globalAlpha = fa;
      ctx.textAlign = "center";
      ctx.shadowColor = "rgba(0,0,0,0.6)";
      ctx.shadowBlur = 18;
      ctx.font = '600 92px "Barlow Condensed"';
      ctx.fillStyle = "#F4EEE2";
      ctx.fillText("FACT TR", 960, 820 + (1 - fa) * 14);
      ctx.fillStyle = "#E8B04A";
      ctx.fillRect(960 - 60 * fa, 846, 120 * fa, 3);
      ctx.restore();
    }
    const sa = FX.ease.out(FX.clamp((t - TS + 0.05) / 0.4, 0, 1));
    if (sa > 0) {
      const press = FX.clamp((t - TS - 0.45) / 0.18, 0, 1),
        s = 1 - 0.06 * Math.sin(press * Math.PI);
      const filled = t > TS + 0.5;
      ctx.save();
      ctx.globalAlpha = sa;
      ctx.translate(960, 922);
      ctx.scale(s, s);
      ctx.shadowColor = "rgba(0,0,0,0.5)";
      ctx.shadowBlur = 16;
      ctx.beginPath();
      ctx.roundRect(-150, -32, 300, 64, 32);
      ctx.fillStyle = filled ? "#E8B04A" : "rgba(10,8,6,0.45)";
      ctx.fill();
      ctx.shadowBlur = 0;
      ctx.strokeStyle = "#E8B04A";
      ctx.lineWidth = 2.5;
      ctx.stroke();
      ctx.font = '600 34px "Barlow Condensed"';
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = filled ? "#120c08" : "#F4EEE2";
      ctx.fillText(filled ? "SUBSCRIBED" : "SUBSCRIBE", 0, 2);
      ctx.restore();
    }
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 99, alpha: 0.4, size: 2, speed: 8 });
  },
});
