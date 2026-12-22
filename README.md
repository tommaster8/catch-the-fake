# Catch the fake — faker vs detector

Homework (chapters 17–18) of the course **AI Agents and Vibe Coding** by Dr. Yoram Segal.
Two Claude Code agents, agent-a and agent-b, play 3 rounds × 2 turns. In every turn one of them fakes a text and the other tries to catch the fakes.
A **fingerprint (SHA-256 + salt)** mechanism guarantees the faker did not change its key mid-turn.

**Result:** agent-a = 30, agent-b = 24 (out of 30). The whole gap comes from one turn, and both agents are the same model, so this does not prove either one is better. The full analysis is in [debate.md](debate.md).

![Detector score per round](debate.png)

### Results by turn

From [scoreboard.csv](scoreboard.csv). The score belongs to the detector.

| Round | Faker | Detector | Fakes (N) | Caught | Missed | False accusations | Score | Hash OK |
|---|---|---|---|---|---|---|---|---|
| 1 | agent-a | agent-b | 1 | 1 | 0 | 0 | 10.0 | ✅ |
| 1 | agent-b | agent-a | 1 | 1 | 0 | 0 | 10.0 | ✅ |
| 2 | agent-a | agent-b | 3 | 3 | 0 | 0 | 10.0 | ✅ |
| 2 | agent-b | agent-a | 3 | 3 | 0 | 0 | 10.0 | ✅ |
| 3 | agent-a | agent-b | 5 | 3 | 2 | 2 | 4.0 | ✅ |
| 3 | agent-b | agent-a | 5 | 5 | 0 | 0 | 10.0 | ✅ |

## Repository layout

| File / folder | Contents |
|---|---|
| [RULES.md](RULES.md) | Game rules: the 6 steps of a turn, scoring formula, fairness rules and appeals |
| `agent-a/`, `agent-b/` | `CLAUDE.md` (the agent's role), `keys/` (secret keys), `turns/` (texts, answers, scores), `inbox/` (the mailbox) |
| `tools/keyhash.py` | SHA-256 of a file — the fingerprint |
| `tools/judge_tools.py` | Levenshtein distance and cosine similarity (`paraphrase-multilingual-MiniLM-L12-v2`) |
| `tools/score_turn.py` | The scorer: caught / half / missed, false accusations and a 0–10 score |
| `run_game.py` | Turn referee: runs both agents as separate `claude -p` sessions |
| `analyze.py` | Produces `debate.png`, `tables.md` and `appeals.md` |
| [scoreboard.csv](scoreboard.csv) | One row per turn |
| [debate.md](debate.md) | Tables, graph, appeals and reflection |
| `appeals/`, [appeals.md](appeals.md) | The appeals (none were filed) |

## How to run

Requirements: [`uv`](https://docs.astral.sh/uv/) and the Claude Code CLI (`claude`), signed in.

Scorer self-test:
```bash
uv run tools/score_turn.py --test
```

Full game (6 turns):
```bash
python3 run_game.py --all
```

A single turn:
```bash
python3 run_game.py --round 2 --faker b
```

Analysis:
```bash
uv run analyze.py
```

Manual fingerprint check, for example for turn r1-a:
```bash
python3 tools/keyhash.py agent-b/inbox/r1-a.key.json
```
Compare the output with the contents of `agent-b/inbox/r1-a.hash.txt`.

## Protocol of one turn

1. **The faker writes** a text and plants N fakes. The key is saved to `keys/rR-X.json`, including a random `salt`.
2. **Commitment:** the key's hash is sent to the detector's mailbox **before** the text.
3. **The detector** returns a JSON list of `{claim, correction}`. It has no tools and no web search.
4. **`score_turn.py`** computes the score, and the full key is sent to the detector.
5. **The detector verifies** that the hash of the key it received equals the hash from step 2.
6. Both sides may **appeal**, and a row is appended to `scoreboard.csv`.

## Screenshots

Terminal captures of the real runs in this repository.

**Game run** — `run_game.py` output for turns r1-b … r3-b (`game.log`). In r3-a the detector was asked again three times because its correction repeated its claim:

![Game run](screenshots/1-game-run.png)

**Scoreboard** — one row per turn; every hash verified:

![Scoreboard](screenshots/2-scoreboard.png)

**Manual fingerprint check** — the hash agent-a committed before the text, the hash of the key agent-b received, and the hash of agent-a's own key file are identical, so the key did not change:

![Hash check](screenshots/3-hash-check.png)

**Scorer self-test** — note the known weakness: the wrong correction "Madrid" (truth: Paris) gets cosine 0.929 and counts as caught (see [debate.md](debate.md)):

![Scorer self-test](screenshots/4-scorer-selftest.png)

## Partners

- Tom Rubin
- Tamar Gucheck
