# pron1 — own words for I, you, he, she, we, they (pre-registration, 2026-12-22, before any replacement or reading)

**Question.** Now a personal pronoun is described: he = `{ SOMEONE(=-5) SEX(=+5) | o }`, often read as "a man" or "some men". Do six own words, `I YOU HE SHE WE THEY`, make sentences easier
to understand? Accepted by the user on 2026-12-22.

**Earlier runs.** [closed](../closed/README.md) put the pronouns on the axis of SOMEONE and at the same time added owners and prepositions made of roots: pronouns were kept more often
(36/40 against 28/40), the meaning got worse (−0.23), on sentences with he/she/they −0.10 [−0.38 … +0.17]. The codes were written anew there. No run with separate words was found.

**Change against what the user was told.** Claude had announced 27 sentences of bench2 a. That count included `it` and the variable `i`; with the six words there are 21, too few.
So the run takes all already used sentences with these pronouns that have revised codes: bench2 a (21, set A of pick1), bench1 dev (32, `rev` of write1), bench1 hold (33, `rev` of hold1).
bench2 b stays untouched. The user is told while the run is going on.

**Arms.** old — the codes as they are. new — the same codes; only the words that stand for one of the six pronouns are replaced, by script. Two independent Sonnet processes mark these words;
a word is replaced if both marked it with the same pronoun. The marks D and N of a replaced word go, the rest of its form stays. Sentences without a replaced word are dropped from both arms.
Disagreements are reported. `it` is not touched.

**Readers.** 24 blind readers (Haiku), 12 per arm. The sentences are split into two blocks; a reader reads one block, so every code has 6 readings. Readers of old get the present reader
specification, readers of new the same with one more section about the six words. That is why the arms cannot share readers: whoever knows that HE exists reads `SOMEONE SEX(=+5)` as "a man".

**Judges.** 8 (Sonnet), meaning 0–3, every reading by two, 10 anchors each; a judge with a mean anchor error above 0.8 is replaced.

**Measure:** new − old, mean over sentences. **The deciding 95 % interval resamples sentences and, inside each arm and block, readers** (5000, seed 0).

**Decision, fixed in advance:**
- **at least +0.1 and the interval above 0** → own words help; Claude proposes a confirmation on bench2 b, with codes written from the start with the six words;
- **interval above 0, less than +0.1** → real but too small to pay for six more words;
- **interval includes 0** → no effect shown;
- **below 0** → they hurt.
Whether the words enter the language, and how many words it has, is the user's decision in every case.

**For information:** share of readings that contain every pronoun of the original (counted by script); result by source.

**Stopped or failed agents.** A reader or judge stopped by a safeguard is not run again and is a missing value (`lost.json`); a stopped marking process pauses the run. A process that failed
technically and wrote nothing is started again.

**What this does not show.** The words are English, so a model knows them; a person would have to learn six more. The codes were written without the words, so what a writer could do
with the freed roots is not tested.

**Claude's forecast:** old 1.20, new 1.32 (+0.12); pronouns kept 60 % → 85 %.
