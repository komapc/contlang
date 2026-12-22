# hold1 — does write1 hold on new sentences, and how far is Toki Pona? (pre-registration, 2026-12-22, before codes and readings)

Language: v1, Toki Pona as reference. **Question.** [write1](../write1/README.md) found on dev that revising the codes gives +0.43 and 150 concrete
word roots another +0.27. Do both hold on sentences that nobody tuned anything on, with codes written from scratch?
Chosen by the user on 2026-12-22, together with Toki Pona.

**Sentences:** bench1 hold, 60. No 2.0 run has encoded or read them; learn1, write1 and roots6 only used the list to exclude these sentences
(from example sentences, from the noun counts behind the word roots, and from an item list). Sentences 30 and 32 were in the older run `closed`; they stay in.

**Arms**
- **one** — v1, one pass (Sonnet, 20 sentences per encoder), as codes are written now, with no check for invalid codes, so rev − one
  includes repairing them;
- **rev** — the codes of `one`, revised once: one blind Haiku reading, then a Sonnet reviser with the completeness list
  ([write1/tasks/revise.md](../write1/tasks/revise.md), unchanged);
- **conc** — v1 + the [150 word roots](../write1/word_roots.json), unchanged: encoded from scratch with them, then the same reading and revision;
- **tp** — Toki Pona (specification of [base1](../base1/README.md)), encoded, then the same reading and revision
  ([task](tasks/revise_tp.md), only the format lines differ), so that both languages get the same effort.

**Agents (49):** 9 encoders, 9 read-back readers (20 sentences each), 9 revisers, 16 new blind readers (Haiku, 4 per arm), 6 judges (Sonnet;
every reading scored by two; 10 anchors each; a judge with a mean anchor error above 0.8 is replaced).
Codes that break the rules go back to the same reviser once; what is still wrong is kept and reported.
**If an agent is stopped by a safeguard** it is not run again, and it is recorded in `lost.json`:
- encoder, read-back reader or reviser: its 20 sentences are dropped from all arms;
- blind reader: its arm has fewer readers; with fewer than 2 in an arm, the comparisons of that arm are unresolved;
- judge: its readings keep the other judge's score; if two judges are stopped, the run pauses and the user decides.

**Measures:** rev − one, conc − rev, conc − tp; paired bootstrap over sentences (5000, seed 0), 97.5 % intervals.
A second interval that also resamples readers is reported for information, because the two conc readers in write1 differed by 0.33;
the decision uses the first interval, as in write1.

**Decision, fixed in advance:**
- **rev − one ≥ +0.2 and the interval above 0** → confirmed: read-back with the completeness list is the standard way to write codes for 2.0;
- **conc − rev ≥ +0.2 and the interval above 0** → confirmed: a draft version with concrete roots is worth building; how many roots is the user's decision;
- interval above 0 but the gain under +0.2 → real but small; interval including 0 → not confirmed;
- **conc − tp** decides nothing. It says how much is left: interval above 0 → min-co ahead, below 0 → behind, otherwise not distinguishable.

**For information:** conc − rev by whether the English contains a word root; length of the codes by arm.

**What this does not show.** conc has 195 roots against 120 words of Toki Pona, so it is not a comparison at equal size.
Model readers know Toki Pona and the English word roots from training; they do not know min-co's own roots.
conc − rev now includes a separate encoder run, so it is noisier than in write1.

**Claude's forecast:** one 0.75, rev 1.1, conc 1.35, tp 1.8 (rev − one +0.35, conc − rev +0.25, conc − tp −0.45).

**Notes added after the codes, before the readings (2026-12-22).** No agent was stopped. Two revisers fixed form errors once: conc 1 had written the
placeholder `LINK` literally in 13 codes, rev 3 had one misplaced mark. The dictionary check in `run.py` missed the word `a`; corrected
(it only reports, no code depends on it). Rules and thresholds are unchanged.

**Notes added after the readings, before judging (2026-12-22).** All 16 readers finished. Reader r10 (arm one) reported that five of its lines (41, 42, 43, 58, 60)
are unfinished fragments. It is kept, because no rule for this was set in advance; rev − one is also reported without it, for information.
