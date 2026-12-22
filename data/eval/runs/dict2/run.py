"""dict2 (dec.md): confirmation of dict1 on unused sentences, with the first 300 entries and with all 966 entries of the same dictionary.

    P=.venv/bin/python; S=data/eval/runs/dict2/run.py;  after each step but save and score: $P $S launch SC <stage>
    $P $S enc SC → SC/enc/{base,d300,d1000}_{1..6}     $P $S back SC     $P $S rev SC     $P $S fix SC (only if there are errors in form)
    $P $S read SC → codes.json, plan.json, SC/read/r1..r30     $P $S judge SC → pairs.json, SC/judge/s1..s15
    $P $S save SC → answers/     $P $S score SC → result.txt, judge/
Every agent is a separate process outside the repository. lost.json: {"chunks": [], "sents": [], "read": [], "judge": []}.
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
_s = importlib.util.spec_from_file_location("dict1_run", RUNS / "dict1/run.py")
d1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(d1)
n1, put, numbered, parse, split, show, errors, SPEC, TASK, ANCHORS = d1.n1, d1.put, d1.numbered, d1.parse, d1.split, d1.show, d1.errors, d1.SPEC, d1.TASK, d1.ANCHORS
SENTS = [x["s"] for x in json.load(open(D.parents[1] / "items/bench2/sents_b.json"))]
ENTRIES = json.load(open(RUNS / "dict1/dict.json"))
SIZE = {"base": 0, "d300": 300, "d1000": len(ENTRIES)}
ARMS, N, CHUNK, JUDGES, PER = tuple(SIZE), len(SENTS), 10, 15, 10
READERS = {f"r{k + 1}": ARMS[k % 3] for k in range(3 * PER)}
LOST = {"chunks": [], "sents": [], "read": [], "judge": []}  # sents: numbers from 1
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
PARTS = [c for c in range(1, N // CHUNK + 1) if c not in LOST["chunks"]]
KEEP = [i for i in range(N) if i // CHUNK + 1 in PARTS and i + 1 not in LOST["sents"]]
CODE = ("sonnet", "codes.md", "Read spec.md (language and task), items.md and, if there are any, the dictionary files dict1.md, dict2.md, dict3.md in the current folder in full, all of them to the "
        "last line, " + d1.p1.HAND + ", and write codes.md in the same folder. Do not open any other file or folder. Report only: done, and anything left unfinished.")
n1.PROMPT.update(enc=CODE, rev=CODE, fix=CODE)


def folder(arm, task):
    """spec.md and the dictionary of a writer or reviser."""
    s, x = SPEC["enc"], [f"{e['m']} = {show(e['c'])}\n" for e in ENTRIES[:SIZE[arm]]]
    k = 350
    files = {f"dict{j // k + 1}.md": "".join(x[j:j + k]) for j in range(0, len(x), k)}
    if files:
        s += d1.T["dict_enc"] + f"The entries are in {', '.join(files)}.\n\n"
    return files | {"spec.md": s + task}


def gloss(arm):
    exact, loose = {}, {}
    for e in ENTRIES[:SIZE[arm]]:
        r, p, o = e["c"]
        exact[r, p, o] = e["m"]
        loose.setdefault((r, o), e["m"])

    def one(m):
        r, p, o = split(m[1])
        g = exact.get((r, p, o)) or loose.get((r, o))
        return m[0] + (f"<{g}>" if g else "")
    return lambda code: re.sub(r"\{([^{}]*)\}", one, code)


def dec(arm):
    return SPEC["dec"] + (d1.T["dict_dec"] + "\n" if SIZE[arm] else "")


def clean(x):
    return re.sub(r"\}\s*<[^<>]*>", "}", x.strip().strip("`"))


def lines(sc, st, arm, name="codes.md"):
    out = [""] * N
    for c in PARTS:
        a = parse(sc / f"{st}/{arm}_{c}/{name}")
        for i in rng(c):
            assert i % CHUNK + 1 in a, (st, arm, c, i % CHUNK + 1)
            out[i] = clean(a[i % CHUNK + 1])
    return out


def rng(c):
    """Kept sentences of a part; every sentence keeps its number within the part."""
    return [i for i in range((c - 1) * CHUNK, c * CHUNK) if i in KEEP]


def part(f, c):
    return "".join(f"{i % CHUNK + 1}. {f(i)}\n" for i in rng(c))


def enc(sc):
    for arm in ARMS:
        for c in PARTS:
            put(sc / f"enc/{arm}_{c}", folder(arm, TASK["enc"]) | {"items.md": part(lambda i: SENTS[i], c)})


def back(sc):
    for arm in ARMS:
        x, g = lines(sc, "enc", arm), gloss(arm)
        for c in PARTS:
            put(sc / f"back/{arm}_{c}", {"spec.md": dec(arm) + TASK["back"], "sents.md": part(lambda i: g(x[i]), c)})


def rev(sc):
    for arm in ARMS:
        x, b = lines(sc, "enc", arm), lines(sc, "back", arm, "sents_out.md")
        assert all("=>" in b[i] for i in KEEP), ("read-back without the word-by-word part", arm)
        for c in PARTS:
            put(sc / f"rev/{arm}_{c}", folder(arm, TASK["rev"]) | {
                "items.md": part(lambda i: f"ORIGINAL: {SENTS[i]}\n   CODE: {x[i]}\n   READ AS: {b[i]}\n", c)})


def fix(sc):
    for arm in ARMS:
        bad = [(i, x, errors(x)) for i, x in enumerate(lines(sc, "rev", arm)) if i in KEEP and errors(x)]
        print(arm, "codes with errors:", len(bad))
        if bad:
            put(sc / f"fix/{arm}", folder(arm, d1.p1.FIX) | {"items.md": "".join(f"{i + 1}. {x}\n   ERROR: {'; '.join(e)}\n" for i, x, e in bad)})


def share(xs):
    return sum(len(re.findall(r"\}<", xs[i])) for i in KEEP) / sum(xs[i].count("{") for i in KEEP)


def read(sc):
    codes, plan = {}, {}
    for arm in ARMS:
        x = lines(sc, "rev", arm)
        if (f := sc / f"fix/{arm}/codes.md").exists():
            for i, y in parse(f).items():
                x[i - 1] = clean(y)
        print(arm, "still with errors:", [i + 1 for i in KEEP if errors(x[i])] or "none", f"; words per code {np.mean([x[i].count('{') for i in KEEP]):.1f}")
        codes[arm] = [gloss(arm)(y) for y in x]
        print(f"   words that are entries {share(codes[arm]):.0%}")
    json.dump(codes, open(D / "codes.json", "w"), indent=0, ensure_ascii=False)
    for r, arm in READERS.items():
        plan[r] = random.Random(f"dict2-{r}").sample(KEEP, len(KEEP))
        put(sc / f"read/{r}", {"spec.md": dec(arm) + TASK["read"], "sents.md": numbered(codes[arm][i] for i in plan[r])})
    json.dump(plan, open(D / "plan.json", "w"))


def readings(sc):
    out = {}
    for r, p in json.load(open(D / "plan.json")).items():
        if r not in LOST["read"]:
            a = {k: x for k, x in parse(sc / f"read/{r}/sents_out.md").items() if x.strip()}
            assert set(a) == set(range(1, len(p) + 1)), (r, len(a))
            out.update({(r, i): a[k] for k, i in enumerate(p, 1)})
    return out


def judge(sc):
    rs, g = readings(sc), random.Random("dict2-judge")
    keys = sorted(rs)
    g.shuffle(keys)
    parts, pairs = [keys[j::JUDGES] for j in range(JUDGES)], []
    for j in range(JUDGES):
        part = [{"key": k} for k in parts[j] + parts[j - 1]] + [{"a": a} for a in range(len(ANCHORS))]
        g.shuffle(part)
        out = []
        for t, it in enumerate(part, 1):
            o, x = (ANCHORS[it["a"]]["o"], ANCHORS[it["a"]]["r"]) if "a" in it else (SENTS[it["key"][1]], rs[it["key"]])
            out.append(f"{t}. ORIGINAL: {o}\n   READING: {x}\n")
            pairs.append(it | {"j": j + 1, "t": t})
        put(sc / f"judge/s{j + 1}", {"task.md": TASK["judge"], "items.md": "".join(out)})
    json.dump(pairs, open(D / "pairs.json", "w"))
    print("items per judge", len(pairs) // JUDGES)


def save(sc):
    for d in sorted(sc.iterdir()):
        for f in sorted(d.glob("*/*.md")):
            if f.name in ("codes.md", "sents_out.md"):
                put(D / "answers", {f"{d.name}_{f.parent.name}.md": f.read_text()})


def score(sc):
    rs, codes, S, err = readings(sc), json.load(open(D / "codes.json")), {}, {}
    sj = {j: parse(sc / f"judge/s{j}/scores.md") for j in range(1, JUDGES + 1) if j not in LOST["judge"]}
    for p in json.load(open(D / "pairs.json")):
        if p["j"] in sj:
            v = int(re.match(r"\**([0-3])\b", sj[p["j"]][p["t"]])[1])
            err.setdefault(p["j"], []).append(abs(v - ANCHORS[p["a"]]["want"])) if "a" in p else S.setdefault(tuple(p["key"]), []).append(v)
    err = {j: np.mean(e) for j, e in err.items()}
    assert max(err.values()) <= 0.8, ("replace the judge (dec.md)", err)
    M = {a: np.array([[np.mean(S[r, i]) if (r, i) in S else np.nan for i in KEEP] for r in READERS if READERS[r] == a and r not in LOST["read"]]) for a in ARMS}
    m, n = {a: np.nanmean(M[a], axis=0) for a in ARMS}, len(KEEP)
    g, B = np.random.default_rng(0), {a: [] for a in ARMS}
    for _ in range(5000):
        i = g.integers(0, n, n)
        for a in ARMS:
            B[a].append(np.nanmean(np.nanmean(M[a][g.integers(0, len(M[a]), len(M[a]))][:, i], axis=0)))
    B = {a: np.array(x) for a, x in B.items()}

    def line(a, b, w):
        q = np.percentile(B[a] - B[b], [w, 100 - w])
        return f"  {a} − {b} {m[a].mean() - m[b].mean():+.2f} [{q[0]:+.2f} … {q[1]:+.2f}]"

    two = [v for v in S.values() if len(v) == 2]
    ok = m["d1000"].mean() - m["base"].mean() >= 0.3 and np.percentile(B["d1000"] - B["base"], 1.25) > 0
    part = (B["d300"] - B["base"]) / (B["d1000"] - B["base"]) if ok else None
    out = ["# dict2 — result", "", f"## Unused sentences (bench2 b, {n}), meaning 0–3; sentences and readers resampled"]
    out += [f"  {a}: {m[a].mean():.2f}; share ≥ 2: {np.nanmean(M[a] >= 2):.0%}; words per code {np.mean([codes[a][i].count('{') for i in KEEP]):.1f}, entries {share(codes[a]):.0%}; readers "
            + " / ".join(f"{x:.2f}" for x in np.nanmean(M[a], axis=1)) for a in ARMS]
    out += [line("d1000", "base", 1.25) + " (97.5 %)  ← decides", line("d300", "base", 1.25) + " (97.5 %)  ← decides", line("d1000", "d300", 2.5) + " (95 %)",
            f"  part of the gain of all entries that the first 300 give: " + ("not computed, d1000 not confirmed" if not ok else f"{(m['d300'] - m['base']).mean() / (m['d1000'] - m['base']).mean():.0%} [{np.percentile(part, 2.5):.0%} … {np.percentile(part, 97.5):.0%}]"),
            f"  judges: exact {np.mean([a == b for a, b in two]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in two]):.0%}; anchor error {min(err.values()):.2f}–{max(err.values()):.2f}",
            "", "## By sentence, largest gain of d1000 first"]
    d = m["d1000"] - m["base"]
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} {SENTS[i]}")
        for a in ARMS:
            out.append(f"   {a} {m[a][k]:.2f}: {codes[a][i]}")
            out += [f"        {np.mean(S[r, i]):.1f} {rs[r, i]}" for r in READERS if READERS[r] == a and (r, i) in S]
    for f in sorted((sc / "judge").glob("*/scores.md")):
        put(D / "judge", {f"{f.parent.name}.md": f.read_text()})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:11]))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    if c == "launch":
        n1.launch(sc, sys.argv[3])
        for f in sorted((sc / sys.argv[3]).glob("*/agent.json")):  # a stop the process reports in its own words (amendment)
            a = json.loads(f.read_text())
            if "safety classifier" in str(a.get("result")).lower():
                f.write_text(json.dumps(a | {"status": "safeguard"}, indent=1, ensure_ascii=False))
                print("safeguard:", f.parent.name)
    else:
        {"enc": enc, "back": back, "rev": rev, "fix": fix, "read": read, "judge": judge, "save": save, "score": score}[c](sc)
