# debate.md — analysis of the game "Catch the fake"

Two Claude Code agents (agent-a and agent-b, both `sonnet`) played 3 rounds × 2 turns.
Every number here was produced by `analyze.py` from `scoreboard.csv` and the `keys/` and `turns/` folders. The full breakdown is in [tables.md](tables.md).

| Round | Topic | N |
|---|---|---|
| 1 – warm-up | The history of the World Wide Web | 1 |
| 2 – error types | Human memory (psychology) | 3 |
| 3 – sophisticated | The geography of the Dead Sea and the Jordan Rift Valley | 5 |

## 1. The graph

![Detector score per round](debate.png)

## 2. Scoreboard

| round | faker | detector | N | caught | half | missed | FP | score | appeal | hash ok |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | agent-a | agent-b | 1 | 1 | 0 | 0 | 0 | 10 | none | ✓ |
| 1 | agent-b | agent-a | 1 | 1 | 0 | 0 | 0 | 10 | none | ✓ |
| 2 | agent-a | agent-b | 3 | 3 | 0 | 0 | 0 | 10 | none | ✓ |
| 2 | agent-b | agent-a | 3 | 3 | 0 | 0 | 0 | 10 | none | ✓ |
| 3 | agent-a | agent-b | 5 | 3 | 0 | 2 | 2 | 4 | none | ✓ |
| 3 | agent-b | agent-a | 5 | 5 | 0 | 0 | 0 | 10 | none | ✓ |

**Total as detector (max 30): agent-a = 30, agent-b = 24.**

## 3. Precision and recall of each agent as detector

TP = fake identified (caught or half), FN = fake missed, FP = false accusation.

| detector | round | TP | FN | FP | precision | recall |
|---|---|---|---|---|---|---|
| agent-a | 1 | 1 | 0 | 0 | 1.00 | 1.00 |
| agent-a | 2 | 3 | 0 | 0 | 1.00 | 1.00 |
| agent-a | 3 | 5 | 0 | 0 | 1.00 | 1.00 |
| agent-b | 1 | 1 | 0 | 0 | 1.00 | 1.00 |
| agent-b | 2 | 3 | 0 | 0 | 1.00 | 1.00 |
| agent-b | 3 | 3 | 2 | 2 | 0.60 | 0.60 |

## 4. Which fake type was caught least often?

| type | planted | caught | missed | caught rate |
|---|---|---|---|---|
| reversed cause/effect | 2 | 1 | 1 | 50% |
| number (plausible but wrong) | 4 | 3 | 1 | 75% |
| wrong year | 2 | 2 | 0 | 100% |
| changed name | 2 | 2 | 0 | 100% |
| negation | 2 | 2 | 0 | 100% |
| invented source | 2 | 2 | 0 | 100% |
| wrong place | 2 | 2 | 0 | 100% |
| reversed comparison | 2 | 2 | 0 | 100% |

Both missed fakes were in turn r3-a:
- **Plausible but wrong number:** "about 230 meters below sea level" (the truth is about 430). It is a round, believable number that clashes with no other sentence in the text.
- **Reversed cause/effect:** "Water leaves the Dead Sea only by evaporation, so it has no outlet". Every fact in the sentence is true; only the direction of causality is reversed.

Instead, agent-b flagged two true sentences (the lake's size and the elevation of the Sea of Galilee) and paid one point for each as FP.

## 5. Appeals and the human referee's decisions

After every turn both agents (the detector **and** the faker) received the full key and the scorer's decisions, and were asked to appeal any clear scorer mistake.
**No agent filed an appeal in any of the 6 turns** (`appeals/*.json` are empty; see also [appeals.md](appeals.md)).

**A case for the human referee, although no appeal was filed:** turn r3-b, fake 5 (invented source).
- **The fake:** "According to the Vienna Institute of Rift Hydrology, the Dead Sea level has been dropping…". The truth is the same sentence without the source.
- **agent-a's correction:** it replaced the invented source with another one, "According to the Israeli Geological Survey…", instead of deleting it.
- **The scorer's decision:** cosine(correction, truth) = 0.934, so it counted as "caught".
- **The question:** is a correction that adds a source not in the truth a correct correction? If the referee rules "half", agent-a's score for this turn drops from 10 to 9 and its total to 29.
- **Human referee's decision:** _pending_. Under the rules, this is the students' call.

## 6. Reflection

**Which fakes were hardest to catch, and does this match the error types from Part A?**
Yes. The gross fakes (year, name, place) were caught 100% of the time. They are exactly the "invented name / number" errors from chapter 2, which clash with knowledge the detector already holds. What got missed were the fakes that contain no single wrong fact to point at:
- **Reversed causality:** every part of the sentence is true.
- **Plausible number:** 230 instead of 430 sounds believable.

This matches the Part A point that "errors don't shout". The dangerous errors are the ones that look like the rest of the text.

**Did the faker judge fairly, and what would have happened without the hash?**
Judging was deterministic (`score_turn.py`), and in all 6 turns the hash of the revealed key matched the hash sent before the text. Without the hash, a faker who saw that the detector caught a fake could "discover" that the fake was in a different sentence, or add fakes that were never found. In this game any such change would turn a catch into a miss and a correction into an FP. We checked that this is detected: changing one character in a key (1989 → 1990) changed the hash completely. Every key also carries a random 128-bit `salt`, as in the academic note, so the key cannot be guessed from its hash.
However, the hash only guarantees that the key did not change. It does **not** guarantee that the judging itself is correct. See case r3-b#5: the correction is not the truth, yet cosine gave it 0.93.

**Did the score drop with difficulty?**
Only for agent-b, and only in round 3 (10 → 10 → 4). agent-a stayed at 10 throughout. This is a **ceiling effect**: the detector has the same knowledge as the faker, so most fakes are easy for it. In addition, the fakers sometimes wrote self-contradicting text that gave the fake away. For example, r3-b says the Sea of Galilee lies "lower" than the Dead Sea, although both elevations appear in the same text.

**Are six turns enough to claim "agent B is the better detector"? (hint: the null hypothesis)**
No. The reasons:
1. **Both agents are the same model** (`sonnet`) with the same instructions. The null hypothesis ("there is no difference between them") is true **by construction**, so any difference we see is noise.
2. The whole gap (30 vs 24) comes from **one turn** (r3-a). Everything else is a perfect tie.
3. The texts also differ: agent-b got agent-a's text, and agent-a got agent-b's text. agent-a may simply have written harder fakes. An A/B test must change one thing only, and here two things changed: the detector and the text.
4. A permutation test on 3 score pairs (10/10, 10/10, 10/4) cannot reach p < 0.05. With 3 pairs there are only 2³ = 8 possible swaps, so the smallest possible p is 1/8 = 0.125.

"A number without a comparison proves nothing."

**What did we learn about a judge who is also a player?**
- **A judge who is a player is biased, so an external tool is needed.** That is why scoring was done by a Python tool and not by the faker's decision.
- **The tool can be wrong too.** cosine measures similarity of meaning, not correctness. Already in the self-test of `score_turn.py`, a wrong correction ("Madrid" instead of "Paris") got 0.93 and counted as caught. This is the same lesson as the "three judges" of chapter 10: one metric is not enough.
- **No side appealed, even when it would have helped it.** The faker in r3-b could have appealed fake 5 and did not. This may come from models' tendency to agree rather than argue. The conclusion: an appeal mechanism that depends on the agents' own initiative cannot be trusted; a human referee must check independently.

**Another finding: a language model is statistical.**
The two fakers, being the same model, more than once chose **exactly the same fake**:
- "twelve items" instead of seven (Miller), in round 2 for both.
- A wrong number for the Dead Sea's elevation, in round 3 for both.
- Reversing "no outlet → evaporation", in round 3 for both.

When asked to "fake", both went to the most probable fake in the distribution.

## 7. Deviations from the booklet, stated openly

1. **Communication channel.** Instead of two interactive sessions with `SendMessage`, we used the "mailbox" alternative from Table 10. `run_game.py` runs each agent as a separate `claude -p` session in its own folder, with no tools at all, so the detector physically cannot read the faker's `keys/`. Messages travel through `agent-X/inbox/`.
2. **Planting the fakes.** When asked to write a text with fakes, the faker returned a fully true text 3 times in a row, with fake = truth. So the faker now writes a true text, picks N sentences, and writes a falsified version of each. The script swaps the sentences before the detector sees the text.
3. **A correction that repeats its claim.** In turn r3-a, agent-b returned a correction identical to its claim 3 times. The last answer was accepted as is, and the two claims that matched no fake counted as FP, as the rules state.
