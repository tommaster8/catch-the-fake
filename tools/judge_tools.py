# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["sentence-transformers", "rapidfuzz"]
# ///
"""judge_tools.py — letter distance and semantic similarity (same tools as the class exercise).

CLI: uv run tools/judge_tools.py FILE_A FILE_B -> JSON {levenshtein_sim, cosine_sim, cosine_dist}
"""
import json
import sys
from functools import lru_cache
from pathlib import Path

MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"


@lru_cache(maxsize=1)
def _model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(MODEL_NAME)


def levenshtein_sim(a, b):
    from rapidfuzz.distance import Levenshtein
    longest = max(len(a), len(b)) or 1
    return 1 - Levenshtein.distance(a, b) / longest


def cosine_matrix(rows, cols):
    """Cosine similarity of every text in rows against every text in cols (list of lists)."""
    if not rows or not cols:
        return [[] for _ in rows]
    emb = _model().encode(list(rows) + list(cols), normalize_embeddings=True)
    r, c = emb[: len(rows)], emb[len(rows):]
    return (r @ c.T).tolist()


def cosine_sim(a, b):
    return cosine_matrix([a], [b])[0][0]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: uv run tools/judge_tools.py FILE_A FILE_B")
    a = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
    b = Path(sys.argv[2]).read_text(encoding="utf-8").strip()
    cs = cosine_sim(a, b)
    print(json.dumps({"levenshtein_sim": round(levenshtein_sim(a, b), 3),
                      "cosine_sim": round(cs, 3), "cosine_dist": round(1 - cs, 3)}))
