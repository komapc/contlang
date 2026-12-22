# dict2 — the dictionary is confirmed on unused sentences: 966 entries +1.03 [+0.73 … +1.33], 300 entries +0.49 [+0.24 … +0.76]

Pre-registered: [dec.md](dec.md) (commit `1d8f9a3`; amendment `ac4e5c7`, before any reading; codes `162e8db`, before any reader of the test; readings `632ef21`, before judging). Script [run.py](run.py);
codes [codes.json](codes.json); every sentence with its readings [result.txt](result.txt). The dictionary is the file of [dict1](../dict1/dict.md), unchanged.

## Result (bench2 b, 39 of 60 sentences, never used before; 10 blind readers per arm)

| arm | to learn | meaning 0–3 | share ≥ 2 | words that are entries |
|---|---|---|---|---|
| base | 0 | 1.01 | 15 % | — |
| d300 | 300 entries (321 words) | 1.50 | 39 % | 52 % |
| d1000 | 966 entries (1000 words) | **2.04** | **69 %** | 75 % |

| difference | interval (sentences and readers resampled) |
|---|---|
| **d1000 − base** (decides) | **+1.03 [+0.73 … +1.33]**, 97.5 % |
| **d300 − base** (decides) | **+0.49 [+0.24 … +0.76]**, 97.5 % |
| d1000 − d300 | +0.53 [+0.29 … +0.78], 95 % |

## Decision by the rule

**Both sizes are confirmed** (at least +0.3, interval above 0). The first 300 entries give **48 % [29 % … 69 %]** of the gain of all entries, just under the half fixed in advance. So Claude does not recommend
to stop at 300 and puts both prices before the user:

| | gain | per 100 entries learned |
|---|---|---|
| the first 300 entries | +0.49 | +0.16 |
| the next 666 | +0.53 | +0.08 |

The interval of the share is wide: whether it lies above or below one half is not settled. What is settled is that the entries after the first 300 are still worth something, about half as much each.
Whether the language gets a dictionary, and how large, is the user's decision.

Forecast: 1.00, 1.40, 1.70. Right about base, a little low for d300, clearly too low for d1000.

## Where it helps and where not

- 37 of 39 sentences are read better with all entries, 2 worse. Largest gains in abstract sentences: *A mathematical formula is nothing more than a pattern for solving a specific problem* 0.35 → 2.75.
- Worse: *The explosion sent the hood of the car flying over the roof of the house* 0.95 → 0.60. "Hood" and "roof" are not in the dictionary and were built from other entries.

## Caveats

- **The learner is perfect** and sees the meanings in English next to the words. The gain is an upper bound for a person, for both sizes.
- **21 sentences were lost** to a safety classifier that stopped writers (base 11–20 and 28; d300 31–40); by the rule they were dropped from all arms and not run again. Nothing in them looks unusual.
- One set of codes per arm: the luck of one writing is not in the intervals.
- The dictionary and the sentences both come from Brown.
- A network failure stopped two revisers before they wrote anything; they were started again as the rule allows.
- No reader or judge was stopped. Judges: exact agreement 73 %, ±1 100 %; anchor error 0.20–0.50 (limit 0.8). Logs: no project name, run name or commit list.
- bench2 is now used up: the next confirmation needs new sentences.
