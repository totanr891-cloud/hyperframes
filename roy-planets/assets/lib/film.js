/* Roy Tv 26 — "All planets fit between Earth and Moon". One seekable root timeline.
   Every time comes from window.CUE (generated from work/timeline.json). Deterministic. */
(function () {
  const C = window.CUE,
    TOTAL = window.TOTAL;
  const tl = gsap.timeline({ paused: true });
  const $ = (id) => document.getElementById(id);
  const NS = "http://www.w3.org/2000/svg";
  const div = (cls, parent, html, style) => {
    const e = document.createElement("div");
    if (cls) e.className = cls;
    if (html !== undefined) e.innerHTML = html;
    if (style) e.setAttribute("style", style);
    (parent || $("ovl")).appendChild(e);
    return e;
  };
  const svg = (tag, attrs, parent) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    (parent || $("ovlSvg")).appendChild(e);
    return e;
  };
  const rng = (seed) => {
    let a = seed >>> 0;
    return () => {
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  };
  const fmt = (n) => Math.round(n).toLocaleString("en-US");

  // per-frame draws run from the root timeline's onUpdate (after all tweens for this seek)
  const draws = [];
  tl.eventCallback("onUpdate", () => {
    const t = tl.time();
    for (const d of draws) d(t);
  });

  // ---------- text motion ----------
  const tin = (el, t, d) =>
    tl.fromTo(
      el,
      { opacity: 0, scale: 0.96, filter: "blur(12px)", y: 0 },
      { opacity: 1, scale: 1, filter: "blur(0px)", duration: d || 0.35, ease: "power2.out" },
      t,
    );
  const tout = (el, t) => tl.to(el, { opacity: 0, y: -10, duration: 0.25, ease: "power1.in" }, t);
  const sweep = (host, t) => {
    const s = div("sweep", host);
    tl.fromTo(s, { x: "-160%" }, { x: "360%", duration: 0.9, ease: "power2.inOut" }, t);
  };
  const counter = (el, from, to, t, dur, f) => {
    const p = { v: from };
    f = f || fmt;
    el.textContent = f(from);
    tl.fromTo(
      p,
      { v: from },
      { v: to, duration: dur, ease: "power3.out", onUpdate: () => (el.textContent = f(p.v)) },
      t,
    );
  };
  // kicker + big number block
  const kn = (y, kick, numCls) => {
    const b = div(
      "kn",
      null,
      `<div class="k">${kick}</div><div class="n ${numCls || ""}"><span></span></div>`,
      `top:${y}px`,
    );
    return {
      el: b,
      k: b.querySelector(".k"),
      n: b.querySelector(".n"),
      v: b.querySelector(".n span"),
    };
  };
  const plate = (y, h) => div("plate", null, "", `top:${y}px;height:${h}px`);
  const title = (y, words, under) => {
    const e = div(
      "title",
      null,
      words.map((w, i) => `<span class="w${i === under ? " u" : ""}">${w}</span>`).join(""),
      `top:${y}px`,
    );
    return e;
  };
  const titleIn = (e, t) => {
    tl.set(e, { opacity: 1 }, t);
    e.querySelectorAll(".w").forEach((w, i) =>
      tl.fromTo(
        w,
        { opacity: 0, scale: 0.96, filter: "blur(12px)" },
        { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.35, ease: "power2.out" },
        t + i * 0.12,
      ),
    );
  };
  const pill = (y, text, cls) => div("pill " + (cls || ""), null, text, `top:${y}px`);

  // ---------- media windows ----------
  // show a full-screen media layer t0..t1; fadeOut false = stay until the next layer has covered it
  const media = (id, t0, t1, o) => {
    o = o || {};
    const el = $(id);
    if (t0 <= 0) tl.set(el, { opacity: 1 }, 0);
    else
      tl.fromTo(
        el,
        { opacity: 0 },
        { opacity: 1, duration: o.inDur || 0.3, ease: "power1.inOut" },
        t0,
      );
    if (o.fadeOut === false) tl.set(el, { opacity: 0 }, t1 + 0.35);
    else tl.to(el, { opacity: 0, duration: 0.3, ease: "power1.inOut" }, t1 - 0.3);
    const kb = el.querySelector("img, video");
    if (kb && !o.noKB)
      tl.fromTo(
        kb,
        { scale: o.s0 || 1.0, y: 0 },
        { scale: o.s1 || 1.06, y: o.y1 || 0, duration: t1 - t0 + 0.35, ease: "none" },
        Math.max(0, t0),
      );
  };
  const credits = [];
  const credit = (text, t0, t1) => credits.push([t0, t1, text]);
  draws.push((t) => {
    const c = credits.find(([a, b]) => t >= a && t < b);
    const el = $("credit");
    el.textContent = c ? "Credit: " + c[2] : "";
    el.style.opacity = c ? String(Math.min(1, (t - c[0]) / 0.3, (c[1] - t) / 0.3)) : "0";
  });

  // ---------- star field (2 parallax layers + a few cross-glow stars) ----------
  (function stars() {
    const cv = $("stars"),
      ctx = cv.getContext("2d"),
      r = rng(2626);
    const mk = (n, speed, s0, s1) =>
      Array.from({ length: n }, () => ({
        x: r() * 1080,
        y: r() * 1920,
        s: s0 + r() * (s1 - s0),
        ph: r() * 6.28,
        w: 0.6 + r() * 1.8,
        blue: r() < 0.35,
        sp: speed,
      }));
    const L = [mk(520, 3, 0.5, 1.3), mk(150, 8, 1.0, 2.0)],
      big = mk(16, 5, 2.2, 3.2);
    draws.push((t) => {
      ctx.fillStyle = "#000";
      ctx.fillRect(0, 0, 1080, 1920);
      for (const layer of L)
        for (const s of layer) {
          const a = 0.6 + 0.4 * Math.sin(t * s.w + s.ph);
          const x = (s.x - t * s.sp + 1080 * 50) % 1080;
          ctx.fillStyle = s.blue ? `rgba(160,210,255,${a})` : `rgba(255,255,255,${a})`;
          ctx.beginPath();
          ctx.arc(x, s.y, s.s, 0, 6.283);
          ctx.fill();
        }
      for (const s of big) {
        const a = 0.6 + 0.4 * Math.sin(t * s.w + s.ph),
          x = (s.x - t * s.sp + 1080 * 50) % 1080;
        const g = ctx.createRadialGradient(x, s.y, 0, x, s.y, s.s * 5);
        g.addColorStop(0, `rgba(255,255,255,${a})`);
        g.addColorStop(1, "rgba(255,255,255,0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(x, s.y, s.s * 5, 0, 6.283);
        ctx.fill();
        ctx.strokeStyle = s.blue ? `rgba(170,215,255,${a * 0.7})` : `rgba(255,255,255,${a * 0.7})`;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(x - s.s * 7, s.y);
        ctx.lineTo(x + s.s * 7, s.y);
        ctx.moveTo(x, s.y - s.s * 7);
        ctx.lineTo(x, s.y + s.s * 7);
        ctx.stroke();
      }
    });
  })();

  // grain tile flicker
  draws.push((t) => {
    const f = Math.floor(t * 30),
      g = $("grain");
    g.style.backgroundImage = `url(assets/img/grain${f % 6}.png)`;
    g.style.backgroundPosition = `${(f * 97) % 256}px ${(f * 53) % 256}px`;
  });

  // =====================================================================
  // LINE-UP GEOMETRY (true scale: 397,392 km of gap = 1,560 px)
  // =====================================================================
  const K = 397392 / 1560,
    EY = 1740,
    PX = 470;
  const MOON_AVG = EY - 376292 / K,
    MOON_APO = EY - 397392 / K;
  const DATA = [
    ["mercury", 4879, "MERCURY", 4900, "0 0 10px 2px rgba(220,190,150,0.35)"],
    ["venus", 12104, "VENUS", 12100, "0 0 14px 4px rgba(255,235,170,0.45)"],
    ["mars", 6779, "MARS", 6800, "0 0 10px 2px rgba(255,150,110,0.35)"],
    ["jupiter", 142984, "JUPITER", 143000, "0 0 40px 8px rgba(255,210,160,0.22)"],
    ["saturn", 120536, "SATURN", 120500, ""],
    ["uranus", 51118, "URANUS", 51100, "0 0 24px 6px rgba(150,235,255,0.35)"],
    ["neptune", 49528, "NEPTUNE", 49500, "0 0 26px 6px rgba(70,120,255,0.5)"],
    ["pluto", 2377, "PLUTO", 2377, "0 0 6px 1px rgba(255,220,200,0.4)"],
  ];
  const P = {};
  let bottom = EY;
  const host = $("planets");
  DATA.forEach(([k, km, name, label, glow]) => {
    const d = km / K,
      top = bottom - d;
    const p = { k, km, name, label, d, r: d / 2, cy: bottom - d / 2, top, bottom };
    if (k === "saturn") {
      // body photo + drawn rings (back half behind, front half in front)
      const w = div("", host, "", "position:absolute;left:0;top:0;width:1080px;height:1920px");
      const rb = d / 2,
        cy = p.cy;
      const ringSvg = (front) => {
        const s = svg(
          "svg",
          {
            width: 1080,
            height: 1920,
            viewBox: "0 0 1080 1920",
            style: "position:absolute;left:0;top:0;overflow:visible",
          },
          w,
        );
        const cp = svg("clipPath", { id: "sc" + (front ? "f" : "b") }, s);
        svg(
          "rect",
          front
            ? { x: -400, y: cy, width: 1880, height: 800 }
            : { x: -400, y: cy - 800, width: 1880, height: 800 },
          cp,
        );
        const g = svg("g", { "clip-path": `url(#sc${front ? "f" : "b"})` }, s);
        const gg = svg("g", { transform: `translate(${PX} ${cy}) scale(1 0.21)` }, g);
        [
          [1.24, 1.53, "rgba(170,150,120,0.28)"],
          [1.53, 1.95, "rgba(226,204,165,0.9)"],
          [2.03, 2.27, "rgba(196,176,142,0.75)"],
        ].forEach(([a, b, col]) =>
          svg(
            "circle",
            {
              cx: 0,
              cy: 0,
              r: (rb * (a + b)) / 2,
              fill: "none",
              stroke: col,
              "stroke-width": rb * (b - a),
            },
            gg,
          ),
        );
        return s;
      };
      ringSvg(false);
      const img = document.createElement("img");
      img.src = "assets/cut/saturn_body.png";
      img.setAttribute(
        "style",
        `position:absolute;left:${PX - (d / 2) * 1.02}px;top:${cy - (d / 2) * 1.02}px;width:${d * 1.02}px;height:${d * 1.02}px`,
      );
      w.appendChild(img);
      ringSvg(true);
      p.el = w;
    } else {
      const w = div(
        "",
        host,
        `<img src="assets/cut/${k}.png" alt="" style="position:absolute;left:-2%;top:-2%;width:104%;height:104%">`,
        `position:absolute;left:${PX - d / 2}px;top:${top}px;width:${d}px;height:${d}px;border-radius:50%;box-shadow:${glow}`,
      );
      p.el = w;
    }
    tl.set(p.el, { opacity: 0 }, 0);
    P[k] = p;
    if (k !== "pluto") bottom = top;
  });
  // Pluto sits on Neptune's top
  (function () {
    const p = P.pluto,
      nt = P.neptune.top;
    p.bottom = nt;
    p.top = nt - p.d;
    p.cy = nt - p.r;
    p.el.style.top = p.top + "px";
  })();

  // Moon cap (R=600) — state drives its bottom edge; measuring line follows
  const moon = { b: MOON_AVG };
  const MR = 600;
  draws.push(() => {
    $("moonBox").style.top = moon.b - 2 * MR + "px";
    $("mLine").setAttribute("y2", String(Math.min(meas.y2, EY - (EY - moon.b) * meas.k)));
  });
  const meas = { k: 0, y2: 99999 };
  // ticks every 25,000 km
  for (let km = 25000; km < 397392; km += 25000) {
    const y = EY - km / K;
    svg(
      "line",
      {
        x1: 1000,
        x2: 1020,
        y1: y,
        y2: y,
        stroke: "rgba(255,255,255,0.55)",
        "stroke-width": 1.5,
        class: "tick",
        "data-y": y,
      },
      $("mTicks"),
    );
  }
  draws.push(() => {
    const top = EY - (EY - moon.b) * meas.k;
    $("mTicks")
      .querySelectorAll(".tick")
      .forEach((e) => e.setAttribute("opacity", +e.dataset.y >= top ? "1" : "0"));
  });

  // camera on the stage
  const cam = { s: 1, ox: 470, oy: 1740 };
  draws.push(() => {
    $("stage").style.transform =
      `translate(${cam.ox * (1 - cam.s)}px, ${cam.oy * (1 - cam.s)}px) scale(${cam.s})`;
  });
  const Z1 = { s: 1, ox: 470, oy: 1740 },
    Z3 = { s: 3, ox: 470, oy: 1740 },
    ZP = { s: 2.6, ox: 470, oy: 215 },
    ZT = { s: 2.2, ox: 470, oy: 240 };
  const scr = (x, y, c) => [c.ox + (x - c.ox) * c.s, c.oy + (y - c.oy) * c.s];

  // ---------- HUD ----------
  const hud = { n: 0, gap: 376300, fill: 0 };
  draws.push(() => {
    $("hudCount").textContent = `${Math.round(hud.n)}/7`;
    const g = Math.round(hud.gap / 100) * 100;
    const el = $("hudGap");
    el.textContent = (g < 0 ? "−" : "") + fmt(Math.abs(g)) + " km";
    el.style.color = g < 0 ? "#ff5a4e" : hud.fill > 1.5 ? "#7dffc3" : "#F2C14E";
    const f = Math.max(0, Math.min(1, (376300 - hud.gap) / 376300));
    $("miniFill").setAttribute("y2", String(132 - f * 104));
    $("miniFill").setAttribute("stroke", g < 0 ? "#ff5a4e" : "#F2C14E");
  });
  const hudSet = (t, n, gap) => {
    if (n !== null) tl.to(hud, { n, duration: 0.01 }, t);
    tl.to(hud, { gap, duration: 0.7, ease: "power3.out" }, t);
  };

  // ---------- arrival / brackets / labels ----------
  const bracket = (cx, cy, size, t, lockT, endT) => {
    const b = div("brk", null, "<i></i><i></i><i></i><i></i><b>TARGET</b>");
    b.style.left = cx - size / 2 + "px";
    b.style.top = cy - size / 2 + "px";
    b.style.width = size + "px";
    b.style.height = size + "px";
    tl.fromTo(
      b,
      { opacity: 0, scale: 1.7 },
      { opacity: 1, scale: 1, duration: Math.max(0.5, lockT - t), ease: "power3.out" },
      t,
    );
    tl.to(b, { opacity: 0, duration: 0.3 }, endT);
    draws.push((tt) => {
      const on = tt >= lockT;
      b.classList.toggle("locked", on);
      b.querySelector("b").textContent = on ? "LOCKED" : "TARGET";
    });
    return b;
  };
  const labels = {};
  const arrive = (k, t, dur, c, o) => {
    o = o || {};
    const p = P[k],
      lockT = t + dur;
    const [cx, cy] = scr(PX, p.cy, c);
    const rs = p.r * c.s;
    if (o.drop)
      tl.fromTo(
        p.el,
        { y: -320, x: 0, opacity: 0 },
        { y: 0, opacity: 1, duration: dur, ease: "power3.out" },
        t,
      );
    else
      tl.fromTo(
        p.el,
        { x: 900 / c.s, y: 0, opacity: 0 },
        { x: 0, opacity: 1, duration: dur, ease: o.heavy ? "power4.out" : "power3.out" },
        t,
      );
    // dashed motion trail (screen space)
    const tr = o.drop
      ? svg("line", { x1: cx, y1: cy - 330, x2: cx, y2: cy - 330, class: "dash", opacity: 0 })
      : svg("line", { x1: 1120, y1: cy, x2: 1120, y2: cy, class: "dash", opacity: 0 });
    tl.set(tr, { opacity: 0.8 }, t);
    tl.to(
      tr,
      o.drop
        ? { attr: { y2: cy - rs - 6 }, duration: dur, ease: "power3.out" }
        : { attr: { x2: cx + rs + 8 }, duration: dur, ease: o.heavy ? "power4.out" : "power3.out" },
      t,
    );
    tl.to(tr, { opacity: 0, duration: 0.5 }, lockT + 0.1);
    const size = Math.max(70, rs * 2 * 1.18 + 20);
    bracket(cx, cy, size, t + 0.1, lockT, lockT + 1.1);
    // label box (name at lock, number when spoken)
    const ly = o.ly !== undefined ? o.ly : cy;
    const box = div(
      "lbox" + (o.small ? " small" : ""),
      null,
      `<div class="nm">${p.name}</div><div class="sz">&nbsp;</div>`,
      `left:${o.lx || 770}px;top:${ly - 56}px`,
    );
    const lead = svg("line", {
      x1: cx + rs + 4,
      y1: cy,
      x2: (o.lx || 770) - 2,
      y2: ly,
      stroke: "rgba(255,255,255,0.7)",
      "stroke-width": 1.5,
      opacity: 0,
    });
    tin(box, lockT);
    tl.fromTo(lead, { opacity: 0 }, { opacity: 1, duration: 0.3 }, lockT);
    const sz = box.querySelector(".sz");
    const numT = Math.max(lockT + 0.05, o.numT);
    tl.set(sz, { opacity: 0 }, 0);
    tl.fromTo(sz, { opacity: 0 }, { opacity: 1, duration: 0.2 }, numT);
    const pc = { v: 0 };
    sz.textContent = " ";
    tl.fromTo(
      pc,
      { v: 0 },
      {
        v: p.label,
        duration: 0.6,
        ease: "power3.out",
        onUpdate: () => (sz.textContent = fmt(pc.v) + " km"),
      },
      numT,
    );
    labels[k] = { box, lead, lockT };
    return lockT;
  };
  const hideLabels = (keys, t0, t1, noRestore) => {
    const els = [];
    for (const k of keys) els.push(labels[k].box, labels[k].lead);
    if (!els.length) return;
    tl.to(els, { autoAlpha: 0, duration: 0.2 }, t0);
    if (!noRestore)
      tl.to(els, { autoAlpha: (i, e) => (e.dataset.dim ? 0.45 : 1), duration: 0.25 }, t1 - 0.1);
  };
  const labelOut = (k, t) => {
    tout(labels[k].box, t);
    tl.to(labels[k].lead, { opacity: 0, duration: 0.25 }, t);
  };
  const labelDim = (k, t) => {
    labels[k].box.dataset.dim = labels[k].lead.dataset.dim = "1";
    tl.to([labels[k].box, labels[k].lead], { opacity: 0.45, duration: 0.3 }, t);
  };

  // =====================================================================
  // PART 1 — HOOK
  // =====================================================================
  media("mAI1", 0, 3.6, { fadeOut: false, s1: 1.05 });
  media("mAI2", 3.6, 6.3, { fadeOut: false, s1: 1.05 });
  // dashed Earth→Moon line over AI1 (tracks the pull-back), then over AI2
  const l1 = svg("line", { x1: 558, y1: 933, x2: 558, y2: 933, class: "dash", opacity: 0 });
  tl.set(l1, { opacity: 1 }, 2.5);
  tl.to(l1, { attr: { x2: 792, y2: 627 }, duration: 0.6, ease: "power2.inOut" }, 2.5);
  tl.to(l1, { attr: { x1: 517, y1: 970, x2: 761, y2: 675 }, duration: 0.5, ease: "none" }, 3.1);
  tl.set(l1, { opacity: 0 }, 3.75);
  const l2 = svg("line", { x1: 345, y1: 960, x2: 345, y2: 960, class: "dash", opacity: 0 });
  tl.set(l2, { opacity: 1 }, 3.8);
  tl.to(l2, { attr: { x2: 790 }, duration: 0.5, ease: "power2.inOut" }, 3.8);
  tl.to(l2, { opacity: 0, duration: 0.3 }, 6.3);
  const h1 = kn(660, "EARTH → MOON");
  tin(h1.k, C.n384 - 0.3);
  tl.set(h1.el, { opacity: 1 }, C.n384 - 0.3);
  tl.set(h1.n, { opacity: 0 }, 0);
  tl.to(h1.n, { opacity: 1, duration: 0.2 }, C.n384);
  counter(h1.v, 0, 384400, C.n384, 1.1, (v) => fmt(v) + " km");
  sweep(h1.n, C.n384 + 1.2);
  tout(h1.el, 8.0);
  media("mGal", 6.25, 8.5, { s1: 1.1 });
  credit("NASA/JPL (Galileo)", 6.3, 8.4);

  // tease: Earth below, Moon above, dashed line, 7 silhouettes flash
  tl.fromTo("#tease", { opacity: 0, scale: 1 }, { opacity: 1, duration: 0.3 }, 8.2);
  $("tEarth").setAttribute("style", "left:40px;top:1600px;width:1000px;height:1000px");
  $("tMoon").setAttribute("style", "left:478px;top:196px;width:124px;height:124px");
  tl.fromTo(
    "#tLine",
    { attr: { y2: 1600 } },
    { attr: { y2: 318 }, duration: 0.8, ease: "power2.inOut" },
    8.5,
  );
  const tp = pill(800, "CAN ALL PLANETS FIT?");
  tin(tp, C.kya + 0.2);
  (function sil() {
    const gap = 1600 - 318,
      scale = (gap * 1.03) / 387928;
    let b = 1606;
    DATA.slice(0, 7).forEach(([, km], i) => {
      const d = km * scale;
      const s = div(
        "",
        $("tSil"),
        "",
        `position:absolute;left:${540 - d / 2}px;top:${b - d}px;width:${d}px;height:${d}px;border-radius:50%;background:radial-gradient(circle at 40% 35%, #9a9a9a, #4a4a4a);opacity:0`,
      );
      b -= d;
      tl.to(s, { opacity: 0.85, duration: 0.12 }, C.planets + i * 0.05);
      tl.to(s, { opacity: 0, duration: 0.2 }, C.planets + 0.75);
    });
  })();
  const yn = div("small-cyan", null, "YES / NO ?", "top:905px;color:#fff");
  tin(yn, C.comment);
  tout(yn, C.comment + 1.0);
  tout(tp, C.chalo);
  // zoom-through into the line-up
  tl.to(
    "#tease",
    {
      scale: 2.6,
      opacity: 0,
      filter: "blur(10px)",
      duration: 0.4,
      ease: "power2.in",
      transformOrigin: "540px 960px",
    },
    C.chalo,
  );
  tl.set(cam, { s: 0.82, ox: 540, oy: 960 }, C.chalo);
  tl.fromTo(
    "#stage",
    { opacity: 0 },
    { opacity: 1, duration: 0.4, ease: "power1.out" },
    C.chalo + 0.1,
  );
  tl.to(cam, { s: 1, duration: 0.5, ease: "power2.out" }, C.chalo + 0.1);
  tl.set(cam, { ox: 470, oy: 1740 }, C.chalo + 0.65);

  // =====================================================================
  // PART 2 — RULE + SMALL PLANETS
  // =====================================================================
  tl.fromTo(meas, { k: 0 }, { k: 1, duration: 1.6, ease: "power2.inOut" }, C.surface);
  tl.fromTo("#mLab", { opacity: 0 }, { opacity: 1, duration: 0.4 }, C.surface + 0.6);
  const h2 = kn(820, "AVERAGE GAP");
  tl.set(h2.el, { opacity: 1 }, C.avg);
  tin(h2.k, C.avg);
  tl.set(h2.n, { opacity: 0 }, 0);
  tl.to(h2.n, { opacity: 1, duration: 0.2 }, C.n376);
  counter(h2.v, 0, 376000, C.n376, 1.0, (v) => fmt(v) + " km");
  sweep(h2.n, C.n376 + 1.1);
  tout(h2.el, C.laate);
  tl.fromTo("#hud", { opacity: 0 }, { opacity: 1, duration: 0.4 }, C.n376);
  tl.to("#measure", { opacity: 0, duration: 0.3 }, C.laate);
  tl.to(cam, { s: 3, duration: 1.1, ease: "power2.inOut" }, C.laate + 0.05);

  arrive("mercury", C.mercury, 0.8, Z3, { numT: C.n4900, small: true, ly: 1590 });
  hudSet(C.mercury + 0.8, 1, 371400);
  media("mMerc", 26.0, 27.35, { s1: 1.08 });
  hideLabels(["mercury"], 26.0, 27.35);
  credit("NASA/JHUAPL/Carnegie Institution", 26.0, 27.3);
  const pm = kn(1520, "MERCURY");
  pm.v.textContent = "4,900 km";
  tl.fromTo(pm.el, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 26.05);
  tl.to(pm.el, { opacity: 0, duration: 0.25 }, 27.05);

  arrive("venus", C.venus, 0.8, Z3, { numT: C.n12100, small: true, ly: 1460 });
  hudSet(C.venus + 0.8, 2, 359300);
  media("mVen", 28.95, 30.4, { s1: 1.08 });
  hideLabels(["mercury", "venus"], 28.95, 30.4);
  credit("NASA/JPL-Caltech", 28.95, 30.35);
  const pv = kn(1520, "VENUS");
  pv.v.textContent = "12,100 km";
  tl.fromTo(pv.el, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 29.0);
  tl.to(pv.el, { opacity: 0, duration: 0.25 }, 30.1);

  arrive("mars", C.mars, 0.8, Z3, { numT: C.n6800, small: true, ly: 1330 });
  hudSet(C.mars + 0.8, 3, 352500);
  media("mMars", 32.0, 34.0, { s1: 1.08 });
  hideLabels(["mercury", "venus", "mars"], 32.0, 34.0, true);
  credit("NASA/ESA/STScI", 32.0, 33.95);
  const pa = kn(1520, "MARS");
  pa.v.textContent = "6,800 km";
  tl.fromTo(pa.el, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 32.05);
  tl.to(pa.el, { opacity: 0, duration: 0.25 }, 33.7);
  ["mercury", "venus", "mars"].forEach((k) => labelOut(k, 33.8));
  tl.to(cam, { s: 1, duration: 1.6, ease: "power2.inOut" }, 34.0);
  tl.to("#measure", { opacity: 1, duration: 0.4 }, 34.8);
  const only = div("small-cyan", null, "ONLY 6% FILLED", "top:1520px");
  tin(only, C.khaali);
  tout(only, 36.85);

  // =====================================================================
  // PART 3 — THE GIANTS
  // =====================================================================
  media("mAI3", 36.3, 38.45, { s1: 1.05 });
  const tg = title(400, ["THE", "GIANTS"], 1);
  titleIn(tg, 36.75);
  tout(tg, 39.7);
  arrive("jupiter", C.jupiter, 1.3, Z1, { heavy: true, numT: C.n143 });
  hudSet(C.jupiter + 1.3, 4, 209500);
  media("mAI4", 40.95, 42.65, { s1: 1.05 });
  arrive("saturn", C.saturn - 0.1, 1.0, Z1, { heavy: true, numT: C.n120 + 0.05, ly: 690 });
  labelDim("jupiter", C.saturn);
  hudSet(C.saturn + 0.9, 5, 89000);
  media("mAI5", 44.4, 46.2, { s1: 1.05 });
  arrive("uranus", C.uranus, 0.8, Z1, { numT: C.n51 });
  labelDim("saturn", C.uranus);
  hudSet(C.uranus + 0.8, 6, 37900);
  arrive("neptune", C.neptune, 0.8, Z1, { numT: C.n49, ly: 385 });
  labelDim("uranus", C.neptune);
  hudSet(C.neptune + 0.8, 7, -11600);
  media("mGrid", 51.6, 53.3, { noKB: true });
  hideLabels(["jupiter", "saturn", "uranus", "neptune"], 51.6, 53.3);
  $("mGrid")
    .querySelectorAll(".cell img")
    .forEach((im) =>
      tl.fromTo(im, { scale: 1.0 }, { scale: 1.07, duration: 2.0, ease: "none" }, 51.6),
    );
  credit("NASA/JPL-Caltech/SwRI/MSSS/K. Gill · NASA/JPL-Caltech/SSI", 51.6, 53.25);
  // all seven bracket + total
  const all = div(
    "brk",
    null,
    "<i></i><i></i><i></i><i></i><b>ALL 7 PLANETS</b>",
    `left:150px;top:${P.neptune.top - 14}px;width:640px;height:${EY - P.neptune.top + 28}px`,
  );
  tl.fromTo(
    all,
    { opacity: 0, scale: 1.08 },
    { opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" },
    C.total,
  );
  tl.to(all, { opacity: 0, duration: 0.3 }, 57.6);
  const pl1 = plate(880, 230);
  tl.to(pl1, { opacity: 1, duration: 0.3 }, C.total);
  tl.to(pl1, { opacity: 0, duration: 0.3 }, 57.6);
  const h3 = kn(910, "ALL 7 PLANETS");
  tl.set(h3.el, { opacity: 1 }, C.total);
  tin(h3.k, C.total);
  tl.set(h3.n, { opacity: 0 }, 0);
  tl.to(h3.n, { opacity: 1, duration: 0.2 }, C.n388);
  counter(h3.v, 0, 388000, C.n388, 1.0, (v) => fmt(v) + " km");
  sweep(h3.n, C.n388 + 1.1);
  tout(h3.el, 57.5);
  ["jupiter", "saturn", "uranus", "neptune"].forEach((k) => labelOut(k, 57.6));

  // =====================================================================
  // PART 4 — THE TWIST
  // =====================================================================
  const ov = $("overlapRed"),
    nep = P.neptune;
  ov.setAttribute(
    "style",
    `left:${PX - nep.r}px;top:${nep.top}px;width:${nep.d}px;height:${nep.d}px;clip-path:inset(0 0 ${nep.d - (MOON_AVG - nep.top)}px 0)`,
  );
  tl.to(cam, { s: ZT.s, ox: ZT.ox, oy: ZT.oy, duration: 1.0, ease: "power2.inOut" }, C.ruko);
  tl.set(cam, { ox: ZT.ox, oy: ZT.oy }, C.ruko);
  tl.fromTo(
    ov,
    { opacity: 0 },
    { opacity: 0.95, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" },
    C.ruko + 0.9,
  );
  tl.fromTo(
    ov,
    { opacity: 0 },
    { opacity: 0.95, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" },
    C.ruko + 1.7,
  );
  tl.to(ov, { opacity: 0.7, duration: 0.3 }, C.ruko + 2.5);
  const over = pill(560, "OVER BY ~12,000 km", "red");
  tin(over, C.n12000);
  tout(over, 63.4);
  tl.to(cam, { s: 1, duration: 0.8, ease: "power2.inOut" }, 63.4);
  const pl2 = plate(930, 140);
  tl.to(pl2, { opacity: 1, duration: 0.3 }, C.internet);
  tl.to(pl2, { opacity: 0, duration: 0.25 }, 66.2);
  const myth = pill(960, "MYTH: ALWAYS FITS ✗");
  tin(myth, C.internet);
  tout(myth, 66.2);
  tl.to("#stage", { opacity: 0, duration: 0.3 }, 66.35);
  tl.to("#hud", { opacity: 0.5, duration: 0.3 }, 66.35);
  // DSCOVR real footage (2.85 s)
  tl.fromTo("#mDsc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 66.4);
  tl.fromTo("#mDsc .rframe", { scale: 0.96 }, { scale: 1.02, duration: 2.75, ease: "none" }, 66.4);
  tl.to("#mDsc", { opacity: 0, duration: 0.3 }, 68.83);
  credit("NASA/NOAA (DSCOVR EPIC)", 66.4, 69.1);

  // orbit diagram
  const ob = { cx: 314, rx: 290, ry: 290, th: Math.PI * 0.72, grow: 0 };
  const EX = 314,
    EYO = 980;
  $("oEarth").setAttribute(
    "style",
    `left:${EX - 115}px;top:${EYO - 115}px;width:230px;height:230px`,
  );
  draws.push(() => {
    $("oRing").setAttribute("cx", ob.cx);
    $("oRing").setAttribute("rx", ob.rx);
    $("oRing").setAttribute("ry", ob.ry);
    const mx = ob.cx + ob.rx * Math.cos(ob.th),
      my = EYO + ob.ry * Math.sin(ob.th);
    $("oMoon").setAttribute("style", `left:${mx - 34}px;top:${my - 34}px;width:68px;height:68px`);
    $("oOut").setAttribute("transform", `translate(${mx - 960} ${my - 980})`);
    $("oOutHead").setAttribute("transform", `translate(${mx - 960} ${my - 980})`);
  });
  tl.fromTo(
    "#orbitL",
    { opacity: 0, scale: 1.15 },
    { opacity: 1, scale: 1, duration: 0.45, ease: "power2.out", transformOrigin: "540px 980px" },
    69.0,
  );
  const ts = title(330, ["THE", "SECRET"], 1);
  titleIn(ts, 69.05);
  tout(ts, 73.3);
  tl.to(ob, { th: Math.PI, duration: 1.6, ease: "sine.inOut" }, 69.0);
  tl.to(ob, { cx: 540, rx: 400, duration: 0.9, ease: "power2.inOut" }, C.oval - 0.2);
  tin($("oPeri"), 70.75);
  $("oPeri").style.left = "40px";
  $("oPeri").style.top = "1110px";
  const om = pill(1360, "ONCE EVERY MONTH", "cyan");
  tin(om, C.mahine);
  tout(om, 73.4);
  // dashed arrow along the lower half, perigee -> apogee
  (function () {
    const pts = [];
    for (let i = 0; i <= 60; i++) {
      const a = Math.PI * (1 - i / 60);
      pts.push([540 + 400 * Math.cos(a), EYO + 330 * Math.sin(a) + 40]);
    }
    // lower half: angle from PI down to 0 through +y (sin positive) -> use a = PI + ... flip
    const low = pts.map(([x, y]) => [x, 2 * EYO - (y - 40) + 40]);
    const d = "M " + low.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join(" L ");
    $("oArrow").setAttribute("d", d);
    const defs = svg("defs", {}, $("oArrow").parentNode);
    const mask = svg("mask", { id: "oMask" }, defs);
    const mp = svg(
      "path",
      {
        d,
        fill: "none",
        stroke: "#fff",
        "stroke-width": 12,
        "stroke-dasharray": 2000,
        "stroke-dashoffset": 2000,
      },
      mask,
    );
    $("oArrow").setAttribute("mask", "url(#oMask)");
    const [ex, ey] = low[low.length - 1];
    $("oHead").setAttribute(
      "d",
      `M ${ex - 14} ${ey + 6} L ${ex + 4} ${ey - 16} L ${ex + 14} ${ey + 8} Z`,
    );
    tl.set("#oArrow", { opacity: 1 }, C.door);
    tl.to(mp, { attr: { "stroke-dashoffset": 0 }, duration: 1.4, ease: "power2.inOut" }, C.door);
    tl.to("#oHead", { opacity: 1, duration: 0.2 }, C.door + 1.3);
    tl.to(["#oArrow", "#oHead"], { opacity: 0, duration: 0.3 }, 77.3);
  })();
  tl.to(ob, { th: Math.PI * 2, duration: 2.0, ease: "sine.inOut" }, C.door);
  $("oApo").style.left = "660px";
  $("oApo").style.top = "1110px";
  tin($("oApo"), C.n405 - 0.3);
  (function () {
    const sz = $("oApo").querySelector(".sz"),
      p = { v: 0 };
    tl.fromTo(
      p,
      { v: 363000 },
      {
        v: 405500,
        duration: 1.0,
        ease: "power3.out",
        onUpdate: () => (sz.textContent = "~" + fmt(p.v) + " km"),
      },
      C.n405,
    );
  })();
  tout($("oPeri"), 77.3);
  tout($("oApo"), 77.3);
  tl.to("#orbitL", { opacity: 0, duration: 0.35 }, C.usdin - 0.2);

  // =====================================================================
  // PART 5 — THE PAYOFF
  // =====================================================================
  tl.to("#stage", { opacity: 1, duration: 0.4 }, C.usdin - 0.2);
  tl.to("#hud", { opacity: 1, duration: 0.4 }, C.usdin - 0.2);
  tl.to(moon, { b: MOON_APO, duration: 1.3, ease: "power2.inOut" }, C.n397);
  const upA = svg("line", { x1: 120, y1: 440, x2: 120, y2: 440, class: "dash", opacity: 0 });
  const upH = svg("path", { d: "M 106 326 L 120 300 L 134 326 Z", fill: "#fff", opacity: 0 });
  tl.set(upA, { opacity: 1 }, C.n397);
  tl.to(upA, { attr: { y2: 322 }, duration: 1.1, ease: "power2.inOut" }, C.n397);
  tl.to(upH, { opacity: 1, duration: 0.2 }, C.n397 + 1.0);
  const apo = div("lbox gold small", null, '<div class="nm">APOGEE</div>', "left:60px;top:460px");
  tin(apo, C.n397 + 0.2);
  tl.to([upA, upH], { opacity: 0, duration: 0.3 }, 85.9);
  tout(apo, 85.9);
  const pl3 = plate(880, 230);
  tl.to(pl3, { opacity: 1, duration: 0.3 }, C.n397);
  tl.to(pl3, { opacity: 0, duration: 0.3 }, 84.3);
  const h4 = kn(910, "FARTHEST-DAY GAP");
  tl.set(h4.el, { opacity: 1 }, C.n397 - 0.2);
  tin(h4.k, C.n397 - 0.2);
  tl.set(h4.n, { opacity: 0 }, 0);
  tl.to(h4.n, { opacity: 1, duration: 0.2 }, C.n397);
  counter(h4.v, 376000, 397000, C.n397, 1.1, (v) => fmt(v) + " km");
  tout(h4.el, 82.2);
  tl.to(hud, { gap: 9500, duration: 1.1, ease: "power3.out" }, C.n397 + 0.2);
  tl.to(hud, { fill: 2, duration: 0.01 }, C.n397 + 0.6);
  tl.to(ov, { opacity: 0, duration: 0.8 }, C.n397 + 0.6);
  const h5 = kn(910, "RESULT");
  h5.v.textContent = "ALL 7 FIT ✓";
  tl.set(h5.el, { opacity: 1 }, C.fit2);
  tin(h5.k, C.fit2);
  tin(h5.n, C.fit2 + 0.1);
  sweep(h5.n, C.fit2 + 0.5);
  tout(h5.el, 84.2);
  media("mAI7", 84.5, 86.3, { s1: 1.05 });
  tl.set(cam, { s: ZP.s, ox: ZP.ox, oy: ZP.oy }, 85.9);
  arrive("pluto", C.pluto, 0.7, ZP, { drop: true, numT: C.pluto + 0.75, ly: 430, small: true });
  tl.to(hud, { gap: 7100, duration: 0.7, ease: "power3.out" }, C.pluto + 0.7);
  media("mConj", 87.5, 89.75, { s1: 1.1 });
  credit("NASA/JPL (Galileo)", 87.5, 89.7);
  labelOut("pluto", 87.6);
  tl.set(cam, { s: 1, ox: 470, oy: 1740 }, 88.2);
  // light travels Earth -> Moon in exactly 1.3 s
  const ld = { y: EY };
  draws.push(() => {
    $("lightDot").setAttribute("cy", ld.y);
  });
  tl.set("#lightDot", { opacity: 1 }, C.n13 - 0.05);
  tl.fromTo(ld, { y: EY }, { y: MOON_APO, duration: 1.3, ease: "none" }, C.n13);
  tl.to("#lightDot", { opacity: 0, duration: 0.3 }, C.n13 + 1.35);
  $("lightDot").setAttribute(
    "style",
    "filter: drop-shadow(0 0 10px #7fd8ff) drop-shadow(0 0 22px #7fd8ff)",
  );
  const pl4 = plate(880, 230);
  tl.to(pl4, { opacity: 1, duration: 0.3 }, C.light + 0.6);
  tl.to(pl4, { opacity: 0, duration: 0.3 }, 93.25);
  const h6 = kn(910, "LIGHT TRAVEL TIME", "cyan");
  tl.set(h6.el, { opacity: 1 }, C.light + 0.6);
  tin(h6.k, C.light + 0.6);
  tl.set(h6.n, { opacity: 0 }, 0);
  tl.to(h6.n, { opacity: 1, duration: 0.2 }, C.n13);
  counter(h6.v, 0, 1.3, C.n13, 0.8, (v) => v.toFixed(1) + " SECONDS");
  tout(h6.el, 93.2);
  // Artemis I real footage (2.6 s) + Apollo 3 days
  tl.fromTo("#mArt", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 93.4);
  tl.fromTo("#mArt .rframe", { scale: 0.97 }, { scale: 1.02, duration: 2.6, ease: "none" }, 93.4);
  tl.set("#mArt", { opacity: 0 }, 96.3);
  credit("NASA (Artemis I)", 93.4, 96.0);
  const pl5 = plate(1300, 230);
  tl.to(pl5, { opacity: 1, duration: 0.3 }, C.apollo);
  tl.to(pl5, { opacity: 0, duration: 0.25 }, 95.8);
  const h7 = kn(1330, "APOLLO TRIP");
  tl.set(h7.el, { opacity: 1 }, C.apollo);
  tin(h7.k, C.apollo);
  tl.set(h7.n, { opacity: 0 }, 0);
  tl.to(h7.n, { opacity: 1, duration: 0.2 }, C.n3din);
  counter(h7.v, 0, 3, C.n3din, 0.6, (v) => Math.round(v) + " DAYS");
  tout(h7.el, 95.8);
  tl.to("#hud", { opacity: 0, duration: 0.3 }, 95.7);
  tl.to("#stage", { opacity: 0, duration: 0.01 }, 96.2);
  $("mRise").querySelector("img").style.objectFit = "cover";
  $("mRise").querySelector("img").style.objectPosition = "56% 50%";
  media("mRise", 95.95, 97.5, { s0: 1.0, s1: 1.08 });
  credit("NASA (Apollo 8)", 96.0, 97.45);

  // =====================================================================
  // PART 6 — ENDING + CTA
  // =====================================================================
  tl.set(ob, { cx: 540, rx: 400, ry: 330, th: 0 }, 97.0);
  tl.fromTo("#orbitL", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 97.3);
  tl.to(ob, { rx: 440, ry: 360, duration: 3.6, ease: "sine.inOut" }, 97.6);
  tl.fromTo(["#oOut", "#oOutHead"], { opacity: 0 }, { opacity: 1, duration: 0.3 }, C.n38 - 0.3);
  const h8 = kn(1400, "MOON DRIFTS AWAY");
  tl.set(h8.el, { opacity: 1 }, C.n38 - 0.4);
  tin(h8.k, C.n38 - 0.4);
  tl.set(h8.n, { opacity: 0 }, 0);
  tl.to(h8.n, { opacity: 1, duration: 0.2 }, C.n38);
  counter(h8.v, 0, 3.8, C.n38, 0.8, (v) => v.toFixed(1) + " cm / YEAR");
  sweep(h8.n, C.n38 + 0.9);
  tout(h8.el, 100.9);
  media("mAI6", 101.1, 103.45, { fadeOut: false, s1: 1.06 });
  tl.set("#orbitL", { opacity: 0 }, 101.5);
  media("mAI8", 103.3, 107.35, { fadeOut: false, s1: 1.06, y1: -30 });
  tl.fromTo("#mEnd", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 107.15);
  tl.fromTo(
    "#endStill",
    { scale: 1.06, y: -30 },
    { scale: 1.09, y: -40, duration: 2.3, ease: "none" },
    107.15,
  );
  const g1 = pill(1240, "WAS YOUR GUESS RIGHT?");
  tin(g1, C.guess);
  tout(g1, C.kaunsa - 0.1);
  const g2 = pill(1240, "COMMENT ↓");
  tin(g2, C.kaunsa + 0.1);
  const sb = div("sub-btn", null, "SUBSCRIBE", "top:1370px");
  tl.fromTo(
    sb,
    { opacity: 0, scale: 0.94 },
    { opacity: 1, scale: 1, duration: 0.35, ease: "power2.out" },
    C.kaunsa + 0.5,
  );
  const tClick = C.comment2 - 0.2;
  tl.to(sb, { scale: 0.94, duration: 0.08, yoyo: true, repeat: 1 }, tClick);
  draws.push((t) => {
    const on = t >= tClick + 0.08;
    sb.textContent = on ? "✓ SUBSCRIBED" : "SUBSCRIBE";
    sb.style.background = on ? "#5d5d5d" : "#e62117";
  });
  tl.fromTo(
    "#fadeout",
    { opacity: 0 },
    { opacity: 1, duration: 0.7, ease: "power1.in" },
    TOTAL - 0.75,
  );

  tl.set({}, {}, TOTAL);
  for (const d of draws) d(0);
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
})();
