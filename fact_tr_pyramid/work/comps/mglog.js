// MGLOG: the 4,500-year-old diary beside a modern driver's logbook on a desk, under a real lamp.
const TL = C.logbook ?? 2.12;
Scene.run({
  id: ID,
  dur: DUR,
  images: { wood: "assets/tex/wood.jpg", pap: "assets/p1/pap_sheet.png" },
  vignette: 0.7,
  setup(_im) {
    // ruled logbook page (drawn once)
    const pg = document.createElement("canvas");
    pg.width = 620;
    pg.height = 800;
    const g = pg.getContext("2d");
    g.fillStyle = "#efe9dc";
    g.fillRect(0, 0, 620, 800);
    const r = FX.rng(77);
    for (let i = 0; i < 4000; i++) {
      g.fillStyle = `rgba(120,100,80,${r() * 0.05})`;
      g.fillRect(r() * 620, r() * 800, 1.5, 1.5);
    }
    g.fillStyle = "rgba(60,110,160,0.35)";
    for (let y = 150; y < 780; y += 34) g.fillRect(30, y, 560, 1.4);
    g.fillStyle = "rgba(190,60,60,0.45)";
    g.fillRect(110, 90, 1.6, 700);
    g.fillRect(330, 90, 1.6, 700);
    g.fillRect(470, 90, 1.6, 700);
    g.font = '600 22px "Barlow Condensed"';
    g.fillStyle = "rgba(40,48,60,0.8)";
    const hd = (txt, x) => {
      let xx = x;
      for (const ch of txt) {
        g.fillText(ch, xx, 128);
        xx += g.measureText(ch).width + 1.8;
      }
    };
    hd("DAY", 44);
    hd("ROUTE", 126);
    hd("LOAD", 346);
    hd("CREW", 486);
    // entries: just day numbers and short dashes (no invented text)
    g.font = '500 24px "Barlow Condensed"';
    g.fillStyle = "rgba(30,40,90,0.8)";
    for (let i = 0; i < 12; i++) {
      const y = 176 + i * 34;
      g.fillText(String(13 + i), 48, y);
      g.fillRect(130, y - 8, 120 + r() * 70, 2);
      g.fillRect(350, y - 8, 50 + r() * 50, 2);
      g.fillRect(490, y - 8, 30 + r() * 40, 2);
    }
    return { pg };
  },
  draw(ctx, t, im, S) {
    const push = 1 + t * 0.025,
      pan = t * 6;
    ctx.save();
    ctx.translate(960, 540);
    ctx.scale(push, push);
    ctx.translate(-960 - pan, -540);
    // desk
    ctx.drawImage(im.wood, -100, -100, 2200, 1300);
    ctx.fillStyle = "rgba(40,22,10,0.45)";
    ctx.fillRect(-100, -100, 2200, 1300);
    // papyrus (left), slightly rotated, with contact shadow
    ctx.save();
    ctx.translate(560, 560);
    ctx.rotate(-0.06);
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 30;
    ctx.shadowOffsetX = 14;
    ctx.shadowOffsetY = 18;
    ctx.drawImage(im.pap, -390, -250, 780, 502);
    ctx.restore();
    // logbook (right): open, with spine shadow and pen
    ctx.save();
    ctx.translate(1390, 560);
    ctx.rotate(0.05);
    ctx.shadowColor = "rgba(0,0,0,0.65)";
    ctx.shadowBlur = 34;
    ctx.shadowOffsetX = 16;
    ctx.shadowOffsetY = 20;
    ctx.fillStyle = "#26323d";
    ctx.fillRect(-330, -420, 660, 840);
    ctx.shadowColor = "transparent";
    ctx.drawImage(S.pg, -310, -400, 620, 800);
    let g = ctx.createLinearGradient(-310, 0, -230, 0);
    g.addColorStop(0, "rgba(0,0,0,0.35)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g;
    ctx.fillRect(-310, -400, 80, 800);
    // pen
    ctx.rotate(-0.5);
    ctx.shadowColor = "rgba(0,0,0,0.6)";
    ctx.shadowBlur = 12;
    ctx.shadowOffsetY = 8;
    g = ctx.createLinearGradient(0, 120, 0, 136);
    g.addColorStop(0, "#3a3f46");
    g.addColorStop(0.5, "#9aa3ad");
    g.addColorStop(1, "#1d2126");
    ctx.fillStyle = g;
    ctx.fillRect(-60, 120, 380, 16);
    ctx.fillStyle = "#c9a24a";
    ctx.fillRect(250, 120, 18, 16);
    ctx.restore();
    ctx.restore();
    // lamp: warm pool top-left, falling off into teal-brown shadow
    g = ctx.createRadialGradient(700, 300, 60, 800, 420, 1500);
    g.addColorStop(0, "rgba(255,206,140,0.30)");
    g.addColorStop(0.45, "rgba(120,70,30,0.05)");
    g.addColorStop(1, "rgba(8,16,20,0.6)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 1080);
    // a slow beam sweep links the two on "logbook"
    const k = FX.clamp((t - TL + 0.3) / 0.9, 0, 1);
    if (k > 0 && k < 1) {
      const x = FX.lerp(300, 1800, FX.ease.inOut(k));
      g = ctx.createLinearGradient(x - 300, 0, x + 300, 0);
      g.addColorStop(0, "rgba(255,220,170,0)");
      g.addColorStop(0.5, "rgba(255,220,170,0.12)");
      g.addColorStop(1, "rgba(255,220,170,0)");
      ctx.globalCompositeOperation = "screen";
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.globalCompositeOperation = "source-over";
    }
    FX.dust(ctx, 1920, 1080, t, { n: 40, seed: 12, alpha: 0.4, size: 2.2, speed: 16 });
  },
});
