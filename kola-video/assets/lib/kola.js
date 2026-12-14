/* Fact TR — Kola film shared components. Deterministic: everything is a function of timeline time. */
(function () {
  const K = (window.KOLA = window.KOLA || {});
  const NS = "http://www.w3.org/2000/svg";

  // ---- cues (generated from the transcript into cues.js as window.KOLA_CUES) ----
  K.scene = function (id) {
    const all = window.KOLA_CUES || { scenes: {} };
    const s = all.scenes[id] || { start: 0, dur: 5, cues: {} };
    return {
      dur: s.dur,
      // local time of a named cue (absolute transcript time minus scene start)
      c(name, fallback) {
        const v = s.cues[name];
        return v === undefined ? (fallback === undefined ? 0 : fallback) : v;
      },
    };
  };

  // ---- seeded PRNG ----
  K.rng = function (seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  };

  // ---- text in / out ----
  // kind: "blur" (blur-to-sharp fade-up with tracking tighten) | "wipe" (left-to-right mask)
  K.textIn = function (tl, el, t, kind, dur) {
    kind = kind || "blur";
    dur = dur || 0.7;
    if (kind === "wipe") {
      tl.fromTo(
        el,
        { clipPath: "inset(-20% 100% -20% 0%)", opacity: 1 },
        { clipPath: "inset(-20% 0% -20% 0%)", duration: dur, ease: "power3.inOut" },
        t,
      );
      tl.fromTo(
        el,
        { letterSpacing: "0.16em" },
        { letterSpacing: "0.08em", duration: dur + 0.3, ease: "expo.out" },
        t,
      );
    } else {
      tl.fromTo(
        el,
        { opacity: 0, filter: "blur(14px)", y: 14 },
        { opacity: 1, filter: "blur(0px)", y: 0, duration: dur, ease: "expo.out" },
        t,
      );
    }
  };
  K.textOut = function (tl, el, t, dur) {
    tl.to(el, { opacity: 0, filter: "blur(10px)", duration: dur || 0.35, ease: "power2.in" }, t);
  };
  K.fadeIn = function (tl, el, t, dur) {
    tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: dur || 0.6, ease: "power2.inOut" }, t);
  };
  K.fadeOut = function (tl, el, t, dur) {
    tl.to(el, { opacity: 0, duration: dur || 0.5, ease: "power2.inOut" }, t);
  };

  // Ken Burns on a wrapper: scale 1.00 -> 1.08 plus a slight drift.
  K.kenBurns = function (tl, el, t, dur, o) {
    o = o || {};
    tl.fromTo(
      el,
      { scale: o.s0 || 1.0, x: o.x0 || 0, y: o.y0 || 0 },
      {
        scale: o.s1 || 1.08,
        x: o.x1 === undefined ? -20 : o.x1,
        y: o.y1 === undefined ? -8 : o.y1,
        duration: dur,
        ease: "sine.inOut",
      },
      t,
    );
  };

  // number counter
  K.fmt = function (n) {
    return Math.round(n).toLocaleString("en-US");
  };
  K.counter = function (tl, el, from, to, t, dur, fmt, ease) {
    const p = { v: from };
    fmt = fmt || K.fmt;
    el.textContent = fmt(from);
    tl.fromTo(
      p,
      { v: from },
      {
        v: to,
        duration: dur,
        ease: ease || "power3.inOut",
        onUpdate: () => {
          el.textContent = fmt(p.v);
        },
      },
      t,
    );
  };

  // drive a draw(t) function for the whole scene, linear local time
  K.drive = function (tl, dur, draw) {
    // draws run from the timeline's own onUpdate, i.e. AFTER every child tween has rendered
    // for this seek, so canvases never read state from the previous frame.
    draw(0);
    if (!tl.__kdraws) {
      tl.__kdraws = [];
      tl.eventCallback("onUpdate", () => {
        const t = tl.time();
        for (const d of tl.__kdraws) d.fn(Math.min(t, d.dur));
      });
    }
    tl.__kdraws.push({ fn: draw, dur });
    tl.set({}, {}, dur);
  };

  // ---- floating dust particles on a canvas ----
  // o: {count, color:[r,g,b], rise: px/s (positive = up), drift, size:[min,max], seed, alpha}
  K.particles = function (canvas, o) {
    o = o || {};
    const W = (canvas.width = 1920),
      H = (canvas.height = 1080);
    const ctx = canvas.getContext("2d");
    const r = K.rng(o.seed || 7);
    const n = o.count || 70;
    const c = o.color || [255, 255, 255];
    const sz = o.size || [1, 3.2];
    const ps = [];
    for (let i = 0; i < n; i++) {
      ps.push({
        x: r() * W,
        y: r() * H,
        s: sz[0] + r() * (sz[1] - sz[0]),
        v: (0.4 + r()) * (o.rise === undefined ? 18 : o.rise),
        d: (r() - 0.5) * (o.drift || 14),
        ph: r() * 6.28,
        a: 0.25 + r() * 0.75,
      });
    }
    return function draw(t) {
      ctx.clearRect(0, 0, W, H);
      for (const p of ps) {
        let x = (p.x + p.d * t + Math.sin(t * 0.6 + p.ph) * 12) % W;
        if (x < 0) x += W;
        let y = (p.y - p.v * t) % H;
        if (y < 0) y += H;
        const tw = 0.6 + 0.4 * Math.sin(t * 1.3 + p.ph * 3);
        const al = (o.alpha || 0.7) * p.a * tw;
        const g = ctx.createRadialGradient(x, y, 0, x, y, p.s * 3);
        g.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},${al})`);
        g.addColorStop(1, `rgba(${c[0]},${c[1]},${c[2]},0)`);
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(x, y, p.s * 3, 0, 6.283);
        ctx.fill();
      }
    };
  };

  // falling snow (for cold scenes)
  K.snow = function (canvas, o) {
    o = o || {};
    return K.particles(canvas, {
      count: o.count || 120,
      color: [235, 245, 255],
      rise: -(o.fall || 60),
      drift: 40,
      size: [0.8, 2.6],
      seed: o.seed || 11,
      alpha: o.alpha || 0.6,
    });
  };

  // ---- SVG helpers ----
  K.svg = function (tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };

  // ---- DepthColumn: tall cross-section on the left ----
  // container: absolutely positioned div. o: {maxKm (12 default), x, top, height, width}
  K.depthColumn = function (host, o) {
    o = o || {};
    const maxKm = o.maxKm || 12.5;
    const X = o.x || 300,
      TOP = o.top || 150,
      HGT = o.height || 840,
      WID = o.width || 250;
    const svg = K.svg(
      "svg",
      {
        width: 1920,
        height: 1080,
        viewBox: "0 0 1920 1080",
        style: "position:absolute;left:0;top:0;overflow:visible",
      },
      host,
    );
    const defs = K.svg("defs", {}, svg);
    const uid = "dc" + Math.floor(K.rng(o.seed || 3)() * 1e6);
    // rock gradient: granite grey -> metamorphic dark -> deep heat red-orange
    const lg = K.svg("linearGradient", { id: uid + "g", x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    [
      ["0", "#7d8490"],
      ["0.22", "#5d636d"],
      ["0.45", "#3d3a3f"],
      ["0.68", "#3a2a26"],
      ["0.86", "#6b2a16"],
      ["1", "#c2461b"],
    ].forEach(([off, col]) => K.svg("stop", { offset: off, "stop-color": col }, lg));
    // texture pattern (speckles + strata)
    const pat = K.svg(
      "pattern",
      { id: uid + "p", width: 60, height: 40, patternUnits: "userSpaceOnUse" },
      defs,
    );
    const rr = K.rng(91);
    for (let i = 0; i < 26; i++)
      K.svg(
        "circle",
        {
          cx: rr() * 60,
          cy: rr() * 40,
          r: 0.6 + rr() * 1.6,
          fill: rr() > 0.5 ? "rgba(255,255,255,0.10)" : "rgba(0,0,0,0.28)",
        },
        pat,
      );
    K.svg(
      "path",
      {
        d: "M0 22 Q15 18 30 23 T60 21",
        stroke: "rgba(0,0,0,0.25)",
        "stroke-width": 1.2,
        fill: "none",
      },
      pat,
    );
    const glow = K.svg(
      "filter",
      { id: uid + "f", filterUnits: "userSpaceOnUse", x: 0, y: 0, width: 1920, height: 1080 },
      defs,
    );
    K.svg("feGaussianBlur", { stdDeviation: 6, result: "b" }, glow);
    const m = K.svg("feMerge", {}, glow);
    K.svg("feMergeNode", { in: "b" }, m);
    K.svg("feMergeNode", { in: "SourceGraphic" }, m);

    const g = K.svg("g", {}, svg);
    // soft shadow body
    K.svg(
      "rect",
      { x: X - 8, y: TOP - 8, width: WID + 16, height: HGT + 16, rx: 18, fill: "rgba(0,0,0,0.45)" },
      g,
    );
    const body = K.svg(
      "rect",
      { x: X, y: TOP, width: WID, height: HGT, rx: 12, fill: `url(#${uid}g)` },
      g,
    );
    K.svg("rect", { x: X, y: TOP, width: WID, height: HGT, rx: 12, fill: `url(#${uid}p)` }, g);
    // inner heat glow at bottom
    const heat = K.svg(
      "rect",
      {
        x: X,
        y: TOP + HGT * 0.72,
        width: WID,
        height: HGT * 0.28,
        rx: 12,
        fill: "rgba(255,110,40,0.0)",
      },
      g,
    );
    // edge highlight
    K.svg(
      "rect",
      {
        x: X,
        y: TOP,
        width: WID,
        height: HGT,
        rx: 12,
        fill: "none",
        stroke: "rgba(255,255,255,0.18)",
        "stroke-width": 1.5,
      },
      g,
    );
    // green surface line
    K.svg(
      "line",
      {
        x1: X - 30,
        y1: TOP,
        x2: X + WID + 30,
        y2: TOP,
        stroke: "#58d36a",
        "stroke-width": 4,
        filter: `url(#${uid}f)`,
      },
      g,
    );
    const yFor = (km) => TOP + (km / maxKm) * HGT;
    // ticks
    const ticks = K.svg("g", {}, g);
    for (let km = 0; km <= Math.floor(maxKm); km += o.tickStep || 2) {
      const y = yFor(km);
      K.svg(
        "line",
        {
          x1: X + WID + 10,
          y1: y,
          x2: X + WID + 34,
          y2: y,
          stroke: "rgba(255,255,255,0.7)",
          "stroke-width": 2,
        },
        ticks,
      );
      const tx = K.svg(
        "text",
        {
          x: X + WID + 44,
          y: y + 11,
          fill: "#c9d3df",
          "font-family": "Barlow Condensed",
          "font-weight": 600,
          "font-size": 30,
          "letter-spacing": 1,
        },
        ticks,
      );
      tx.textContent = km + " km";
    }
    // borehole line (drawn as the dot descends)
    const cx = X + WID / 2;
    const hole = K.svg(
      "line",
      {
        x1: cx,
        y1: TOP,
        x2: cx,
        y2: TOP,
        stroke: "#fff",
        "stroke-width": 3.5,
        "stroke-linecap": "round",
        filter: `url(#${uid}f)`,
      },
      g,
    );
    // moving arrows group
    const arrows = K.svg("g", { opacity: 0 }, g);
    for (let i = 0; i < 4; i++)
      K.svg(
        "path",
        {
          d: `M${cx - 14} ${-12} L${cx} ${4} L${cx + 14} ${-12}`,
          stroke: "rgba(255,255,255,0.8)",
          "stroke-width": 3,
          fill: "none",
        },
        arrows,
      );
    // dot + label pill
    const dot = K.svg("circle", { cx, cy: TOP, r: 11, fill: "#fff", filter: `url(#${uid}f)` }, g);
    const lab = K.svg("g", { opacity: 0 }, g);
    const lr = K.svg(
      "rect",
      { x: X - 210, y: TOP - 26, width: 180, height: 52, rx: 26, fill: "#fff" },
      lab,
    );
    const lt = K.svg(
      "text",
      {
        x: X - 120,
        y: TOP + 11,
        fill: "#0b1220",
        "font-family": "Barlow Condensed",
        "font-weight": 700,
        "font-size": 32,
        "text-anchor": "middle",
      },
      lab,
    );
    lt.textContent = "0 m";

    const state = { km: 0 };
    function apply() {
      const y = yFor(state.km);
      dot.setAttribute("cy", y);
      hole.setAttribute("y2", y);
      lr.setAttribute("y", y - 26);
      lt.setAttribute("y", y + 11);
      lt.textContent = K.fmt(state.km * 1000) + " m";
      const kids = arrows.children;
      for (let i = 0; i < kids.length; i++) {
        const span = Math.max(1, y - TOP);
        const ay = TOP + ((state.km * 60 + (i * span) / 4) % span);
        kids[i].setAttribute("transform", `translate(0 ${ay})`);
      }
    }
    apply();
    return {
      svg,
      g,
      yFor,
      cx,
      X,
      TOP,
      HGT,
      WID,
      dot,
      hole,
      label: lab,
      labelText: lt,
      arrows,
      heat,
      body,
      defs,
      uid,
      state,
      set(km) {
        state.km = km;
        apply();
      },
      // tween the dot to a depth (km)
      goTo(tl, km, t, dur, ease) {
        tl.to(state, { km, duration: dur, ease: ease || "power2.inOut", onUpdate: apply }, t);
      },
      showLabel(tl, t) {
        tl.fromTo(lab, { opacity: 0 }, { opacity: 1, duration: 0.4 }, t);
      },
      showArrows(tl, t, t2) {
        tl.fromTo(arrows, { opacity: 0 }, { opacity: 0.9, duration: 0.4 }, t);
        if (t2) tl.to(arrows, { opacity: 0, duration: 0.4 }, t2);
      },
      // horizontal marker line at a depth, returns element
      marker(km, color, dashed, labelText, side) {
        const y = yFor(km);
        const mg = K.svg("g", { opacity: 0 }, g);
        K.svg(
          "line",
          {
            x1: X - 20,
            y1: y,
            x2: X + WID + 20,
            y2: y,
            stroke: color,
            "stroke-width": 3,
            "stroke-dasharray": dashed ? "14 10" : "none",
            filter: `url(#${uid}f)`,
          },
          mg,
        );
        if (labelText) {
          const t = K.svg(
            "text",
            {
              x: side === "left" ? X - 30 : X + WID + 150,
              y: y + 12,
              fill: color,
              "font-family": "Barlow Condensed",
              "font-weight": 700,
              "font-size": 36,
              "letter-spacing": 2,
              "text-anchor": side === "left" ? "end" : "start",
            },
            mg,
          );
          t.textContent = labelText;
        }
        return mg;
      },
      band(km0, km1, fill) {
        return K.svg(
          "rect",
          { x: X, y: yFor(km0), width: WID, height: yFor(km1) - yFor(km0), fill, opacity: 0 },
          g,
        );
      },
    };
  };

  // ---- vertical capsule gauge ----
  // o: {x, y, w, h, from:[r,g,b] color css strings, label}
  K.gauge = function (host, o) {
    const X = o.x,
      Y = o.y,
      W = o.w || 110,
      H = o.h || 620;
    const svg = K.svg(
      "svg",
      {
        width: 1920,
        height: 1080,
        viewBox: "0 0 1920 1080",
        style: "position:absolute;left:0;top:0;overflow:visible",
      },
      host,
    );
    const defs = K.svg("defs", {}, svg);
    const id = "gg" + Math.floor(X * 7 + Y);
    const lg = K.svg("linearGradient", { id: id + "g", x1: 0, y1: 1, x2: 0, y2: 0 }, defs);
    (
      o.stops || [
        ["0", "#ffd84a"],
        ["0.55", "#ff7a2f"],
        ["1", "#e8452c"],
      ]
    ).forEach(([a, b]) => K.svg("stop", { offset: a, "stop-color": b }, lg));
    const cp = K.svg("clipPath", { id: id + "c" }, defs);
    K.svg("rect", { x: X, y: Y, width: W, height: H, rx: W / 2 }, cp);
    const fl = K.svg(
      "filter",
      { id: id + "f", x: "-50%", y: "-50%", width: "200%", height: "200%" },
      defs,
    );
    K.svg("feGaussianBlur", { stdDeviation: 10 }, fl);
    K.svg(
      "rect",
      {
        x: X,
        y: Y,
        width: W,
        height: H,
        rx: W / 2,
        fill: "rgba(255,255,255,0.05)",
        stroke: "rgba(255,255,255,0.35)",
        "stroke-width": 2,
      },
      svg,
    );
    const glow = K.svg(
      "rect",
      {
        x: X,
        y: Y + H,
        width: W,
        height: 0,
        rx: W / 2,
        fill: `url(#${id}g)`,
        filter: `url(#${id}f)`,
        opacity: 0.55,
      },
      svg,
    );
    const fill = K.svg(
      "rect",
      { x: X, y: Y + H, width: W, height: 0, fill: `url(#${id}g)`, "clip-path": `url(#${id}c)` },
      svg,
    );
    K.svg(
      "rect",
      {
        x: X + W * 0.18,
        y: Y + 16,
        width: W * 0.14,
        height: H - 32,
        rx: W * 0.07,
        fill: "rgba(255,255,255,0.10)",
      },
      svg,
    );
    const st = { v: 0 };
    function apply() {
      const h = H * st.v;
      fill.setAttribute("y", Y + H - h);
      fill.setAttribute("height", h);
      glow.setAttribute("y", Y + H - h);
      glow.setAttribute("height", h);
    }
    apply();
    return {
      svg,
      X,
      Y,
      W,
      H,
      state: st,
      yAt(v) {
        return Y + H - H * v;
      },
      fillTo(tl, v, t, dur, ease, onUpdate) {
        tl.to(
          st,
          {
            v,
            duration: dur,
            ease: ease || "power2.inOut",
            onUpdate: () => {
              apply();
              if (onUpdate) onUpdate(st.v);
            },
          },
          t,
        );
      },
    };
  };
})();

/* scene entrance: crossfade over the previous scene (hosts overlap by 0.45 s) */
(function () {
  const K = window.KOLA;
  K.enter = function (tl, el) {
    tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.inOut" }, 0);
  };
  // show a full-frame layer (photo/video wrapper) at t with a soft dissolve, optional blur-zoom
  K.show = function (tl, el, t, o) {
    o = o || {};
    if (o.zoom)
      tl.fromTo(
        el,
        { opacity: 0, scale: 1.08, filter: "blur(16px)" },
        { opacity: 1, scale: 1, filter: "blur(0px)", duration: o.dur || 0.6, ease: "power3.out" },
        t,
      );
    else
      tl.fromTo(
        el,
        { opacity: 0 },
        { opacity: 1, duration: o.dur || 0.5, ease: "power1.inOut" },
        t,
      );
  };
  K.hide = function (tl, el, t, d) {
    tl.to(el, { opacity: 0, duration: d || 0.45, ease: "power1.inOut" }, t);
  };
  // photo frame entrance: rise + blur clear, then a light sweep
  K.frameIn = function (tl, frame, t, sweep) {
    tl.fromTo(
      frame,
      { opacity: 0, y: 40, scale: 0.96, filter: "blur(10px)" },
      { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.8, ease: "expo.out" },
      t,
    );
    if (sweep)
      tl.fromTo(sweep, { x: "-120%" }, { x: "420%", duration: 1.6, ease: "power2.inOut" }, t + 0.5);
  };
  // question mini-reveal: push-in + glow
  K.question = function (tl, el, t, hold) {
    tl.fromTo(
      el,
      { opacity: 0, scale: 0.94, filter: "blur(18px)" },
      { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.7, ease: "expo.out" },
      t,
    );
    tl.to(el, { scale: 1.04, duration: hold || 2, ease: "none" }, t + 0.7);
  };
})();
