import json, sys, importlib.util
ROOT = "/home/user/hyperframes/fact_tr_pyramid/"
spec = importlib.util.spec_from_file_location("plan", ROOT + "work/scripts/plan.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
T = json.load(open(ROOT + "timing.json")); W = T["words"]
def ws(i): return W[i]["s"]
SPAN = {"mg08", "mgp22", "mgcompass"}
def resolve():
    shots = []
    for n, s in enumerate(P.S):
        c = s["cue"]
        t0 = round(ws(c) - P.LEAD, 3) if isinstance(c, int) else float(c)
        s = dict(s); s["t0"] = max(0.0, t0); s["n"] = n
        s["cue_word"] = W[c]["w"] if isinstance(c, int) else None
        for l in s["labels"]:
            l["t"] = round(ws(l["cue"]), 3); l["word"] = W[l["cue"]]["w"]
        shots.append(s)
    for a, b in zip(shots, shots[1:]): a["t1"] = b["t0"]
    shots[-1]["t1"] = P.END
    for s in shots:
        s["dur"] = round(s["t1"] - s["t0"], 3)
        s["id"] = (s.get("src") or s.get("comp")) + "_" + str(s["cue"]).replace(".", "p")
        if s["k"] == "ai":
            L_ = 4.03 if s["src"] >= "AI40" else 3.03
            s["srclen"] = L_
            if s["sp"] == "fit": s["sp"] = round(min(1.0, (L_ - s["i"] - 0.02) / s["dur"]), 3)
    return shots
if __name__ == "__main__":
    sh = resolve(); bad = 0
    tot = {"ai": 0, "real": 0, "photo": 0, "mg": 0}
    for s in sh:
        tot[s["k"]] += s["dur"]
        lim = {"ai": 4.0, "real": 3.0}.get(s["k"])
        flag = ""
        if s["dur"] <= 0.45: flag += " SHORT"
        if lim and s["dur"] > lim + 0.01: flag += " LONG"
        if s["k"] in ("ai", "real"):
            need = s["dur"] * s["sp"]; src = s.get("srclen", 999)
            if s["i"] + need > src + 0.01: flag += f" SRC-OVER({s['i']+need:.2f})"
            if s["sp"] < 0.74: flag += f" SLOW({s['sp']})"
            s["src_out"] = s["i"] + need
        for l in s["labels"]:
            if not (s["t0"] - 0.01 <= l["t"] <= s["t1"] - 0.6): flag += f" LBL-OUT({l['text']}@{l['t']})"
        if flag: bad += 1
        print(f"{s['id']} {s['t0']:7.2f}-{s['t1']:7.2f} {s['dur']:5.2f} {s['k']:5} {s.get('src') or s.get('comp'):12} {s.get('cue_word') or ''}{flag}")
    from collections import defaultdict
    use = defaultdict(list)
    for s in sh:
        if s["k"] in ("ai", "real"): use[s["src"]].append((s["i"], s["src_out"], s["id"]))
    for k, v in use.items():
        v.sort()
        for a, b in zip(v, v[1:]):
            if b[0] < a[1] - 0.01: print("OVERLAP", k, a, b); bad += 1
    MGPHOTO = {"mgp22", "mg03"}
    for s in sh:
        if s["k"] == "mg" and s["comp"] in MGPHOTO: tot["mg"] -= s["dur"]; tot["photo"] += s["dur"]
    T_ = sum(tot.values()); print({k: f"{v:.1f}s {100*v/T_:.0f}%" for k, v in tot.items()}, "bad", bad)
