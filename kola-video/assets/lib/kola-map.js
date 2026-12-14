/* Fact TR — MapZoom (2D globe -> region -> site) built on d3-geo + world-atlas. Deterministic. */
(function () {
  const K = (window.KOLA = window.KOLA || {});
  const USSR = [
    "643",
    "804",
    "112",
    "498",
    "233",
    "428",
    "440",
    "268",
    "051",
    "031",
    "398",
    "860",
    "795",
    "417",
    "762",
  ];

  K.map = function (host, o) {
    o = o || {};
    const W = 1920,
      H = 1080;
    const w110 = window.KOLA_WORLD_110m,
      w50 = window.KOLA_WORLD_50m;
    const _c110 = topojson.feature(w110, w110.objects.countries).features;
    const c50 = topojson.feature(w50, w50.objects.countries).features;
    const land50 = topojson.feature(w50, w50.objects.land);
    const land110 = topojson.feature(w110, w110.objects.land);
    const borders50 = topojson.mesh(w50, w50.objects.countries, (a, b) => a !== b);
    const borders110 = topojson.mesh(w110, w110.objects.countries, (a, b) => a !== b);
    const nr50 = topojson.mesh(
      w50,
      w50.objects.countries,
      (a, b) => (a.id === "578" && b.id === "643") || (a.id === "643" && b.id === "578"),
    );

    const svg = K.svg(
      "svg",
      { width: W, height: H, viewBox: `0 0 ${W} ${H}`, style: "position:absolute;left:0;top:0" },
      host,
    );
    const defs = K.svg("defs", {}, svg);
    const rg = K.svg("radialGradient", { id: "mp-ocean", cx: "40%", cy: "35%", r: "75%" }, defs);
    K.svg("stop", { offset: "0", "stop-color": "#123052" }, rg);
    K.svg("stop", { offset: "0.7", "stop-color": "#0a1a30" }, rg);
    K.svg("stop", { offset: "1", "stop-color": "#050c18" }, rg);
    const lgd = K.svg("linearGradient", { id: "mp-land", x1: 0, y1: 0, x2: 0.4, y2: 1 }, defs);
    K.svg("stop", { offset: "0", "stop-color": "#4c5a52" }, lgd);
    K.svg("stop", { offset: "0.5", "stop-color": "#36433e" }, lgd);
    K.svg("stop", { offset: "1", "stop-color": "#262f2e" }, lgd);
    const relief = K.svg(
      "filter",
      { id: "mp-relief", filterUnits: "userSpaceOnUse", x: 0, y: 0, width: W, height: H },
      defs,
    );
    K.svg(
      "feTurbulence",
      { type: "fractalNoise", baseFrequency: "0.012", numOctaves: 4, seed: 4, result: "n" },
      relief,
    );
    K.svg(
      "feDiffuseLighting",
      { in: "n", "surface-scale": 4, "lighting-color": "#ffffff", result: "l" },
      relief,
    ).appendChild(
      (function () {
        const d = document.createElementNS("http://www.w3.org/2000/svg", "feDistantLight");
        d.setAttribute("azimuth", 225);
        d.setAttribute("elevation", 45);
        return d;
      })(),
    );
    K.svg("feComposite", { in: "l", in2: "SourceGraphic", operator: "in", result: "lc" }, relief);
    K.svg("feBlend", { in: "SourceGraphic", in2: "lc", mode: "multiply" }, relief);
    const glow = K.svg(
      "filter",
      { id: "mp-glow", filterUnits: "userSpaceOnUse", x: 0, y: 0, width: W, height: H },
      defs,
    );
    K.svg("feGaussianBlur", { stdDeviation: 5, result: "b" }, glow);
    const mg = K.svg("feMerge", {}, glow);
    K.svg("feMergeNode", { in: "b" }, mg);
    K.svg("feMergeNode", { in: "SourceGraphic" }, mg);
    const atm = K.svg("radialGradient", { id: "mp-atm", cx: "50%", cy: "50%", r: "50%" }, defs);
    K.svg("stop", { offset: "0.86", "stop-color": "rgba(95,211,243,0)" }, atm);
    K.svg("stop", { offset: "0.94", "stop-color": "rgba(95,211,243,0.35)" }, atm);
    K.svg("stop", { offset: "1", "stop-color": "rgba(95,211,243,0)" }, atm);

    const gAtm = K.svg("circle", { fill: "url(#mp-atm)" }, svg);
    const gSphere = K.svg("path", { fill: "url(#mp-ocean)" }, svg);
    const gGrat = K.svg(
      "path",
      { fill: "none", stroke: "rgba(140,190,230,0.10)", "stroke-width": 1 },
      svg,
    );
    const gLand = K.svg("path", { fill: "url(#mp-land)", filter: "url(#mp-relief)" }, svg);
    const gUssr = K.svg("g", { opacity: 0 }, svg);
    const gBord = K.svg(
      "path",
      { fill: "none", stroke: "rgba(235,240,245,0.38)", "stroke-width": 1.2 },
      svg,
    );
    const gArctic = K.svg(
      "path",
      {
        fill: "none",
        stroke: "#8fe3ff",
        "stroke-width": 3,
        "stroke-dasharray": "14 10",
        filter: "url(#mp-glow)",
        opacity: 0,
      },
      svg,
    );
    const gNor = K.svg(
      "path",
      { fill: "none", stroke: "#ffd23d", "stroke-width": 4, filter: "url(#mp-glow)", opacity: 0 },
      svg,
    );
    const gLabels = K.svg("g", {}, svg);
    const gPin = K.svg("g", { opacity: 0 }, svg);

    // USSR republic paths
    const ussrFeat = c50.filter((f) => USSR.indexOf(f.id) >= 0);
    const ussrPaths = ussrFeat.map((_f) =>
      K.svg(
        "path",
        {
          fill: "rgba(242,179,61,0.55)",
          stroke: "#fff",
          "stroke-width": 0,
          "stroke-linejoin": "round",
        },
        gUssr,
      ),
    );

    const proj = d3.geoOrthographic().clipAngle(90).precision(0.4);
    const path = d3.geoPath(proj);
    const grat = d3.geoGraticule10();
    const arctic = {
      type: "LineString",
      coordinates: d3.range(-180, 181, 2).map((lon) => [lon, 66.56]),
    };

    const labels = (o.labels || []).map((L) => {
      const g = K.svg("g", { opacity: 0 }, gLabels);
      const tx = K.svg(
        "text",
        {
          "font-family": "Barlow Condensed",
          "font-weight": 700,
          "font-size": L.size || 30,
          "letter-spacing": 2,
          fill: "#0b0f16",
          "text-anchor": "middle",
        },
        g,
      );
      tx.textContent = L.text;
      const rect = K.svg("rect", { fill: "#fff", rx: 4 }, g);
      g.insertBefore(rect, tx);
      return {
        L,
        g,
        tx,
        rect,
        w: L.text.length * (L.size || 30) * 0.55 + 24,
        h: (L.size || 30) + 14,
      };
    });

    // pin
    const PIN = o.pin || [30.608, 69.396];
    const ring = K.svg(
      "circle",
      { r: 26, fill: "none", stroke: "#ff4b3a", "stroke-width": 3, filter: "url(#mp-glow)" },
      gPin,
    );
    const pinG = K.svg("g", {}, gPin);
    const pinDrop = K.svg("g", {}, pinG);
    K.svg(
      "path",
      {
        d: "M0 0 C -14 -22 -22 -34 -22 -46 A 22 22 0 1 1 22 -46 C 22 -34 14 -22 0 0 Z",
        fill: "#e8302a",
        stroke: "#fff",
        "stroke-width": 2.5,
        filter: "url(#mp-glow)",
      },
      pinDrop,
    );
    K.svg("circle", { cx: 0, cy: -46, r: 8, fill: "#fff" }, pinDrop);
    K.svg("ellipse", { cx: -7, cy: -56, rx: 6, ry: 4, fill: "rgba(255,255,255,0.55)" }, pinDrop);

    const st = {
      lon: o.lon || 10,
      lat: o.lat || 30,
      scale: o.scale || 420,
      cx: W / 2,
      cy: H / 2,
      ring: 0,
      split: 0,
      ussrBorder: 0,
    };
    function render() {
      proj.rotate([-st.lon, -st.lat]).scale(st.scale).translate([st.cx, st.cy]);
      const hi = st.scale > 1400;
      const r = st.scale;
      gAtm.setAttribute("cx", st.cx);
      gAtm.setAttribute("cy", st.cy);
      gAtm.setAttribute("r", r * 1.12);
      gSphere.setAttribute("d", path({ type: "Sphere" }));
      gGrat.setAttribute("d", path(grat));
      gLand.setAttribute("d", path(hi ? land50 : land110));
      gBord.setAttribute("d", path(hi ? borders50 : borders110));
      gArctic.setAttribute("d", path(arctic));
      gNor.setAttribute("d", path(nr50) || "");
      if (+gUssr.getAttribute("opacity") > 0 || st.split > 0) {
        const cAll = d3.geoCentroid({ type: "FeatureCollection", features: ussrFeat });
        const pc = proj(cAll) || [W / 2, H / 2];
        ussrFeat.forEach((f, i) => {
          const c = proj(d3.geoCentroid(f)) || pc;
          let dx = c[0] - pc[0],
            dy = c[1] - pc[1];
          const len = Math.max(1, Math.hypot(dx, dy));
          const push = st.split * (f.id === "643" ? 10 : 26);
          ussrPaths[i].setAttribute("d", path(f) || "");
          ussrPaths[i].setAttribute(
            "transform",
            `translate(${(dx / len) * push} ${(dy / len) * push})`,
          );
          ussrPaths[i].setAttribute("stroke-width", st.ussrBorder * 2.2);
        });
      }
      labels.forEach((l) => {
        const p = proj(l.L.at);
        if (!p) return;
        l.tx.setAttribute("x", p[0]);
        l.tx.setAttribute("y", p[1] + (l.L.size || 30) * 0.35);
        l.rect.setAttribute("x", p[0] - l.w / 2);
        l.rect.setAttribute("y", p[1] - l.h / 2);
        l.rect.setAttribute("width", l.w);
        l.rect.setAttribute("height", l.h);
      });
      const pp = proj(PIN);
      if (pp) {
        pinG.setAttribute("transform", `translate(${pp[0]} ${pp[1]})`);
        ring.setAttribute("cx", pp[0]);
        ring.setAttribute("cy", pp[1]);
        const rr = 14 + st.ring * 40;
        ring.setAttribute("r", rr);
        ring.setAttribute("opacity", Math.max(0, 1 - st.ring * 0.9));
      }
    }
    render();
    return {
      svg,
      state: st,
      render,
      labels,
      gPin,
      gArctic,
      gNor,
      gUssr,
      proj,
      to(tl, s, t, dur, ease) {
        tl.to(
          st,
          Object.assign({}, s, { duration: dur, ease: ease || "power2.inOut", onUpdate: render }),
          t,
        );
      },
      showLabel(tl, i, t) {
        tl.fromTo(labels[i].g, { opacity: 0 }, { opacity: 1, duration: 0.5 }, t);
      },
      pin(tl, t, pulses) {
        tl.fromTo(gPin, { opacity: 0 }, { opacity: 1, duration: 0.4 }, t);
        tl.fromTo(pinDrop, { y: -40 }, { y: 0, duration: 0.6, ease: "expo.out" }, t);
        for (let i = 0; i < (pulses || 3); i++)
          tl.fromTo(
            st,
            { ring: 0 },
            { ring: 1, duration: 1.2, ease: "power1.out", onUpdate: render },
            t + 0.3 + i * 1.3,
          );
      },
    };
  };
})();
