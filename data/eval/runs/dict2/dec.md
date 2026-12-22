# dict2 — the dictionary on unused sentences, with 300 and with 966 entries (pre-registration, 2026-12-22, before any code or reading)

**Question.** [dict1](../dict1/README.md): a learned dictionary of 1000 common words raised the meaning from 0.95 to 1.78. Does this hold on sentences no run has used, and how much of it is left with
300 entries, which are far easier to learn? Accepted by the user on 2026-12-22.

**Earlier runs.** lexn1 simulated 300 / 1000 / 3000 words with hints on fixed codes: +0.17 / +0.53 / +0.82. In dict1 the first 300 entries made up 47 % of all words of the codes, but the
writer had all 966 at hand. No run gave a writer 300 entries.

**Dictionary.** The file of dict1 as it is, nothing corrected. **d300** = its first 300 entries (by frequency), **d1000** = all 966 entries. The user was asked
about 300 and 1000 words; 300 entries cover 321 words, 966 entries 1000.

**Sentences.** bench2 b, 60 sentences, never used before. After this run they are used.

**Arms.** All codes are written anew in this run by the same procedure (Sonnet writes, a blind Haiku reader reads back, Sonnet revises once, form errors are corrected once): **base** without a
dictionary, **d300**, **d1000**. As in dict1 a script puts the agreed meaning after every word that is an entry; this stands for a reader who has learned that dictionary.
There is no arm for readers who have not learned it: dict1 showed no gain for them (−0.12 [−0.27 … +0.03]).
Writing, reading back and revising go in parts of 10 sentences, so that a stopped process costs few of them.

**Readers and judges.** 30 blind readers (Haiku), 10 per arm, each reads all 60 sentences in one arm. 15 judges (Sonnet), meaning 0–3, every reading by two, 10 anchors each; a judge with a mean anchor error
above 0.8 is replaced.

**Measure:** d1000 − base and d300 − base, mean over sentences. Two decisions, so 97.5 % intervals; sentences and, inside each arm, readers are resampled (5000, seed 0).

**Decision, fixed in advance:**
- **confirmed** for a size if its gain is at least +0.3 and its interval is above 0;
- both confirmed and d300 gives at least half of the gain of d1000 → Claude recommends the 300 entries, as the better price per unit learned;
- both confirmed and d300 gives less than half, or only d1000 confirmed → Claude puts both prices before the user and recommends no dictionary of 300;
- only d300 confirmed → Claude recommends the 300 entries and reports that more entries did not show more;
- none confirmed → the result of dict1 is not confirmed, Claude recommends no dictionary.
The point estimate decides about the half; its interval is reported. It is computed only if d1000 is confirmed. A size with fewer than 5 readers left is undecided. Stops are reported by arm.
Whether the language gets a dictionary is the user's decision in every case; their principle is that learned compounds should ideally not exist.

**Stopped or failed agents.** As in dict1: a process stopped by a safeguard is not run again (a missing reader or judge; the sentences of a stopped writer, reader-back or reviser are dropped from all
arms; `lost.json`). A process that failed technically and wrote nothing is started again.

**What this does not show.** The learner is perfect and reads the meanings in English, so the gain is an upper bound for a person, for both sizes. Every arm has one set of codes: the interval
covers sentences and readers, not the luck of one writing; this matters most for d1000 − d300. The dictionary and the sentences both come from Brown.

**Claude's forecast:** base 1.00, d300 1.40 (+0.40), d1000 1.70 (+0.70).

## Amendment 1 (2026-12-22, after the first writing, before any reading)

A safety classifier stopped two writers before they wrote anything (base, sentences 11–20; d300, sentences 31–40), and one writer (base, 21–30) left out sentence 28 after such a stop. The launcher
called the first two a technical failure, because the processes reported the stop in their own words; the script now recognises this. By the rule nothing is run again: sentences 11–20 and 31–40 are
dropped from all arms. Of the third writer only sentence 28 is dropped, since its other nine codes are complete. **39 of 60 sentences remain;** the decision rule is unchanged, the intervals get wider.
If a reader stopped in this way leaves out lines, the lines are missing values.

Also before any reading: the network failed during the revision. Two revisers (base and d300, sentences 1–10) had written nothing and were started again, as the rule allows; a third (d1000, 1–10) had
written all ten codes before the failure and was kept.
