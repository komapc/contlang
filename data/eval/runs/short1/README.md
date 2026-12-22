# short1 — short clauses not adopted (−0.14, borderline "hurt", resting on one reader); Toki Pona still well ahead

Pre-registered: [dec.md](dec.md) (commit `91785d5`; codes `7b57b0c`, readings `269a21b`, both before judging). Script [run.py](run.py);
every sentence with codes and readings [result.txt](result.txt); codes [codes.json](codes.json), statistics [check.txt](check.txt).

## Result (bench2 part a, 60 new sentences, blind readers)

| | rev (usual revision) | short (several short clauses) | Toki Pona (same permission) |
|---|---|---|---|
| meaning 0–3 | 1.20 | 1.07 | **1.72** |
| share ≥ 2 | 19 % | 18 % | **53 %** |
| readers | 1.26 / 1.27 / 1.06 / 1.26 / 1.18 | 0.60 / 1.21 / 1.26 / 1.20 | 1.67 / 1.74 / 1.74 / 1.67 / 1.78 |
| length per sentence | 7.5 words, 13.1 roots, 1.38 clauses | 9.2 words, 15.6 roots, 2.13 clauses | 30.9 words, 3.2 sentences |

| 97.5 % intervals | over sentences (decides) | readers resampled too |
|---|---|---|
| short − rev | **−0.14 [−0.27 … −0.00]** | [−0.52 … +0.16] |
| short − tp | **−0.65 [−0.85 … −0.44]** | [−1.05 … −0.32] |
| rev − tp (for information) | −0.52 [−0.69 … −0.35] | [−0.73 … −0.31] |

## Decision by the rule

- **Verdict by the rule: short clauses hurt** (interval below 0), borderline: the upper bound is −0.001, and −0.001 to −0.010 with other bootstrap
  seeds. They are not adopted; the usual revision stays. The instruction was followed (+0.75 clauses per sentence, threshold +0.5), so this is a real test.
- **Interpretation, not the rule:** the harm rests on one reader, r4 (0.60; the other three 1.20–1.26). Without the lowest reader of each arm, as announced
  in dec.md, the difference is −0.02 [−0.17 … +0.13]. Without r4 alone, computed after the result, +0.02 [−0.12 … +0.16]. So harm is doubtful,
  and no version shows a gain; a small one, up to about +0.15, is not excluded.
- **Toki Pona** is above short on 48 of 60 sentences and above rev on 47 (5 equal). Within this run the distance is no smaller
  with the permission (short − tp −0.65) than without it (rev − tp −0.52). The permission that Toki Pona had in hold1 gave min-co nothing here.

Forecast: rev 1.25, short 1.4, tp 1.85. Right for rev, wrong for the sign of short − rev.

## Exploratory

- No sign that sentences which got more extra clauses did better: short − rev is −0.22 with no extra clause (25 sentences), −0.07 with one (27), −0.12 with two or more (8).
- Sentence length does not matter: −0.14 up to 12 English words, −0.14 above.

## Caveats

- **Readers.** r3 (short) was stopped by a safeguard and by the rule not run again, so short has 4 readers. r4 reported less care on lines 8–60, and the
  scores agree (computed after the result): 1.00 on its lines 1–7 (the other short readers on the same sentences 1.05), 0.55 on lines 8–60 (others 1.25).
  Its lines were complete sentences, so the rule returned nothing, and its scores count in the main result.
- A session restart interrupted 13 readers before they wrote anything; they were started again. The texts of r1 and r4 were restored from the agent logs;
  every line of r4 was matched to its code, and ten were compared by eye: they are in the right places.
- Toki Pona without the extra point was not run, so its own gain from it is unknown. Model readers know Toki Pona from training and not min-co.
- Each arm had its own 3 revisers; differences between them are part of the noise.
- The sentences are shorter than in hold1, so means are not comparable between the runs.
- Judges: exact agreement 62 %, ±1 98 %; anchor error 0.20–0.60 (limit 0.8).
- bench2 part b (60 sentences) is still not encoded or read.
