# field1 — the rule is met (+0.09 for fields in roots), but the gain is the same where there is no field: no effect of the fields shown

Pre-registered: [dec.md](dec.md) (commit `abf0993`; readings `4e70389`, before judging). Script [run.py](run.py); list [fields.json](fields.json), choice [themes.json](themes.json);
every sentence with all readings [result.txt](result.txt).

## Result (60 sentences of bench2 a, the min-co codes of short1)

| | none | root (`LA [ { LAND(=-5) \| o } ]`) | eng (`LA [ sea ]`) |
|---|---|---|---|
| meaning 0–3 | 0.89 | **0.98** | 0.92 |
| share ≥ 2 | 12 % | 12 % | 13 % |
| readers | 0.98 / 0.85 / 0.99 / 0.85 / 0.90 / 0.97 / 0.45 / 1.12 | 0.81 / 1.07 / 0.93 / 1.22 / 1.12 / 0.88 / 0.82 | 1.18 / 1.03 / 0.79 / 0.41 / 1.08 / 0.97 / 0.92 / 0.97 |

| 97.5 % intervals | over sentences | readers resampled too | without the lowest reader of each arm |
|---|---|---|---|
| root − none (decides) | **+0.09 [+0.02 … +0.16]** | [−0.11 … +0.32] | +0.06 [−0.02 … +0.13] |
| eng − none (decides) | **+0.03 [−0.05 … +0.11]** | [−0.23 … +0.27] | +0.04 [−0.04 … +0.12] |
| eng − root | −0.06 [−0.14 … +0.01] | [−0.32 … +0.16] | −0.02 [−0.09 … +0.05] |

## Decision by the rule

**root is above 0, so by the rule a closed list on existing roots "works" and a confirmation on part b may be proposed.** By the definition in dec.md the result is borderline:
both checks include 0.

**Claude advises against that confirmation.** A check made after the result, not in dec.md:

| root − none | |
|---|---|
| 50 sentences with a field | +0.09 [+0.01 … +0.17] |
| 10 sentences **without** a field (the line is the same in all arms) | +0.09 [−0.03 … +0.19] |

A field cannot help where there is none. The equal gain points to the readers: one reader of none was very weak (0.45), and the arms have only 7–8 readers. Ten sentences are few, and a
general effect of the longer instructions is not excluded, but an effect of the fields themselves is not shown. The English field, which should do at least as well, did not gain either.

The rule itself was too weak: its interval resamples sentences, not readers, so luck with readers can pass it. Later runs should decide on the interval that resamples both.
The same weakness applies to the +0.18 of the English theme in [theme1](../theme1/README.md), also borderline there; a coarse list of 20 did not repeat it.

Forecast: none 0.85, root 0.92, eng 0.95.

## Form of the mark (user, 2026-12-22, during the run)

`LA` is ambiguous (sentence 29, see dec.md); the user agreed to another particle. Claude proposed `RE` before the field. The user turned it round: **theme `RE` rheme**, for example
`{ FIGHT(=+5) | o } RE …`, so that the theme before it may be anything and not only one word of a list. Not tested; this run used LA.

## Caveats

- r1 (root) was stopped by a safeguard (`[bio]`) and by the rule not run again: 7 readers.
- 20 fields cover the sentences loosely: 10 have none, some are odd (wind and rain: sea; 0.94 lower with the English name, 2.00 → 1.06).
- Readings that contain the English field name: none 9 %, root 29 %, eng 25 %. The field often gets into the translation, though the instructions forbid it.
- Single sentences only. Logs of all readers, judges and both preparing processes are clean. No line was returned as unfinished.
- Judges: exact agreement 73 %, ±1 100 %; anchor error 0.20–0.40 (limit 0.8).
