# field1 — a closed list of 20 fields, each a fixed code on existing roots, given by LA (pre-registration, 2026-12-22, before readings)

**Question.** In [theme1](../theme1/README.md) a field named before the text helped when it was an English word (+0.18, borderline) and not when it was a code composed anew for each text
(+0.01). The user asked whether the fields can be described within the language, without anything new. Proposal, accepted by the user on 2026-12-22: 20 fields and no others, each with a
fixed code of one or two existing roots that the reader finds in the dictionary, and no new mark: `LA [ { LAND(=-5) | o } ] …`.

**Codes.** The 60 min-co codes of short1, arm rev (bench2 part a, a development set by now), unchanged. Part b is not touched.

**Fields.** Eight were fixed by Claude, who knows the sentences, and shown to the user before the run: war, sea, law, art, technology, trade, food, health. The other 12 were added by one
process (Sonnet) that saw the roots and these eight, not the sentences ([fields.json](fields.json)). Another (Sonnet) saw the sentences and the English names with descriptions, not the
codes, and chose a field for each sentence or "nofield" ([themes.json](themes.json)). Both taken as they came, also where the choice is odd (34, wind and rain: sea; 36, sun and moon: history).
10 sentences have no field; they are the same in all arms and stay in the main measure, since a writer would meet such texts too.

**Arms (8 blind readers each, Haiku)**
- **none** — the codes as they are;
- **root** — `LA [ { LAND(=-5) | o } ] …`; the instructions list the 20 codes with a description of three words;
- **eng** — `LA [ sea ] …`; the same list with English names instead of the codes. Shows what is lost by writing the same field in roots.

**A collision, found before the run.** The code of sentence 29 itself begins with `LA [ { FIGHT(=+5) | o } ]` ("in combat"), exactly the field war. With the field in front it stands twice.
So LA is not free of ambiguity. In a language that adopted this, a separate mark or a rule would be needed; the run does not decide that.

**Blind, judges, unfinished lines, safeguard stops:** as in [theme1](../theme1/dec.md), with 12 judges (Sonnet), every reading by two.

**Measure:** root − none and eng − none; paired bootstrap over sentences (5000, seed 0), 97.5 % intervals (two contrasts). For information: eng − root, readers resampled, without the
lowest reader of each arm, without the 10 sentences that have no field. If the deciding interval excludes 0 but one of the first two checks includes it, the result is called borderline.

**Decision, fixed in advance:**
- **root above 0** → a closed list on existing roots works. Claude proposes to the user a confirmation on part b; nothing enters the language before that;
- **root not above 0, eng above 0** → even with a fixed list roots do not carry the field. For single sentences Claude proposes to drop fields written in roots; own words for fields
  would be new units and are the user's decision;
- **neither above 0** → fields from a closed list of 20 are dropped for single sentences.
Paragraphs, where one field serves many words, stay untested in every case.

**Caveats known now.** Readers have the list in front of them; a person would have to remember 20 pairs. Means are not comparable with theme1.

**Claude's forecast:** none 0.85, root 0.92, eng 0.95.
