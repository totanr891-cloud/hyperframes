/* Voyager 1 — Roy Tv 26. One canvas, everything drawn per frame from the MP3 cue times. */
"use strict";
const W = 1080,
  H = 1920,
  FPS = 30;
const cv = document.getElementById("c"),
  X = cv.getContext("2d");
const Q = window.CUE; // cue name -> seconds (speech onset)
const q = (k) => Q[k] - 0.05; // text lands at most 0.05 s before its word
const END = window.VIDEO_DUR;

/* ---------- maths ---------- */
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;
const P = (t, t0, d) => clamp((t - t0) / d);
const eo = (t) => 1 - Math.pow(1 - t, 3);
const eio = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const eo5 = (t) => 1 - Math.pow(1 - t, 5);
function rng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

/* ---------- assets ---------- */
const IMG = {};
function load(name, src) {
  return new Promise((res) => {
    const i = new Image();
    i.onload = () => {
      IMG[name] = i;
      res();
    };
    i.onerror = () => {
      console.error("missing " + src);
      res();
    };
    i.src = src;
  });
}
const VID = {
  ai1: 90,
  ai2: 90,
  ai3: 150,
  ai4: 120,
  ai5: 120,
  ai6: 120,
  ai7: 120,
  f1: 90,
  launch: 90,
};
const vcache = new Map();
function vframe(name, lt) {
  const n = clamp(Math.floor(lt * FPS), 0, VID[name] - 1);
  return vcache.get(name + n);
}
async function needFrames(t) {
  // make sure every video frame any scene may draw at time t is decoded
  const want = [];
  for (const s of SCENES) {
    if (!s.v) continue;
    if (t < s.t0 - 0.6 || t > s.t1 + 0.6) continue;
    const lt = t - s.t0 + (s.vo || 0);
    const n = clamp(Math.floor(lt * FPS), 0, VID[s.v] - 1);
    want.push([s.v, n]);
  }
  await Promise.all(
    want.map(([v, n]) => {
      const k = v + n;
      if (vcache.has(k)) return null;
      return new Promise((res) => {
        const i = new Image();
        i.onload = () => {
          vcache.set(k, i);
          res();
        };
        i.src = `assets/v/${v}/${String(n).padStart(4, "0")}.jpg`;
      });
    }),
  );
  if (vcache.size > 400) {
    const ks = [...vcache.keys()];
    for (let i = 0; i < 150; i++) vcache.delete(ks[i]);
  }
}

/* ---------- colours ---------- */
const C = {
  bg: "#03050A",
  gold: "#FFB938",
  orange: "#FF8A1F",
  cyan: "#6FE3FF",
  white: "#FFFFFF",
  label: "#AEB9C7",
  red: "#FF4D3D",
};

/* ---------- star field (3 layers + cross glows) ---------- */
const STARS = (() => {
  const r = rng(7),
    L = [];
  const mk = (n, z, rmin, rmax) => {
    for (let i = 0; i < n; i++)
      L.push({
        x: r() * 1.6 - 0.3,
        y: r() * 1.6 - 0.3,
        z,
        s: lerp(rmin, rmax, Math.pow(r(), 3)),
        ph: r() * 6.28,
        sp: 0.6 + r() * 2.2,
        blue: r() < 0.35,
        cross: z > 0.3 && r() < 0.06,
      });
  };
  mk(1100, 0.15, 0.5, 1.5);
  mk(320, 0.45, 0.8, 2.4);
  mk(45, 1.0, 1.5, 3.4);
  return L;
})();
const DUST = (() => {
  const r = rng(21),
    L = [];
  for (let i = 0; i < 40; i++)
    L.push({ x: r(), y: r(), s: 2 + r() * 6, a: 0.04 + r() * 0.08, z: 1.6 + r() });
  return L;
})();
/** cam: {x,y} drift in px at depth 1; zoom about centre; streak: 0..1 radial warp */
function stars(ctx, t, o = {}) {
  const cam = o.cam || { x: -t * 6, y: t * 3 },
    zoom = o.zoom || 1,
    streak = o.streak || 0,
    dim = o.dim == null ? 1 : o.dim;
  ctx.save();
  ctx.fillStyle = C.bg;
  ctx.fillRect(0, 0, W, H);
  for (const s of STARS) {
    const z = s.z,
      zz = 1 + (zoom - 1) * z;
    let x = ((((s.x * W + cam.x * z) % (W * 1.6)) + W * 1.6) % (W * 1.6)) - W * 0.3;
    let y = ((((s.y * H + cam.y * z) % (H * 1.6)) + H * 1.6) % (H * 1.6)) - H * 0.3;
    x = W / 2 + (x - W / 2) * zz;
    y = H / 2 + (y - H / 2) * zz;
    if (x < -20 || x > W + 20 || y < -20 || y > H + 20) continue;
    const tw = 0.65 + 0.35 * Math.sin(t * s.sp + s.ph);
    const a = clamp((0.35 + 0.65 * z) * tw * dim);
    const col = s.blue ? `rgba(150,205,255,${a})` : `rgba(255,255,255,${a})`;
    if (streak > 0.01) {
      const dx = x - W / 2,
        dy = y - H / 2,
        len = streak * 0.35 * z;
      ctx.strokeStyle = col;
      ctx.lineWidth = s.s * 0.9;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x - dx * len, y - dy * len);
      ctx.stroke();
    } else {
      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(x, y, s.s * 0.6, 0, 6.283);
      ctx.fill();
      if (s.cross) {
        const g = ctx.createRadialGradient(x, y, 0, x, y, 14 * s.s);
        g.addColorStop(0, `rgba(170,215,255,${0.35 * a})`);
        g.addColorStop(1, "rgba(170,215,255,0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(x, y, 14 * s.s, 0, 6.283);
        ctx.fill();
        ctx.strokeStyle = `rgba(200,230,255,${0.45 * a})`;
        ctx.lineWidth = 0.8;
        const L = 9 * s.s * tw;
        ctx.beginPath();
        ctx.moveTo(x - L, y);
        ctx.lineTo(x + L, y);
        ctx.moveTo(x, y - L);
        ctx.lineTo(x, y + L);
        ctx.stroke();
      }
    }
  }
  ctx.restore();
}
function dust(ctx, t, o = {}) {
  const cam = o.cam || { x: -t * 6, y: t * 3 };
  ctx.save();
  for (const d of DUST) {
    const x = (((d.x * W + cam.x * d.z * 3 + t * 14 * d.z) % W) + W) % W,
      y = (((d.y * H + cam.y * d.z * 3 - t * 9) % H) + H) % H;
    const a = d.a * (o.a == null ? 1 : o.a),
      g = ctx.createRadialGradient(x, y, 0, x, y, d.s * 1.8);
    g.addColorStop(0, `rgba(200,220,255,${a})`);
    g.addColorStop(1, "rgba(200,220,255,0)");
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(x, y, d.s * 1.8, 0, 6.283);
    ctx.fill();
  }
  ctx.restore();
}

/* ---------- text ---------- */
const TB = document.createElement("canvas");
TB.width = W;
TB.height = 520;
const TX = TB.getContext("2d");
const STY = {
  num: { size: 116, weight: 700, color: C.gold, ls: 0.01 },
  num2: { size: 104, weight: 700, color: C.cyan, ls: 0.01 },
  phrase: { size: 58, weight: 600, color: C.white, ls: 0.03 },
  phraseC: { size: 56, weight: 600, color: C.cyan, ls: 0.03 },
  label: { size: 26, weight: 500, color: C.label, ls: 0.22 },
  small: { size: 24, weight: 500, color: C.label, ls: 0.18 },
};
/**
 * Draw centred text. Entrance: blur->sharp, spacing closes, rises 18 px, 0.45 s, words one after another.
 * o: {t0, t1, y, x, st, color, size, sweep(bool), alpha, noExit}
 */
function text(ctx, t, s, o) {
  const st = Object.assign(
    {},
    STY[o.st || "phrase"],
    o.size ? { size: o.size } : {},
    o.color ? { color: o.color } : {},
  );
  const t0 = o.t0,
    t1 = o.t1 == null ? 1e9 : o.t1;
  if (t < t0 || t > t1 + 0.01) return;
  const lines = s.split("\n"),
    lh = st.size * 1.12;
  const font = `${st.weight} ${st.size}px Sora`;
  const stag = o.stagger == null ? 0.075 : o.stagger;
  const xo = o.x == null ? W / 2 : o.x,
    yc = o.y == null ? 960 : o.y;
  const out = o.noExit ? 0 : P(t, t1 - 0.25, 0.25);
  let wi = 0;
  ctx.save();
  ctx.globalAlpha = o.alpha == null ? 1 : o.alpha;
  lines.forEach((line, li) => {
    const words = line.split(" ");
    const y = yc + (li - (lines.length - 1) / 2) * lh;
    // measure with the final spacing
    TX.font = font;
    TX.letterSpacing = st.ls * st.size + "px";
    const space = TX.measureText(" ").width;
    const ws = words.map((w) => TX.measureText(w).width);
    const tot = ws.reduce((a, b) => a + b, 0) + space * (words.length - 1);
    let x = xo - tot / 2;
    words.forEach((w, k) => {
      const p = eo(P(t, t0 + wi * stag, 0.45));
      wi++;
      const lsNow = (st.ls + (1 - p) * 0.12) * st.size;
      const a = p * (1 - out);
      if (a > 0.003) {
        ctx.font = font;
        ctx.letterSpacing = lsNow + "px";
        ctx.textBaseline = "middle";
        ctx.textAlign = "left";
        const blur = (1 - p) * 10 + out * 6;
        ctx.filter = blur > 0.2 ? `blur(${blur.toFixed(1)}px)` : "none";
        ctx.globalAlpha = a * (o.alpha == null ? 1 : o.alpha);
        // soft dark shadow, no outline
        ctx.shadowColor = "rgba(0,0,0,0.85)";
        ctx.shadowBlur = st.size * 0.55;
        ctx.shadowOffsetY = 3;
        const wNow = TX.measureText(w).width + (lsNow - st.ls * st.size) * w.length;
        const xx = x + (ws[k] - wNow) / 2;
        ctx.fillStyle = st.color;
        ctx.fillText(w, xx, y + (1 - p) * 18);
        ctx.shadowColor = "transparent";
        if (o.sweep && li === 0) sweepWord(ctx, t, o.t0 + 0.35, w, xx, y, font, lsNow);
      }
      x += ws[k] + space;
    });
  });
  ctx.restore();
}
/* one thin light sweep over an important number */
function sweepWord(ctx, t, ts, w, x, y, font, ls) {
  const u = P(t, ts, 0.7);
  if (u <= 0 || u >= 1) return;
  TX.clearRect(0, 0, W, TB.height);
  TX.font = font;
  TX.letterSpacing = ls + "px";
  TX.textBaseline = "middle";
  TX.fillStyle = "#fff";
  TX.fillText(w, x, 260);
  const ww = TX.measureText(w).width,
    sx = x - 120 + (ww + 240) * eio(u);
  TX.globalCompositeOperation = "source-in";
  const g = TX.createLinearGradient(sx - 60, 0, sx + 60, 0);
  g.addColorStop(0, "rgba(255,255,255,0)");
  g.addColorStop(0.5, "rgba(255,250,235,0.95)");
  g.addColorStop(1, "rgba(255,255,255,0)");
  TX.fillStyle = g;
  TX.fillRect(0, 0, W, TB.height);
  TX.globalCompositeOperation = "source-over";
  ctx.save();
  ctx.filter = "none";
  ctx.globalAlpha = 1;
  ctx.globalCompositeOperation = "lighter";
  ctx.drawImage(TB, 0, y - 260);
  ctx.restore();
}
/** rolling counter that settles softly */
function counter(t, t0, dur, a, b, fmt) {
  const p = eo5(P(t, t0, dur));
  return fmt(lerp(a, b, p));
}
const fmtInt = (v) => Math.round(v).toLocaleString("en-US");

/* pill (date) */
function pill(ctx, t, s, o) {
  if (t < o.t0 || t > o.t1) return;
  const p = eo(P(t, o.t0, 0.45)),
    out = P(t, o.t1 - 0.25, 0.25),
    a = p * (1 - out);
  ctx.save();
  ctx.globalAlpha = a;
  ctx.font = `600 ${o.size || 40}px Sora`;
  ctx.letterSpacing = "6px";
  const w = ctx.measureText(s).width + 70,
    h = (o.size || 40) * 1.9,
    x = (o.x || W / 2) - w / 2,
    y = (o.y || 960) - h / 2 + (1 - p) * 18;
  ctx.filter = `blur(${((1 - p) * 8).toFixed(1)}px)`;
  ctx.shadowColor = "rgba(0,0,0,0.7)";
  ctx.shadowBlur = 30;
  rr(ctx, x, y, w, h, h / 2);
  ctx.fillStyle = "rgba(8,12,22,0.72)";
  ctx.fill();
  ctx.shadowColor = "transparent";
  const g = ctx.createLinearGradient(x, 0, x + w, 0);
  g.addColorStop(0, C.orange);
  g.addColorStop(1, C.gold);
  ctx.lineWidth = 2.5;
  ctx.strokeStyle = g;
  ctx.stroke();
  ctx.fillStyle = o.color || C.white;
  ctx.textBaseline = "middle";
  ctx.textAlign = "center";
  ctx.fillText(s, x + w / 2 + 3, y + h / 2 + 2);
  ctx.restore();
}
/* label box beside objects: small bold white text, dark rounded box, thin white outline */
function lbox(ctx, t, s, x, y, o = {}) {
  const t0 = o.t0,
    t1 = o.t1 == null ? 1e9 : o.t1;
  if (t < t0 || t > t1) return;
  const p = eo(P(t, t0, 0.4)),
    out = P(t, t1 - 0.25, 0.25),
    a = p * (1 - out);
  ctx.save();
  ctx.globalAlpha = a;
  ctx.font = "700 26px Sora";
  ctx.letterSpacing = "3px";
  const w = ctx.measureText(s).width + 40,
    h = 54;
  const bx = o.align === "right" ? x - w : o.align === "left" ? x : x - w / 2;
  ctx.filter = `blur(${((1 - p) * 6).toFixed(1)}px)`;
  ctx.translate(0, (1 - p) * 12);
  rr(ctx, bx, y - h / 2, w, h, 14);
  ctx.fillStyle = "rgba(6,9,16,0.78)";
  ctx.fill();
  ctx.lineWidth = 1.5;
  ctx.strokeStyle = "rgba(255,255,255,0.85)";
  ctx.stroke();
  ctx.fillStyle = "#fff";
  ctx.textBaseline = "middle";
  ctx.fillText(s, bx + 21, y + 2);
  if (o.lead) {
    // thin leader line to a point
    const lx = o.lead[0],
      ly = o.lead[1],
      sx = o.align === "right" ? bx + w : bx,
      k = eo(P(t, t0 + 0.15, 0.45));
    ctx.strokeStyle = "rgba(255,255,255,0.9)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(sx, y);
    ctx.lineTo(lerp(sx, lx, k), lerp(y, ly, k));
    ctx.stroke();
    if (k > 0.98) {
      ctx.fillStyle = "#fff";
      ctx.beginPath();
      ctx.arc(lx, ly, 5, 0, 6.283);
      ctx.fill();
    }
  }
  ctx.restore();
}
function rr(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
}
const SHC = new Map();
/* pre-blurred rounded rect (shadow or glow ring), cached by size: canvas filters are slow in software */
function blurredRect(w, h, r, blur, ring, col) {
  const k = [Math.round(w), Math.round(h), r, blur, ring, col].join("|");
  if (SHC.has(k)) return SHC.get(k);
  const pad = blur * 2.5,
    c = document.createElement("canvas");
  c.width = Math.round(w + pad * 2);
  c.height = Math.round(h + pad * 2);
  const x = c.getContext("2d");
  x.filter = `blur(${blur}px)`;
  rr(x, pad, pad, w, h, r);
  if (ring) {
    x.lineWidth = ring;
    x.strokeStyle = col;
    x.stroke();
  } else {
    x.fillStyle = col;
    x.fill();
  }
  const o = { c, pad };
  SHC.set(k, o);
  return o;
}
const SPC = new Map();
/* blurred silhouette of an RGBA sprite, cached by width */
function silhouette(img, w, blur) {
  const k = img.src + Math.round(w) + "|" + blur;
  if (SPC.has(k)) return SPC.get(k);
  const h = (w * img.height) / img.width,
    pad = blur * 2.5,
    c = document.createElement("canvas");
  c.width = Math.round(w + pad * 2);
  c.height = Math.round(h + pad * 2);
  const x = c.getContext("2d");
  x.filter = `blur(${blur}px) brightness(0)`;
  x.drawImage(img, pad, pad, w, h);
  const o = { c, pad };
  SPC.set(k, o);
  return o;
}

/* light pulse: bright cyan point with soft trail */
function lightPt(ctx, x, y, o = {}) {
  const r = o.r || 7,
    a = o.a == null ? 1 : o.a;
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  if (o.trail && o.trail.length > 1) {
    for (let i = 1; i < o.trail.length; i++) {
      const k = i / o.trail.length;
      ctx.strokeStyle = `rgba(111,227,255,${0.5 * k * a})`;
      ctx.lineWidth = r * 1.4 * k;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(o.trail[i - 1][0], o.trail[i - 1][1]);
      ctx.lineTo(o.trail[i][0], o.trail[i][1]);
      ctx.stroke();
    }
  }
  const g = ctx.createRadialGradient(x, y, 0, x, y, r * 7);
  g.addColorStop(0, `rgba(230,250,255,${a})`);
  g.addColorStop(0.18, `rgba(111,227,255,${0.85 * a})`);
  g.addColorStop(1, "rgba(111,227,255,0)");
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.arc(x, y, r * 7, 0, 6.283);
  ctx.fill();
  ctx.restore();
}

/* ---------- 2026 photo border card ---------- */
/**
 * img, o: {t0,t1,cx,cy,w,credit,src:[sx,sy,sw,sh], dir, push, maxH, dim, glowOnly}
 * returns geometry so scenes can place leader lines etc.
 */
function card(ctx, t, img, o) {
  if (!img) return null;
  const src = o.src || [0, 0, img.width, img.height];
  const w = o.w || 860;
  let h = (w * src[3]) / src[2];
  const maxH = o.maxH || 1060;
  if (h > maxH) h = maxH;
  const cx = o.cx || W / 2,
    cy = o.cy || 900,
    lt = t - o.t0,
    dur = (o.t1 || o.t0 + 3) - o.t0;
  const p = eio(P(t, o.t0, 0.6)),
    dir = o.dir || 1;
  const drift = o.drift == null ? 1 : o.drift;
  ctx.save();
  ctx.translate(
    cx + drift * Math.sin(lt * 0.5) * 6,
    cy + (1 - p) * 40 + drift * Math.cos(lt * 0.4) * 4,
  );
  // tilt in with perspective (rotate + skew + squash), then flatten
  const k = 1 - p;
  ctx.rotate(dir * 0.09 * k);
  ctx.transform(1, dir * 0.06 * k, -dir * 0.03 * k, 1, 0, 0);
  ctx.scale(1 - 0.05 * k + (o.scale || 0), 1 - 0.03 * k + (o.scale || 0));
  ctx.globalAlpha = clamp(p * 1.4) * (o.alpha == null ? 1 : o.alpha);
  const blur = k * 14 + (o.blur || 0);
  // soft shadow below
  {
    const sh = blurredRect(w - 60, h, 36, 40, 0, "rgba(0,0,0,0.75)");
    ctx.drawImage(sh.c, -w / 2 + 30 - sh.pad, -h / 2 + 60 - sh.pad);
  }
  // breathing orange glow
  const br = 0.5 + 0.25 * Math.sin(lt * 2.2);
  {
    const gl = blurredRect(w, h, 36, 18, 10, "rgba(255,138,31,1)");
    ctx.save();
    ctx.globalAlpha *= 0.55 * br;
    ctx.drawImage(gl.c, -w / 2 - gl.pad, -h / 2 - gl.pad);
    ctx.restore();
    rr(ctx, -w / 2, -h / 2, w, h, 36);
    ctx.fillStyle = "#05070c";
    ctx.fill();
  }
  // the picture, clipped, with slow 5% push-in and parallax drift
  ctx.save();
  rr(ctx, -w / 2, -h / 2, w, h, 36);
  ctx.clip();
  if (blur > 0.3) ctx.filter = `blur(${blur.toFixed(1)}px)`;
  const push =
    1 + (o.push == null ? 0.05 : o.push) * eio(clamp(lt / Math.max(dur, 1))) + (o.zoom || 0);
  const ar = w / h,
    sar = src[2] / src[3];
  let sw = src[2],
    sh = src[3];
  if (sar > ar) sw = sh * ar;
  else sh = sw / ar;
  const fx = o.focus ? o.focus[0] : src[0] + src[2] / 2,
    fy = o.focus ? o.focus[1] : src[1] + src[3] / 2;
  sw /= push;
  sh /= push;
  let sx = clamp(fx - sw / 2 + Math.sin(lt * 0.35) * sw * 0.006, src[0], src[0] + src[2] - sw),
    sy = clamp(fy - sh / 2, src[1], src[1] + src[3] - sh);
  ctx.drawImage(img, sx, sy, sw, sh, -w / 2, -h / 2, w, h);
  if (o.dim) {
    ctx.fillStyle = `rgba(3,5,10,${o.dim})`;
    ctx.fillRect(-w / 2, -h / 2, w, h);
  }
  if (o.after)
    o.after(ctx, {
      w,
      h,
      sx,
      sy,
      sw,
      sh,
      map: (px, py) => [-w / 2 + ((px - sx) / sw) * w, -h / 2 + ((py - sy) / sh) * h],
    });
  ctx.restore();
  // inner hairline 35% white, outer 3 px orange->gold line
  ctx.lineWidth = 1.5;
  ctx.strokeStyle = "rgba(255,255,255,0.35)";
  rr(ctx, -w / 2 + 5, -h / 2 + 5, w - 10, h - 10, 31);
  ctx.stroke();
  const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2);
  g.addColorStop(0, C.orange);
  g.addColorStop(0.55, C.gold);
  g.addColorStop(1, C.orange);
  ctx.lineWidth = 3;
  ctx.strokeStyle = g;
  rr(ctx, -w / 2, -h / 2, w, h, 36);
  ctx.stroke();
  // a point of light travels once around the border on arrival
  const u = P(t, o.t0 + 0.35, 1.1);
  if (u > 0 && u < 1) {
    const per = 2 * (w + h),
      d = eio(u) * per;
    let x, y;
    if (d < w) {
      x = -w / 2 + d;
      y = -h / 2;
    } else if (d < w + h) {
      x = w / 2;
      y = -h / 2 + d - w;
    } else if (d < 2 * w + h) {
      x = w / 2 - (d - w - h);
      y = h / 2;
    } else {
      x = -w / 2;
      y = h / 2 - (d - 2 * w - h);
    }
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    const rg = ctx.createRadialGradient(x, y, 0, x, y, 40);
    rg.addColorStop(0, "rgba(255,240,200,1)");
    rg.addColorStop(0.2, "rgba(255,185,56,0.8)");
    rg.addColorStop(1, "rgba(255,138,31,0)");
    ctx.fillStyle = rg;
    ctx.beginPath();
    ctx.arc(x, y, 40, 0, 6.283);
    ctx.fill();
    ctx.restore();
  }
  if (o.credit && !window.NOMARK) {
    ctx.globalAlpha *= 0.6;
    ctx.filter = "none";
    ctx.font = "400 20px Sora";
    ctx.letterSpacing = "1px";
    ctx.fillStyle = "#fff";
    ctx.textAlign = "center";
    ctx.textBaseline = "top";
    ctx.fillText(o.credit, 0, h / 2 + 20);
  }
  ctx.restore();
  return { cx, cy, w, h };
}
const NJ = "NASA/JPL-Caltech",
  AC = "Artist's concept · NASA/JPL-Caltech";

/* full-frame video (AI clips are already 1080x1920) */
function video(ctx, t, s, o = {}) {
  const img = vframe(s.v, t - s.t0 + (s.vo || 0));
  if (!img) return;
  const lt = t - s.t0,
    z = 1 + (o.push == null ? 0.04 : o.push) * eio(clamp(lt / (s.t1 - s.t0))) + (o.z || 0);
  ctx.save();
  ctx.fillStyle = C.bg;
  ctx.fillRect(0, 0, W, H);
  const iw = img.width,
    ih = img.height,
    sc = Math.max(W / iw, H / ih) * z;
  ctx.drawImage(
    img,
    W / 2 - (iw * sc) / 2 + (o.dx || 0),
    H / 2 - (ih * sc) / 2 + (o.dy || 0),
    iw * sc,
    ih * sc,
  );
  ctx.restore();
}
function vignette(ctx, a = 0.55) {
  const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.75);
  g.addColorStop(0, "rgba(0,0,0,0)");
  g.addColorStop(1, `rgba(0,0,0,${a})`);
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);
}

/* ---------- sprites ---------- */
function earth(ctx, t, x, y, r, o = {}) {
  const k = Math.floor((((t * (o.spin || 2)) % 24) + 24) % 24),
    img = IMG["e" + k];
  if (!img) return;
  const s = ((r * 2) / 0.86 / img.width) * img.width; // sprite has 8% halo pad each side
  ctx.save();
  ctx.globalAlpha = o.a == null ? 1 : o.a;
  ctx.drawImage(img, x - s / 2, y - s / 2, s, s);
  ctx.restore();
}
function voyager(ctx, x, y, w, o = {}) {
  const img = IMG.voy;
  if (!img) return;
  const h = (w * img.height) / img.width;
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(o.rot || 0);
  ctx.globalAlpha = o.a == null ? 1 : o.a;
  if (o.shadow) {
    const sh = silhouette(img, w, 22);
    ctx.save();
    ctx.globalAlpha *= 0.75;
    ctx.drawImage(sh.c, -w * 0.28 - sh.pad, -h * 0.4 - sh.pad + 30);
    ctx.restore();
  }
  if (o.blur) ctx.filter = `blur(${o.blur}px)`;
  if (o.dark != null)
    ctx.filter = (ctx.filter === "none" ? "" : ctx.filter + " ") + `brightness(${o.dark})`;
  ctx.drawImage(img, -w * 0.28, -h * 0.4, w, h); // anchor near the dish
  ctx.restore();
}
function sun(ctx, x, y, r, a = 1) {
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  const g = ctx.createRadialGradient(x, y, 0, x, y, r * 6);
  g.addColorStop(0, `rgba(255,250,235,${a})`);
  g.addColorStop(0.12, `rgba(255,214,140,${0.9 * a})`);
  g.addColorStop(0.4, `rgba(255,160,60,${0.25 * a})`);
  g.addColorStop(1, "rgba(255,140,40,0)");
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.arc(x, y, r * 6, 0, 6.283);
  ctx.fill();
  ctx.restore();
}
function notToScale(ctx, a = 1) {
  ctx.save();
  ctx.globalAlpha = 0.55 * a;
  ctx.font = "500 20px Sora";
  ctx.letterSpacing = "3px";
  ctx.fillStyle = C.label;
  ctx.textAlign = "center";
  ctx.fillText("NOT TO SCALE", W / 2, 1450);
  ctx.restore();
}
function quad(a, c, b, u) {
  const v = 1 - u;
  return [
    v * v * a[0] + 2 * v * u * c[0] + u * u * b[0],
    v * v * a[1] + 2 * v * u * c[1] + u * u * b[1],
  ];
}
function strokeQuad(ctx, a, c, b, u0, u1, o = {}) {
  ctx.save();
  ctx.strokeStyle = o.color || "rgba(255,255,255,0.7)";
  ctx.lineWidth = o.w || 2;
  if (o.dash) ctx.setLineDash(o.dash);
  if (o.dashOff) ctx.lineDashOffset = o.dashOff;
  if (o.glow) {
    ctx.shadowColor = o.glow;
    ctx.shadowBlur = 18;
  }
  ctx.beginPath();
  const N = 80;
  for (let i = 0; i <= N; i++) {
    const u = lerp(u0, u1, i / N),
      p = quad(a, c, b, u);
    if (i) ctx.lineTo(p[0], p[1]);
    else ctx.moveTo(p[0], p[1]);
  }
  ctx.stroke();
  ctx.restore();
}
function arrowHead(ctx, p, q2, col, s = 16) {
  const ang = Math.atan2(p[1] - q2[1], p[0] - q2[0]);
  ctx.save();
  ctx.fillStyle = col;
  ctx.translate(p[0], p[1]);
  ctx.rotate(ang);
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(-s, -s * 0.55);
  ctx.lineTo(-s, s * 0.55);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}
/* cyan data wave: detail 1 = lively, 0 = one thin plain line */
function wave(ctx, t, y, detail, o = {}) {
  const x0 = o.x0 == null ? 90 : o.x0,
    x1 = o.x1 == null ? 990 : o.x1,
    col = o.color || C.cyan;
  ctx.save();
  ctx.globalCompositeOperation = "lighter";
  ctx.strokeStyle = col;
  ctx.lineWidth = o.w || 3;
  ctx.shadowColor = col;
  ctx.shadowBlur = 16 * (o.a == null ? 1 : o.a);
  ctx.globalAlpha = o.a == null ? 1 : o.a;
  ctx.beginPath();
  for (let x = x0; x <= x1; x += 3) {
    const u = (x - x0) / (x1 - x0),
      env = Math.sin(u * Math.PI);
    const v =
      Math.sin(x * 0.045 - t * 9) * 0.55 +
      Math.sin(x * 0.11 + t * 5) * 0.3 +
      Math.sin(x * 0.023 - t * 3) * 0.4 +
      (((x * 7919) % 13) / 13 - 0.5) * 0.5 * Math.sin(t * 20 + x);
    const yy = y + v * 90 * env * detail;
    if (x === x0) ctx.moveTo(x, yy);
    else ctx.lineTo(x, yy);
  }
  ctx.stroke();
  ctx.restore();
}
function brackets(ctx, x, y, w, h, k, col = "#fff") {
  const L = 46,
    d = (1 - k) * 80;
  ctx.save();
  ctx.strokeStyle = col;
  ctx.lineWidth = 3;
  ctx.globalAlpha = k;
  const c = [
    [x - w / 2 - d, y - h / 2 - d, 1, 1],
    [x + w / 2 + d, y - h / 2 - d, -1, 1],
    [x - w / 2 - d, y + h / 2 + d, 1, -1],
    [x + w / 2 + d, y + h / 2 + d, -1, -1],
  ];
  for (const [a, b, sx, sy] of c) {
    ctx.beginPath();
    ctx.moveTo(a, b + sy * L);
    ctx.lineTo(a, b);
    ctx.lineTo(a + sx * L, b);
    ctx.stroke();
  }
  ctx.restore();
}

/* ======================= SCENES ======================= */
/* each scene: {t0,t1,draw(ctx,t,s), v?, vo?, tin:"push"|"cut"|"fade"|"blur"} — draw gets absolute time */
const S = [];
const add = (o) => (S.push(o), o);
const T = {}; // scene boundaries derived from cues
T.ai2 = 1.9;
T.gA = 2.62;
T.streak = 4.66;
T.p01 = 6.12;
T.s2 = q("insaan") - 0.1;
T.p04 = T.s2 + 1.28;
T.p05 = T.p04 + 1.1;
T.s3 = q("date");
T.gB = q("light_day");
T.chalo = q("chalo");
T.ai3 = q("earth_nikle");
T.ai4 = q("hours4");
T.dark = q("lagbhag20");
T.found = q("milta") + 0.3;
T.s5 = q("ye1977");
T.f1 = q("jupiter") - 0.15;
T.io = q("io");
T.sat = q("saturn");
T.rings = T.sat + 0.78;
T.gC = q("phir");
T.p09 = q("yeh_photo");
T.s6 = q("lekin");
T.ai5 = q("data");
T.map = q("signal");
T.p10 = T.map + 1.12;
T.s7 = q("command");
T.gE = q("send1") - 0.1;
T.p13 = q("machine") - 0.05;
T.s8 = q("engineers");
T.cards = T.s8 + 2.5;
T.reset = q("reset");
T.days = q("din24");
T.alive = q("haal") - 0.05;
T.s9 = q("ab");
T.s10 = q("power");
T.p14 = q("golden") - 0.1;
T.p15 = q("india");
T.disc = q("kesarbai") - 0.1;
T.s11 = q("jawab_end");
T.s12 = q("aap") + 0.75;
T.end = END;

/* ---- HOOK ---- */
add({
  t0: 0,
  t1: T.ai2,
  v: "ai1",
  vo: 0,
  tin: "cut",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: 0.03 });
    // gold light slides over the metal
    const u = P(t, 0.05, 1.3);
    if (u > 0 && u < 1) {
      ctx.save();
      ctx.globalCompositeOperation = "soft-light";
      const x = lerp(-500, 1500, eio(u));
      const g = ctx.createLinearGradient(x - 380, 0, x + 380, 400);
      g.addColorStop(0, "rgba(255,185,56,0)");
      g.addColorStop(0.5, "rgba(255,200,110,0.85)");
      g.addColorStop(1, "rgba(255,185,56,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);
      ctx.restore();
    }
    vignette(ctx, 0.45);
  },
});
add({
  t0: T.ai2,
  t1: T.gA,
  v: "ai2",
  vo: 0.8,
  tin: "blur",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: 0.05 });
    vignette(ctx, 0.4);
  },
});
// graphic A: Earth rising from the bottom, Voyager at the top, a point flies up (24 HR) and back (48 HR), then 2 DAYS
const gA = { e: [540, 2260], v: [610, 360], ctl: [980, 1150] };
add({
  t0: T.gA,
  t1: T.streak,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.gA,
      push = 1 + 0.12 * eio(P(t, q("two_days") - 0.2, 1.1));
    ctx.save();
    ctx.translate(W / 2, 1150);
    ctx.scale(push, push);
    ctx.translate(-W / 2, -1150);
    stars(ctx, t, { cam: { x: -lt * 10, y: lt * 30 } });
    const rise = eo(P(t, T.gA, 0.7));
    earth(ctx, t, gA.e[0], lerp(2700, gA.e[1], rise), 720, { spin: 1.5 });
    voyager(ctx, gA.v[0] + Math.sin(lt) * 4, gA.v[1], 300, { a: eo(P(t, T.gA + 0.1, 0.5)) });
    const a = [540, 1545 + (1 - rise) * 400];
    strokeQuad(ctx, a, gA.ctl, gA.v, 0, eo(P(t, T.gA + 0.05, 0.45)), {
      color: "rgba(255,255,255,0.55)",
      w: 2,
    });
    // the point: up 0.38 s, back down 0.38 s
    const up = P(t, T.gA + 0.08, 0.36),
      down = P(t, T.gA + 0.46, 0.38);
    let u = down > 0 ? 1 - eio(down) : eio(up);
    if (t < q("two_days") + 0.2 && up > 0) {
      const tr = [];
      for (let i = 8; i >= 0; i--) {
        const uu =
          down > 0
            ? 1 - eio(P(t - i * 0.02, T.gA + 0.46, 0.38))
            : eio(P(t - i * 0.02, T.gA + 0.08, 0.36));
        tr.push(quad(a, gA.ctl, gA.v, uu));
      }
      const pp = quad(a, gA.ctl, gA.v, u);
      lightPt(ctx, pp[0], pp[1], { trail: tr, a: 1 - P(t, q("two_days"), 0.2) });
    }
    ctx.restore();
    // counter 24 HR then 48 HR, melting into 2 DAYS
    const melt = P(t, q("two_days") - 0.05, 0.16);
    if (up > 0 && melt < 1) {
      const v = down > 0 ? lerp(24, 48, eo5(down)) : lerp(0, 24, eo5(up));
      ctx.save();
      ctx.globalAlpha = 1 - melt;
      ctx.filter = melt > 0 ? `blur(${melt * 14}px)` : "none";
      text(ctx, t, `${Math.round(v)} HR`, {
        t0: T.gA + 0.08,
        st: "num",
        color: C.cyan,
        y: 1150,
        noExit: true,
        stagger: 0,
      });
      ctx.restore();
    }
    text(ctx, t, "2 DAYS", {
      t0: q("two_days") + 0.06,
      t1: T.streak + 0.1,
      st: "num",
      y: 1150,
      sweep: true,
    });
    text(ctx, t, "FOR ONE REPLY", {
      t0: q("two_days") + 0.25,
      t1: T.streak + 0.1,
      st: "label",
      y: 1255,
    });
  },
});
add({
  t0: T.streak,
  t1: T.p01,
  tin: "blur",
  draw(ctx, t) {
    const k = Math.sin(Math.PI * P(t, T.streak, 1.3)),
      z = 1 + 0.25 * eio(P(t, T.streak, 1.5));
    stars(ctx, t, { streak: k * 1.2, zoom: z, cam: { x: 0, y: 0 } });
    dust(ctx, t, { a: 0.6 });
    text(ctx, t, "AT THE SPEED\nOF LIGHT", {
      t0: q("light_speed"),
      t1: T.p01 + 0.15,
      st: "phraseC",
      size: 64,
      y: 960,
    });
  },
});
// p01 breaks out of its border: the spacecraft cut-out floats in front of the frame
const VJ = { x0: 234, y0: 154, x1: 953, y1: 717, W: 1155 };
add({
  t0: T.p01,
  t1: T.s2,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.p01;
    stars(ctx, t, { cam: { x: -lt * 8, y: lt * 4 } });
    const pop = eio(P(t, T.p01 + 0.45, 0.9));
    card(ctx, t, IMG.p01, {
      t0: T.p01,
      t1: T.s2,
      cy: 880,
      w: 860,
      credit: AC,
      dim: 0.72 * pop,
      push: 0.04,
    });
    // VOYAGER 1 sits behind the spacecraft
    text(ctx, t, "VOYAGER 1", {
      t0: q("voyager1"),
      t1: T.s2 - 0.05,
      st: "num",
      color: C.white,
      size: 112,
      y: 1020,
    });
    const lw = 300 * eo(P(t, q("voyager1") + 0.35, 0.5));
    if (t < T.s2 - 0.2 && lw > 1) {
      ctx.save();
      ctx.globalAlpha = 1 - P(t, T.s2 - 0.3, 0.25);
      ctx.fillStyle = C.gold;
      ctx.fillRect(540 - lw / 2, 1096, lw, 3);
      ctx.restore();
    }
    // cut-out: starts exactly over its place in the photo, then floats forward
    const sc = 860 / VJ.W,
      sw0 = (VJ.x1 - VJ.x0) * sc,
      cx0 = 540 - 430 + VJ.x0 * sc,
      cy0 = 880 - (768 * sc) / 2 + VJ.y0 * sc;
    const grow = 1 + 0.75 * pop + 0.06 * eio(P(t, T.p01 + 1.3, 2.4));
    const w2 = sw0 * grow,
      h2 = (w2 * IMG.voy.height) / IMG.voy.width;
    const x2 = cx0 - (w2 - sw0) * 0.3 - 30 * pop + Math.sin(lt * 0.8) * 6,
      y2 = cy0 - (w2 - sw0) * 0.55 - 120 * pop + Math.cos(lt * 0.6) * 5;
    if (pop > 0) {
      const ws = Math.round(w2 / 20) * 20,
        sh = silhouette(IMG.voy, ws, 26),
        k = w2 / ws;
      ctx.save();
      ctx.globalAlpha = clamp(pop * 3) * 0.8 * pop;
      ctx.drawImage(
        sh.c,
        x2 - sh.pad * k + 30 * pop,
        y2 - sh.pad * k + 60 * pop,
        sh.c.width * k,
        sh.c.height * k,
      );
      ctx.restore();
      ctx.save();
      ctx.globalAlpha = clamp(pop * 3);
      ctx.drawImage(IMG.voy, x2, y2, w2, h2);
      ctx.restore();
      // rim light sweep, masked to the spacecraft
      const u = P(t, T.p01 + 1.7, 1.1);
      if (u > 0 && u < 1) {
        const m = sweepBuf(IMG.voy, w2, h2, u);
        ctx.save();
        ctx.globalCompositeOperation = "lighter";
        ctx.globalAlpha = Math.sin(Math.PI * u) * 0.55;
        ctx.drawImage(m, x2, y2);
        ctx.restore();
      }
    }
    dust(ctx, t, { a: 0.9 });
  },
});

const SWB = document.createElement("canvas");
function sweepBuf(img, w, h, u) {
  SWB.width = Math.ceil(w);
  SWB.height = Math.ceil(h);
  const x = SWB.getContext("2d");
  x.drawImage(img, 0, 0, w, h);
  x.globalCompositeOperation = "source-in";
  const xx = lerp(-w * 0.3, w * 1.3, eio(u)),
    g = x.createLinearGradient(xx - w * 0.15, 0, xx + w * 0.15, h * 0.3);
  g.addColorStop(0, "rgba(255,200,120,0)");
  g.addColorStop(0.5, "rgba(255,225,170,1)");
  g.addColorStop(1, "rgba(255,200,120,0)");
  x.fillStyle = g;
  x.fillRect(0, 0, w, h);
  return SWB;
}
/* ---- SCENE 2: never done before (p12, p04, p05) ---- */
const lowText = 1290;
add({
  t0: T.s2,
  t1: T.p04,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    card(ctx, t, IMG.p12, { t0: T.s2, t1: T.p04, cy: 820, credit: NJ, dir: -1 });
    textNever(ctx, t);
  },
});
add({
  t0: T.p04,
  t1: T.p05,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    card(ctx, t, IMG.p04, { t0: T.p04, t1: T.p05, cy: 820, credit: "NASA/KSC" });
    textNever(ctx, t);
  },
});
add({
  t0: T.p05,
  t1: T.s3,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    card(ctx, t, IMG.p05, { t0: T.p05, t1: T.s3, cy: 820, credit: NJ, dir: -1 });
    textNever(ctx, t);
  },
});
function textNever(ctx, t) {
  text(ctx, t, "NO MACHINE\nHAD EVER DONE THIS", {
    t0: q("insaan"),
    t1: T.s3,
    y: lowText,
    size: 56,
  });
}

/* ---- SCENE 3: the record ---- */
add({
  t0: T.s3,
  t1: T.gB,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    card(ctx, t, IMG.p02, { t0: T.s3, t1: T.gB, cy: 900, credit: AC });
    pill(ctx, t, "18 NOVEMBER 2026", { t0: q("date"), t1: T.gB + 0.1, y: 1330, size: 42 });
  },
});
// graphic B: Earth at the bottom, Voyager at the top, a glowing cyan line draws between them
add({
  t0: T.gB,
  t1: T.chalo,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.gB;
    stars(ctx, t, { cam: { x: -lt * 6, y: lt * 18 } });
    const er = 520,
      ey = 2140 - 60 * eo(P(t, T.gB, 1));
    earth(ctx, t, 540, ey, er, { spin: 1.2 });
    const vy = 330 + Math.sin(lt * 0.7) * 6;
    voyager(ctx, 560, vy, 260, { a: eo(P(t, T.gB, 0.5)) });
    const a = [540, ey - er + 10],
      b = [560, vy + 40],
      c = [470, 960];
    const u = eio(P(t, T.gB + 0.1, 1.6));
    strokeQuad(ctx, a, c, b, 0, u, { color: "rgba(111,227,255,0.95)", w: 3, glow: C.cyan });
    const pp = quad(a, c, b, ((lt * 0.45) % 1) * u);
    lightPt(ctx, pp[0], pp[1], { r: 6 });
    text(ctx, t, "1 LIGHT-DAY", {
      t0: q("light_day"),
      t1: q("billion") - 0.05,
      st: "phrase",
      size: 66,
      y: 900,
      color: C.cyan,
    });
    if (t >= q("billion")) {
      const v = counter(t, q("billion"), 0.9, 0, 26, (x) => Math.round(x));
      text(ctx, t, `≈ ${v} BILLION KM`, {
        t0: q("billion"),
        t1: T.chalo,
        st: "num",
        size: 96,
        y: 900,
        stagger: 0,
        sweep: true,
      });
    }
    notToScale(ctx);
  },
});

/* ---- SCENE 4: chase the light ---- */
// f4 was not supplied: an animated path graphic of the journey in a bordered frame, then we fly into it
add({
  t0: T.chalo,
  t1: T.ai3,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.chalo;
    stars(ctx, t);
    const fly = eio(P(t, T.ai3 - 0.45, 0.45));
    ctx.save();
    ctx.translate(540, 900);
    ctx.scale(1 + fly * 1.6, 1 + fly * 1.6);
    ctx.translate(-540, -900);
    ctx.globalAlpha = 1 - fly * 0.8;
    const w = 860,
      h = 860,
      x = 540 - w / 2,
      y = 900 - h / 2;
    ctx.save();
    ctx.shadowColor = "rgba(255,138,31,0.4)";
    ctx.shadowBlur = 30;
    rr(ctx, x, y, w, h, 36);
    ctx.fillStyle = "#04060c";
    ctx.fill();
    ctx.restore();
    ctx.save();
    rr(ctx, x, y, w, h, 36);
    ctx.clip();
    // orbits fading into the distance
    const cx = 540,
      cy = 980;
    const orb = [
      [70, 0.9, "#6fb6ff", 5],
      [150, 0.75, "#e3c79b", 9],
      [240, 0.6, "#e8d6a8", 8],
      [330, 0.45, "#9fd6e8", 6],
      [400, 0.35, "#7aa8ff", 6],
    ];
    orb.forEach(([r, a, col, pr], i) => {
      ctx.strokeStyle = `rgba(255,255,255,${a * 0.6})`;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.ellipse(cx, cy, r, r * 0.42, -0.2, 0, 6.283);
      ctx.stroke();
      const an = 0.6 + i * 1.3 + lt * (0.5 / (i + 1)),
        px = cx + Math.cos(an) * r * Math.cos(-0.2) - Math.sin(an) * r * 0.42 * Math.sin(-0.2),
        py = cy + Math.cos(an) * r * Math.sin(-0.2) + Math.sin(an) * r * 0.42 * Math.cos(-0.2);
      const g = ctx.createRadialGradient(px - pr * 0.3, py - pr * 0.3, 0, px, py, pr);
      g.addColorStop(0, "#fff");
      g.addColorStop(0.35, col);
      g.addColorStop(1, "#111");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(px, py, pr, 0, 6.283);
      ctx.fill();
    });
    sun(ctx, cx, cy, 11);
    const path = [
      [cx + 60, cy + 30],
      [cx + 260, cy - 120],
      [cx + 300, y + 60],
    ];
    const u = eio(P(t, T.chalo + 0.1, 1.5));
    strokeQuad(ctx, path[0], [cx + 280, cy + 40], path[2], 0, u, {
      color: "rgba(255,255,255,0.95)",
      w: 3,
      dash: [14, 10],
      dashOff: -lt * 40,
    });
    const pp = quad(path[0], [cx + 280, cy + 40], path[2], u),
      pq = quad(path[0], [cx + 280, cy + 40], path[2], Math.max(0, u - 0.02));
    if (u > 0.02) arrowHead(ctx, pp, pq, "#fff", 20);
    ctx.restore();
    ctx.lineWidth = 3;
    const g = ctx.createLinearGradient(x, y, x + w, y + h);
    g.addColorStop(0, C.orange);
    g.addColorStop(1, C.gold);
    ctx.strokeStyle = g;
    rr(ctx, x, y, w, h, 36);
    ctx.stroke();
    ctx.restore();
    lbox(ctx, t, "VOYAGER 1 · PATH", 540, 1420, { t0: T.chalo + 0.3, t1: T.ai3 - 0.2 });
    notToScale(ctx, 1 - fly);
  },
});
function hud(ctx, t, val, o = {}) {
  text(ctx, t, "LIGHT TRAVEL TIME", {
    t0: T.ai3,
    t1: T.found + 0.05,
    st: "label",
    y: 420,
    noExit: o.noExit,
  });
}
add({
  t0: T.ai3,
  t1: T.ai4,
  v: "ai3",
  vo: 0,
  tin: "push",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: 0.03 });
    vignette(ctx, 0.45);
    hud(ctx, t);
    const v = counter(t, T.ai3 + 0.1, q("sec13") - T.ai3 - 0.05, 0, 1.3, (x) => x.toFixed(1));
    text(ctx, t, t < q("sec13") ? `${v} S` : "1.3 SECONDS", {
      t0: T.ai3 + 0.1,
      t1: T.ai4 + 0.02,
      st: "num",
      color: C.cyan,
      size: 100,
      y: 520,
      stagger: 0,
      sweep: t >= q("sec13"),
    });
    lbox(ctx, t, "MOON", 640, 1180, { t0: q("moon") - 0.1, t1: T.ai4, lead: [760, 1290] });
    card(ctx, t, IMG.p03, {
      t0: q("sec13") + 0.45,
      t1: T.ai4,
      cy: 820,
      w: 560,
      credit: "REAL PHOTO · VOYAGER 1 · 1977",
      push: 0.03,
      alpha: 1 - P(t, T.ai4 - 0.25, 0.25),
    });
  },
});
add({
  t0: T.ai4,
  t1: T.dark,
  v: "ai4",
  vo: 0,
  tin: "push",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: 0.04 });
    vignette(ctx, 0.5);
    hud(ctx, t);
    const v = counter(t, T.ai4, 0.6, 1.3, 4, (x) => (x < 3.95 ? x.toFixed(1) : "4"));
    text(ctx, t, `≈ ${v} HOURS`, {
      t0: T.ai4,
      t1: T.dark + 0.1,
      st: "num",
      color: C.cyan,
      size: 100,
      y: 520,
      stagger: 0,
      sweep: true,
    });
    lbox(ctx, t, "NEPTUNE", 330, 1380, { t0: q("neptune"), t1: T.dark });
  },
});
// 20 hours of nothing: only a few stars and the small moving light point; then Voyager's rim light
add({
  t0: T.dark,
  t1: T.s5,
  tin: "blur",
  draw(ctx, t) {
    const lt = t - T.dark;
    stars(ctx, t, { dim: 0.35, cam: { x: 0, y: lt * 25 } });
    hud(ctx, t);
    const hrs = lerp(4, 24, eio(P(t, T.dark + 0.2, T.found - T.dark + 0.3)));
    text(ctx, t, `${Math.round(hrs)} HOURS`, {
      t0: T.dark,
      t1: T.found + 0.05,
      st: "num",
      color: C.cyan,
      size: 100,
      y: 520,
      stagger: 0,
    });
    // the light point keeps travelling upward
    const py = lerp(1500, 1000, eio(P(t, T.dark, 2.4))),
      tr = [];
    for (let i = 10; i >= 0; i--) tr.push([540, py + i * 14]);
    if (t < T.found + 0.3) lightPt(ctx, 540, py, { trail: tr, a: 1 - P(t, T.found, 0.3) });
    text(ctx, t, "20 HOURS OF NOTHING", { t0: q("hours20"), t1: T.found, y: 1180, size: 54 });
    // Voyager appears out of the darkness
    const k = eo(P(t, T.found, 0.8));
    if (k > 0) {
      voyager(ctx, 470, 960 + Math.sin(lt * 0.6) * 5, 620, {
        a: k,
        dark: lerp(0.15, 0.85, k),
        shadow: true,
      });
      ctx.save();
      ctx.globalCompositeOperation = "lighter";
      const g = ctx.createRadialGradient(560, 900, 10, 560, 900, 380);
      g.addColorStop(0, `rgba(111,227,255,${0.18 * k})`);
      g.addColorStop(1, "rgba(111,227,255,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 400, W, 1100);
      ctx.restore();
      const b = eo(P(t, q("voyager_found") - 0.1, 0.45));
      brackets(ctx, 560, 950, 520, 480, b, C.white);
      text(ctx, t, "VOYAGER 1 · 24 HR", {
        t0: q("voyager_found"),
        t1: T.s5 + 0.1,
        st: "label",
        size: 30,
        color: C.white,
        y: 1280,
      });
    }
  },
});

/* ---- SCENE 5: the journey and the dot ---- */
const smoke = (() => {
  const r = rng(5),
    L = [];
  for (let i = 0; i < 22; i++)
    L.push({
      x: 60 + r() * 960,
      y: 1020 + r() * 260,
      s: 90 + r() * 160,
      v: 8 + r() * 22,
      a: 0.025 + r() * 0.035,
    });
  return L;
})();
add({
  t0: T.s5,
  t1: T.f1,
  v: "launch",
  vo: 0,
  tin: "push",
  draw(ctx, t, s) {
    stars(ctx, t);
    const img = vframe("launch", t - s.t0);
    if (img)
      card(ctx, t, img, {
        t0: s.t0,
        t1: s.t1,
        cy: 860,
        w: 860,
        credit: "NASA · 1977 launch film",
        push: 0.04,
      });
    ctx.save();
    ctx.globalCompositeOperation = "screen";
    for (const p of smoke) {
      const x = p.x + (t - s.t0) * p.v,
        y = p.y - (t - s.t0) * p.v * 0.6,
        g = ctx.createRadialGradient(x, y, 0, x, y, p.s);
      g.addColorStop(0, `rgba(255,236,210,${p.a})`);
      g.addColorStop(1, "rgba(255,236,210,0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(x, y, p.s, 0, 6.283);
      ctx.fill();
    }
    ctx.restore();
    text(ctx, t, "1977", { t0: q("y1977"), t1: T.f1 + 0.05, st: "num", y: 1350, sweep: true });
  },
});
add({
  t0: T.f1,
  t1: T.io,
  v: "f1",
  vo: 0,
  tin: "push",
  draw(ctx, t, s) {
    stars(ctx, t);
    const img = vframe("f1", t - s.t0);
    if (img) card(ctx, t, img, { t0: s.t0, t1: s.t1, cy: 860, w: 700, credit: NJ, push: 0.03 });
    lbox(ctx, t, "JUPITER · 1979", 540, 1330, { t0: q("jupiter"), t1: T.io });
  },
});
add({
  t0: T.io,
  t1: T.sat,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    let plume = null;
    card(ctx, t, IMG.p06, {
      t0: T.io,
      t1: T.sat,
      cy: 860,
      w: 860,
      credit: NJ,
      after: (c, g) => {
        plume = g.map(165, 205);
      },
    });
    if (plume)
      lbox(ctx, t, "VOLCANO ON IO", 500, 1290, {
        t0: T.io + 0.35,
        t1: T.sat,
        align: "left",
        lead: [540 + plume[0], 860 + plume[1]],
      });
  },
});
add({
  t0: T.sat,
  t1: T.gC,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    const thru = eio(P(t, T.rings - 0.3, 0.45));
    if (t < T.rings + 0.1)
      card(ctx, t, IMG.p07, {
        t0: T.sat,
        t1: T.rings,
        cy: 860,
        w: 760,
        credit: NJ,
        zoom: thru * 0.9,
        blur: thru * 8,
        alpha: 1 - P(t, T.rings - 0.05, 0.15),
      });
    if (t > T.rings - 0.15)
      card(ctx, t, IMG.p08, {
        t0: T.rings - 0.15,
        t1: T.gC,
        cy: 860,
        w: 860,
        credit: NJ,
        push: 0.08,
      });
    lbox(ctx, t, "SATURN · 1980", 540, 1440, { t0: q("saturn"), t1: T.gC });
  },
});
// graphic C: Voyager turns back, a dashed curved arrow sweeps towards a small Sun
add({
  t0: T.gC,
  t1: T.p09,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.gC;
    stars(ctx, t, { cam: { x: lt * 12, y: lt * 4 } });
    sun(ctx, 300, 1380, 8, 0.9);
    voyager(ctx, 700, 640, 420, { rot: -0.25 + 0.35 * eio(P(t, q("peeche"), 1.2)), shadow: true });
    const a = [700, 760],
      c = [880, 1300],
      b = [330, 1360],
      u = eio(P(t, q("peeche") - 0.1, 1.0));
    strokeQuad(ctx, a, c, b, 0, u, {
      color: "rgba(255,255,255,0.9)",
      w: 3,
      dash: [16, 12],
      dashOff: -lt * 60,
    });
    if (u > 0.03) arrowHead(ctx, quad(a, c, b, u), quad(a, c, b, u - 0.03), "#fff", 22);
    pill(ctx, t, "1990", { t0: q("y1990"), t1: T.p09 + 0.1, y: 960, size: 48, color: C.gold });
    notToScale(ctx);
  },
});
// p09 opens up to the full frame, no text at first. Earth sits at (687,593) in the picture.
const DOT = [687, 593];
add({
  t0: T.p09,
  t1: T.s6,
  tin: "fade",
  draw(ctx, t) {
    const img = IMG.p09,
      _lt = t - T.p09;
    ctx.fillStyle = C.bg;
    ctx.fillRect(0, 0, W, H);
    const z = (H / img.height) * (1.05 + 0.18 * eio(P(t, T.p09, T.s6 - T.p09)));
    // keep the dot at a fixed screen point while pushing in
    const sx = 600,
      sy = 900,
      ox = sx - DOT[0] * z,
      oy = sy - DOT[1] * z;
    ctx.drawImage(img, ox, oy, img.width * z, img.height * z);
    vignette(ctx, 0.4);
    const k = eio(P(t, q("chhota"), 0.8));
    if (k > 0) {
      ctx.save();
      ctx.strokeStyle = C.gold;
      ctx.lineWidth = 3;
      ctx.shadowColor = C.gold;
      ctx.shadowBlur = 12;
      ctx.beginPath();
      ctx.arc(sx, sy, 44, -Math.PI / 2, -Math.PI / 2 + 6.283 * k);
      ctx.stroke();
      ctx.restore();
    }
    text(ctx, t, "EARTH", {
      t0: q("earth_hai"),
      t1: T.s6,
      st: "label",
      size: 30,
      color: C.white,
      x: sx + 130,
      y: sy,
    });
    text(ctx, t, "ALL OF US.\nRIGHT HERE.", {
      t0: q("hum_sab"),
      t1: T.s6 + 0.05,
      y: 1250,
      size: 58,
    });
  },
});

/* ---- SCENE 6: the silence ---- */
add({
  t0: T.s6,
  t1: T.ai5,
  tin: "push",
  draw(ctx, t) {
    const _lt = t - T.s6;
    stars(ctx, t);
    voyager(ctx, 600, 520, 360, { shadow: true });
    wave(ctx, t, 1020, 1, { x0: 90, x1: 990 });
    pill(ctx, t, "14 NOVEMBER 2026", { t0: q("din4"), t1: T.ai5 + 0.05, y: 1260, size: 40 });
    text(ctx, t, "4 DAYS BEFORE THE RECORD", {
      t0: q("din4") + 0.2,
      t1: T.ai5 + 0.05,
      st: "label",
      y: 1360,
    });
  },
});
add({
  t0: T.ai5,
  t1: T.map,
  v: "ai5",
  vo: 0.3,
  tin: "push",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: 0.03 });
    vignette(ctx, 0.5);
    const d = 1 - eio(P(t, T.ai5 + 0.1, q("band") - T.ai5 + 0.1));
    wave(ctx, t, 1250, d, { a: 0.95 });
    text(ctx, t, "DATA LOST", {
      t0: q("band"),
      t1: q("band") + 1.0,
      st: "phrase",
      size: 64,
      color: C.red,
      y: 1110,
    });
  },
});
// map zoom: Earth -> Australia -> red pin at Canberra, then p10
add({
  t0: T.map,
  t1: T.p10,
  tin: "blur",
  draw(ctx, t) {
    const _lt = t - T.map;
    stars(ctx, t);
    const k1 = eio(P(t, T.map, 0.55));
    // Earth turned to Australia, growing until it dissolves into the relief map
    const er = lerp(330, 1400, k1);
    const au = IMG.map_au,
      a2 = P(t, T.map + 0.3, 0.3);
    if (a2 < 1) {
      ctx.save();
      ctx.globalAlpha = 1 - a2;
      earthAU(ctx, 540, 960 + er * 0.35 * k1, er);
      ctx.restore();
    }
    if (a2 > 0 && au) {
      // Canberra in map_au pixels
      const cb = [1740, 1343],
        z = lerp(1.0, 2.4, eio(P(t, T.map + 0.3, 0.8)));
      ctx.save();
      ctx.globalAlpha = a2;
      const sc = z * 0.85;
      ctx.drawImage(au, 540 - cb[0] * sc, 900 - cb[1] * sc, au.width * sc, au.height * sc);
      vignette(ctx, 0.6);
      ctx.restore();
      const pk = eo(P(t, T.map + 0.7, 0.35));
      if (pk > 0) {
        ctx.save();
        ctx.globalAlpha = pk;
        ctx.globalCompositeOperation = "lighter";
        const g = ctx.createRadialGradient(540, 900, 0, 540, 900, 60);
        g.addColorStop(0, "rgba(255,77,61,0.9)");
        g.addColorStop(1, "rgba(255,77,61,0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(540, 900, 60, 0, 6.283);
        ctx.fill();
        ctx.restore();
        ctx.save();
        ctx.globalAlpha = pk;
        ctx.fillStyle = C.red;
        ctx.beginPath();
        ctx.arc(540, 900 - (1 - pk) * 30, 12, 0, 6.283);
        ctx.fill();
        ctx.strokeStyle = "#fff";
        ctx.lineWidth = 3;
        ctx.stroke();
        ctx.restore();
      }
      lbox(ctx, t, "CANBERRA", 540, 820, { t0: T.map + 0.75, t1: T.p10 + 0.1 });
    }
    text(ctx, t, "SIGNAL: YES.\nDATA: NO.", { t0: q("khaali"), t1: T.s7, y: 1300, size: 58 });
  },
});
const _AUS = { lon: 140, lat: -28 };
function earthAU(ctx, x, y, r) {
  const img = IMG.eau;
  if (!img) return;
  const s = (r * 2) / 0.86;
  ctx.drawImage(img, x - s / 2, y - s / 2, s, s);
}
add({
  t0: T.p10,
  t1: T.s7,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    card(ctx, t, IMG.p10, { t0: T.p10, t1: T.s7, cy: 820, credit: NJ });
    text(ctx, t, "SIGNAL: YES.\nDATA: NO.", { t0: q("khaali"), t1: T.s7, y: 1300, size: 58 });
  },
});

/* ---- SCENE 7: two days for every try ---- */
add({
  t0: T.s7,
  t1: T.gE,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    let dish = null;
    card(ctx, t, IMG.p11, {
      t0: T.s7,
      t1: T.gE,
      cy: 860,
      credit: NJ,
      after: (c, g) => {
        dish = g.map(600, 420);
      },
    });
    if (dish) {
      const u = P(t, T.s7 + 0.4, 0.9);
      if (u > 0 && u < 1) {
        const x = 540 + dish[0] + 260 * eio(u),
          y = 860 + dish[1] - 560 * eio(u);
        const tr = [];
        for (let i = 8; i >= 0; i--) {
          const uu = eio(clamp(u - i * 0.03));
          tr.push([540 + dish[0] + 260 * uu, 860 + dish[1] - 560 * uu]);
        }
        lightPt(ctx, x, y, { trail: tr, a: 1 - P(t, T.gE - 0.2, 0.2) });
      }
    }
  },
});
add({
  t0: T.gE,
  t1: T.p13,
  tin: "push",
  draw(ctx, t) {
    const _lt = t - T.gE;
    stars(ctx, t);
    earth(ctx, t, 540, 2060, 470, { spin: 1 });
    voyager(ctx, 560, 300, 240);
    const A = [470, 1600],
      B = [520, 360],
      ca = [170, 980],
      cb = [870, 980];
    const u1 = eio(P(t, q("send1"), 0.6)),
      u2 = eio(P(t, q("reply1"), 0.6));
    strokeQuad(ctx, A, ca, B, 0, u1, { color: "rgba(111,227,255,0.95)", w: 3, glow: C.cyan });
    if (u1 > 0.03) arrowHead(ctx, quad(A, ca, B, u1), quad(A, ca, B, u1 - 0.03), C.cyan, 18);
    strokeQuad(ctx, [620, 380], cb, [610, 1600], 0, u2, {
      color: "rgba(255,185,56,0.95)",
      w: 3,
      glow: C.gold,
    });
    if (u2 > 0.03)
      arrowHead(
        ctx,
        quad([620, 380], cb, [610, 1600], u2),
        quad([620, 380], cb, [610, 1600], u2 - 0.03),
        C.gold,
        18,
      );
    text(ctx, t, "SEND · 1 DAY", {
      t0: q("send1"),
      t1: T.p13 + 0.05,
      st: "phrase",
      size: 46,
      color: C.cyan,
      y: 880,
    });
    text(ctx, t, "REPLY · 1 DAY", {
      t0: q("reply1"),
      t1: T.p13 + 0.05,
      st: "phrase",
      size: 46,
      color: C.gold,
      y: 1050,
    });
    notToScale(ctx);
  },
});
add({
  t0: T.p13,
  t1: T.s8,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    let reel = null;
    card(ctx, t, IMG.p13, {
      t0: T.p13,
      t1: T.s8,
      cy: 760,
      credit: NJ,
      after: (c, g) => {
        reel = g.map(330, 470);
      },
    });
    if (reel)
      lbox(ctx, t, "8-TRACK TAPE RECORDER", 540, 1180, {
        t0: T.p13 + 0.3,
        t1: T.s8,
        lead: [540 + reel[0], 760 + reel[1]],
      });
    if (t >= q("y49old")) {
      const v = counter(t, q("y49old"), 0.7, 0, 49, Math.round);
      text(ctx, t, `${v} YEARS OLD`, {
        t0: q("y49old"),
        t1: T.s8 + 0.05,
        st: "num",
        size: 100,
        y: 1340,
        stagger: 0,
        sweep: true,
      });
    }
  },
});

/* ---- SCENE 8: the rescue ---- */
const paper = (() => {
  const c = document.createElement("canvas");
  c.width = 420;
  c.height = 540;
  const x = c.getContext("2d");
  const r = rng(11);
  x.fillStyle = "#d9c9a3";
  x.fillRect(0, 0, 420, 540);
  for (let i = 0; i < 4000; i++) {
    x.fillStyle = `rgba(${90 + r() * 60},${70 + r() * 40},${40 + r() * 30},${r() * 0.08})`;
    x.fillRect(r() * 420, r() * 540, 2 + r() * 6, 2 + r() * 6);
  }
  const g = x.createRadialGradient(210, 270, 100, 210, 270, 380);
  g.addColorStop(0, "rgba(0,0,0,0)");
  g.addColorStop(1, "rgba(90,60,20,0.45)");
  x.fillStyle = g;
  x.fillRect(0, 0, 420, 540);
  // body kept blurred: soft grey bars only, never readable text
  x.filter = "blur(3px)";
  for (let i = 0; i < 14; i++) {
    x.fillStyle = "rgba(60,50,40,0.35)";
    x.fillRect(40, 110 + i * 28, 200 + r() * 140, 7);
  }
  return c;
})();
add({
  t0: T.s8,
  t1: T.reset,
  v: "ai6",
  vo: 0,
  tin: "push",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: 0.05 });
    const k = eio(P(t, q("y1981") - 0.1, 0.6));
    if (k > 0) {
      ctx.fillStyle = `rgba(3,5,10,${0.55 * k})`;
      ctx.fillRect(0, 0, W, H);
      const pos = [
        [300, 1000, -0.16, 0.6],
        [780, 1060, 0.14, 0.6],
        [540, 960, -0.03, 1],
      ];
      pos.forEach(([x, y, r, depth], i) => {
        const kk = eio(P(t, q("y1981") - 0.1 + i * 0.12, 0.7)),
          lit = i === 2 ? eo(P(t, q("records") - 0.1, 0.5)) : 0;
        ctx.save();
        ctx.translate(x + (1 - kk) * (i === 0 ? -500 : 500), y + (1 - kk) * 200);
        ctx.rotate(r);
        const sc = 0.8 + 0.25 * depth;
        ctx.scale(sc, sc);
        ctx.globalAlpha = kk;
        if (depth < 1) ctx.filter = "blur(4px) brightness(0.6)";
        ctx.shadowColor = lit > 0 ? `rgba(255,185,56,${0.8 * lit})` : "rgba(0,0,0,0.7)";
        ctx.shadowBlur = 50;
        ctx.drawImage(paper, -210, -270);
        ctx.shadowColor = "transparent";
        if (i === 2) {
          ctx.font = "700 84px Sora";
          ctx.textAlign = "center";
          ctx.fillStyle = `rgba(40,28,14,${0.9})`;
          ctx.fillText("1981", 0, -150);
        }
        ctx.restore();
      });
    }
    text(ctx, t, "1981 RECORDS", {
      t0: q("records"),
      t1: T.reset + 0.05,
      st: "phrase",
      size: 60,
      color: C.gold,
      y: 1420,
    });
  },
});
add({
  t0: T.reset,
  t1: T.days,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    const k = eio(P(t, T.reset + 0.1, 0.9)),
      turn = eo(P(t, T.reset + 1.0, 0.5));
    // a small chip, a thin ring closes around it, red -> gold
    ctx.save();
    ctx.translate(540, 860);
    ctx.fillStyle = "#11161f";
    ctx.strokeStyle = "rgba(255,255,255,0.6)";
    ctx.lineWidth = 2;
    rr(ctx, -110, -110, 220, 220, 24);
    ctx.fill();
    ctx.stroke();
    for (let i = 0; i < 6; i++) {
      ctx.fillStyle = "rgba(200,210,225,0.7)";
      for (const sgn of [-1, 1]) {
        ctx.fillRect(-90 + i * 34, sgn * 118 - 6, 14, 12);
        ctx.fillRect(sgn * 118 - 6, -90 + i * 34, 12, 14);
      }
    }
    const gg = ctx.createLinearGradient(-80, -80, 80, 80);
    gg.addColorStop(0, "#2a3446");
    gg.addColorStop(1, "#151b26");
    ctx.fillStyle = gg;
    rr(ctx, -70, -70, 140, 140, 12);
    ctx.fill();
    const col =
      turn > 0
        ? `rgb(${lerp(255, 255, turn)},${lerp(77, 185, turn)},${lerp(61, 56, turn)})`
        : C.red;
    ctx.strokeStyle = col;
    ctx.lineWidth = 5;
    ctx.shadowColor = col;
    ctx.shadowBlur = 24;
    ctx.beginPath();
    ctx.arc(0, 0, 230, -Math.PI / 2, -Math.PI / 2 + 6.283 * k);
    ctx.stroke();
    ctx.restore();
    text(ctx, t, "COMPUTER RESET", {
      t0: q("reset"),
      t1: T.days + 0.05,
      st: "phrase",
      size: 56,
      y: 1260,
    });
  },
});
add({
  t0: T.days,
  t1: T.alive,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    wave(ctx, t, 1250, 0, { a: 0.6, w: 2 });
    const v = counter(t, q("din24"), 1.6, 1, 24, Math.round);
    text(ctx, t, v < 24 ? `DAY ${v}` : "24 DAYS LATER", {
      t0: q("din24"),
      t1: T.alive + 0.05,
      st: "num",
      size: 100,
      y: 920,
      stagger: 0,
      sweep: v >= 24,
    });
  },
});
add({
  t0: T.alive,
  t1: T.s9,
  tin: "blur",
  draw(ctx, t) {
    stars(ctx, t);
    voyager(ctx, 610, 520, 340, { shadow: true });
    wave(ctx, t, 1250, eio(P(t, T.alive, 0.7)), { a: 1 });
    text(ctx, t, "VOYAGER IS\nTALKING AGAIN", {
      t0: q("haal") + 0.2,
      t1: T.s9 + 0.05,
      y: 960,
      size: 60,
    });
  },
});

/* ---- SCENE 9: the big scale. Two lanes, same distance: Voyager 49 years, light 1 day ---- */
add({
  t0: T.s9,
  t1: T.s10,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.s9;
    const zo = eio(P(t, q("star_system"), 2.4)); // zoom out until the lanes are one tiny dot
    stars(ctx, t, { zoom: 1 - 0.3 * zo, cam: { x: -lt * 5, y: 0 } });
    ctx.save();
    const s = lerp(1, 0.035, zo),
      ox = lerp(0, -240, zo),
      oy = lerp(0, 280, zo);
    ctx.translate(540 + ox, 960 + oy);
    ctx.scale(s, s);
    ctx.translate(-540, -960);
    const L0 = 150,
      L1 = 930,
      y1 = 820,
      y2 = 1110;
    const draw = eio(P(t, T.s9, 0.8));
    ctx.strokeStyle = "rgba(255,255,255,0.5)";
    ctx.lineWidth = 2 / Math.max(s, 0.08);
    ctx.setLineDash([12, 10]);
    ctx.beginPath();
    ctx.moveTo(L0, y1);
    ctx.lineTo(lerp(L0, L1, draw), y1);
    ctx.moveTo(L0, y2);
    ctx.lineTo(lerp(L0, L1, draw), y2);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = "rgba(255,255,255,0.9)";
    ctx.fillRect(L1, y1 - 70, 3 / Math.max(s, 0.08), y2 - y1 + 140);
    ctx.save();
    ctx.font = "500 22px Sora";
    ctx.letterSpacing = "4px";
    ctx.fillStyle = C.label;
    ctx.textAlign = "center";
    ctx.globalAlpha = draw * (1 - zo);
    ctx.fillText("SAME FINISH LINE", L1 - 10, y2 + 110);
    ctx.restore();
    earth(ctx, t, L0 - 40, 960, 70, { spin: 1 });
    // lane 1: Voyager, 49 years (slow); lane 2: light point, 1 day (fast) — both stop at the same finish line
    const u1 = eio(P(t, q("y49") - 0.1, 2.2)),
      u2 = eio(P(t, q("light_raasta"), 0.9));
    {
      const vx = lerp(L0 + 30, L1 - 40, u1);
      ctx.save();
      ctx.strokeStyle = C.gold;
      ctx.lineWidth = 4 / Math.max(s, 0.08);
      ctx.shadowColor = C.gold;
      ctx.shadowBlur = 10;
      ctx.beginPath();
      ctx.moveTo(L0, y1);
      ctx.lineTo(vx, y1);
      ctx.stroke();
      ctx.restore();
      voyager(ctx, vx, y1 - 25, 150);
    }
    if (u2 > 0) {
      ctx.save();
      ctx.strokeStyle = C.cyan;
      ctx.lineWidth = 4 / Math.max(s, 0.08);
      ctx.shadowColor = C.cyan;
      ctx.shadowBlur = 10;
      ctx.beginPath();
      ctx.moveTo(L0, y2);
      ctx.lineTo(lerp(L0, L1, u2), y2);
      ctx.stroke();
      ctx.restore();
    }
    if (u2 > 0) {
      const x = lerp(L0, L1, u2);
      const tr = [];
      for (let i = 10; i >= 0; i--)
        tr.push([lerp(L0, L1, eio(P(t - i * 0.025, q("light_raasta"), 0.9))), y2]);
      lightPt(ctx, x, y2, { trail: tr });
    }
    ctx.restore();
    const fade = 1 - zo;
    if (fade > 0.02) {
      ctx.save();
      ctx.globalAlpha = fade;
      text(ctx, t, "49 YEARS", {
        t0: q("y49"),
        t1: q("star_system"),
        st: "num",
        size: 92,
        y: 660,
        stagger: 0,
        sweep: true,
      });
      if (t >= q("k61")) {
        const v = counter(t, q("k61"), 0.9, 0, 61000, fmtInt);
        text(ctx, t, `${v} KM/H`, {
          t0: q("k61"),
          t1: q("light_raasta") - 0.1,
          st: "label",
          size: 34,
          color: C.white,
          y: 900,
          stagger: 0,
        });
      }
      text(ctx, t, "1 DAY", {
        t0: q("one_day"),
        t1: q("star_system"),
        st: "num2",
        size: 92,
        y: 1260,
        stagger: 0,
        sweep: true,
      });
      text(ctx, t, "SAME DISTANCE", {
        t0: q("one_day") + 0.3,
        t1: q("star_system"),
        st: "label",
        y: 1360,
      });
      ctx.restore();
    }
    // the nearest star system glows at the other end
    const sk = eo(P(t, q("star_system") + 0.6, 1.0));
    if (sk > 0) {
      const _fx = 300,
        _fy = 1240;
      const lx = 540 - 240 * zo + (L1 - 540) * s,
        ly = 960 + 280 * zo; // the finish line, now one tiny dot
      ctx.save();
      ctx.globalAlpha = sk;
      ctx.setLineDash([8, 12]);
      ctx.lineDashOffset = -t * 30;
      ctx.strokeStyle = "rgba(255,255,255,0.75)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(lx + 16, ly - 14);
      ctx.lineTo(805, 440);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.strokeStyle = "rgba(255,185,56,0.9)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(lx, ly, 18, 0, 6.283);
      ctx.stroke();
      ctx.restore();
      sun(ctx, 820, 420, 10, sk);
      lbox(ctx, t, "NEAREST STAR SYSTEM", 820, 520, {
        t0: q("star_system") + 0.75,
        t1: T.s10,
        align: "right",
      });
    }
    if (t >= q("k75")) {
      const v = counter(t, q("k75"), 1.0, 0, 75000, fmtInt);
      text(ctx, t, `≈ ${v} YEARS`, {
        t0: q("k75"),
        t1: T.s10 + 0.05,
        st: "num",
        size: 100,
        y: 930,
        stagger: 0,
        sweep: true,
      });
      text(ctx, t, "AT VOYAGER'S SPEED", {
        t0: q("k75") + 0.25,
        t1: T.s10 + 0.05,
        st: "label",
        y: 1040,
      });
    }
    notToScale(ctx);
  },
});

/* ---- SCENE 10: the Golden Record ---- */
add({
  t0: T.s10,
  t1: T.p14,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.s10;
    stars(ctx, t, { cam: { x: -lt * 16, y: lt * 5 } });
    const x = 470 + lt * 14,
      y = 760 - lt * 6;
    voyager(ctx, x, y, 520, { shadow: true });
    // a small light on the craft dims slowly
    const dim = 1 - eio(P(t, q("power") + 0.4, 2.4)) * 0.92;
    lightPt(ctx, x + 30, y + 60, { r: 4, a: dim });
    text(ctx, t, "ONE DAY,\nIT WILL GO SILENT", {
      t0: q("power"),
      t1: q("rukega") - 0.05,
      y: 1260,
      size: 56,
    });
    text(ctx, t, "BUT IT WON'T STOP", {
      t0: q("rukega"),
      t1: T.p14 + 0.05,
      y: 1260,
      size: 58,
      color: C.gold,
    });
  },
});
add({
  t0: T.p14,
  t1: T.p15,
  tin: "push",
  draw(ctx, t) {
    stars(ctx, t);
    card(ctx, t, IMG.p14, { t0: T.p14, t1: T.p15, cy: 880, credit: NJ });
  },
});
const DISC = { cx: 585, cy: 605, r: 575 }; // golden disc inside p15 crop (crop is 1160x1210 at 2x)
add({
  t0: T.p15,
  t1: T.s11,
  tin: "push",
  draw(ctx, t) {
    const lt = t - T.p15;
    stars(ctx, t);
    const into = eio(P(t, T.disc, 0.8)); // the card opens into the bare disc
    if (into < 1)
      card(ctx, t, IMG.p15, {
        t0: T.p15,
        t1: T.disc + 0.6,
        cy: 820,
        w: 760,
        credit: NJ,
        alpha: 1 - into,
      });
    if (into > 0) {
      const img = IMG.p15,
        r = 360,
        a = lt * 0.12;
      ctx.save();
      ctx.globalAlpha = into;
      ctx.translate(540, 780);
      ctx.rotate(a);
      ctx.beginPath();
      ctx.arc(0, 0, r, 0, 6.283);
      ctx.clip();
      const sc = r / (DISC.r * 0.98);
      ctx.drawImage(img, -DISC.cx * sc, -DISC.cy * sc, img.width * sc, img.height * sc);
      ctx.restore();
      // light slides across the gold
      ctx.save();
      ctx.globalAlpha = into;
      ctx.beginPath();
      ctx.arc(540, 780, r, 0, 6.283);
      ctx.clip();
      ctx.globalCompositeOperation = "lighter";
      const sx = 540 + Math.sin(lt * 0.9) * 300;
      const g = ctx.createLinearGradient(sx - 120, 400, sx + 120, 1160);
      g.addColorStop(0, "rgba(255,220,150,0)");
      g.addColorStop(0.5, "rgba(255,220,150,0.28)");
      g.addColorStop(1, "rgba(255,220,150,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 300, W, 1000);
      ctx.restore();
    }
    // thin gold sound waves spread from the disc
    const wk = P(t, q("india"), 0.3);
    if (wk > 0)
      for (let i = 0; i < 5; i++) {
        const ph = ((t - q("india")) * 0.55 + i / 5) % 1;
        ctx.save();
        ctx.strokeStyle = `rgba(255,185,56,${(1 - ph) * 0.55 * wk})`;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(540, lerp(820, 780, into), lerp(300, 380, into) + ph * 420, 0, 6.283);
        ctx.stroke();
        ctx.restore();
      }
    text(ctx, t, "A VOICE FROM INDIA", { t0: q("india"), t1: q("jaat") - 0.05, y: 1300, size: 56 });
    text(ctx, t, "KESARBAI KERKAR", {
      t0: q("kesarbai"),
      t1: q("jaat") - 0.05,
      st: "label",
      size: 30,
      color: C.gold,
      y: 1395,
    });
    // the song title gently changes into its meaning
    const ch = P(t, q("kahan_ja"), 0.5);
    text(ctx, t, "“JAAT KAHAN HO”", {
      t0: q("jaat"),
      t1: q("kahan_ja") + 0.3,
      y: 1330,
      size: 62,
      color: C.gold,
      alpha: 1 - ch,
    });
    text(ctx, t, "“WHERE ARE\nYOU GOING?”", {
      t0: q("kahan_ja"),
      t1: T.s11 + 0.05,
      y: 1330,
      size: 60,
    });
  },
});

/* ---- SCENE 11 + 12: the answer, the question, and the loop ---- */
add({
  t0: T.s11,
  t1: T.s12,
  v: "ai7",
  vo: 0.75,
  tin: "blur",
  draw(ctx, t, s) {
    video(ctx, t, s, { push: -0.04 });
    vignette(ctx, 0.5);
    text(ctx, t, "EVEN VOYAGER\nDOESN'T KNOW.", {
      t0: q("nahi_pata"),
      t1: T.s12 + 0.1,
      y: 1260,
      size: 58,
    });
  },
});
add({
  t0: T.s12,
  t1: T.end,
  tin: "blur",
  draw(ctx, t) {
    const lt = t - T.s12;
    stars(ctx, t, { cam: { x: -lt * 6, y: lt * 4 } });
    // a far, tiny Voyager point in the same sky
    lightPt(ctx, 760, 520, { r: 2.5, a: 0.7 });
    // message field with the blinking cursor from the first second
    const k = eo(P(t, T.s12, 0.45)),
      fly = P(t, T.end - 0.75, 0.75);
    const msg = "YOUR MESSAGE TO VOYAGER...",
      n = Math.floor(clamp((t - T.s12 - 0.15) / 1.1) * msg.length);
    ctx.save();
    ctx.globalAlpha = k * (1 - fly);
    rr(ctx, 120, 900, 840, 120, 26);
    ctx.fillStyle = "rgba(10,14,24,0.85)";
    ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.55)";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.font = "600 40px Sora";
    ctx.letterSpacing = "2px";
    ctx.fillStyle = "#fff";
    ctx.textBaseline = "middle";
    ctx.fillText(msg.slice(0, n), 160, 962);
    const cw = ctx.measureText(msg.slice(0, n)).width;
    ctx.restore();
    const cx = 168 + cw,
      blink = Math.floor(t * 2.2) % 2 === 0 || n < msg.length;
    if (fly <= 0) {
      if (blink) {
        ctx.save();
        ctx.globalAlpha = k;
        ctx.fillStyle = C.cyan;
        ctx.fillRect(cx, 930, 4, 64);
        ctx.restore();
      }
    } else {
      // the cursor turns into the cyan light point and flies up (loops into the opening shot)
      const y = lerp(962, -40, eio(fly)),
        tr = [];
      for (let i = 10; i >= 0; i--) tr.push([cx, lerp(962, -40, eio(clamp(fly - i * 0.03)))]);
      lightPt(ctx, cx, y, { trail: tr, r: 8 });
    }
    text(ctx, t, "COMMENT BELOW", {
      t0: q("comment"),
      t1: T.end - 0.7,
      st: "label",
      size: 30,
      color: C.white,
      y: 1110,
    });
    // small clean subscribe button tap
    const sb = P(t, q("comment") + 0.6, 0.35),
      tap = P(t, q("comment") + 1.05, 0.35);
    if (sb > 0 && fly < 1) {
      const a = eo(sb) * (1 - fly),
        press = 1 - 0.08 * Math.sin(Math.PI * tap);
      ctx.save();
      ctx.globalAlpha = a;
      ctx.translate(540, 1260);
      ctx.scale(press, press);
      rr(ctx, -150, -42, 300, 84, 42);
      ctx.fillStyle = tap > 0.5 ? "#2a2f3a" : "#e5322d";
      ctx.fill();
      ctx.font = "700 28px Sora";
      ctx.letterSpacing = "2px";
      ctx.fillStyle = "#fff";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(tap > 0.5 ? "SUBSCRIBED" : "SUBSCRIBE", 0, 2);
      if (tap > 0 && tap < 1) {
        ctx.strokeStyle = `rgba(255,255,255,${1 - tap})`;
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.arc(40, 10, 20 + tap * 60, 0, 6.283);
        ctx.stroke();
      }
      ctx.restore();
    }
  },
});

/* ---------- 'Hello' typing over the opening (spans ai1 -> ai2) ---------- */
function helloLayer(ctx, t) {
  const t0 = q("hello");
  if (t < t0 || t > T.gA + 0.1) return;
  const s = "Hello",
    n = Math.min(s.length, Math.floor((t - t0) / 0.07) + 1);
  const shrink = eio(P(t, 2.05, 0.4));
  const x = 540,
    y = 960;
  if (shrink < 1) {
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(1 - shrink, 1 - shrink);
    ctx.globalAlpha = 1 - shrink * 0.6;
    ctx.font = "600 68px Sora";
    ctx.letterSpacing = "2px";
    ctx.textBaseline = "middle";
    ctx.textAlign = "left";
    ctx.shadowColor = "rgba(0,0,0,0.85)";
    ctx.shadowBlur = 36;
    const full = ctx.measureText(s).width,
      tw = ctx.measureText(s.slice(0, n)).width;
    ctx.fillStyle = "#fff";
    ctx.fillText(s.slice(0, n), -full / 2, 0);
    if (Math.floor(t * 3) % 2 === 0 || t - t0 < 0.5) {
      ctx.shadowColor = "transparent";
      ctx.fillStyle = C.cyan;
      ctx.fillRect(-full / 2 + tw + 6, -36, 4, 72);
    }
    ctx.restore();
  }
  if (shrink > 0) {
    // the point of light rises with the beam
    const up = eio(P(t, 2.35, 0.3)),
      py = lerp(y, 520, up);
    lightPt(ctx, x, py, { r: 7, a: 1 - P(t, T.gA - 0.1, 0.2) });
  }
}

/* ======================= COMPOSITOR ======================= */
const SCENES = S;
const BUF = [0, 1].map(() => {
  const c = document.createElement("canvas");
  c.width = W;
  c.height = H;
  return c;
});
const TR = 0.32; // transition length
function drawScene(i, t, ctx) {
  const s = SCENES[i];
  ctx.save();
  ctx.clearRect(0, 0, W, H);
  s.draw(ctx, t, s);
  ctx.restore();
}
function compose(t) {
  let i = SCENES.findIndex((s) => t >= s.t0 && t < s.t1);
  if (i < 0) i = SCENES.length - 1;
  const cur = SCENES[i],
    nxt = SCENES[i + 1];
  X.save();
  X.fillStyle = C.bg;
  X.fillRect(0, 0, W, H);
  // transition into the next scene, centred on the boundary
  const half = TR / 2;
  let mode = null,
    u = 0,
    a = null,
    b = null;
  if (nxt && t > nxt.t0 - half && nxt.tin !== "cut") {
    mode = nxt.tin;
    u = (t - (nxt.t0 - half)) / TR;
    a = i;
    b = i + 1;
  } else if (i > 0 && t < cur.t0 + half && cur.tin !== "cut") {
    mode = cur.tin;
    u = (t - (cur.t0 - half)) / TR;
    a = i - 1;
    b = i;
  }
  if (!mode) {
    drawScene(i, t, X);
  } else {
    u = eio(clamp(u));
    drawScene(a, t, BUF[0].getContext("2d"));
    drawScene(b, t, BUF[1].getContext("2d"));
    if (mode === "push") {
      // push through the picture
      X.save();
      X.globalAlpha = 1;
      X.translate(W / 2, H / 2);
      const s1 = 1 + 0.12 * u;
      X.scale(s1, s1);
      X.translate(-W / 2, -H / 2);
      X.filter = `blur(${(u * 10).toFixed(1)}px)`;
      X.drawImage(BUF[0], 0, 0);
      X.restore();
      X.save();
      X.globalAlpha = u;
      X.translate(W / 2, H / 2);
      const s2 = 0.9 + 0.1 * u;
      X.scale(s2, s2);
      X.translate(-W / 2, -H / 2);
      X.filter = `blur(${((1 - u) * 10).toFixed(1)}px)`;
      X.drawImage(BUF[1], 0, 0);
      X.restore();
    } else {
      // soft depth blur / fade
      X.save();
      X.filter = mode === "blur" ? `blur(${(u * 12).toFixed(1)}px)` : "none";
      X.drawImage(BUF[0], 0, 0);
      X.restore();
      X.save();
      X.globalAlpha = u;
      X.filter = mode === "blur" ? `blur(${((1 - u) * 12).toFixed(1)}px)` : "none";
      X.drawImage(BUF[1], 0, 0);
      X.restore();
    }
  }
  X.restore();
  helloLayer(X, t);
  // channel mark: top left, for the whole video
  if (!window.NOMARK) {
    X.save();
    X.globalAlpha = 0.75;
    X.font = "600 28px Sora";
    X.letterSpacing = "1px";
    X.fillStyle = "#fff";
    X.textBaseline = "middle";
    X.shadowColor = "rgba(0,0,0,0.6)";
    X.shadowBlur = 10;
    X.fillText("Roy Tv 26", 90, 150);
    X.restore();
  }
}

/* ---------- entry points for the renderer ---------- */
window.ready = (async () => {
  const L = [];
  for (let i = 1; i <= 15; i++) {
    const n = "p" + String(i).padStart(2, "0");
    L.push(load(n, `assets/ph/${n}.jpg`));
  }
  for (let k = 0; k < 24; k++)
    L.push(load("e" + k, `assets/sprites/earth/e${String(k).padStart(2, "0")}.png`));
  L.push(
    load("voy", "assets/sprites/voyager.png"),
    load("map_au", "assets/sprites/map_au.jpg"),
    load("eau", "assets/sprites/earth_au.png"),
  );
  await Promise.all(L);
  await document.fonts.load("700 40px Sora");
  await document.fonts.load("600 40px Sora");
  await document.fonts.load("500 40px Sora");
  await document.fonts.load("400 40px Sora");
  return true;
})();
window.renderFrame = async (t) => {
  await window.ready;
  await needFrames(t);
  compose(t);
  return true;
};
window.T = T;
