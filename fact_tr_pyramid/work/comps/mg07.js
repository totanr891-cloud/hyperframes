// MG-07: Merer the inspector at the stern, then ~40 boatmen lit one by one along the hull at dusk.
const TI = C.insp ?? 0.1,
  TF = C.forty ?? 1.56;
Scene.run({
  id: ID,
  dur: DUR,
  images: { wood: "assets/tex/wood.jpg" },
  vignette: 0.68,
  setup(im) {
    const r = FX.rng(4040),
      men = [];
    // two rows of 20: far row (higher, smaller, darker) and near row
    for (let row = 0; row < 2; row++)
      for (let i = 0; i < 20; i++) {
        const u = (i + 0.5) / 20;
        men.push({
          row,
          u,
          x: 470 + u * 1060 + (r() - 0.5) * 8,
          h: (row ? 118 : 100) * (0.94 + r() * 0.1),
          ph: r() * 6.28,
          lean: (r() - 0.5) * 0.08,
        });
      }
    // order of lighting: stern (left) to bow (right), alternating rows
    men.forEach((m) => (m.lt = TF - 0.25 + m.u * 1.25 + m.row * 0.06));
    const wood = document.createElement("canvas");
    wood.width = 1400;
    wood.height = 260;
    const g = wood.getContext("2d");
    g.drawImage(im.wood, 0, 0, 1400, 260);
    g.globalCompositeOperation = "multiply";
    g.fillStyle = "rgb(150,100,70)";
    g.fillRect(0, 0, 1400, 260);
    return { men, wood };
  },
  draw(ctx, t, im, S) {
    // dusk sky and the Nile
    let g = ctx.createLinearGradient(0, 0, 0, 640);
    g.addColorStop(0, "#1b2a36");
    g.addColorStop(0.55, "#6a4a3a");
    g.addColorStop(1, "#d98a4a");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 640);
    g = ctx.createRadialGradient(1500, 610, 10, 1500, 610, 700);
    g.addColorStop(0, "rgba(255,200,120,0.75)");
    g.addColorStop(1, "rgba(255,140,60,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 1920, 700);
    ctx.fillStyle = "#2a2a24";
    ctx.beginPath();
    ctx.moveTo(0, 640);
    for (let x = 0; x <= 1920; x += 40)
      ctx.lineTo(x, 628 - 10 * Math.sin(x * 0.004) - 6 * Math.sin(x * 0.017));
    ctx.lineTo(1920, 650);
    ctx.fill();
    g = ctx.createLinearGradient(0, 640, 0, 1080);
    g.addColorStop(0, "#7a5034");
    g.addColorStop(0.4, "#2b2420");
    g.addColorStop(1, "#12171a");
    ctx.fillStyle = g;
    ctx.fillRect(0, 640, 1920, 440);
    // sun glitter on the water
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    const r = FX.rng(9);
    for (let i = 0; i < 160; i++) {
      const y = 650 + Math.pow(r(), 1.6) * 420,
        x = 1500 + (r() - 0.5) * (80 + (y - 640) * 1.4) + Math.sin(t * 2 + i) * 6;
      ctx.fillStyle = `rgba(255,200,130,${0.5 * (1 - (y - 640) / 460) * (0.5 + 0.5 * Math.sin(t * 5 + i * 1.7))})`;
      ctx.fillRect(x, y, 10 + r() * 22, 2);
    }
    ctx.restore();
    const bob = Math.sin(t * 1.3) * 4,
      cam = 1 + t * 0.012;
    ctx.save();
    ctx.translate(960, 700);
    ctx.scale(cam, cam);
    ctx.translate(-960 - t * 10, -700 + bob);
    // hull: long curved papyrus-boat profile with high stern/bow posts
    const hull = () => {
      ctx.beginPath();
      ctx.moveTo(330, 600);
      ctx.quadraticCurveTo(360, 700, 520, 720);
      ctx.lineTo(1420, 720);
      ctx.quadraticCurveTo(1590, 705, 1650, 590);
      ctx.lineTo(1620, 640);
      ctx.quadraticCurveTo(1560, 680, 1420, 690);
      ctx.lineTo(520, 690);
      ctx.quadraticCurveTo(400, 680, 360, 640);
      ctx.closePath();
    };
    // rowers (behind the gunwale)
    for (const m of S.men) {
      const lit = FX.clamp((t - m.lt) / 0.3, 0, 1);
      const stroke = Math.sin(t * 3.2 - m.u * 2.0 + m.row) * 0.5 + 0.5;
      const bx = m.x + (m.row ? 10 : 0),
        by = m.row ? 690 : 676,
        h = m.h,
        sc = m.row ? 1 : 0.86;
      ctx.save();
      ctx.translate(bx, by);
      ctx.scale(sc, sc);
      ctx.rotate(m.lean - 0.25 + stroke * 0.35);
      const body = `rgb(${18 + 12 * (1 - m.row)},${14 + 8 * (1 - m.row)},${12})`;
      ctx.fillStyle = body;
      // seated rower: hips, broad back leaning into the stroke, neck, head, two-part arm
      ctx.beginPath();
      ctx.moveTo(-16, 0);
      ctx.bezierCurveTo(-22, -h * 0.3, -20, -h * 0.58, -10, -h * 0.7);
      ctx.quadraticCurveTo(0, -h * 0.76, 12, -h * 0.7);
      ctx.bezierCurveTo(16, -h * 0.5, 14, -h * 0.25, 16, 0);
      ctx.fill();
      ctx.fillRect(-3, -h * 0.78, 7, h * 0.1);
      ctx.beginPath();
      ctx.ellipse(2, -h * 0.85, h * 0.085, h * 0.1, 0.2, 0, 6.283);
      ctx.fill();
      ctx.strokeStyle = body;
      ctx.lineWidth = 8;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      ctx.moveTo(6, -h * 0.66);
      ctx.lineTo(22 + stroke * 6, -h * 0.46);
      ctx.lineTo(44 + stroke * 12, -h * 0.44);
      ctx.stroke();
      // rim light (warm sunset from the right) when this man's turn comes
      if (lit > 0) {
        ctx.globalCompositeOperation = "lighter";
        ctx.globalAlpha = lit * 0.9;
        ctx.strokeStyle = "rgba(255,190,110,0.9)";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(16, -2);
        ctx.bezierCurveTo(14, -h * 0.25, 16, -h * 0.5, 12, -h * 0.7);
        ctx.stroke();
        ctx.beginPath();
        ctx.ellipse(2, -h * 0.85, h * 0.085, h * 0.1, 0.2, -1.2, 1.0);
        ctx.stroke();
        ctx.globalCompositeOperation = "source-over";
      }
      ctx.restore();
      // oar into the water
      ctx.save();
      ctx.strokeStyle = m.row ? "rgba(26,19,14,0.95)" : "rgba(40,30,22,0.8)";
      ctx.lineWidth = m.row ? 3.5 : 2.5;
      const ox = bx + 44 + stroke * 12,
        oy = by - h * sc * 0.44,
        ex = ox + 120 - stroke * 150,
        ey = m.row ? 768 : 744;
      ctx.beginPath();
      ctx.moveTo(ox, oy);
      ctx.lineTo(ex, ey);
      ctx.stroke();
      ctx.fillStyle = ctx.strokeStyle;
      ctx.beginPath();
      ctx.ellipse(ex, ey, 10, 3, Math.atan2(ey - oy, ex - ox), 0, 6.283);
      ctx.fill();
      ctx.restore();
      if (lit > 0) {
        ctx.save();
        ctx.globalAlpha = 0.14 * lit;
        ctx.fillStyle = "rgba(255,200,140,0.9)";
        ctx.beginPath();
        ctx.ellipse(bx + 164 - stroke * 138, m.row ? 770 : 746, 16, 3, 0, 0, 6.283);
        ctx.fill();
        ctx.restore();
      }
    }
    // hull over the rowers' legs
    ctx.save();
    hull();
    ctx.clip();
    ctx.drawImage(S.wood, 320, 580, 1340, 150);
    g = ctx.createLinearGradient(0, 590, 0, 720);
    g.addColorStop(0, "rgba(255,170,90,0.35)");
    g.addColorStop(1, "rgba(0,0,0,0.55)");
    ctx.fillStyle = g;
    ctx.fillRect(320, 580, 1340, 150);
    ctx.restore();
    ctx.save();
    ctx.strokeStyle = "rgba(255,190,120,0.6)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(360, 640);
    ctx.quadraticCurveTo(400, 680, 520, 690);
    ctx.lineTo(1420, 690);
    ctx.quadraticCurveTo(1560, 680, 1620, 640);
    ctx.stroke();
    ctx.restore();
    // mast and furled sail
    ctx.fillStyle = "#1a130e";
    ctx.fillRect(1010, 330, 9, 360);
    ctx.save();
    ctx.translate(1014, 360);
    ctx.fillStyle = "rgba(60,44,30,0.95)";
    ctx.fillRect(-170, -8, 340, 16);
    ctx.restore();
    // the inspector standing at the stern, picked out first
    const ia = FX.clamp((t - TI) / 0.4, 0, 1);
    ctx.save();
    ctx.translate(430, 640);
    ctx.fillStyle = "#120d0a";
    ctx.beginPath();
    ctx.moveTo(-16, 0);
    ctx.lineTo(-12, -110);
    ctx.lineTo(12, -110);
    ctx.lineTo(16, 0);
    ctx.fill();
    ctx.beginPath();
    ctx.arc(0, -126, 15, 0, 6.283);
    ctx.fill();
    ctx.fillRect(14, -100, 5, 104); // staff
    if (ia > 0) {
      ctx.globalCompositeOperation = "lighter";
      ctx.globalAlpha = ia;
      ctx.strokeStyle = "rgba(232,176,74,0.95)";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(16, 0);
      ctx.lineTo(12, -110);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(0, -126, 15, -1.3, 1.1);
      ctx.stroke();
    }
    ctx.restore();
    // reflection of the boat
    ctx.restore();
    ctx.save();
    ctx.translate(990, 726);
    ctx.scale(760, 110);
    g = ctx.createRadialGradient(0, 0, 0, 0, 0, 1);
    g.addColorStop(0, "rgba(8,8,8,0.5)");
    g.addColorStop(1, "rgba(8,8,8,0)");
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(0, 0, 1, 0, 6.283);
    ctx.fill();
    ctx.restore();
    FX.dust(ctx, 1920, 1080, t, { n: 30, seed: 7, alpha: 0.35, size: 2, speed: 14 });
  },
});
