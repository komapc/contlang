# names1 — invented root names are read slightly worse than the English ones (0.90 vs 0.99); by the rule the names stay, borderline

Pre-registered: [dec.md](dec.md) (commit `f4bd8a9`). Script [run.py](run.py); names of every reader [vocab.json](vocab.json); every sentence with all readings
[result.txt](result.txt).

## Result (60 sentences of bench2 a, the min-co codes of short1, arm rev)

| | eng (English root names) | inv (invented root names) |
|---|---|---|
| meaning 0–3 | **0.99** | 0.90 |
| share ≥ 2 | 11 % | 7 % |
| readers | 1.04 / 1.09 / 1.05 / 0.97 / 0.80 / 0.97 | 0.68 / 0.96 / 1.08 / 0.84 / 0.93 |

| inv − eng | |
|---|---|
| over sentences, 97.5 % (decides) | **−0.09 [−0.18 … −0.01]** |
| readers resampled too | [−0.29 … +0.10] |
| without the lowest reader of each arm | −0.07 [−0.17 … +0.02] |
| sentences | inv higher 25, lower 35 |

## Decision by the rule

**The interval is below 0: English names help; the suspicion from mask1 does not hold for min-co, the names stay.**

How firm this is: borderline. The interval ends at −0.01, and both checks given for information include 0; readers differ from each other more (0.68–1.09) than the arms do.
What the run does support is narrower: **invented names bring no visible gain**. inv also carries the cost of looking up 45 unknown words, so a small misleading effect
of the English names, hidden under that cost, is not excluded.

Forecast: eng 1.25, inv 1.1 (−0.15). Right about the direction, too high about both levels.

## What follows

- Renaming the roots is not a way to better reading, at least not for model readers. The low level is there with either set of names (about 1 of 3).
- The better result of invented words over English labels in mask1 (−0.13, exploratory) did not carry over to min-co. There one label stood for a list of unrelated senses;
  a min-co root has one axis, and its values are spelled out. That is a possible reason, not a tested one.

## Blindness

Every reader and judge was a separate process in its own folder outside the repository. The logs of all 12 readers and 6 judges were searched after the run:
no "Toki", project name, run name or commit list. This is the first run of the series checked this way; `run.py launch` can be reused.

## Caveats

- r7 (inv) was stopped by a safeguard (`[bio]`) and by the rule not run again, so inv has 5 readers.
- The codes were written and revised by models that saw the English names, which favours eng.
- The means are not comparable with short1 or mask1 (other instructions, other way of starting, other judges' batch).
- Says nothing about people, who would learn the names by heart.
- Judges: exact agreement 64 %, ±1 100 %; anchor error 0.20–0.40 (limit 0.8). No line was returned as unfinished.
