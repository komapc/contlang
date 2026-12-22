"""learn1 (dec.md): the same min-co codes read with a reference only, with a naming rule, and after practice.

    P=.venv/bin/python; S=data/eval/runs/learn1/run.py
    $P $S read SC     → practice.json, specs/, SC/read/r1..r9   (9 Haiku readers write sents_out.md)
    $P $S judges SC   → pairs.json, SC/judge/s1..s3             (3 Sonnet judges write scores.md)
    $P $S score SC    → result.txt, answers/, judge/
"""
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent
RUNS = D.parent
ITEMS = D.parents[1] / "items/bench1"
READERS = {"r1": "prac", "r2": "mc", "r3": "name", "r4": "name", "r5": "prac", "r6": "mc", "r7": "mc", "r8": "name", "r9": "prac"}
ARMS = ("mc", "name", "prac")
JUDGES = 3
SENTS = [x["s"] for x in json.load(open(ITEMS / "sents_dev.json"))]
MC = json.load(open(RUNS / "v2b2/codes.json"))["mc"]["sents"]
ANCHORS = json.load(open(ITEMS / "judge_anchors.json"))
N = len(SENTS)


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


def practice():
    sys.path.insert(0, str(D.parents[3] / "scripts/mincode"))
    from validator import Validator
    lines = [x for x in (RUNS / "pipe/holdout/codes/W2.md").read_text().split("\n") if x.strip()][-60:]
    codes = [re.match(r"(\d+)\. (.+)", x) for x in lines]
    assert [int(m[1]) for m in codes] == list(range(1, 61))
    en = [x["s"] for x in json.load(open(RUNS / "pipe/sents.json"))["holdout"]]
    test = set(SENTS) | {x["s"] for x in json.load(open(ITEMS / "sents_hold.json"))}
    v = Validator()
    for m, e in zip(codes, en):
        assert not v.check_braced(m[2]) and e not in test, e
    return [{"code": m[2].strip(), "en": e} for m, e in zip(codes, en)]


def read(sc):
    pr = practice()
    dump("practice.json", pr)
    spec = (RUNS / "v2b2/specs/mc_dec.md").read_text().rstrip() + "\n"
    pairs = "".join(f"{p['code']}\n= {p['en']}\n\n" for p in pr)
    specs = {"mc": spec, "name": spec + "\n" + (D / "tasks/name_rule.md").read_text(),
             "prac": spec + "\n" + (D / "tasks/practice_head.md").read_text() + pairs}
    put(D / "specs", {f"{a}_dec.md": specs[a] for a in ("name", "prac")})
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists = {}
    for r, arm in READERS.items():
        order = list(range(N))
        random.Random(f"learn1-{r}").shuffle(order)
        put(sc / f"read/{r}", {"spec.md": specs[arm] + "\n" + task, "sents.md": numbered(MC[i] for i in order)})
        lists[r] = order
    json.dump(lists, open(D / "lists.json", "w"))


def readings(sc):
    rs = {}
    for r, order in json.load(open(D / "lists.json")).items():
        a = parse(sc / f"read/{r}/sents_out.md")
        assert set(a) == set(range(1, N + 1)), (r, len(a))
        for k, i in enumerate(order, 1):
            rs[r, i] = a[k]
    return rs


def judges(sc):
    rs = readings(sc)
    rng = random.Random(41)
    parts = [[] for _ in range(JUDGES)]
    for r in READERS:  # 20 sentences of every reader in each part; each part goes to two judges
        order = list(range(N))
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


def score(sc):
    rs = readings(sc)
    sj = {j: parse(sc / f"judge/s{j}/scores.md") for j in range(1, JUDGES + 1)}
    S, anc = {}, {}
    for p in json.load(open(D / "pairs.json")):
        v = int(sj[p["j"]][p["t"]][0])
        assert 0 <= v <= 3
        if "a" in p:
            anc.setdefault(p["a"], []).append(v)
        else:
            S.setdefault((p["r"], p["i"]), []).append(v)
    by = {r: np.array([np.mean(S[r, i]) for i in range(N)]) for r in READERS}
    mae = {j: np.mean([abs(int(sj[j][p["t"]][0]) - ANCHORS[p["a"]]["want"]) for p in json.load(open(D / "pairs.json")) if "a" in p and p["j"] == j]) for j in sj}
    print("anchor error by judge", mae)
    assert max(mae.values()) <= 0.8, "replace the judge (dec.md, anchor rule)"
    per = {arm: np.mean([by[r] for r in READERS if READERS[r] == arm], axis=0) for arm in ARMS}
    out = ["# learn1 — result", "", f"## Sentences (dev, {N}), meaning 0–3; 97.5 % intervals"]
    for arm in ARMS:
        x = [np.mean(S[r, i]) for r in READERS if READERS[r] == arm for i in range(N)]
        out.append(f"  {arm}: {per[arm].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in READERS if READERS[r] == arm))
    for a in ("prac", "name"):
        out.append(f"  {a} − mc: {boot(per[a] - per['mc'])}")
    d = per["prac"] - per["mc"]
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchors (expected → judges): " + "; ".join(f"{ANCHORS[a]['want']}→" + "/".join(map(str, anc[a])) for a in sorted(anc)))
    out.append("  anchor error by judge: " + " / ".join(f"{v:.2f}" for v in mae.values()))
    out += ["", "## By sentence, largest gain of prac first"]
    for i in np.argsort(-d, kind="stable"):
        out.append(f"{i + 1}. {d[i]:+.2f} (mc {per['mc'][i]:.2f}, name {per['name'][i]:.2f}, prac {per['prac'][i]:.2f}) {SENTS[i]}")
        if abs(d[i]) >= 0.6:
            out += [f"     code: {MC[i]}"] + [f"     {READERS[r]}: {rs[r, i]}" for r in sorted(READERS, key=READERS.get)]
    for r in READERS:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("sents.md", "sents_out.md")})
    for j in range(1, JUDGES + 1):
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:16]))


if __name__ == "__main__":
    {"read": read, "judges": judges, "score": score}[sys.argv[1]](Path(sys.argv[2]))
