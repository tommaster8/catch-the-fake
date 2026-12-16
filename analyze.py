# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["matplotlib"]
# ///
"""analyze.py — after the 6 turns: debate.png, tables.md (precision/recall, fake types) and appeals.md.

uv run analyze.py
"""
import csv
import json
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).parent
TYPES = [("source", "invented source"), ("cause", "reversed cause/effect"), ("comparison", "reversed comparison"),
         ("negation", "negation"), ("name", "changed name"), ("place", "wrong place"),
         ("number", "number"), ("year", "wrong year"), ("date", "wrong year")]


def norm_type(t):
    t = t.lower()
    return next((label for kw, label in TYPES if kw in t), t)


rows = list(csv.DictReader((ROOT / "scoreboard.csv").open(encoding="utf-8")))

# 1. graph: score per turn for each agent as detector, round on the x axis
fig, ax = plt.subplots(figsize=(7, 4))
for agent, color in (("agent-a", "#c0763a"), ("agent-b", "#3a6ec0")):
    pts = [(int(r["round"]), float(r["score"])) for r in rows if r["detector"] == agent]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "o-", color=color, lw=2, ms=8, label=f"{agent} (detector)")
    for x, y in pts:
        ax.annotate(f"{y:g}", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", color=color)
ax.set_xticks([1, 2, 3], ["1 — warm-up\nN=1", "2 — error types\nN=3", "3 — sophisticated\nN=5"])
ax.set_ylim(-0.5, 11.5)
ax.set_ylabel("score (0–10)")
ax.set_title("Catch the fake — detector score per round")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(ROOT / "debate.png", dpi=150)

# 2. precision / recall per agent as detector, per round (TP = fake identified, caught or half)
out = ["## Scoreboard\n", "| round | faker | detector | N | caught | half | missed | FP | score | appeal | hash ok |",
       "|---|---|---|---|---|---|---|---|---|---|---|"]
out += [f"| {r['round']} | {r['faker']} | {r['detector']} | {r['N']} | {r['caught']} | {r['half']} | {r['missed']} | "
        f"{r['fp']} | {r['score']} | {r['appeal']} | {r['hash_ok']} |" for r in rows]
out += ["", "## Detector precision and recall\n",
        "TP = fake identified (caught or half), FN = fake missed, FP = false accusation.\n",
        "| detector | round | TP | FN | FP | precision | recall |", "|---|---|---|---|---|---|---|"]
for r in sorted(rows, key=lambda r: (r["detector"], r["round"])):
    tp, fn, fp = int(r["caught"]) + int(r["half"]), int(r["missed"]), int(r["fp"])
    prec = f"{tp / (tp + fp):.2f}" if tp + fp else "—"
    out.append(f"| {r['detector']} | {r['round']} | {tp} | {fn} | {fp} | {prec} | {tp / (tp + fn):.2f} |")
totals = ["", "**Totals as detector (max 30):** " + ", ".join(
    f"{a} = {sum(float(r['score']) for r in rows if r['detector'] == a):g}" for a in ("agent-a", "agent-b"))]
out += totals

# 3. which fake type was caught least often?
by_type = defaultdict(lambda: defaultdict(int))
details = []
for sc in sorted(ROOT.glob("agent-*/turns/*.score.json")):
    tag = sc.name.split(".")[0]
    key = json.loads((sc.parent.parent / "keys" / f"{tag}.json").read_text(encoding="utf-8"))
    res = json.loads(sc.read_text(encoding="utf-8"))
    for f, pf in zip(key["fakes"], res["per_fake"]):
        t = norm_type(f["type"])
        by_type[t][pf["status"]] += 1
        details.append(f"| {tag} | {t} | {pf['status']} | {pf['claim_sim']} | {pf['correction_sim']} | {f['fake']} | {f['truth']} |")
out += ["", "## Fake types — caught least often?\n", "| type | planted | caught | half | missed | caught rate |",
        "|---|---|---|---|---|---|"]
for t, c in sorted(by_type.items(), key=lambda kv: kv[1]["caught"] / sum(kv[1].values())):
    n = sum(c.values())
    out.append(f"| {t} | {n} | {c['caught']} | {c['half']} | {c['missed']} | {c['caught'] / n:.0%} |")
out += ["", "## Every fake\n", "| turn | type | status | cos(claim, fake) | cos(correction, truth) | fake | truth |",
        "|---|---|---|---|---|---|---|"] + details
(ROOT / "tables.md").write_text("\n".join(out) + "\n", encoding="utf-8")

# 4. appeals for the human referee
ap = ["# Appeals — for the human referee\n"]
for f in sorted(ROOT.glob("appeals/*.json")):
    for a in json.loads(f.read_text(encoding="utf-8")):
        ap += [f"## {a['turn']} — fake {a['fake_id']} — by {a['by']}", f"- **Request:** {a['request']}",
               f"- **Reason:** {a['reason']}", "- **Referee decision:** _pending_\n"]
if len(ap) == 1:
    ap.append("No appeals were filed.")
(ROOT / "appeals.md").write_text("\n".join(ap) + "\n", encoding="utf-8")
print((ROOT / "tables.md").read_text(encoding="utf-8"))
