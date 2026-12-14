"""Scene generator for the Kola film.

Each scene is written to compositions/<id>.html (one file per scene, editable).
Scene bodies live in work/scenes_*.py as SCENES = [dict(id=..., css=..., html=..., js=...)].
timeline.json (from the transcript) gives every scene its start and its named cues;
build_index() writes index.html hosts and assets/lib/cues.js from it.
"""
import json, os, importlib.util, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERLAP = 0.45  # crossfade between scenes (s)

TEMPLATE = """<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #05080f; }}
{css}
  </style>
  <div id="root" data-composition-id="{id}" data-width="1920" data-height="1080">
    <div id="{id}-w" class="k-fill">
{html}
    </div>
  </div>
  <script>
    (function () {{
      const S = KOLA.scene("{id}");
      const tl = gsap.timeline({{ paused: true }});
      const $ = (q) => document.getElementById("{id}-" + q);
      KOLA.enter(tl, $("w"));
{js}
      tl.set({{}}, {{}}, S.dur + 0.5);
      window.__timelines["{id}"] = tl;
    }})();
  </script>
</template>
"""


def indent(s, n):
    pad = " " * n
    return "\n".join((pad + l) if l.strip() else l for l in s.strip("\n").split("\n"))


def load_scenes():
    out = []
    for name in sorted(os.listdir(os.path.join(ROOT, "work"))):
        if name.startswith("scenes_") and name.endswith(".py"):
            spec = importlib.util.spec_from_file_location(name[:-3], os.path.join(ROOT, "work", name))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            out.extend(m.SCENES)
    return out


def write_scenes(scenes):
    os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
    for s in scenes:
        sid = s["id"]
        body = TEMPLATE.format(id=sid, css=indent(s.get("css", ""), 4), html=indent(s["html"].replace("@", sid + "-"), 6),
                               js=indent(s.get("js", ""), 6))
        with open(os.path.join(ROOT, "compositions", sid + ".html"), "w") as f:
            f.write(body)


def build_index(scenes):
    tl = json.load(open(os.path.join(ROOT, "work", "timeline.json")))
    total = tl["total"]
    ids = [s["id"] for s in scenes]
    starts = {k: v["start"] for k, v in tl["scenes"].items()}
    missing = [i for i in ids if i not in starts]
    if missing:
        print("WARNING: no timing for", missing)
    order = sorted([i for i in ids if i in starts], key=lambda i: starts[i])
    cues = {"scenes": {}}
    hosts = []
    for n, sid in enumerate(order):
        st = starts[sid]
        end = starts[order[n + 1]] if n + 1 < len(order) else total
        dur = round(end - st + (OVERLAP if n + 1 < len(order) else 0), 3)
        sc = {k: round(v - st, 3) for k, v in tl["scenes"][sid].get("cues", {}).items()}
        cues["scenes"][sid] = {"start": st, "dur": round(end - st, 3), "cues": sc}
        hosts.append(
            f'      <div id="{sid}" class="clip" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
            f'data-start="{st}" data-duration="{dur}" data-track-index="{1 + n % 2}" data-track-kind="graphics" '
            f'data-width="1920" data-height="1080" style="z-index:{10 + n}"></div>'
        )
    with open(os.path.join(ROOT, "assets", "lib", "cues.js"), "w") as f:
        f.write("/* generated from work/timeline.json by work/gen.py — edit timeline.json, not this file */\n")
        f.write("window.KOLA_CUES = " + json.dumps(cues, indent=1) + ";\n")
    idx = open(os.path.join(ROOT, "work", "index.tpl.html")).read()
    idx = idx.replace("{{HOSTS}}", "\n".join(hosts)).replace("{{TOTAL}}", str(total))
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(idx)
    print(f"{len(order)} scenes, total {total}s")


if __name__ == "__main__":
    sc = load_scenes()
    only = sys.argv[1:]
    write_scenes(sc)
    build_index(sc)
