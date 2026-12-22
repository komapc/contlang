"""write1 (dec.md): the v2b2 codes as they are, revised after a blind reading, and revised with 150 word roots.

    P=.venv/bin/python; S=data/eval/runs/write1/run.py
    $P $S readback SC → specs/, SC/back                        (1 Haiku reader writes sents_out.md)
    $P $S revise SC   → SC/rev/{rev,conc}_{1,2,3}              (6 Sonnet revisers write codes.md)
    $P $S check SC    → problems in the new codes, by reviser
    $P $S read SC     → codes.json, check.txt, SC/read/r1..r9  (9 Haiku readers write sents_out.md)
    $P $S judges SC   → pairs.json, SC/judge/s1..s3            (3 Sonnet judges write scores.md)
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
# r4 (conc) was stopped by a model safeguard and is left out, see the amendment in dec.md
READERS = {"r1": "rev", "r2": "conc", "r3": "base", "r5": "base", "r6": "rev", "r7": "base", "r8": "rev", "r9": "conc"}
ARMS = ("base", "rev", "conc")
CHUNK = 20
WORDS = json.load(open(D / "word_roots.json"))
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


def spec(arm, kind):
    s = (RUNS / f"v2b2/specs/mc_{kind}.md").read_text().rstrip() + "\n"
    if arm == "conc":
        n = 45 + len(WORDS)
        k = s.index("\n## Form marks")
        s = s[:k].rstrip() + "\n" + (D / "tasks/word_roots.md").read_text() + ", ".join(w.upper() for w in WORDS) + "\n" + s[k:]
        s = s.replace("## Roots (45)", f"## Roots ({n})").replace("Use ONLY the 45 roots below", f"Use ONLY the {n} roots below")
        s = s.replace("or use English words as roots", "or use other English words as roots")
    return s


def readback(sc):
    put(D / "specs", {f"conc_{k}.md": spec("conc", k) for k in ("enc", "dec")})
    put(sc / "back", {"spec.md": spec("base", "dec") + "\n" + (D / "tasks/readback.md").read_text(), "sents.md": numbered(MC)})


def revise(sc):
    back = parse(sc / "back/sents_out.md")
    assert set(back) == set(range(1, N + 1)) and all("=>" in x for x in back.values())
    put(D / "answers", {"readback.md": (sc / "back/sents_out.md").read_text()})
    for arm in ("rev", "conc"):
        for c in range(0, N, CHUNK):
            items = "".join(f"{k}. ORIGINAL: {SENTS[i]}\n   CODE: {MC[i]}\n   READ AS: {back[i + 1]}\n\n" for k, i in enumerate(range(c, c + CHUNK), 1))
            put(sc / f"rev/{arm}_{c // CHUNK + 1}", {"spec.md": spec(arm, "enc") + "\n" + (D / "tasks/revise.md").read_text(), "items.md": items})


def new_codes(sc):
    codes = {"base": MC}
    for arm in ("rev", "conc"):
        codes[arm] = []
        for c in range(1, N // CHUNK + 1):
            a = parse(sc / f"rev/{arm}_{c}/codes.md")
            assert set(a) == set(range(1, CHUNK + 1)), (arm, c, len(a))
            codes[arm] += [a[k].strip("`") for k in range(1, CHUNK + 1)]
    return codes


def words(code):
    return re.findall(r"\{([^{}]*)\}", code)


def roots(code):
    return [x for w in words(code) for x in re.findall(r"\b[A-Z]{2,}\b", re.sub(r'"[^"]*"', "", w.split("|")[0]))]


def check(sc):
    sys.path.insert(0, str(RUNS.parents[2] / "scripts/mincode"))
    from validator import Validator
    v, out = Validator(), []
    for arm, cs in new_codes(sc).items():
        up = {w.upper() for w in WORDS} if arm == "conc" else set()
        for i, c in enumerate(cs):
            bad = [f"{x.kind}: {x.msg}" for x in v.check_braced(re.sub(r"\b[A-Z]{2,}\b(?!\(=)", lambda m: "BODY" if m[0] in up else m[0], c)) if x.level == "error"]
            bad += [f"value on a word root: {w}" for w in re.findall(r"\b([A-Z]{2,})\(=", c) if w in up]
            if bad:
                out.append(f"{arm}_{i // CHUNK + 1} item {i % CHUNK + 1} (sentence {i + 1}): {'; '.join(bad)} | {c}")
    return out


def read(sc):
    codes = new_codes(sc)
    dump("codes.json", {a: codes[a] for a in ("rev", "conc")})
    out = ["problems left in the codes:"] + check(sc) + ["", "per sentence:"]
    for a in ARMS:
        out.append(f"  {a}: words {np.mean([len(words(c)) for c in codes[a]]):.1f}, roots {np.mean([len(roots(c)) for c in codes[a]]):.1f}, changed from base {sum(c != m for c, m in zip(codes[a], MC))}")
    used = [x for c in codes["conc"] for x in roots(c) if x.lower() in WORDS]
    out.append(f"  conc: word roots used {len(used)} times, {len(set(used))} different, in {sum(any(x.lower() in WORDS for x in roots(c)) for c in codes['conc'])} sentences: " + " ".join(sorted(set(used))))
    (D / "check.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists = {}
    for r, arm in READERS.items():
        order = list(range(N))
        random.Random(f"write1-{r}").shuffle(order)
        put(sc / f"read/{r}", {"spec.md": spec(arm, "dec") + "\n" + task, "sents.md": numbered(codes[arm][i] for i in order)})
        lists[r] = order
    json.dump(lists, open(D / "lists.json", "w"))


def has_word_root(s):
    t = set(re.findall(r"[a-z]+", s.lower()))
    irregular = {"men": "man", "children": "child", "women": "woman", "feet": "foot"}
    t |= {irregular.get(x, x) for x in t} | {x[:-1] for x in t if x.endswith("s")} | {x[:-2] for x in t if x.endswith("es")}
    return bool(t & set(WORDS))


def readings(sc):
    rs = {}
    for r, order in json.load(open(D / "lists.json")).items():
        if r not in READERS:
            continue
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
    out = ["# write1 — result", "", f"## Sentences (dev, {N}), meaning 0–3; 97.5 % intervals"]
    for arm in ARMS:
        x = [np.mean(S[r, i]) for r in READERS if READERS[r] == arm for i in range(N)]
        out.append(f"  {arm}: {per[arm].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in READERS if READERS[r] == arm))
    d = per["rev"] - per["base"]
    e = per["conc"] - per["rev"]
    h = np.array([has_word_root(x) for x in SENTS])
    out.append(f"  rev − base: {boot(d)}")
    out.append(f"  conc − rev: {boot(e)}")
    out.append(f"    English has a word root (n={h.sum()}): {boot(e[h])}")
    out.append(f"    English has none (n={(~h).sum()}): {boot(e[~h])}")
    best = np.array([by[r] for r in READERS])
    out.append("  best reading of an arm (base and rev 3 readers, conc 2): " + ", ".join(f"{a} {np.max([by[r] for r in READERS if READERS[r] == a], axis=0).mean():.2f}" for a in ARMS) + f"; best of all 8: {best.max(0).mean():.2f}")
    codes = {"base": MC, **json.load(open(D / "codes.json"))}
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchors (expected → judges): " + "; ".join(f"{ANCHORS[a]['want']}→" + "/".join(map(str, anc[a])) for a in sorted(anc)))
    out.append("  anchor error by judge: " + " / ".join(f"{v:.2f}" for v in mae.values()))
    out += ["", "## By sentence, largest gain of rev first"]
    for i in np.argsort(-d, kind="stable"):
        out.append(f"{i + 1}. {d[i]:+.2f} (base {per['base'][i]:.2f}, rev {per['rev'][i]:.2f}, conc {per['conc'][i]:.2f}) {SENTS[i]}")
        for arm in ARMS:
            out.append(f"     {arm}: {codes[arm][i]}")
            out += [f"        {np.mean(S[r, i]):.1f} {rs[r, i]}" for r in READERS if READERS[r] == arm]
    for r in READERS:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("sents.md", "sents_out.md")})
    for j in range(1, JUDGES + 1):
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:18]))


if __name__ == "__main__":
    f = {"readback": readback, "revise": revise, "check": lambda sc: print("\n".join(check(sc)) or "ok"), "read": read, "judges": judges, "score": score}
    f[sys.argv[1]](Path(sys.argv[2]))
