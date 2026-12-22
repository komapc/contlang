# learn1 — is min-co unreadable, or just unlearned? (pre-registration, 2026-12-22, before readings)

Language: v1. **Question.** Every blind test so far used readers who see the language for the first time, with a reference
page only. How much of the loss disappears if the reader (a) is told to name things instead of describing them, or (b) has
practised on 60 translated sentences? Codes do not change. Chosen by the user on 2026-12-22; this goes ahead of the step fixed in
[class1](../class1/dec.md) (names on first mention).

**Arms** (bench1 dev, 60 sentences, codes of [v2b2](../v2b2/README.md), as in class1). Each differs from mc by one block:
- **mc** — the specification only;
- **name** — plus [the reading rule](tasks/name_rule.md) (its examples come from pipe, not from dev);
- **prac** — plus 60 pairs "code = English sentence" ([practice.json](practice.json)).

**Practice pairs:** the 60 holdout sentences of [pipe](../pipe/README.md) with the revised one-pass codes (E0V, file `W2.md`,
final block) and the original English. Checked: no sentence is in bench1 dev or hold; all 60 codes pass the current validator and use only
roots in the mc specification; density is close (5.7 words per sentence and 1.57 roots per word, against 5.4 and 1.56).
All 60 are used, good and bad. They were revised after a blind reading and the test codes were not, so practice shows somewhat better codes than the test has.

**Readers:** 3 new Haiku readers per arm, folder names do not reveal the arm. **Judges:** 3 Sonnet; every one of the 540
readings is scored by two judges, sheets are balanced by reader, plus 10 anchors each; 0–3 scale as before. 12 agents.
**Anchor rule:** a judge whose mean absolute error on the anchors is above 0.8 is replaced by a new one before arms are compared.

**Measures:** prac − mc and name − mc, paired bootstrap over sentences (5000, seed 0), 97.5 % intervals because there are two comparisons.

**Decision, fixed in advance:**
- **prac − mc ≥ +0.2 and the interval above 0** → practice matters: confirm on hold, with a control that gets the same 60 English sentences without codes;
- **name − mc ≥ +0.1 and the interval above 0** → confirm on hold, then propose the rule for the reader's specification;
- **interval below +0.2 for prac** → a page of practice does not rescue these codes; the next test is concrete roots on sentences;
- anything else → unresolved, not "no effect". The interval is about ±0.1, so the design can barely see +0.1.

**What this does not show.** The practice pairs also reveal what kind of sentences to expect (the same corpus, Brown), so a gain is
not yet proof that the language was learned. Reading 60 examples in a prompt is not how a person practises. Dev is heavily reused.

**Claude's forecast:** name +0.1, prac +0.2.
