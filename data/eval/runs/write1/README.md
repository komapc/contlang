# write1 — revising the codes +0.43, concrete roots another +0.27: both pass

Pre-registered: [dec.md](dec.md) (commit `a0c0cef`, before codes and readings; amendment `0ed37f7`, before judging). Script
[run.py](run.py); every sentence with codes and readings [result.txt](result.txt); codes [codes.json](codes.json), statistics
[check.txt](check.txt), word roots [word_roots.json](word_roots.json).

## Result (bench1 dev, 60 sentences; all arms start from the same codes)

| | base (codes as they were) | rev (read-back + completeness list) | conc (rev + 150 word roots) |
|---|---|---|---|
| meaning 0–3 | 0.73 | 1.16 | **1.43** |
| share ≥ 2 | 8 % | 17 % | **37 %** |
| readers | 0.72 / 0.73 / 0.72 | 1.27 / 1.12 / 1.08 | 1.59 / 1.26 |
| words / roots per sentence | 5.4 / 8.5 | 7.5 / 12.7 | 7.2 / 11.9 |

- **rev − base = +0.43 [+0.27 … +0.60]** (97.5 %): passes the +0.2 bar.
- **conc − rev = +0.27 [+0.08 … +0.46]**: passes the +0.2 bar, but on two readers (below).
- For information: conc − rev is +0.43 [+0.02 … +0.83] where the English contains a word root (17 sentences) and
  +0.20 [−0.01 … +0.41] where it does not (43). So part of the gain may be composition, but that is not shown.

Forecast +0.35 and +0.2: close, slightly low.

**By the rule both steps now go to the hold set.** Nothing in the language changes before that.

## Examples

- *A farm provides a wholesome and healthful environment for children*: rev `LAND DO THING` "The ship gives good and lively gifts";
  conc `FARM … FOR CHILD` "A farm provides a healthy place for children" (3.0).
- *Suddenly I understood why she had the umbrella*: base 0; rev has I, she and why, but the umbrella is "a tall rope" (1.0);
  conc `HAT HAND | o FOR { WATER SKY | o }` was read once as "an umbrella for the rain", once as "a glove for the rain". Umbrella is not a word root.
- Revision can hurt: *…a very severe shock to the bride* fell from 2.17 to 1.00.

## Caveats

- **conc has 2 readers, not 3.** The third was stopped by a model safeguard and not run again. The two differ a lot (1.59 and 1.26, and the best rev
  reader has 1.27); the interval covers the choice of sentences, not the choice of readers.
- The codes are about 40 % longer than base. The gain is partly paid for in length; conc is no longer than rev.
- rev bundles read-back and the completeness list. The list was written after looking at dev failures, so dev favours it.
- Word roots were available at revision only, not when encoding from scratch.
- A word root is an English word that the model reader already knows. A person would learn 195 roots instead of 45.
- Compare only within this run: base is 0.73 here and 0.69–0.87 in learn1 and class1.
- Judges: exact agreement 72 %, ±1 100 %; anchor error 0.30 / 0.40 / 0.40.
