# mask1 — with other words Toki Pona loses about half of its lead (1.85 → 1.51) and stays above min-co (1.22); not separated from familiarity

Pre-registered: [dec.md](dec.md) (commit `e761e7d`; readings `b95fde3`, before judging). Script [run.py](run.py); words of every reader
[vocab.json](vocab.json); every sentence with the new readings [result.txt](result.txt); recognition answers [recognised.md](answers/recognised.md).

## Result (60 sentences of bench2 a, the texts of short1, all readings judged together)

| | Toki Pona | mask (invented words) | gloss (English labels) | min-co (rev) |
|---|---|---|---|---|
| meaning 0–3 | **1.85** | 1.51 | 1.38 | 1.22 |
| share ≥ 2 | 67 % | 42 % | 32 % | 24 % |
| readers | 1.77 / 1.85 / 1.91 / 1.88 / 1.86 | 1.53 / 1.49 / 1.52 / 1.48 | 1.33 / 1.43 / 1.31 / 1.38 / 1.42 | 1.16 / 1.31 / 1.12 / 1.32 / 1.18 |

| 97.5 % intervals | over sentences | readers resampled too |
|---|---|---|
| mask − rev (decides) | **+0.29 [+0.11 … +0.47]** | [+0.07 … +0.49] |
| gloss − rev (decides only if mask fails) | +0.16 [+0.00 … +0.32] | [−0.05 … +0.35] |
| mask − tp | −0.35 [−0.46 … −0.24] | [−0.48 … −0.20] |
| gloss − tp | −0.48 [−0.59 … −0.36] | [−0.62 … −0.33] |
| gloss − mask | −0.13 [−0.20 … −0.06] | [−0.25 … −0.02] |
| tp − rev | +0.64 [+0.47 … +0.80] | [+0.43 … +0.83] |

## Decision by the rule

- **mask − rev is above 0: the lead is not explained by knowing the word forms alone.** Masked Toki Pona is better on 41 of 60 sentences, min-co on 19.
- All 4 readers of mask named Toki Pona (3 were enough), so by the rule the verdict is **"not separated from familiarity"**.
- **The recognition check itself is void: the readers had been told.** See "The readers were not blind" below. Their answers do not show that the grammar gives the language
  away, and mask may be too high, because its readers could use what they know of Toki Pona.
- Next step by the rule: test one feature borrowed from Toki Pona texts in min-co.

About half of the lead (0.35 of 0.64) went away with the words. That is familiarity with the words mixed with the cost of looking up 120 invented ones; this run cannot split it.
Gloss needs no looking up and fell further, which speaks against looking up as the main cause, unless the labels themselves mislead (exploratory).
So the plain gap between the two languages in hold1 and short1 overstates what Toki Pona's design gives, at least for model readers.

Forecast: tp 1.7, mask 1.35, gloss 1.6, rev 1.2. Wrong about gloss: I expected English labels to be easier than invented words.

## English labels were worse than invented words (exploratory)

Same texts, same dictionary, and yet −0.13. A possible reason is that readers hold on to the label and pass over the other meanings. Two illustrations,
picked from the four sentences where gloss lost most against mask, not a count:

- `MAKE HEAD THEY` (`lawa`: head, mind, control, lead, rule) — gloss "drove them out of their mind"; mask "death to their own leadership". Original: political suicide.
- `TO SKIN` (`selo`: outer layer, skin, shell) — gloss "up to the skin"; mask "toward the outer shell". Original: pulled the pocket inside out.

This matters for min-co, **whose roots are also single English words** with a wider meaning behind them. Whether its readers are misled in the same way is not tested.
The labels were one fixed set chosen by Claude, and unluckily chosen ones may be part of the effect.

## The readers were not blind (found after scoring)

Every agent started from this session receives the session's context: the git branch, the last five commit titles and the index of Claude's project notes.
Checked in the logs:

- **mask1:** all 9 readers and both judges checked saw the commit title "mask1: pre-registration — Toki Pona with other words, against min-co, on the short1 texts" and
  the note "Toki Pona ahead 0.50". Claude wrote that title just before starting them.
- **short1:** the three readers and one judge checked saw that run's title ("several short clauses against the usual revision, next to Toki Pona") and the same note.
  Runs before that were started in the same way and were not checked.
- Nobody saw test sentences or which arm a text belongs to: there are none in the notes and titles, and the agents were told to open only their own folder.
  The full note files were not passed on, only the index.

What follows: in short1 the context was the same for all arms, so its differences are not biased in an obvious way. Here it was not: tp and rev were read with the context
of short1, mask and gloss with that of mask1. In both runs readers and judges knew the question and the earlier result,
and expectation can favour Toki Pona. That is not measured. Later runs need neutral branch names, commit titles and notes before any agent starts.

## Caveats

- m2 (mask) was stopped by a safeguard and by the rule not run again, so mask has 4 readers.
- The readings of tp and rev are those of short1. Judged again here they got 1.85 and 1.22 (1.72 and 1.20 there): scores are comparable only within a run.
- The instructions of tp name the language, those of mask and gloss do not (but the commit title did).
- The texts were written by models that know Toki Pona, and are about four times as long in words as the min-co codes.
- Judges: exact agreement 70 %, ±1 99 %; anchor error 0.30–0.50 (limit 0.8).
