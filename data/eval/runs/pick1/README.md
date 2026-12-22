# pick1 — choosing the best-read of three codes: +0.07 [−0.00 … +0.14], no effect shown

Pre-registered: [dec.md](dec.md) (commit `8fa9641`, before any code; codes `311005c`, readings `9e03b55`, the choice `9d55044`, before the test was judged). Script [run.py](run.py);
every sentence with codes and readings [result.txt](result.txt).

## Result (bench2 a, 60 sentences; three independent codes, each revised once; new blind readers)

| | ordinary code (mean of three) | chosen code | difference, 95 % |
|---|---|---|---|
| meaning 0–3 | 1.07 | 1.14 | **+0.07 [−0.00 … +0.14]** (decides: sentences and trios of readers resampled) |

Sets A 1.00, B 1.12, C 1.09. Only sentences resampled: [+0.01 … +0.13].

## Decision by the rule

**The interval includes 0: no effect shown.** The lower bound is −0.002, and −0.003 to −0.007 with other bootstrap seeds. The upper bound, +0.14, is below the +0.2 that would have
justified a confirmation, so the practical answer does not depend on this narrow miss: writing three codes and choosing is not worth about three times the work.

Forecast: ordinary 1.20, chosen 1.38. Too optimistic.

## Why: there was little to choose from (exploratory, [room.py](room.py), [room.txt](room.txt))

- The three codes of a sentence differ little in how well they are understood: standard deviation of the true differences about 0.17 points, against 0.43 for the noise of one reading.
- With differences of this size even a perfect choice among three would give about +0.14; three readings per code give about +0.08, which is what was found. More readers would add little.
- To the readers of the selection the chosen code looked better by +0.24. Most of that was luck, and new readers did not confirm it.
- The sets were written by the same model with the same instructions. Codes that differ more, for example by another model or another instruction, were not tested.

So the level of a sentence is set mostly by the sentence and the language, not by which of several similar attempts one takes. This agrees with lex2, where choosing helped only where it
changed the code, and with reader2, where choosing by a reader model gave no proven gain.

## Caveats

- One of the 12 test readers (r4) was stopped by a safeguard and by the rule not run again. Its trio has two readers; with the three complete trios the difference is
  +0.06 [−0.01 … +0.13].
- The estimate of the room for choice assumes normally distributed differences and is itself uncertain.
- Tied codes (13 of 60 sentences) shared the choice.
- Judges: exact agreement 70 %, ±1 100 %; anchor error 0.30–0.40 (limit 0.8). No code broke the rules of form.
- Logs of all processes were searched: no project name, run name or commit list.
- Scores are comparable only within this run (the usual revision had 1.20 on the same sentences in short1).
