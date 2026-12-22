"""re1 (dec.md): theme RE rheme on paragraphs. The same codes with and without a theme; every reader gets half of the paragraphs of each kind.

    P=.venv/bin/python; S=data/eval/runs/re1/run.py
    $P $S enc SC    → SC/enc/e1..e3 (paragraph codes);        launch SC enc
    $P $S theme SC  → SC/theme/e1..e3 (adds `theme RE`);      launch SC theme
    $P $S keep SC   → codes.json;  read SC → plan.json, SC/read/r1..r24;  launch SC read
    $P $S judges SC → pairs.json, SC/judge/s1..s6;            launch SC judge
    $P $S score SC  → result.txt, answers/, judge/
Every agent is a separate process outside the repository (launcher of names1). lost.json: {"readers": [], "judges": []}.
"""
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent
RUNS = D.parent
_s = importlib.util.spec_from_file_location("names1_run", RUNS / "names1/run.py")
n1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(n1)
n1.parse = lambda p: {k: x for k, x in enumerate(Path(p).read_text().splitlines()) if x.strip()}  # launch only counts lines
put = n1.put
PARAS = json.load(open(RUNS.parent / "items/bench1/paras_dev.json"))
IDS = [p["id"] for p in PARAS]
FACTS = json.load(open(RUNS / "base1/facts.json"))
SPECS, TASKS = RUNS / "v2b2/specs", RUNS / "base1/tasks"
ENC, PAIRS_PER_ENC, JUDGES = ("e1", "e2", "e3"), 4, 6
READERS = {f"r{2 * k + h + 1}": (ENC[k % 3], k, h) for k in range(3 * PAIRS_PER_ENC) for h in (0, 1)}  # encoder, pair, half
LOST = json.load(open(D / "lost.json")) if (D / "lost.json").exists() else {"readers": [], "judges": []}

RE_SECTION = """
## Theme and rheme

`X RE …`: X is what the text is about, and what comes after RE is said about it, or with it as the background.
- X can be anything: a word, two words with a link word, a name in quotes, or a clause in `[ … ]`. Examples: `{ FIGHT(=+5) | o } RE …` = about war: …;
  `"Rome" RE …` = as for Rome, …
- The theme holds for the following sentences too, until the next `X RE`.
- RE is not a condition or a circumstance of one sentence; for that there is `LA`.
"""
THEME_TASK = """
# Task: add themes

paras.md has short English paragraphs, codes.md the same paragraphs in the language of the spec above, one line per sentence. Add themes to the codes with RE.

- Every paragraph gets a theme at the start of its first line. Start another line with a new theme only where the text turns to something else.
- Choose the theme that helps most a reader who has only the code: what the paragraph is about, or the field or setting it belongs to. You are free in its form.
- Only add `X RE ` at the start of a line. Do not change, remove or correct anything else in the codes, not even a mistake.
- No English words in the theme; quotes only where the rules of the language allow them.

Write themed.md in the same layout as codes.md: the same headers and the same number of lines. No other text.
"""
_do = " Do not open any other file or folder. Report only: done, and anything left unfinished."
n1.PROMPT.update({
    "enc": ("sonnet", "codes.md", "Read spec.md (language and task) and items.md in the current folder, do the task yourself by hand, and write codes.md in the same folder." + _do),
    "theme": ("sonnet", "themed.md", "Read spec.md (language and task), paras.md and codes.md in the current folder, do the task yourself by hand, and write themed.md in the same folder." + _do),
    "read": ("haiku", "paras_out.md", "Read spec.md (language and task) and paras.md in the current folder in full, do the task yourself by hand, and write paras_out.md in the same folder. "
             "Give every paragraph the same care." + _do),
    "judge": ("sonnet", "scores.md", "Read task.md and items.md in the current folder in full (in parts if needed), judge every fact yourself by reading, and write scores.md in the same folder." + _do),
})


def md(blocks):
    return "".join(f"## {k}\n" + "\n".join(v) + "\n\n" for k, v in blocks)


def blocks(path):
    out, cur = {}, None
    for x in Path(path).read_text().splitlines():
        if m := re.match(r"##\s*(\S+)", x):
            cur = out.setdefault(m[1], [])
        elif x.strip() and cur is not None:
            cur.append(x.strip().strip("`"))
    return out


ORIG = md((p["id"], p["sents"]) for p in PARAS)


def enc(sc):
    for e in ENC:
        put(sc / f"enc/{e}", {"spec.md": (SPECS / "mc_enc.md").read_text() + "\n" + (TASKS / "enc_paras.md").read_text(), "items.md": ORIG})


def codes(path):
    """Two encoders numbered their lines; the numbers are dropped in both arms."""
    return {k: [re.sub(r"^\d+\.\s*", "", x) for x in v] for k, v in blocks(path).items()}


def plain(sc, e):
    c = codes(sc / f"enc/{e}/codes.md")
    assert list(c) == IDS and all(len(c[p["id"]]) == len(p["sents"]) for p in PARAS), e
    return c


def theme(sc):
    for e in ENC:
        put(sc / f"theme/{e}", {"spec.md": (SPECS / "mc_enc.md").read_text() + RE_SECTION + THEME_TASK, "paras.md": ORIG, "codes.md": md(plain(sc, e).items())})


def keep(sc):
    out, bad = {}, []
    for e in ENC:
        c, t = plain(sc, e), codes(sc / f"theme/{e}/themed.md")
        th = {}
        for i in IDS:
            th[i] = []
            for a, b in zip(c[i], t[i], strict=True):
                x = "" if a == b else b[: -len(a)].strip() if b.endswith(a) else None
                if x is None or (x and not x.endswith(" RE")) or "RE [" in a:
                    bad.append((e, i, a, b))
                th[i].append(x)
            if not th[i][0]:
                bad.append((e, i, "no theme at the start"))
            print(e, i, " || ".join(x or "·" for x in th[i]))
        out[e] = {"plain": c, "re": t}
    json.dump(out, open(D / "codes.json", "w"), indent=0, ensure_ascii=False)
    print("lines changed or without a theme:", bad or "none")


def read(sc):
    C, plan = json.load(open(D / "codes.json")), {}
    spec = (SPECS / "mc_dec.md").read_text() + RE_SECTION + "\n" + (TASKS / "dec_paras.md").read_text()
    for r, (e, k, h) in READERS.items():
        first = random.Random(f"re1-pair{k}").sample(IDS, 5)
        arm = {i: "re" if (i in first) == (h == 0) else "plain" for i in IDS}
        order = list(IDS)
        random.Random(f"re1-{r}").shuffle(order)
        # neutral headers: the reader sees only a number
        plan[r] = [[str(n), i, arm[i]] for n, i in enumerate(order, 1)]
        put(sc / f"read/{r}", {"spec.md": spec, "paras.md": md((n, C[e][a][i]) for n, i, a in plan[r])})
    json.dump(plan, open(D / "plan.json", "w"))


def readings(sc):
    plan, rs = json.load(open(D / "plan.json")), {}
    for r in READERS:
        if r not in LOST["readers"]:
            b = blocks(sc / f"read/{r}/paras_out.md")
            assert set(b) == {n for n, _, _ in plan[r]}, (r, list(b))
            rs.update({(r, i, a): " ".join(b[n]) for n, i, a in plan[r]})
    return rs


def judges(sc):
    rs, rng = readings(sc), random.Random(46)
    keys = sorted(rs)
    rng.shuffle(keys)
    parts = [keys[j::JUDGES] for j in range(JUDGES)]
    pairs = []
    for j in range(JUDGES):
        items = [{"r": r, "i": i, "a": a, "read": rs[r, i, a]} for r, i, a in parts[j] + parts[j - 1]]
        for n in range(2):  # controls: the original paragraph (all facts) and the original of another paragraph (none)
            i, o = IDS[(j + 5 * n) % 10], IDS[(j + 5 * n + 3) % 10]
            text = {p["id"]: " ".join(p["sents"]) for p in PARAS}
            items += [{"control": 1, "i": i, "read": text[i]}, {"control": 0, "i": i, "read": text[o]}]
        rng.shuffle(items)
        out = []
        for t, it in enumerate(items, 1):
            out.append(f"## {t}\nREADING: {it.pop('read')}\nFACTS:\n" + n1.numbered(FACTS[it["i"]]) + "\n")
            pairs.append(it | {"j": j + 1, "t": t})
        put(sc / f"judge/s{j + 1}", {"task.md": (TASKS / "judge_facts.md").read_text(), "items.md": "".join(out)})
        print(f"s{j + 1}: {len(items)} blocks")
    json.dump(pairs, open(D / "pairs.json", "w"))


def score(sc):
    rs, pairs, plan = readings(sc), json.load(open(D / "pairs.json")), json.load(open(D / "plan.json"))
    S, F, ctl = {}, {}, {}
    for p in pairs:
        if p["j"] in LOST["judges"]:
            continue
        b = blocks(sc / f"judge/s{p['j']}/scores.md")[str(p["t"])]
        v = [int(re.match(r"\d+\.\s*\**([012])", x)[1]) for x in b]
        assert len(v) == len(FACTS[p["i"]]), p
        if "control" in p:
            ctl.setdefault((p["j"], p["control"]), []).append(np.mean(v) / 2)
        else:
            S.setdefault((p["r"], p["i"], p["a"]), []).append(np.mean(v) / 2)
            F.setdefault((p["r"], p["i"], p["a"]), []).append(v)
    for (j, c), v in sorted(ctl.items()):
        assert (np.mean(v) >= 0.8) if c else (np.mean(v) <= 0.2), ("replace the judge (dec.md)", j, c, v)
    X = {k: 100 * np.mean(v) for k, v in S.items()}
    npair = 3 * PAIRS_PER_ENC
    # M[arm][pair, paragraph]: exactly one reader of a pair has the paragraph in each arm
    M = {a: np.full((npair, 10), np.nan) for a in ("plain", "re")}
    for (r, i, a), v in X.items():
        M[a][READERS[r][1], IDS.index(i)] = v
    d = M["re"] - M["plain"]
    mean = lambda x: float(np.nanmean(np.nanmean(x, axis=0)))
    def boot(pick):
        g = np.random.default_rng(0)
        b = [mean(d[np.ix_(*pick(g))]) for _ in range(5000)]
        return "[{:+.1f} … {:+.1f}]".format(*np.nanpercentile(b, [2.5, 97.5]))
    by_enc = lambda g: np.concatenate([g.choice([k for k in range(npair) if k % 3 == e], PAIRS_PER_ENC) for e in range(3)])
    out = ["# re1 — result", "", "## Paragraphs (bench1 dev, 10), share of facts, %; 95 % intervals",
           f"  plain {mean(M['plain']):.1f}; re {mean(M['re']):.1f}",
           f"  re − plain {mean(d):+.1f} {boot(lambda g: (by_enc(g), g.integers(0, 10, 10)))}  ← decides (paragraphs and pairs of readers resampled)",
           f"  only paragraphs resampled {boot(lambda g: (np.arange(npair), g.integers(0, 10, 10)))}; only readers {boot(lambda g: (by_enc(g), np.arange(10)))}"]
    out += [f"  codes {ENC[e]}: plain {mean(M['plain'][e::3]):.1f}, re {mean(M['re'][e::3]):.1f}, difference {mean(d[e::3]):+.1f}" for e in range(3)]
    two = [(a, b) for v in F.values() if len(v) == 2 for a, b in zip(*v)]
    out.append(f"  judges on {len(two)} facts: exact {np.mean([a == b for a, b in two]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in two]):.0%}; "
               f"controls: original {np.mean([np.mean(v) for (j, c), v in ctl.items() if c]):.0%}, other paragraph {np.mean([np.mean(v) for (j, c), v in ctl.items() if not c]):.0%}")
    C = json.load(open(D / "codes.json"))
    out += ["", "## By paragraph"]
    for n, p in enumerate(PARAS):
        i = p["id"]
        out += [f"### {i} ({p['cat']}): plain {np.nanmean(M['plain'][:, n]):.0f}, re {np.nanmean(M['re'][:, n]):.0f}", "  " + " ".join(p["sents"])]
        for e in ENC:
            th = [b[: -len(a)].strip() for a, b in zip(C[e]["plain"][i], C[e]["re"][i]) if a != b]
            out.append(f"  {e} themes: " + " || ".join(th))
            out += [f"     {a} {X[r, i, a]:.0f} {rs[r, i, a]}" for a in ("plain", "re") for r in READERS if READERS[r][0] == e and (r, i, a) in rs]
    for r in READERS:
        if r not in LOST["readers"]:
            put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("paras.md", "paras_out.md")})
    for j in range(1, JUDGES + 1):
        if j not in LOST["judges"]:
            put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:10]))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    n1.launch(sc, sys.argv[3]) if c == "launch" else {"enc": enc, "theme": theme, "keep": keep, "read": read, "judges": judges, "score": score}[c](sc)
