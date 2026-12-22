"""short1 (dec.md): revision into several short clauses against the usual revision, next to Toki Pona.

    P=.venv/bin/python; S=data/eval/runs/short1/run.py
    $P $S encode SC   → SC/enc/{one,tp}_{1,2,3}         (6 Sonnet encoders write codes.md)
    $P $S readback SC → SC/back/{one,tp}_{1,2,3}        (6 Haiku readers write sents_out.md)
    $P $S revise SC   → SC/rev/{rev,short,tp}_{1,2,3}   (9 Sonnet revisers write codes.md)
    $P $S check SC    → problems in the final codes, by reviser
    $P $S read SC     → codes.json, check.txt, SC/read/r1..r15 (15 Haiku readers write sents_out.md)
    $P $S fragments SC → lines a reader left unfinished (dec.md, returned once)
    $P $S judges SC   → pairs.json, SC/judge/s1..s6     (6 Sonnet judges write scores.md)
    $P $S score SC    → result.txt, answers/, judge/

lost.json lists what a safeguard stopped (dec.md): {"chunks": [1-3], "readers": ["r5"], "judges": [2]}; absent = nothing.
"""
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent
RUNS = D.parent
ITEMS = D.parents[1] / "items"
READERS = {f"r{k}": a for k, a in enumerate("tp rev short short tp rev rev short tp short rev tp tp short rev".split(), 1)}
ARMS = ("rev", "short", "tp")
FIRST = ("one", "tp")  # encoded from scratch; rev and short both start from one
W1 = RUNS / "write1"
CHUNK = 20
JUDGES = 6
SENTS = [x["s"] for x in json.load(open(ITEMS / "bench2/sents_a.json"))]
ANCHORS = json.load(open(ITEMS / "bench1/judge_anchors.json"))
N = len(SENTS)
LOST = {"chunks": [], "readers": [], "judges": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
KEEP = [i for i in range(N) if i // CHUNK + 1 not in LOST["chunks"]]
READERS = {r: a for r, a in READERS.items() if r not in LOST["readers"]}


def put(d, files):
    d.mkdir(parents=True, exist_ok=True)
    for k, v in files.items():
        (d / k).write_text(v)


def numbered(xs):
    return "".join(f"{k}. {x}\n" for k, x in enumerate(xs, 1))


def parse(path):
    return {int(m[1]): m[2].strip() for x in open(path) if (m := re.match(r"\s*(\d+)\.\s*(.+)", x))}


def dump(name, x):
    json.dump(x, open(D / name, "w"), indent=1, ensure_ascii=False)


def spec(arm, kind):
    if arm == "tp":
        return (RUNS / f"base1/specs/tp_{kind}.md").read_text().rstrip() + "\n"
    return (RUNS / f"v2b2/specs/mc_{kind}.md").read_text().rstrip() + "\n"


def parts():
    return [c for c in range(1, N // CHUNK + 1) if c not in LOST["chunks"]]


def chunks(sc, stage, arm, name="codes.md"):
    """All N lines of an arm; the lines of a dropped chunk are empty."""
    out = [""] * N
    for c in parts():
        a = parse(sc / f"{stage}/{arm}_{c}/{name}")
        assert set(a) == set(range(1, CHUNK + 1)), (stage, arm, c, len(a))
        for k in range(1, CHUNK + 1):
            out[(c - 1) * CHUNK + k - 1] = a[k].strip("`")
    return out


def encode(sc):
    for arm in FIRST:
        for c in parts():
            put(sc / f"enc/{arm}_{c}", {"spec.md": spec(arm, "enc") + "\n" + (RUNS / "retell1/tasks/enc_sents.md").read_text(), "items.md": numbered(SENTS[(c - 1) * CHUNK:c * CHUNK])})


def readback(sc):
    for arm in FIRST:
        task = (RUNS / "hold1/tasks/readback_tp.md" if arm == "tp" else W1 / "tasks/readback.md").read_text()
        first = chunks(sc, "enc", arm)
        for c in parts():
            put(sc / f"back/{arm}_{c}", {"spec.md": spec(arm, "dec") + "\n" + task, "sents.md": numbered(first[(c - 1) * CHUNK:c * CHUNK])})


def revise(sc):
    for arm in ARMS:
        src = "tp" if arm == "tp" else "one"
        first, back = chunks(sc, "enc", src), chunks(sc, "back", src, "sents_out.md")
        assert all("=>" in back[i] for i in KEEP), src
        put(D / "answers", {f"readback_{src}.md": numbered(back)})
        task = (W1 / "tasks/revise.md" if arm == "rev" else D / f"tasks/revise_{arm}.md").read_text()
        for c in parts():
            items = "".join(f"{k}. ORIGINAL: {SENTS[i]}\n   CODE: {first[i]}\n   READ AS: {back[i]}\n\n" for k, i in enumerate(range((c - 1) * CHUNK, c * CHUNK), 1))
            put(sc / f"rev/{arm}_{c}", {"spec.md": spec(arm, "enc") + "\n" + task, "items.md": items})


def new_codes(sc):
    return {a: chunks(sc, "rev", a) for a in ARMS}


def tp_words():
    t = spec("tp", "dec")
    d = t[t.index("exist):") + 7:t.index("Phrases:")]
    return {w for e in re.findall(r"(?:^|, |\n)([a-z/]+) \(", d) for w in e.split("/")}


def words(code):
    return re.findall(r"\{([^{}]*)\}", code)


def roots(code):
    return [x for w in words(code) for x in re.findall(r"\b[A-Z]{2,}\b", re.sub(r'"[^"]*"', "", w.split("|")[0]))]


def check(sc):
    sys.path.insert(0, str(RUNS.parents[2] / "scripts/mincode"))
    from validator import Validator
    v, out = Validator(), []
    tw = tp_words()
    assert len(tw) >= 120, len(tw)
    for arm, cs in new_codes(sc).items():
        if arm == "tp":
            for i, c in enumerate(cs):
                bad = [w for w in re.findall(r"[^\W\d_]+", c) if w[0].islower() and w not in tw]
                if bad:
                    out.append(f"tp_{i // CHUNK + 1} item {i % CHUNK + 1} (sentence {i + 1}): not in the dictionary: {bad} | {c}")
            continue
        for i, c in enumerate(cs):
            if i not in KEEP:
                continue
            bad = [f"{x.kind}: {x.msg}" for x in v.check_braced(c) if x.level == "error"]
            if bad:
                out.append(f"{arm}_{i // CHUNK + 1} item {i % CHUNK + 1} (sentence {i + 1}): {'; '.join(bad)} | {c}")
    return out


def read(sc):
    codes = new_codes(sc)
    dump("codes.json", {**codes, "one": chunks(sc, "enc", "one"), "tp_first": chunks(sc, "enc", "tp")})
    kept = {a: [codes[a][i] for i in KEEP] for a in ARMS}
    out = ["problems left in the codes:"] + check(sc) + ["", "per sentence:"]
    for a in ARMS:
        if a == "tp":
            out.append(f"  tp: words {np.mean([len(re.findall(r'[A-Za-z]+', c)) for c in kept[a]]):.1f} (particles included), sentences {np.mean([len(re.findall(r'[.!?:](?=\s|$)', c)) for c in kept[a]]):.1f}")
        else:
            out.append(f"  {a}: words {np.mean([len(words(c)) for c in kept[a]]):.1f}, roots {np.mean([len(roots(c)) for c in kept[a]]):.1f}, clauses {np.mean([c.count(';') + 1 for c in kept[a]]):.1f}")
    (D / "check.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists = {}
    for r, arm in READERS.items():
        order = list(KEEP)
        random.Random(f"short1-{r}").shuffle(order)
        put(sc / f"read/{r}", {"spec.md": spec(arm, "dec") + "\n" + task, "sents.md": numbered(codes[arm][i] for i in order)})
        lists[r] = order
    json.dump(lists, open(D / "lists.json", "w"))


def readings(sc):
    rs = {}
    for r, order in json.load(open(D / "lists.json")).items():
        if r not in READERS:
            continue
        a = parse(sc / f"read/{r}/sents_out.md")
        assert set(a) == set(range(1, len(KEEP) + 1)), (r, len(a))
        for k, i in enumerate(order, 1):
            rs[r, i] = a[k]
    return rs


FUNCTION = re.compile(r"\b(the|a|an|his|her|their|its|this|that|he|she|it|they|we|i|you|was|were|is|are|had|has|have)\b", re.I)


def fragments(sc, limit=10):
    """dec.md: lines to return to a reader. Code signs, an ellipsis or under 3 words: always; under 8 % function words: only if the
    reader has at least `limit` such lines (hold1: 27 of 60 for r10, 0–6 for the other 15 readers)."""
    out = []
    for r in READERS:
        a = parse(sc / f"read/{r}/sents_out.md")
        bad = {k for k, t in a.items() if len(t.split()) < 3 or re.search(r"\.\.\.|…|/|[{}|]|\(=", t)}
        low = {k for k, t in a.items() if len(FUNCTION.findall(t)) < 0.08 * len(t.split())}
        back = sorted(bad | low if len(low) >= limit else bad)
        out.append(f"{r}: {len(low)} lines with few function words; return {back or 'none'}")
    return out


def judges(sc):
    rs = readings(sc)
    rng = random.Random(42)
    parts = [[] for _ in range(JUDGES)]
    for r in READERS:  # an equal share of every reader's sentences in each part; each part goes to two judges
        order = list(KEEP)
        rng.shuffle(order)
        for k, i in enumerate(order):
            parts[k % JUDGES].append((r, i))
    pairs = []
    for j in range(JUDGES):
        items = [{"r": r, "i": i} for r, i in parts[j] + parts[j - 1]] + [{"a": a} for a in range(len(ANCHORS))]
        rng.shuffle(items)
        lines = []
        for t, it in enumerate(items, 1):
            it.update(j=j + 1, t=t)
            o, rd = (ANCHORS[it["a"]]["o"], ANCHORS[it["a"]]["r"]) if "a" in it else (SENTS[it["i"]], rs[it["r"], it["i"]])
            lines.append(f"{t}. ORIGINAL: {o}\n   READING: {rd}\n")
        pairs += items
        put(sc / f"judge/s{j + 1}", {"task.md": (RUNS / "retell1/tasks/judge_sents.md").read_text(), "items.md": "".join(lines)})
    json.dump(pairs, open(D / "pairs.json", "w"))
    print("items per judge", len(pairs) // JUDGES)


def boot(d, n=5000):
    m = d[np.random.default_rng(0).integers(0, len(d), (n, len(d)))].mean(1)
    return f"{d.mean():+.2f} [{np.percentile(m, 1.25):+.2f} … {np.percentile(m, 98.75):+.2f}]"


def boot2(by, a, b, n=5000):
    """Resamples sentences and, inside each arm, readers."""
    g = np.random.default_rng(0)
    A, B = (np.array([by[r] for r in READERS if READERS[r] == x]) for x in (a, b))
    m = []
    for _ in range(n):
        i = g.integers(0, len(KEEP), len(KEEP))
        m.append(A[g.integers(0, len(A), len(A))][:, i].mean() - B[g.integers(0, len(B), len(B))][:, i].mean())
    return f"[{np.percentile(m, 1.25):+.2f} … {np.percentile(m, 98.75):+.2f}]"


def score(sc):
    JS = [j for j in range(1, JUDGES + 1) if j not in LOST["judges"]]
    rs = readings(sc)
    sj = {j: parse(sc / f"judge/s{j}/scores.md") for j in JS}
    S, anc = {}, {}
    for p in json.load(open(D / "pairs.json")):
        if p["j"] not in JS:
            continue
        v = int(sj[p["j"]][p["t"]][0])
        assert 0 <= v <= 3
        if "a" in p:
            anc.setdefault(p["a"], []).append(v)
        else:
            S.setdefault((p["r"], p["i"]), []).append(v)
    by = {r: np.array([np.mean(S[r, i]) for i in KEEP]) for r in READERS}
    mae = {j: np.mean([abs(int(sj[j][p["t"]][0]) - ANCHORS[p["a"]]["want"]) for p in json.load(open(D / "pairs.json")) if "a" in p and p["j"] == j]) for j in sj}
    print("anchor error by judge", mae)
    assert max(mae.values()) <= 0.8, "replace the judge (dec.md, anchor rule)"
    per = {arm: np.mean([by[r] for r in READERS if READERS[r] == arm], axis=0) for arm in ARMS}
    out = ["# short1 — result", "", f"## Sentences (bench2 a, {len(KEEP)}), meaning 0–3; 97.5 % intervals"]
    for arm in ARMS:
        x = [np.mean(S[r, i]) for r in READERS if READERS[r] == arm for i in KEEP]
        out.append(f"  {arm}: {per[arm].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in READERS if READERS[r] == arm))
    d = per["short"] - per["rev"]
    for a, b, note in (("short", "rev", ""), ("short", "tp", ""), ("rev", "tp", " (for information)")):
        out.append(f"  {a} − {b}: {boot(per[a] - per[b])}; with readers resampled {boot2(by, a, b)}{note}")
    low = {arm: min((r for r in READERS if READERS[r] == arm), key=lambda r: by[r].mean()) for arm in ARMS}
    rest = {arm: np.mean([by[r] for r in READERS if READERS[r] == arm and r != low[arm]], axis=0) for arm in ARMS}
    for a, b in (("short", "rev"), ("short", "tp")):
        out.append(f"  {a} − {b} without the lowest reader of each arm: {boot(rest[a] - rest[b])} (for information)")
    n = np.array([len(re.findall(r"[A-Za-z']+", SENTS[i])) for i in KEEP])
    out.append(f"  short − rev, English up to 12 words (n={(n <= 12).sum()}): {boot(d[n <= 12])}; longer (n={(n > 12).sum()}): {boot(d[n > 12])} (for information)")
    codes = json.load(open(D / "codes.json"))
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchors (expected → judges): " + "; ".join(f"{ANCHORS[a]['want']}→" + "/".join(map(str, anc[a])) for a in sorted(anc)))
    out.append("  anchor error by judge: " + " / ".join(f"{v:.2f}" for v in mae.values()))
    out += ["", "## By sentence, largest gain of short first"]
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} (" + ", ".join(f"{a} {per[a][k]:.2f}" for a in ARMS) + f") {SENTS[i]}")
        for arm in ARMS:
            out.append(f"     {arm}: {codes[arm][i]}")
            out += [f"        {np.mean(S[r, i]):.1f} {rs[r, i]}" for r in READERS if READERS[r] == arm]
    for r in READERS:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("sents.md", "sents_out.md")})
    for j in JS:
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:16]))


if __name__ == "__main__":
    def show(sc):
        print("\n".join(check(sc)) or "ok")
        n = {a: np.mean([c.count(";") + 1 for i, c in enumerate(new_codes(sc)[a]) if i in KEEP]) for a in ("rev", "short")}
        print(f"clauses: rev {n['rev']:.2f}, short {n['short']:.2f} →", "followed" if n["short"] - n["rev"] >= 0.5 else "NOT FOLLOWED, stop (dec.md)")

    f = {"encode": encode, "readback": readback, "revise": revise, "fragments": lambda sc: print("\n".join(fragments(sc)) or "none"), "check": show, "read": read, "judges": judges, "score": score}
    f[sys.argv[1]](Path(sys.argv[2]))
