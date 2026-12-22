# theme1 — a theme in English helps (+0.18), the same theme in min-co roots does not (+0.01)

Pre-registered: [dec.md](dec.md) (commit `91eda5b`; readings `8fe43d6` and `ef5b20c`, before judging). Script [run.py](run.py); themes [themes.json](themes.json);
every sentence with all readings [result.txt](result.txt).

## Result (60 sentences of bench2 a, the min-co codes of short1, 6 blind readers per arm)

| | none | root (theme in roots) | eng (theme in English) |
|---|---|---|---|
| meaning 0–3 | 0.83 | 0.85 | **1.01** |
| share ≥ 2 | 9 % | 11 % | 14 % |
| readers | 0.71 / 0.85 / 0.97 / 0.88 / 0.93 / 0.67 | 1.04 / 0.92 / 0.83 / 0.78 / 0.80 / 0.72 | 0.88 / 1.19 / 1.21 / 0.96 / 0.98 / 0.85 |

| 97.5 % intervals | over sentences | readers resampled too | without the lowest reader of each arm | without the 8 sentences with a close theme |
|---|---|---|---|---|
| eng − none (decides) | **+0.18 [+0.09 … +0.28]** | [−0.02 … +0.39] | +0.18 [+0.08 … +0.28] | +0.16 [+0.06 … +0.26] |
| root − none (decides) | **+0.01 [−0.04 … +0.07]** | [−0.14 … +0.18] | +0.01 [−0.06 … +0.07] | +0.02 [−0.04 … +0.08] |
| eng − root | +0.17 [+0.08 … +0.25] | [−0.03 … +0.37] | +0.17 [+0.08 … +0.26] | |

## Decision by the rule

**eng above 0, root not: a theme helps when it is understood, roots do not carry it well enough.** By the rule Claude proposes to the user a short closed list of learned themes;
its size is the user's decision. Nothing enters the language by this run.

By the definition in dec.md the gain of eng is **borderline**: with readers resampled the interval includes 0. It does not come from the eight themes close to the content of their
sentence, and few readings repeat the theme word (none 2 %, root 5 %, eng 9 %).

Forecast: none 1.0, root 1.1, eng 1.25. The gain of eng was about right (+0.18 against +0.25), that of root was not there, all levels were lower.

## What it looks like

- *Then the wind died and the rain squall held steady* (`weather`): 1.08 without a theme, "the gas movement died, and the excited liquid below stayed the same";
  2.08 with the English theme, "the wind died, and the heavy rain continued"; 1.33 with `{ HAPPEN ABOVE(=+5) HEAT | o }`.
- It can also mislead: with `recreation` the marinas for boatmen were read as campgrounds (0.92 → 0.50), with `history` *meanwhile* became "throughout history" (1.33 → 0.92).

These are the sentences with the largest gain and the two largest losses, picked as illustrations.

A theme in roots has the same weakness as any other word in roots: the reader has to guess it. This fits diag1, where the loss was in reading single words.
That is an interpretation; what readers took the root themes to mean was not asked.

## Caveats

- Even with an English theme the level stays about 1 of 3. A theme is an aid, not a cure.
- eng is a ceiling, not a rule of the language: the theme was a free English noun, 60 different ones. A short closed list would fit less exactly and may gain less.
- A theme adds information about the sentence; the run does not separate this from choosing better between meanings.
- Single sentences only. In a paragraph one theme would serve many words; not tested.
- Part a of bench2 is now a development set (fourth run on it). Part b is not touched.
- r2 (root) had 10 lines returned once by the rule for unfinished lines (its first version: `answers/r2_sents_out_first.md`). The lines were in fact complete; the rule is mechanical.
- The logs of all 18 readers, 9 judges and both theme writers have no project name, run name, commit list or "Toki". No agent was stopped by a safeguard.
- Judges: exact agreement 74 %, ±1 100 %; anchor error 0.20–0.60 (limit 0.8).
