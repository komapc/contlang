"""class1 (dec.md): the same min-co codes with and without a class marker on nouns.

    P=.venv/bin/python; S=data/eval/runs/class1/run.py
    $P $S tag SC      → SC/tag/t1, t2                      (2 Sonnet taggers write classes.md)
    $P $S read SC     → classes.json, codes.json, specs/, SC/read/r1..r6   (6 Haiku readers write sents_out.md)
    $P $S judges SC   → pairs.json, SC/judge/s1..s3        (3 Sonnet judges write scores.md)
    $P $S score SC    → result.txt, answers/, judge/
"""
import json
import random
import re
import shutil
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent
RUNS = D.parent
ITEMS = D.parents[1] / "items/bench1"
CLASSES = "person animal plant food body clothing tool place stuff event text idea".split()
READERS = {"r1": "cls", "r2": "mc", "r3": "mc", "r4": "cls", "r5": "mc", "r6": "cls"}
JUDGES, OVERLAP = 3, 30
SENTS = [x["s"] for x in json.load(open(ITEMS / "sents_dev.json"))]
MC = json.load(open(RUNS / "v2b2/codes.json"))["mc"]["sents"]
ANCHORS = json.load(open(ITEMS / "judge_anchors.json"))
N = len(SENTS)
NOUN = re.compile(r"\{[^{}|]*\|\s*o\b[^{}]*\}")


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


def tag(sc):
    items = []
    for i in range(N):
        ns = NOUN.findall(MC[i])
        items.append(f"{i + 1}. ENGLISH: {SENTS[i]}\n   CODE: {MC[i]}\n   NOUNS ({len(ns)}):\n" + "".join(f"     [{k}] {w}\n" for k, w in enumerate(ns, 1)))
    for t in ("t1", "t2"):
        put(sc / f"tag/{t}", {"task.md": (D / "tasks/tag.md").read_text(), "items.md": "\n".join(items)})
    print("nouns", sum(len(NOUN.findall(c)) for c in MC), "sentences without nouns", [i + 1 for i in range(N) if not NOUN.search(MC[i])])


def read(sc):
    tags = {}
    for t in ("t1", "t2"):
        a = parse(sc / f"tag/{t}/classes.md")
        tags[t] = [[x.strip() for x in a.get(i + 1, "").split("|") if x.strip()] for i in range(N)]
        bad = [i + 1 for i in range(N) if len(tags[t][i]) != len(NOUN.findall(MC[i])) or set(tags[t][i]) - set(CLASSES)]
        assert not bad, (t, bad)
    dump("classes.json", tags)
    codes = []
    for i in range(N):
        it = iter(tags["t1"][i])
        codes.append(NOUN.sub(lambda m: m[0][:-1].rstrip() + f" :{next(it)} }}", MC[i]))
        assert re.sub(r" :[a-z]+ \}", " }", codes[i]) == MC[i], i
    dump("codes.json", {"cls": codes})
    spec = (RUNS / "v2b2/specs/mc_dec.md").read_text().rstrip() + "\n"
    specs = {"mc": spec, "cls": spec + "\n" + (D / "tasks/class_note.md").read_text()}
    put(D / "specs", {"cls_dec.md": specs["cls"]})
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists = {}
    for r, arm in READERS.items():
        order = list(range(N))
        random.Random(f"class1-{r}").shuffle(order)
        put(sc / f"read/{r}", {"spec.md": specs[arm] + "\n" + task, "sents.md": numbered(({"mc": MC, "cls": codes}[arm])[i] for i in order)})
        lists[r] = order
    json.dump(lists, open(D / "lists.json", "w"))
    print(codes[0])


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
    keys = sorted(rs)
    rng.shuffle(keys)
    parts = [keys[j::JUDGES] for j in range(JUDGES)]
    pairs = []
    for j in range(JUDGES):
        items = [{"r": r, "i": i} for r, i in parts[j] + parts[j - 1][:OVERLAP]] + [{"a": a} for a in range(len(ANCHORS))]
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
    return f"{d.mean():+.2f} [{np.percentile(m, 2.5):+.2f} … {np.percentile(m, 97.5):+.2f}]"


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
    per = {arm: np.mean([by[r] for r in READERS if READERS[r] == arm], axis=0) for arm in ("mc", "cls")}
    d = per["cls"] - per["mc"]
    tags = json.load(open(D / "classes.json"))
    t1, t2 = (sum(tags[t], []) for t in ("t1", "t2"))
    k = np.array([sum("SOMEONE" not in w for w in NOUN.findall(c)) for c in MC])
    out = ["# class1 — result", "", f"## Sentences (dev, {N}), meaning 0–3"]
    for arm in per:
        x = [np.mean(S[r, i]) for r in READERS if READERS[r] == arm for i in range(N)]
        out.append(f"  {arm}: {per[arm].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in READERS if READERS[r] == arm))
    out.append(f"  cls − mc: {boot(d)}")
    for name, m in (("0–1", k <= 1), ("2", k == 2), ("3+", k >= 3)):
        out.append(f"  nouns other than SOMEONE {name} (n={m.sum()}): {boot(d[m])}")
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchors (expected → judges): " + "; ".join(f"{ANCHORS[a]['want']}→" + "/".join(map(str, anc[a])) for a in sorted(anc)))
    out.append(f"  taggers agree on {np.mean([a == b for a, b in zip(t1, t2)]):.0%} of {len(t1)} nouns; classes: " + ", ".join(f"{c} {t1.count(c)}" for c in CLASSES))
    out += ["", "## By sentence, largest gain first"]
    for i in np.argsort(-d, kind="stable"):
        out.append(f"{i + 1}. {d[i]:+.2f} (mc {per['mc'][i]:.2f}, cls {per['cls'][i]:.2f}) {SENTS[i]}")
        if abs(d[i]) >= 0.6:
            out += [f"     code: {json.load(open(D / 'codes.json'))['cls'][i]}"] + [f"     {READERS[r]}: {rs[r, i]}" for r in sorted(READERS, key=READERS.get)]
    for r in READERS:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("sents.md", "sents_out.md")})
    for t in ("t1", "t2"):
        shutil.copy(sc / f"tag/{t}/classes.md", D / f"answers/{t}_classes.md")
    for j in range(1, JUDGES + 1):
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:16]))


if __name__ == "__main__":
    {"tag": tag, "read": read, "judges": judges, "score": score}[sys.argv[1]](Path(sys.argv[2]))
