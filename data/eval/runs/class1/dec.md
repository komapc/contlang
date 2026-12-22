# class1 — does a class marker on nouns make min-co readable? (pre-registration, 2026-12-22, before tags and readings)

Language: v1. **Question.** [diag1](../diag1/README.md) showed that meaning is lost in decoding words. A min-co noun says
*what it is like* but rarely *what sort of thing it is*: `ABOVE(=+5) LONG | o` fits an umbrella and a beam equally well. Would
a small closed set of 12 noun classes (person, animal, plant, food, body, clothing, tool, place, stuff, event, text, idea)
fix a useful part of that? Chosen by the user from four ideas on 2026-12-22.

**Arms** (bench1 dev, 60 sentences, codes of [v2b2](../v2b2/README.md), unchanged):
- **mc** — the codes as they are;
- **cls** — the same codes, with `:class` added to each word with part of speech `o` (164 of 326 words). Nothing else changes.

Classes are assigned by Sonnet taggers who see the English and the code ([tasks/tag.md](tasks/tag.md)). Two taggers each tag
everything; tagger 1 is used, tagger 2 only measures agreement. The cls reader gets the mc specification plus
[the class note](tasks/class_note.md).

**Readers:** 3 new Haiku readers per arm. mc is re-read, so both arms have readers of the same model and day. Folder names do not
reveal the arm. **Judges:** 3 Sonnet, 360 readings split equally, 30 shared items each, 10 anchors, 0–3 scale as in diag1.
11 agents in all.

**Measure:** cls − mc, paired bootstrap over sentences (5000, seed 0).

**Decision, fixed in advance:**
- cls − mc ≥ +0.3 and the interval above 0 → build version v2d with classes and check it on the hold set;
- otherwise → drop the idea as a priority and try names on first mention, on paragraphs. If the interval is above 0 but the
  gain is under +0.3, report it as a real but small effect.

**For information only:** tagger agreement; gain by number of nouns that are not `SOMEONE`; examples.

**What this does not show.** The encoder did not plan for classes: with them it might write better codes, so this is not a
strict ceiling. The tagger sees the English, as an encoder would. A real encoder may tag less accurately.
Dev has been used by many runs, so a positive result needs hold.

**Claude's forecast:** +0.3 (range told to the user: +0.3 … +0.5), about even odds of passing the rule. Only about 2.7 nouns
per sentence get a class, and many of them are `SOMEONE`, where the class adds nothing.
