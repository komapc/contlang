# min-co 2.0 — how codes are written

A code of a sentence is not finished after the first draft. **Read-back and one revision are an obligatory part of writing it.**
This is a rule about the way of writing. Roots, axes, marks and grammar are not affected.

## Steps

1. **Draft.** The writer encodes the sentence with the encoder specification.
2. **Blind reading.** Another model, in a separate process, gets only the reader specification and the code ([tasks/readback.md](tasks/readback.md)). It gives the meaning
   of every word, then the whole sentence. It must not see the original.
3. **Revision.** A reviser gets the encoder specification, the original, the code and the reading ([tasks/revise.md](tasks/revise.md)). It keeps what was read right, changes what was
   misread, then goes through the completeness list: who, to whom and whose; negation; time; connections (why, if, although); how much; what the sentence is about.
4. **Form check.** `scripts/mincode/validator.py --lang v2`. A code with errors goes back to the reviser once; what is still wrong is reported.

One round, not more. On single words a second round gave nothing (73 % → 73 %, [lex2](../../data/eval/runs/lex2/README.md)); on sentences it has not been tested. Both task files are exact copies of those used in the confirmed experiment. They expect every word in
braces, so build both specifications with `scripts/eval/prepare.py spec enc|dec sents OUT.md --lang v2 --braces`.
Append the task to the specification. In the reader specification first delete the heading `## Task` and the paragraph under it, otherwise the reader
gets two tasks; keep the line `WORD BOUNDARIES` that follows.
Built this way, the reader specification is the one of the experiment, and the encoder specification differs from it in one introductory sentence.

**The reviser must be a strong model.** In write1 and hold1 the writer and the reviser were Sonnet and the reader Haiku. When gpt-5-mini did all three steps, revision gave nothing
(+0.01 [−0.13 … +0.15], [mini](../../data/eval/runs/mini/README.md)). Sonnet revising the codes and readings of gpt-5-mini gave +0.19 [+0.02 … +0.36], under the threshold
of that run ([mini2](../../data/eval/runs/mini2/README.md)).

## Evidence

| run | sentences | one pass | with revision | difference, 97.5 % interval over sentences |
|---|---|---|---|---|
| [write1](../../data/eval/runs/write1/README.md) | 60, dev | 0.73 | 1.16 | +0.43 [+0.27 … +0.60] |
| [hold1](../../data/eval/runs/hold1/README.md) | 60, new | 0.80 | 1.20 | **+0.40 [+0.27 … +0.54]**, confirmed by the rule fixed in advance |

An earlier run without the completeness list, [pipe](../../data/eval/runs/pipe/README.md) (60 held-out sentences), points the same way: 1.03 → 1.35, +0.32 [+0.12 … +0.51], 95 % interval, exploratory arm.
Scores are comparable only within a run.

Meaning is scored 0–3 by judges from the answers of new blind readers. All codes were in min-co v1; the roots and templates of v2 are still the same.

- One weak reader in hold1 enlarges the gain. Without that reader it is +0.26 [+0.12 … +0.41].
- With readers resampled too, the interval in hold1 is [+0.10 … +0.78].
- Codes get longer: from 7.8 to 8.5 words per sentence in hold1, from 5.4 to 7.5 in write1.
- Read-back helps without the list too (pipe). How much the list adds is unknown: in write1 and hold1 they were tested together. The gain in hold1 includes the repair of four invalid codes.
- Revision can make a single sentence worse (an example is in write1).
- Toki Pona, revised in the same way, stays ahead (1.75 in hold1, against 1.25 for min-co with 150 extra word roots).

## Scope

- **Sentences.** The step is obligatory only here.
- **Single words:** read-back and revision without the list gave 64 % → 71 % read close, +6.5 points [+1.9 … +11.2] ([lex](../../data/eval/runs/lex/README.md)), less than the 10 points
  required in advance. Not obligatory.
- **Paragraphs** have not been tested with this step.
- **Experiments on 2.0** use revised codes for sentences by default. A run that needs one-pass codes says so in its `dec.md`. Compare arms only when both got the same treatment.
- The site and the worker stay on v1 and are not affected.
