# write1 — better-written codes, then concrete roots (pre-registration, 2026-12-22, before codes and readings)

Language: v1. **Question.** [learn1](../learn1/README.md) suggests the meaning is mostly gone before the reader starts: the best of nine
readings is 1.18 of 3. How much comes back (a) if the codes are revised after a blind reading and checked for completeness, and
(b) if the writer also has 150 concrete word roots? Chosen by the user on 2026-12-22.

**Arms** (bench1 dev, 60 sentences). All start from the same [v2b2](../v2b2/README.md) codes, so a new encoder run is not part of the difference:
- **base** — those codes unchanged (as in class1 and learn1). Two of them contain a root that does not exist (sentences 10 and 28), two lack
  a form mark (22, 27); they stay as they are;
- **rev** — the codes revised by Sonnet, who sees the English, the code, one blind Haiku reading of it, the encoder specification and
  [the revision task](tasks/revise.md) with a completeness list;
- **conc** — the same inputs and the same task, but the specification also has [150 word roots](word_roots.json)
  ([note](tasks/word_roots.md)); its readers get them too.

**Word roots** are picked by [a rule](pick_roots.py), not by hand: the most frequent concrete Brown nouns, bench1 sentences
removed. They were fixed before any code was written.

**Agents (19):** 1 read-back reader (Haiku, not used again); 3 revisers per arm (Sonnet, 20 sentences each); 3 new readers per
arm (Haiku); 3 judges (Sonnet), every reading scored by two, 10 anchors each, a judge with a mean anchor error above 0.8 is replaced.
A code that breaks the rules goes back to the same reviser once; what is still wrong is kept and reported.

**Measures:** rev − base and conc − rev, paired bootstrap over sentences (5000, seed 0), 97.5 % intervals.

**Decision, fixed in advance:**
- **rev − base ≥ +0.2 and the interval above 0** → read-back and the completeness list become the standard way to write codes
  for 2.0 tests, after a check on hold;
- **conc − rev ≥ +0.2 and the interval above 0** → concrete roots go into the next draft version, after a check on hold. Their number
  stays the user's decision;
- interval below +0.2 → that step is not enough and is not the next priority; anything else → unresolved.

**For information:** conc − rev separately for sentences whose English contains one of the word roots and for the others (the gain by
identity against the gain by composition); words and roots per sentence by arm; best of nine readings.

**What this does not show.**
- rev bundles read-back with the completeness list; they cannot be told apart here (read-back alone gave +0.32 in [pipe](../pipe/README.md)).
- The list was written after looking at failures on dev, so dev favours it. Its wording has no dev example.
- conc measures word roots available at revision, not encoding from scratch with them.
- The reviser and both groups of readers are the same models as in the read-back, so codes may fit Haiku in particular.
- A word root is an English word: a person has to learn 150 more items, the model reader already knows them.

**Claude's forecast:** rev − base +0.35; conc − rev +0.2.

## Amendment (after the readings, before any judging)

Reader r4 (arm conc) was stopped by a model safeguard (API error, category "bio") and wrote no usable result. It was not run again.
conc therefore has **2 readers** instead of 3, 480 readings are judged instead of 540, and conc − rev is less precise. The thresholds do not change.
