# re1 — a free theme (`X RE …`) does not help readers of paragraphs: −1.6 points [−5.2 … +2.1]

Pre-registered: [dec.md](dec.md) (commit `558547e`; readings `3caec1a`, before judging). Script [run.py](run.py); codes [codes.json](codes.json);
every paragraph with its themes and readings [result.txt](result.txt).

## Result (10 paragraphs of bench1 dev, 24 blind readers, each with 5 paragraphs of either kind)

| | plain | re | re − plain |
|---|---|---|---|
| share of facts | **45.0 %** | 43.4 % | **−1.6 [−5.2 … +2.1]** (decides: paragraphs and pairs of readers resampled) |
| codes e1 | 47.4 % | 46.1 % | −1.3 |
| codes e2 | 41.0 % | 41.4 % | +0.4 |
| codes e3 | 46.5 % | 42.6 % | −3.9 |

Largest difference in one paragraph: p3d 42 % → 31 %. No paragraph gains more than 2 points.

## Decision by the rule

**The interval includes 0: no effect shown. RE is not put forward as an aid to understanding; whether to have it for expression is the user's decision.**

The design with both arms in every reader was more precise than expected: the interval leaves no room for a gain above about 2 points on these texts. That is a stronger statement than
"nothing seen", but it holds for these 10 paragraphs, these readers and one-pass codes.

Forecast: plain 42 %, re 45 %. Wrong about the direction.

## What it looks like

The theme is itself a code to be guessed, and readers usually put it into the translation as a heading. Two examples from the same text (p10d, a woman waiting for John):

- `{ JOIN WANT(=+5) RULE | o } PI "Linda" RE` — "Linda's marriage", but also "A fan club for Linda";
- `[ "Linda" { WANT(=+5) | i } E "John" ] RE` — "Linda loves John", understood by all four readers, and still not more facts (plain 38 %, re 47 %, four readings each, too few to tell).

Together with theme1 and field1: naming the theme or field in roots has shown no gain of its own in any of the three forms, composed freely, from a closed list, or as a free phrase over a paragraph.

## Caveats

- The code after RE was not shortened. A theme that replaces repeated words, as in Toki Pona or in ordinary speech, was not tested.
- All 30 themes stand at the start of a paragraph; nobody set a second one.
- Judges: 6, exact agreement 73 %, ±1 100 %; controls: original paragraph 100 %, another paragraph 0 %. No agent was stopped by a safeguard.
- Logs of all readers, judges, encoders and theme writers were searched: no project name, run name or commit list (one match in r8 was a chance string in encoded data).
- Two encoders numbered their lines; the numbers were dropped in both arms.
