# learn1 — practice and a naming rule barely help; the loss is in the codes

Pre-registered: [dec.md](dec.md) (commit `119eb4d`, before readings). Script [run.py](run.py); every sentence
[result.txt](result.txt); practice pairs [practice.json](practice.json), readings [answers/](answers/), judges [judge/](judge/).
12 agents: 9 readers (Haiku), 3 judges (Sonnet).

## Result (bench1 dev, 60 sentences, the same codes in all arms)

| | mc (reference only) | name (+ "name it, don't describe it") | prac (+ 60 translated sentences) |
|---|---|---|---|
| meaning 0–3 | 0.69 | 0.76 | 0.74 |
| share ≥ 2 | 7 % | 9 % | 9 % |
| readers | 0.66 / 0.70 / 0.70 | 0.71 / 0.76 / 0.80 | 0.70 / 0.82 / 0.69 |

- **prac − mc = +0.05 [−0.02 … +0.13]** (97.5 %). The interval is below +0.2, so by the rule **a page of practice does not rescue
  these codes**; the next test is concrete roots on sentences.
- **name − mc = +0.07 [−0.02 … +0.16]**: under the +0.1 bar and the interval includes 0. **Unresolved**, at best a small gain.

Forecast was prac +0.2, name +0.1: too high for practice.

## Where the ceiling is (looked at after the result, not pre-registered)

Take the **best of all nine readings** of each sentence, chosen with knowledge of the scores. The mean is only **1.18**, and
for **48 of 60** sentences no reader reached 2 ("the main meaning is there"). Nine different attempts do not find
a meaning that is not in the code. Compare: revising the codes after a blind reading gave +0.32 … +0.44 ([pipe](../pipe/README.md)),
naming the intended word for each root group +1.20 ([diag1](../diag1/README.md)).

Examples of what is lost before the reader starts:
- *Suddenly I understood why she had the umbrella*: no "I", "she", "why" or "suddenly" in the code, and `ABOVE(=+5) LONG` for the
  umbrella. All nine readings score 0.
- *He knew now…* `KNOW(=+5) | i` is read as "knew", "informed", "taught" or "told": the specification itself gives +5 = "know, inform, teach".

## Caveats

- Practice means 60 examples in the prompt of a small model. People practising for weeks may gain more; this does not measure that.
- Practice codes had been revised after a blind reading, the test codes had not, so practice shows a slightly different style.
- The reader is Haiku; a stronger reader was not tested here.
- Judges: exact agreement 66 %, ±1 100 %; error on anchors 0.50 / 0.30 / 0.30, all under the 0.8 limit.
- mc is 0.69 here and 0.87 in class1 on the same codes with other readers and judges: compare only within this run.
