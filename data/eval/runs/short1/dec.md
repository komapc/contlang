# short1 — several short clauses instead of one dense sentence (pre-registration, 2026-12-22, before codes and readings)

Language: v1, unchanged; only the manner of writing differs. Toki Pona as reference.
**Question.** In [hold1](../hold1/README.md) revised Toki Pona was 0.50 ahead. Its reviser was told that several sentences are fine and its texts grew by
54 %; the min-co reviser was not told so, and its codes grew by about 10 %. Does min-co gain when it may also say one sentence in several
short simple clauses? Proposed by Claude, accepted by the user on 2026-12-22.

**Sentences:** [bench2](../../items/bench2/pick.py) part a, 60 new Brown sentences, 6 of each genre, same filter as bench1. Part b (60) is not encoded or read.
They are a little shorter than the hold set (12.1 against 13.5 words), so means are not comparable with hold1.

**Arms**
- **rev** — v1, one pass, one blind reading, then the usual revision ([write1/tasks/revise.md](../write1/tasks/revise.md), unchanged);
- **short** — the same first codes and the same reading as rev, revised with [one more point](tasks/revise_short.md): short simple clauses with one
  verb each, the subject named again, an unusual thing may be explained, length does not matter;
- **tp** — Toki Pona, encoded, read, and revised with [the same extra point](tasks/revise_tp.md).

rev and short differ only in that point and the line about `;`. Unlike hold1, both languages now get the same permission.

**Agents (42):** 6 encoders (Sonnet, 20 sentences each), 6 read-back readers (Haiku), 9 revisers (Sonnet), 15 new blind readers (Haiku, 5 per arm),
6 judges (Sonnet; every reading scored by two; 10 anchors each; a judge with a mean anchor error above 0.8 is replaced).
Codes that break the rules go back to the same reviser once; what is still wrong is kept and reported.
**Was the instruction followed?** Checked after the revision and before any reader starts: short must have at least 0.5 more clauses per sentence
than rev (`;` + 1). If not, the readers are not started and the result is "not tested", not "no gain".
**Pilot of the new point** (hold1 sentences 21–40, already used; one reviser per language, no readers): min-co 2.3 clauses against 1.45 in the hold1
revision, 19.2 roots against 15.5, no invalid codes, 17 nested or context clauses against 14; Toki Pona 4.1 sentences against 2.85, 41 words
against 35. The wording was not changed after the pilot. The sentence about keeping links was added before it.
**Unfinished lines** (new, after reader r10 of hold1): before judging, `run.py fragments` lists lines with code signs, an ellipsis or under 3 words; and, if a
reader has 10 or more lines with under 8 % function words, those lines too (on hold1 this finds 27 lines of r10 and 0–6 for each of the other 15
readers, so only r10 would be returned for it). They go back to that reader once, with the request to write full sentences. What is still a fragment is kept.
**If an agent is stopped by a safeguard** it is not run again, and it is recorded in `lost.json`: encoder, read-back reader or reviser — its 20 sentences
are dropped from all arms; blind reader — its arm has fewer readers, under 2 the arm is unresolved; judge — the other judge's score stands,
with two judges stopped the run pauses and the user decides.

**Measures:** short − rev, short − tp; paired bootstrap over sentences (5000, seed 0), 97.5 % intervals. Intervals that also resample readers
are for information, as before; so are the same differences without the lowest reader of each arm.

**Decision, fixed in advance:**
- **short − rev ≥ +0.2 and the interval above 0** → short clauses become the standard manner for 2.0 codes;
- interval above 0 but the gain under +0.2 → real but small, not adopted because the codes get longer;
- interval including 0 → no gain shown, the usual revision stays; interval below 0 → short clauses hurt;
- **short − tp** decides nothing; it says how much of the distance is left when both languages may write at length.

**For information:** rev − tp; words, roots and clauses per sentence; short − rev for English sentences up to 12 words and longer.

**What this does not show.** Toki Pona without the extra point is not run, so its own gain from it is unknown, and rev − tp does not repeat
the 0.50 of hold1. Whether people find the longer text easier. Model readers know Toki Pona from training and not min-co.
The arms come from separate reviser runs, 3 per arm, so a difference between revisers is part of the noise.

**Claude's forecast:** rev 1.25, short 1.4, tp 1.85 (short − rev +0.15, short − tp −0.45).

**Notes added after the codes, before the readings (2026-12-22).** No agent was stopped. No invalid codes. The instruction was followed: 2.13 clauses in short
against 1.38 in rev before the fix below. One reviser of short had quoted two common English words, "tsunami" and "chop suey", which the spec forbids and the
script does not detect; both lines went back once and are now written with roots. "real" stays quoted in all arms (the sentence is about that word), and so does the variable "i".

**Notes added during the readings (2026-12-22).** The session restarted while the readers worked. r1 and r4 had finished; their texts were restored from the agent
logs. The other 13 had written nothing and were started again with the same prompt. Then reader r3 (short) was stopped by a safeguard ("[bio]"); by the rule it is
not run again (`lost.json`), so short has 4 readers.
All 14 readings are complete; the rule for unfinished lines returned nothing (0–9 lines with few function words per reader).
