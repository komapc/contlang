# names1 — do the English names of the roots mislead readers? (pre-registration, 2026-12-22, before readings)

**Question.** In [mask1](../mask1/README.md) Toki Pona texts were read worse with English labels than with invented words (−0.13, exploratory), possibly because
readers hold on to the label and pass over the wider meaning. The roots of min-co are such labels: `LAND(=-5)` is the sea, `SIDE(=-5)` a return. Does min-co gain from
names that mean nothing in English? Proposed by Claude, accepted by the user on 2026-12-22.

**Codes.** The 60 min-co codes of short1, arm rev, unchanged. bench2 part b is not touched.

**Arms (6 new blind readers each)**
- **eng** — the codes and the decoder instructions with the English root names;
- **inv** — the same with every one of the 45 root names replaced by an invented one, in the instructions as well. Each reader gets its own names.

The name of a root also tells its plain meaning. So that inv does not lose this information, the root list of **both** arms now says it: `GOOD (plain: good): -5 terrible …`.
Particles, marks, link words, values and quoted names are the same. `vocab.json` is the record of the names.

**Truly blind this time.** In mask1 the readers had seen commit titles and Claude's notes. Now every reader (Haiku) and judge (Sonnet) is a separate `claude -p` process
started in its own folder outside the repository, without settings, plugins or skills and with the tools Read and Write only (`run.py launch`). Checked before the start on a throwaway folder
with the same launcher (2 lines, not test sentences): its full log has no branch, commit title, project name, Toki Pona or note; the folder is no repository, its notes folder is empty,
there is no CLAUDE.md for the user or in a parent folder. The logs of all readers and judges are searched for the same words after the run. The instructions themselves say "min-co", in both arms.

**Judges:** 6, every reading by two, both arms mixed in equal parts, 10 anchors each; a judge with a mean anchor error above 0.8 is replaced.
Unfinished lines: rule of [short1](../short1/dec.md), returned once, to the same reader (its session is resumed). A process stopped by a safeguard, known by its message, is not run again
(`lost.json`); an arm with under 2 readers is unresolved. A process that failed technically and wrote nothing is started again.

**Measure:** inv − eng; paired bootstrap over sentences (5000, seed 0), 97.5 % interval. For information: readers resampled, without the lowest reader of each arm.

**Decision, fixed in advance:**
- **interval above 0** → English names mislead, by more than looking up invented names costs. Claude proposes to the user a test of other names for 2.0; the names are not changed by this run;
- **interval below 0** → English names help; the suspicion from mask1 does not hold for min-co, the names stay;
- **interval including 0** → no difference shown, the names stay. Misleading names and the cost of looking up could cancel out; this run cannot tell.

**What this does not show.** Nothing about people, who must learn the names by heart. The codes were written and revised by models that saw the English names, which favours eng.
Some invented names may still recall a word of some language; each reader has other names, so no single one weighs much.
Means are not comparable with short1: the instructions have the added plain meanings, and the readers are started differently.

**Claude's forecast:** eng 1.25, inv 1.1 (inv − eng −0.15).
