# mask1 — is Toki Pona ahead because the readers already know it? (pre-registration, 2026-12-22, before readings)

**Question.** Model readers know Toki Pona from training and see min-co for the first time. In [hold1](../hold1/README.md) and [short1](../short1/README.md)
Toki Pona was 0.5 ahead. How much of that is left when its words are replaced? Proposed by Claude, accepted by the user on 2026-12-22 (arm mask);
arm gloss was added by Claude before the start, for the reason below.

**Texts.** The 60 final Toki Pona texts of short1 and its min-co codes of arm rev. Nothing is encoded again; bench2 part b is not touched.

**Arms**
- **tp** — Toki Pona as it is: the 5 readings of short1;
- **mask** — the same texts, every one of the 120 words replaced by an invented one, the same dictionary with the invented words, in their alphabetical order.
  The language is not named. Each of the 5 readers gets its own vocabulary, so that no single set of invented words decides;
- **gloss** — the same texts, every word replaced by one English label in capitals (`jan` → PERSON, `li` → PRED), same dictionary. The labels were chosen by Claude
  from the dictionary meanings before the readings (`run.py`, LABELS). Reason: min-co roots are
  English words, while invented words must be looked up one by one. If mask alone fell, that could be the cost of looking up and not lost familiarity. Gloss is the fair neighbour of min-co;
- **rev** — min-co, usual revision: the 5 readings of short1.

Besides the words, two things differ from the instructions of tp: the header does not name the language (the tp readers were told "Toki Pona"), and the meaning
of `pu`, "the official book", is now "a certain book". Kept: the meanings, the roles of the particles, the word order, the names (also `Sonko`, `Inli`). `vocab.json` is the record of the words.

**Agents (20):** 10 new blind readers (Haiku, 5 per arm, the prompt of short1), 10 judges (Sonnet, 60 readings of each arm for every judge). The judges score the readings of all four arms mixed,
the old ones again too; every reading by two judges, 10 anchors each, a judge with a mean anchor error above 0.8 is replaced.
Unfinished lines, safeguard stops and `lost.json`: as in [short1](../short1/dec.md); an arm with under 2 readers is unresolved.

**Was the language recognised?** After its text is saved, each new reader is asked, in these words: "Did the language remind you of one you already knew?
Which one, and what gave it away?" Counted per arm: how many name Toki Pona.

**Measures:** mask − rev and gloss − rev; paired bootstrap over sentences (5000, seed 0), 97.5 % intervals.

**Decision, fixed in advance:**
- **mask − rev above 0** → the advantage is not explained by knowing the word forms. Next step: test one feature borrowed from Toki Pona texts in min-co;
- mask − rev not above 0, **gloss − rev above 0** → the advantage survives when the words are as readable as min-co roots; the drop of mask is the cost of
  looking up or lost familiarity, which this run cannot separate. Same next step;
- **neither above 0** → without its own words Toki Pona has no shown advantage here. The 0.5 is not used as a target for min-co any more.
- **If 3 or more of the 5 readers of the arm that carries the conclusion name Toki Pona**, the first two outcomes read "not separated from familiarity": the
  advantage survives, but the readers may have read through the disguise.

The test is one-sided: a fall to the level of min-co says much, survival says less. mask − tp is a lower bound on the share of familiarity, mixed with the cost of looking up.

**For information:** mask − tp, gloss − tp, gloss − mask, tp − rev; readers resampled; without the lowest reader of each arm.

**What this does not show.** Readers can still recognise the grammar of Toki Pona (`li`, `e`, `pi`, `la` keep their places), and the texts were written and
revised by models that know it. So a surviving advantage may still contain some familiarity, and does not carry over to people. The readings of tp and rev are
older than those of mask and gloss (same day, model and prompt), and their scores in short1 are known: 1.72 and 1.20. Texts differ in length (30.9 words against 7.5).

**Claude's forecast:** tp 1.7, mask 1.35, gloss 1.6, rev 1.2.

**Notes added during the readings (2026-12-22).** Reader m2 (mask) was stopped by a safeguard ("[bio]"); by the rule it is not run again (`lost.json`).
Reader m1 mentioned "the min-co notes in memory": the readers get Claude's project notes, which name Toki Pona and its lead (not the sentences). This makes
recognition easier here and applies to every arm and probably to earlier runs as well. Found during the readings, before judging.
All other 9 readings are complete; the rule for unfinished lines returned nothing.

**Note added after scoring (2026-12-22).** The logs show more than the note above says: every reader also saw the commit title of this pre-registration, which names Toki Pona. The recognition check is void; see README.
