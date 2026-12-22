# hold1 — revision confirmed (+0.40), concrete roots not (+0.05), Toki Pona ahead by 0.50

Pre-registered: [dec.md](dec.md) (commit `997d31d`; notes `8e56155` before the readings, `863fbce` before judging). Script [run.py](run.py);
every sentence with codes and readings [result.txt](result.txt); codes [codes.json](codes.json), statistics [check.txt](check.txt).

## Result (bench1 hold, 60 sentences, codes from scratch, 4 blind readers per arm)

| | one (single pass) | rev (+ read-back and revision) | conc (rev + 150 word roots) | Toki Pona (revised too) |
|---|---|---|---|---|
| meaning 0–3 | 0.80 | 1.20 | 1.25 | **1.75** |
| share ≥ 2 | 9 % | 24 % | 30 % | **56 %** |
| readers | 1.01 / 0.97 / 0.38 / 0.84 | 1.36 / 1.13 / 1.09 / 1.23 | 1.46 / 1.24 / 1.21 / 1.11 | 1.81 / 1.73 / 1.75 / 1.72 |
| length per sentence | 7.8 words, 14.2 roots | 8.5 words, 15.4 roots | 8.6 words, 14.3 roots | 33 words, 25 without particles |

| 97.5 % intervals | over sentences (decides) | readers resampled too |
|---|---|---|
| rev − one | **+0.40 [+0.27 … +0.54]** | [+0.10 … +0.78] |
| conc − rev | **+0.05 [−0.08 … +0.19]** | [−0.20 … +0.30] |
| conc − tp | **−0.50 [−0.70 … −0.30]** | [−0.75 … −0.22] |

## Decision by the rule

- **Revision: confirmed.** Read-back with the completeness list becomes the standard way to write codes for 2.0. The gain was +0.43 on dev.
- **150 concrete roots: not confirmed.** +0.27 on dev did not repeat; the interval includes 0. By this rule no draft version is built from this list.
- **Toki Pona is ahead**, on 42 of 60 sentences (min-co with word roots ahead on 11, 7 equal).

Forecast: one 0.75, rev 1.1, conc 1.35, tp 1.8. Right except for the concrete roots (+0.25 expected).

## Reader r10

One reader of `one` (0.38) wrote word-by-word fragments in several lines and said so before judging. Without it rev − one is **+0.26 [+0.12 … +0.41]**:
the conclusion holds, but the size is probably nearer +0.3 than +0.4.

## Why the concrete roots did not help (exploratory)

- They were used in 49 of 60 sentences, 153 times. The gain is +0.23 [−0.05 … +0.53] where the English contains a word root (19 sentences) and −0.03 elsewhere.
- They help where they name the thing: *He was a Londoner, married, with three sons* 1.75 → 2.75; the baseball sentence 0.50 → 2.00.
- They do not repair the rest of the sentence. *She was blonde, and young, and nice and round in a tight white dress*: with `HAIR`, `WOMAN`, `SUN`
  still 1.0 ("the woman began to live, and her body was good at ball"); Toki Pona 3.0.
- On dev both arms revised the same codes. Here conc had its own encoders, which adds noise. A small effect is still possible; +0.2 is not shown.

## Caveats

- **Toki Pona had more room.** Its revision task said that several sentences per block are fine; the min-co task did not say so, which dec.md
  passed off as a format line. Its revision made texts 54 % longer (21.5 → 33 words); min-co grew by about 10 %. How much of the 0.50 this explains
  is unknown: across sentences the gap does not follow Toki Pona's relative length (r = −0.04). Toki Pona was not scored before revision.
- Model readers know Toki Pona from training. They do not know min-co.
- Different sizes: 195 roots in conc, 120 words in Toki Pona.
- Judges: exact agreement 64 %, ±1 99 %; anchor error 0.40–0.60 (limit 0.8). They score the three "1" anchors mostly 0 and the "2" anchors mostly 3, in all arms alike.
- Four codes of `one` were invalid and were kept; revision repaired them, as announced.
- The hold sentences are now used. The next confirmation needs new sentences.
