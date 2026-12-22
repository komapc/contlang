# pick1 — three codes per sentence, keep the best-read one (pre-registration, 2026-12-22, before any code or reading)

**Question.** Now a sentence gets one code, revised once ([lang/v2/encoding.md](../../../../lang/v2/encoding.md)). If three independent codes are written and revised, and blind readers choose
between them, does the chosen code also do better with new readers? On single words choosing gave +24 points on the 25 words of 120 where it changed the code, but only
+3.1 [−1.1 … +7.8] over all words ([lex2](../lex2/README.md)). Accepted by the user on 2026-12-22.

**An earlier rejection.** [reader2](../reader2/README.md) found no proven gain from choosing codes by a reader model (+4.7 % [−4.0 … +13.3], single words). There a model trained on vectors
predicted how a code would be read, and chose among codes found by mathematics. Here nothing is predicted: several blind readers read each code, and the codes are written and revised by a
strong model. The user was not told about reader2 before agreeing; Claude tells the user while the run is going on.

**Sentences:** bench2 a, 60, already used in short1 and mask1. bench2 b stays untouched for a confirmation.

**Codes.** Language v1 (roots and grammar of v2 are the same). Sets A, B, C: each written from scratch by its own 3 Sonnet encoders (20 sentences each), read back by its own Haiku
readers, revised once by its own Sonnet revisers; tasks unchanged from write1. Codes that break the rules go once to a new process that corrects only the form; what is still wrong
stays and is reported.

**Selection.** 9 blind Haiku readers in 3 trios. A reader gets each sentence once, a third of them from each set; a trio together reads all three codes. So every code has 3 readings.
6 Sonnet judges score them 0–3, each reading by two. The code with the highest mean is chosen; tied codes share the choice equally (the mean of their results is used).

**Test.** 12 new Haiku readers in 4 trios, dealt in the same way, and 6 new judges. They see neither the choice nor the sets. They may read while the selection is
still being judged, because they read all codes; the choice is committed before their readings are judged.

**Measure:** chosen code − ordinary code, where the ordinary code is the mean of the three sets: what one gets by writing a single code. Both come from the same readers and judges.
**The deciding 95 % interval resamples sentences and trios of readers together** (5000, seed 0).

**Decision, fixed in advance:**
- **at least +0.2 and the interval above 0** → choosing works; Claude proposes a confirmation on bench2 b;
- **interval above 0, less than +0.2** → real, but small for about three times the work plus the selection; not proposed as a standard step;
- **interval includes 0** → no effect shown;
- **below 0** → choosing hurts.

**Stopped or failed agents.** A process stopped by a safeguard is not run again (`lost.json`): an encoder, read-back reader or reviser drops its 20 sentences from all sets; a reader or
judge is a missing value. A process that failed technically and wrote nothing is started again. A judge with a mean anchor error above 0.8 is replaced.

**What this does not show.** The choice uses judges who know the original, so it is a way of writing, not of reading. Readers who choose and readers who test are the same model.
The run does not compare with one code improved by the same amount of work in another way, nor with Toki Pona.

**Claude's forecast:** ordinary 1.20, chosen 1.38 (+0.18).
