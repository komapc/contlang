# class1 — a class marker on nouns does not make min-co readable (−0.04 [−0.12 … +0.05])

Pre-registered: [dec.md](dec.md) (commit `727bfc2`, before tags and readings). Script [run.py](run.py); totals and every
sentence [result.txt](result.txt); codes [codes.json](codes.json), tags [classes.json](classes.json), readings
[answers/](answers/), judges [judge/](judge/). 11 agents: 2 taggers and 3 judges (Sonnet), 6 readers (Haiku).

## Result (bench1 dev, 60 sentences, 3 new readers per arm)

| | mc (codes as they are) | cls (same codes + class on every noun) |
|---|---|---|
| meaning 0–3 | 0.87 | 0.83 |
| share ≥ 2 | 7 % | 7 % |
| readers | 0.87 / 0.85 / 0.88 | 0.81 / 0.86 / 0.82 |

**cls − mc = −0.04 [−0.12 … +0.05].** The rule asked for +0.3, so the idea is **dropped**. The upper bound also excludes a
useful small effect with these codes. More nouns do not help either: with 3 or more nouns other than `SOMEONE` (12 sentences)
the difference is −0.03 [−0.17 … +0.11].

Claude's forecast was +0.3: wrong.

## Why (reading examples, not a measurement)

1. **The class is read but does not name the thing.** Umbrella, `ABOVE(=+5) LONG | o :tool`: "a high pole", "a tall, long
   tool", "a tall wooden tool"; without the class "the upper beam". The reader moved to the right sort of thing and still had
   no umbrella. Both arms score 0 on this sentence.
2. **Most nouns gain nothing.** 64 of 164 are `person` and 37 `idea`; the roots usually say that already.
3. **A class can mislead.** *bank* was tagged `person` (organisation): "the marketplace" became "the merchant", "the homeowner".

Together with [diag1](../diag1/README.md) (the intended word for every root group: +1.20) this narrows the loss: readers lack
the **identity** of the thing, not its category. That favours concrete roots or shared names over more grammar.

## Caveats

- The codes were not written with classes in mind. An encoder that relies on them might choose other roots; not tested.
- Judges agree exactly on 59 % of 90 shared items (±1: 99 %), less than the 67–76 % of earlier runs; two of ten anchors were
  scored 2 points apart by different judges. This widens the interval but does not favour an arm.
- The example in the class note, `ABOVE(=+5) LONG | o :tool`, is the code of one dev sentence (umbrella). It could only help cls.
- mc scores 0.87 here and 0.97–1.05 in earlier runs with other readers and judges: compare only within this run.
