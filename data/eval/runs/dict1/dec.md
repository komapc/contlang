# dict1 — a real shared dictionary of 1000 common words (pre-registration, 2026-12-22, before any entry, code or reading)

**Question.** The meaning of sentences is lost in content words: a reader has to guess what three roots stand for. If writer and reader share a dictionary of ready-made words, built from the
present 45 roots, how much clearer do sentences get? Accepted by the user on 2026-12-22.

**Earlier runs.** [lexn1](../lexn1/README.md) simulated such a dictionary with hints taken from the original sentence: 300 words +0.17, 1000 words +0.53, 3000 words +0.82. That is a ceiling: no real
dictionary existed. [lex](../lex/README.md), [lex2](../lex2/README.md): codes of single words. The branch `eval-lexs` planned a dictionary in sentences for the model of the site and stopped before
any result (key limit). [hold1](../hold1/README.md): 150 additional *roots* gave +0.05 with revision.

**Tension with a principle of the user.** Learned compounds should ideally not exist, but this is negotiable. So the run asks whether the price could be worth paying, not whether to pay it.
Entries are written by a model; the older rule that only the mathematical coder may write codes was lifted by the user on 2026-11-07.

**The dictionary.** The most frequent lemmas of Brown (ranks of lexn1) without function words. 23 Sonnet processes write one entry each per word (up to 3 roots, the most common meaning, no
context); they see neither the sentences nor the purpose of the test. Entries with the same code or an error go back, up to three rounds; words of near meaning may share an entry; what is still wrong is dropped.
The first 1000 words that remain are the dictionary; if fewer remain, the run goes on with them. The number of words and the number of
entries, which is what has to be learned, are both reported. If the finished list shows a systematic fault, the rule is changed by an amendment before any sentence is coded. Entries are not tested by reading and not chosen by hand.

**Sentences.** 60 of bench2 a, already used in short1 … pick1, so the baseline codes exist. bench2 b stays untouched for a confirmation.

**Arms** (8 blind readers, Haiku, each; every reader reads all sentences in one arm):
- **base** — set A of pick1: Sonnet writes, a blind reader reads back, Sonnet revises once;
- **dict** — new codes, the same procedure, writer and reviser have the dictionary. The reader sees the agreed meaning after every word that is an entry, put there by a script
  (`{ PLACE LIVE | o }<house>`): this stands for a person who has learned the dictionary;
- **unlearned** — the codes of dict without these meanings: a reader who does not know the dictionary.

**Judges.** 12 (Sonnet), meaning 0–3, every reading by two, 10 anchors each; a judge with a mean anchor error above 0.8 is replaced.

**Measure:** dict − base, mean over sentences. **The deciding 95 % interval resamples sentences and, inside each arm, readers** (5000, seed 0).

**Decision, fixed in advance:**
- **at least +0.3 and the interval above 0** → a dictionary works; Claude proposes a confirmation on bench2 b; size and adoption are the user's decision;
- **interval above 0, less than +0.3** → it helps, but too little for 1000 things to learn; Claude recommends to close the idea;
- **interval includes 0** → no effect shown, closed;
- **below 0** → it hurts, closed.

**For information:** dict − unlearned (what knowing the entries gives), unlearned − base (are the codes themselves better or worse), share of words that are entries.

**Stopped or failed agents.** A process stopped by a safeguard is not run again: a reader or judge is a missing value, sentences of a stopped writer are dropped from all arms, words of a stopped
dictionary process pause the run (`lost.json`). A process that failed technically and wrote nothing is started again.

**What this does not show.** The learner is perfect: nobody forgets or confuses an entry, not even two that differ by one step of a value (their number is reported), and the meanings are English words. The frequency list comes from Brown, the source of the sentences too, so the
coverage is somewhat flattering. The base codes were written on the same day by the same model, but in another run.

**Claude's forecast:** base 1.10, dict 1.45 (+0.35), unlearned 1.00; 45 % of words are entries.
