# theme1 — does one theme word before a text help the reader? (pre-registration, 2026-12-22, before readings)

**Question.** Meaning is lost in single words (diag1). A theme (`court`, `kitchen`, `navy`) given once before the text narrows the guess for all its words together,
at the price of one mark to learn. Noun classes (class1) did not help, but they qualified each word on its own and only by category. Proposed by Claude, accepted by
the user on 2026-12-22.

**Codes.** The 60 min-co codes of short1, arm rev (bench2 part a), unchanged in all arms. Part a has been used in short1, mask1 and names1 and counts as a development set;
part b is not touched.

**Themes.** One separate process (Sonnet) saw only the 60 English sentences and was told to name the field of each in one English noun: not a summary, no word of the sentence and no synonym
(checked only: no shared word beginnings).
Another (Sonnet) saw only the list of theme words and wrote each as one min-co word of 1–3 roots. Both were made once and taken as they came: [themes.json](themes.json).

**Arms (6 blind readers each, Haiku)**
- **none** — the codes as they are;
- **root** — `THEME { MOVE ABOVE(=+5) ART(=-5) | o } : …`, the theme in min-co roots. This is the arm that could become a rule of the language;
- **eng** — `THEME aviation : …`, the same theme in English. The ceiling: a theme that is understood for certain.

root and eng have one more section in the instructions, "Theme", the same but for the form of the example. The theme is to be used for choosing meanings, not translated.

**Blind.** Every reader and judge is a separate process outside the repository (launcher of [names1](../names1/dec.md)); logs are searched afterwards.
**Judges:** 9 (Sonnet), every reading by two, arms mixed, 10 anchors each; a judge with a mean anchor error above 0.8 is replaced. Judges see the original and the reading, not the theme.
Unfinished lines: rule of [short1](../short1/dec.md), returned once to the same reader. A process stopped by a safeguard is not run again (`lost.json`); an arm with under 2 readers
is unresolved. A process that failed technically and wrote nothing is started again.

**Measure:** eng − none and root − none; paired bootstrap over sentences (5000, seed 0), 97.5 % intervals (two contrasts). For information: eng − root, readers resampled,
without the lowest reader of each arm.
If one of the last two includes 0 while the deciding interval does not, the result is called borderline. There is no minimum size of the effect.
Also for information, because a theme can be copied into the translation without reading any code word better:
- both contrasts without the 8 sentences whose theme names a state or event of the sentence and not a field, listed now: 18 crowd, 27 intimacy, 42 emergency, 46 morality, 47 fear,
  48 illness, 49 violence, 57 admiration;
- the share of readings that contain the English theme word, by arm.

**Decision, fixed in advance:**
- **eng not above 0** (interval includes 0 or is below) → the idea is closed for single sentences, whatever root does; if root alone is above 0, this is reported as a contradiction, not as a success;
- **eng above 0, root above 0** → Claude proposes to the user a confirmation on part b; nothing enters the language before that;
- **eng above 0, root not** → a theme helps when it is understood, roots do not carry it well enough. Claude proposes a short closed list of learned themes; its size is the user's decision.

**What this does not show.**
- A theme adds information about the sentence, it does not only help to choose between meanings. For the language both count, since the theme is a part of the code, but the run does not separate them.
- Some themes come close to the content of their sentence (`illness`, `footwear`, `shipbuilding`), which favours eng.
- With single sentences the theme costs one word for each; its natural place is a paragraph, where one theme serves many words. That is not tested here.

- Means are not comparable with names1: its instructions had added plain meanings of the roots.

**Claude's forecast:** none 1.0, root 1.1, eng 1.25.
