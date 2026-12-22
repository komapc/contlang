# dict1 — a real dictionary of 1000 common words makes sentences much clearer: 0.95 → 1.78, +0.83 [+0.55 … +1.10], but only for a reader who has learned it

Pre-registered: [dec.md](dec.md) (commit `8361c8e`; dictionary `2995e84`, before any sentence was coded; codes `8da4784`, before any reading; readings `37c4308`, before judging). Script [run.py](run.py);
the dictionary [dict.md](dict.md); codes [codes.json](codes.json); every sentence with its readings [result.txt](result.txt).

## Result (bench2 a, 60 sentences, blind readers)

| arm | readers | meaning 0–3 | share ≥ 2 |
|---|---|---|---|
| base — present codes | 8 | 0.95 | 13 % |
| **dict** — codes with the dictionary, reader knows it | 6 | **1.78** | **57 %** |
| unlearned — the same codes, reader does not know it | 8 | 0.83 | 9 % |

| difference | 95 % (sentences and readers resampled) |
|---|---|
| **dict − base** (decides) | **+0.83 [+0.55 … +1.10]** |
| dict − unlearned: what knowing the entries gives | +0.95 [+0.69 … +1.21] |
| unlearned − base: the codes alone | −0.12 [−0.27 … +0.03] |

## Decision by the rule

**At least +0.3 and the interval above 0: a dictionary works.** Claude proposes a confirmation on bench2 b. Whether the language gets a dictionary, and how large, is the user's decision.

Forecast: 1.10 → 1.45, unlearned 1.00, 45 % of words from the dictionary. The gain was underestimated by more than half.

## What the dictionary is

1000 frequent words in **966 entries to learn**, 2.2 roots per entry, all from the present 45 roots. 64 words had the code of another word at first; one round of corrections resolved them. 29 pairs of
entries differ by a single step of one value.

## Why more than the "ceiling" of lexn1 (+0.53)

There the codes were fixed and the hints covered 45 % of the words. Here the writer knows the dictionary and builds the sentence from it: **77 % of the words are entries**. Only about a third of
the entries used stand literally in the original; the others paraphrase it. So +0.53 was no ceiling for a writer who may choose words. The runs are not directly comparable, though.

## Which entries are used ([usage.py](usage.py), [usage.txt](usage.txt), exploratory)

| entries, by frequency | share of all words in these codes |
|---|---|
| first 100 | 21 % |
| first 300 | 47 % |
| first 500 | 58 % |
| all 966 | 77 % |

60 sentences use 250 different entries. The first 300 do more than half of the work, so a smaller dictionary may be worth its price better. That is not tested: a writer with 300 entries would write
other codes.

## What it does not solve

- **The entries cannot be guessed.** Without learning them the reader is no better off than with the present codes. The gain is bought by memory alone.
- Rare content words: *sprouted grains, chop suey* −0.56. Short sentences that were already clear can get worse: *He wants me to do everything for him* −0.88.

## Caveats

- **The learner is perfect.** A script writes the meaning next to the word, in English, so the reader partly reads English words. Nobody forgets or confuses entries. A person will gain less.
- Two of the eight readers of dict were stopped by a safeguard (`[bio]`) and by the rule not run again; the arm has 6 readers, and the interval takes this into account.
- Frequencies come from Brown, the source of the sentences too.
- The base codes were written on the same day by the same model and procedure, but in another run.
- Judges: exact agreement 69 %, ±1 100 %; anchor error 0.30–0.50 (limit 0.8).
- Logs were searched: no project name, run name or commit list; every writer and reviser had read the dictionary to the last line.
