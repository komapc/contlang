# min-co 2.0 — optional dictionary

[dictionary.txt](dictionary.txt) lists 966 entries for 1000 frequent English words: `meaning = ROOTS | FORM`, the most frequent first. Each entry fixes which combination of roots stands for a common meaning.

**It is optional.** The language is complete without it: 45 roots, axes, marks and grammar, which it does not change. A learner who wants to understand more learns entries from the top, as many as they like.

## Rules

- An entry is an ordinary word made of 1–3 of the 45 roots. It adds no root and no rule.
- **Writing with the dictionary:** use the entry when the sentence says its meaning, with exactly its roots and values. Do not use the roots of an entry for another meaning.
- Marks (tense, number, negation …) are free. The part of speech may change if the meaning changes only accordingly (*decide*, *decision*).
- Everything else is built from roots as before.
- **Writing for a reader who may not know it:** write without the dictionary. That is the default.

## What it gives

Meaning of a sentence, 0–3, from blind readers. "Knows" means knows every entry of that size.

| run | sentences | no dictionary | knows the first 300 | knows all 966 | all 966, reader does not know them |
|---|---|---|---|---|---|
| [dict1](../../data/eval/runs/dict1/README.md) | 60 | 0.95 | — | 1.78 | 0.83 |
| [dict2](../../data/eval/runs/dict2/README.md) (confirmation) | 39, new | 1.01 | 1.50 | **2.04** | — |

- Confirmed by the rule fixed in advance: all entries +1.03 [+0.73 … +1.33], the first 300 +0.49 [+0.24 … +0.76].
- The first 300 entries give about +0.16 per 100 learned, the rest about +0.08. No size is prescribed.
- Without learning, the codes are not clearer: −0.12 [−0.27 … +0.03] against codes without the dictionary. Some harm is not ruled out.
- Scores are comparable only within a run.

## Limits

- **The gain is an upper bound for a person.** The test reader forgot nothing and saw the meaning in English next to each entry. No person has learned the dictionary yet.
- The entries cannot be guessed reliably; the gain is bought by memory.
- 29 pairs of entries differ by a single step of one value and are easy to confuse.
- Rare words outside the dictionary are still often lost.
- Order and choice of words come from Brown, a corpus of written American English of 1961.

## In experiments

By default codes are written without the dictionary. A run that uses it says so in its `dec.md`, with the number of entries.

- Writer and reviser: append [tasks/dict_enc.md](tasks/dict_enc.md) to the encoder specification and give them the entries as files. In the tests they came in up to three parts, each to be read to the last line.
- Blind reader: append [tasks/dict_dec.md](tasks/dict_dec.md) to the reader specification. The meaning is put after each entry by a script, `{ … }<house>` (see [dict1/run.py](../../data/eval/runs/dict1/run.py)).
- The read-back and revision of [encoding.md](encoding.md) stay obligatory.

`dictionary.txt` and both task files are exact copies of those tested. `tests/test_versions.py` checks every entry against the rules of v2.
