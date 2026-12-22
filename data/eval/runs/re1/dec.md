# re1 — theme RE rheme on paragraphs (pre-registration, 2026-12-22, before readings)

**Question.** The user's form: `X RE …`, where X is the theme and may be anything (a word, two linked words, a name, a clause), and what follows is said about it. On single sentences
a field written in roots showed no effect of its own ([theme1](../theme1/README.md), [field1](../field1/README.md)). In a paragraph one theme serves several sentences. Does it help the
reader there? Accepted by the user on 2026-12-22.

**Texts.** The 10 paragraphs of bench1 dev (36 sentences) and their frozen facts, [base1/facts.json](../base1/facts.json). The hold paragraphs are not touched.

**Codes.** Three processes (Sonnet) each encoded all 10 paragraphs in one pass with the instructions of min-co v1. Three others saw the paragraphs, the codes and the rule of RE and only
added themes: the rest of the code is the same in both arms, checked by script ([codes.json](codes.json)). They could set several themes in a paragraph; all 30 got exactly one, at the start.

**Arms, within the reader.** plain — the codes; re — the same with the theme. 24 blind readers (Haiku) in 12 pairs, 4 pairs for each set of codes. A reader gets all 10 paragraphs, 5 plain
and 5 with a theme, in random order under neutral numbers; the other reader of the pair gets the opposite. So no reader sees a paragraph twice, and a strong or weak reader counts in both
arms alike. The instructions are the same for everybody and explain RE. This answers the weakness found in field1, where the difference came from the readers.

**Judges:** 6 (Sonnet), every reading by two; each fact 0, 1 or 2; score = share of the maximum. Each judge also gets 4 controls: two original paragraphs with their own facts (mean at
least 80 %) and two with the facts of another (at most 20 %); a judge that fails is replaced. A process stopped by a safeguard is not run again (`lost.json`); its paragraphs are missing
values and its partner's stay out of the paired difference. A process that failed technically and wrote nothing is started again.

**Measure:** re − plain in percentage points, within pairs and paragraphs. **The deciding 95 % interval resamples paragraphs and pairs of readers together** (5000, seed 0).

**Decision, fixed in advance:**
- **above 0** → a theme helps in paragraphs. Claude proposes to the user a confirmation on the hold paragraphs;
- **includes 0** → no effect shown. RE is not put forward as an aid to understanding; whether to have it for expression is the user's decision;
- **below 0** → themes hurt; the same, with the warning.
With 10 paragraphs only a large effect can be seen, probably 8 points or more.

**What this does not show.** The theme adds words, and it can add information (`"Rome"` in p5d); the run does not separate this from understanding the other words better. The codes were not
shortened where the theme makes words superfluous. Means are not comparable with base1 or v2b2.

**Claude's forecast:** plain 42 %, re 45 %.
