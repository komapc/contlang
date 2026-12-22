# pron1 — own words for pronouns: pronouns kept 61 % → 97 %, meaning of the sentence +0.05 [−0.08 … +0.17], no effect shown

Pre-registered: [dec.md](dec.md) (commit `5a1a2bb`; codes `92b5149`, before any reading; readings `6a47f4d`, before judging). Script [run.py](run.py); codes [codes.json](codes.json);
every sentence with its readings [result.txt](result.txt).

## Result (79 already used sentences with I, you, he, she, we, they; the same codes, 153 words replaced; 12 blind readers per arm)

| | old (descriptions with SOMEONE) | new (I YOU HE SHE WE THEY) | new − old, 95 % |
|---|---|---|---|
| meaning 0–3 | 1.17 | 1.22 | **+0.05 [−0.08 … +0.17]** (decides: sentences and readers resampled) |
| share ≥ 2 | 20 % | 25 % | |
| every pronoun of the sentence is in the reading | 61 % | **97 %** | +36 points [+26 … +47] |
| roots per code | 15.0 | 13.5, with a personal word counted as a root, except I | |

Only sentences resampled: [−0.00 … +0.10].

## Decision by the rule

**The interval includes 0: no effect on the meaning is shown,** and by the rule no confirmation is proposed. A gain up to about +0.17 is not excluded. Whether the words enter the language is
the user's decision; this run gives them one clear merit, the pronouns themselves.

Forecast: 1.20 → 1.32, pronouns 60 % → 85 %. Right about the pronouns, too optimistic about the meaning.

## Which pronouns were lost ([kept.py](kept.py), [kept.txt](kept.txt), exploratory)

| | sentences | kept old | kept new |
|---|---|---|---|
| he | 45 | 49 % | 99 % |
| she | 10 | 27 % | 95 % |
| they | 13 | 69 % | 88 % |
| I | 15 | 97 % | 99 % |
| we | 10 | 98 % | 100 % |
| you | 5 | 100 % | 100 % |

`SOMEONE(=+5)`, with N+3 for we, and `SOMEONE(=+3)` already work. Only he, she and partly they need anything. HE and SHE alone would bring most of the effect at the price of two words, but
that was not tested as an arm of its own.

## Why the meaning hardly moves

"The man" instead of "he" costs the judges little: the main point is lost elsewhere, in content words. *They cringed under sodden covers…*: both arms have "they", and both have ships, sailors and
wet cords. This agrees with closed and conj, where better function words did not make sentences clearer either.

## Caveats

- The arms have different readers, so chance in the readers is in the interval and widens it.
- The words are English and known to the model; a person would learn six more units.
- The codes were written without these words. What a writer would do with the freed roots is not tested.
- The section for the readers of new also says that `SOMEONE SEX(=+5)` is a man; the effect of words and explanation is not separated.
- Of 86 sentences 7 were dropped: 6 codes had no word for the pronoun, in one the two marking processes disagreed.
- Judges: exact agreement 73 %, ±1 100 %; anchor error 0.20–0.50 (limit 0.8). No agent was stopped. Reader r10 ended with an empty line "41.", which the script skips.
- Logs of all processes were searched: no project name, run name or commit list.
