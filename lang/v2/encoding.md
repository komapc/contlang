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

One round, not more: further rounds have not been tested. Both task files are exact copies of those used in the confirmed experiment. They expect every word in
braces, so build both specifications with `scripts/eval/prepare.py spec enc|dec sents OUT.md --lang v2 --braces`.
Append the task to the specification. In the reader specification first delete the heading `## Task` and the paragraph under it, otherwise the reader
gets two tasks; keep the line `WORD BOUNDARIES` that follows.
Built this way, the reader specification is the one of the experiment, and the encoder specification differs from it in one introductory sentence.

In the experiments the writer and the reviser were Sonnet and the reader Haiku. Other combinations have not been tested.

## Evidence

| run | sentences | one pass | with revision | difference, 97.5 % interval over sentences |
|---|---|---|---|---|
| [write1](../../data/eval/runs/write1/README.md) | 60, dev | 0.73 | 1.16 | +0.43 [+0.27 … +0.60] |
| [hold1](../../data/eval/runs/hold1/README.md) | 60, new | 0.80 | 1.20 | **+0.40 [+0.27 … +0.54]**, confirmed by the rule fixed in advance |

Meaning is scored 0–3 by judges from the answers of new blind readers. All codes were in min-co v1; the roots and templates of v2 are still the same.

- One weak reader in hold1 enlarges the gain. Without that reader it is +0.26 [+0.12 … +0.41].
- With readers resampled too, the interval in hold1 is [+0.10 … +0.78].
- Codes get longer: from 7.8 to 8.5 words per sentence in hold1, from 5.4 to 7.5 in write1.
- Reading and list were tested together; which of them brings the gain is unknown. The gain in hold1 includes the repair of four invalid codes.
- Revision can make a single sentence worse (an example is in write1).
- Toki Pona, revised in the same way, stays ahead (1.75 in hold1, against 1.25 for min-co with 150 extra word roots).

## Scope

- **Sentences.** Paragraphs and single words have not been tested with this step.
- **Experiments on 2.0** use revised codes for sentences by default. A run that needs one-pass codes says so in its `dec.md`. Compare arms only when both got the same treatment.
- The site and the worker stay on v1 and are not affected.
