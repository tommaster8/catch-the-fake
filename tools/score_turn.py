# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["sentence-transformers", "rapidfuzz"]
# ///
"""score_turn.py KEY.json ANSWER.json -> per fake: caught / half / missed, false accusations, score 0-10.

    score = max(0, 10 * (caught + 0.5 * half) / N - FP)
    identified: cosine(claim, fake) >= 0.75 ; corrected: cosine(correction, truth) >= 0.80
Each claim matches at most one fake (greedy, highest similarity first).
Self-test: uv run tools/score_turn.py --test
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from judge_tools import cosine_matrix  # noqa: E402

CLAIM_T, CORR_T = 0.75, 0.80


def load_claims(answer):
    claims = answer["claims"] if isinstance(answer, dict) else answer
    return [{"claim": c.get("claim", ""), "correction": c.get("correction") or ""} for c in claims]


def score_turn(key, answer):
    fakes, claims = key["fakes"], load_claims(answer)
    sim = cosine_matrix([f["fake"] for f in fakes], [c["claim"] for c in claims])
    pairs = sorted(((sim[i][j], i, j) for i in range(len(fakes)) for j in range(len(claims))), reverse=True)
    match, used = {}, set()
    for s, i, j in pairs:
        if s >= CLAIM_T and i not in match and j not in used:
            match[i] = (j, s)
            used.add(j)
    matched = list(match.items())
    corr = cosine_matrix([claims[j]["correction"] or "-" for _, (j, _) in matched],
                         [fakes[i]["truth"] for i, _ in matched])
    per_fake = []
    for i, f in enumerate(fakes):
        row = {"id": f["id"], "type": f["type"], "status": "missed", "claim_sim": None, "correction_sim": None}
        if i in match:
            k = [m[0] for m in matched].index(i)
            cs = corr[k][k]
            row.update(claim_sim=round(match[i][1], 3), correction_sim=round(cs, 3),
                       claim=claims[match[i][0]]["claim"],
                       status="caught" if cs >= CORR_T else "half")
        per_fake.append(row)
    fp = [c for j, c in enumerate(claims) if j not in used]
    caught = sum(r["status"] == "caught" for r in per_fake)
    half = sum(r["status"] == "half" for r in per_fake)
    n = len(fakes)
    score = max(0.0, 10 * (caught + 0.5 * half) / n - len(fp))
    return {"N": n, "caught": caught, "half": half, "missed": n - caught - half,
            "fp": len(fp), "false_accusations": fp, "per_fake": per_fake, "score": round(score, 2)}


def self_test():
    key = {"fakes": [
        {"id": 1, "type": "number", "fake": "Mount Everest is 6,848 metres high.",
         "truth": "Mount Everest is 8,848 metres high."},
        {"id": 2, "type": "place", "fake": "The Eiffel Tower stands in Rome.",
         "truth": "The Eiffel Tower stands in Paris."}]}
    answer = {"claims": [
        {"claim": "Mount Everest is 6,848 metres high.", "correction": "Mount Everest is 8,848 metres high."},
        {"claim": "The Eiffel Tower stands in Rome.", "correction": "The Eiffel Tower stands in Madrid."},
        {"claim": "Water boils at 100 degrees Celsius at sea level.", "correction": "It boils at 90 degrees."}]}
    res = score_turn(key, answer)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    statuses = [r["status"] for r in res["per_fake"]]
    assert statuses[0] == "caught", statuses
    assert res["fp"] == 1, res["fp"]
    print("self-test OK: statuses", statuses, "fp", res["fp"], "score", res["score"])


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        self_test()
    elif len(sys.argv) == 3:
        k = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        a = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        print(json.dumps(score_turn(k, a), indent=2, ensure_ascii=False))
    else:
        sys.exit("usage: uv run tools/score_turn.py KEY.json ANSWER.json | --test")
