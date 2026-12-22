"""pron1 (dec.md): own words I YOU HE SHE WE THEY instead of descriptions with SOMEONE; everything else in the codes is the same.

    P=.venv/bin/python; S=data/eval/runs/pron1/run.py;  after each step but save and score: $P $S launch SC <stage>
    $P $S mark SC  → items.json, SC/mark/{m1,m2}_{1..4}   which words of a code stand for a pronoun (two independent processes)
    $P $S read SC  → codes.json, plan.json, SC/read/r1..r24
    $P $S judge SC → pairs.json, SC/judge/s1..s8;  $P $S save SC → answers/;  $P $S score SC → result.txt, judge/
Every agent is a separate process outside the repository (launcher of names1). lost.json: {"read": [], "judge": []}.
"""
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent
RUNS, ITEMS = D.parent, D.parents[1] / "items"
_s = importlib.util.spec_from_file_location("names1_run", RUNS / "names1/run.py")
n1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(n1)
put, numbered, parse = n1.put, n1.numbered, n1.parse
ANCHORS = json.load(open(ITEMS / "bench1/judge_anchors.json"))
WORDS = {"I": "I me my", "YOU": "you your", "HE": "he him his", "SHE": "she her", "WE": "we us our", "THEY": "they them their"}
FORMS = "I me my mine myself you your yours yourself he him his himself she her hers herself they them their theirs themselves we us our ours ourselves".split()
OF = {f: next(w for w in WORDS if f.startswith({"I": ("i", "me", "my", "mi"), "YOU": ("you",), "HE": ("he", "hi"), "SHE": ("she", "her"), "WE": ("we", "us", "our"),
                                               "THEY": ("the",)}[w]) and not (w == "HE" and f.startswith("her"))) for f in map(str.lower, FORMS)}
ARMS, BLOCKS, PER, JUDGES, PART = ("old", "new"), 2, 6, 8, 22
READERS = {f"r{k + 1}": (ARMS[k % 2], k // 2 % BLOCKS) for k in range(2 * BLOCKS * PER)}
LOST = {"read": [], "judge": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))

SECTION = """
## Personal words

Six more words, always alone in their braces and without a value: I, YOU, HE, SHE, WE, THEY.
`{ HE | o }` = he, him; `{ HE | a }` or `PI { HE | o }` = his. The others work in the same way.
SOMEONE is used for people who are not such a pronoun: `{ SOMEONE SEX(=+5) | o }` = a man, `{ SOMEONE | o N+3 }` = people.
"""
MARK = """In items.md every item has an English sentence and its CODE in a constructed language. Every word of the code is in braces and has a number before it.
Many words describe a personal pronoun with the root SOMEONE: SOMEONE(=+5) = I, SOMEONE(=+5) with N+3 = we, SOMEONE(=+3) = you, SOMEONE(=-5) with N+3 = they,
SOMEONE with SEX(=+5) = he or a man, SOMEONE with SEX(=-5) = she or a woman. The order of the roots and the exact values vary.

Find the words of the code that stand for I, you, he, she, we or they of the sentence (also me, my, him, his, her, us, our, them, their …).
- Mark a word only if it means nothing but the pronoun. A man, a woman, people, somebody or other people who are not a pronoun in the sentence stay unmarked,
  and so does a word that says more than the pronoun.
- A pronoun may be repeated in the code, or stand where the sentence leaves it out: mark it if the code means the same person and a pronoun would be natural there.
- `they` for things is not marked.

Write marks.md: one line per item, same numbering, `N. number=WORD number=WORD …` with WORD one of I YOU HE SHE WE THEY, or `N. none`. No other text.
"""
_tail = " Do not open any other file or folder. Report only: done, and anything left unfinished."
n1.PROMPT.update(
    mark=("sonnet", "marks.md", "Read task.md and items.md in the current folder in full, do the task yourself by reading, and write marks.md in the same folder." + _tail),
    read=("haiku", "sents_out.md", "Read spec.md (language and task) and sents.md in the current folder in full, do the task yourself by hand, giving every line the same care, "
          "and write sents_out.md in the same folder." + _tail),
    judge=("sonnet", "scores.md", "Read task.md and items.md in the current folder in full, judge every item yourself by reading, and write scores.md in the same folder." + _tail))


def pronouns(s):
    return {OF[m.lower()] for m in re.findall(r"\b(" + "|".join(FORMS) + r")\b", s, re.I) if m != "i"}


def items():
    out = []
    for name, sents, codes in (("bench2 a", "bench2/sents_a.json", json.load(open(RUNS / "pick1/codes.json"))["A"]),
                               ("bench1 dev", "bench1/sents_dev.json", json.load(open(RUNS / "write1/codes.json"))["rev"]),
                               ("bench1 hold", "bench1/sents_hold.json", json.load(open(RUNS / "hold1/codes.json"))["rev"])):
        out += [{"from": f"{name} {i + 1}", "s": x["s"], "old": codes[i]} for i, x in enumerate(json.load(open(ITEMS / sents))) if pronouns(x["s"])]
    random.Random("pron1").shuffle(out)
    return out


def count(code):
    n = iter(range(1, 999))
    return re.sub(r"\{", lambda m: f"{next(n)}:{{", code)


def mark(sc):
    its = items()
    json.dump(its, open(D / "items.json", "w"), indent=0, ensure_ascii=False)
    for m in ("m1", "m2"):
        for c in range(0, len(its), PART):
            put(sc / f"mark/{m}_{c // PART + 1}", {"task.md": MARK, "items.md": "".join(f"{k}. {x['s']}\n   CODE: {count(x['old'])}\n" for k, x in enumerate(its[c:c + PART], 1))})
    print(len(its), "sentences")


def marks(sc, m, n):
    out = []
    for c in range(0, n, PART):
        a = parse(sc / f"mark/{m}_{c // PART + 1}/marks.md")
        assert set(a) == set(range(1, min(PART, n - c) + 1)), (m, c)
        out += [{(int(k), w) for k, w in re.findall(r"(\d+)=(I|YOU|HE|SHE|WE|THEY)\b", a[k0])} for k0 in sorted(a)]
    return out


def swap(code, chosen):
    """Only the marked braces change: the roots become the word, D and N go (a personal word is definite and has its number), the rest of the form stays."""
    by, n = dict(chosen), iter(range(1, 999))

    def one(m):
        w = by.get(next(n))
        if not w:
            return m[0]
        form = m[1].split("|")[1].split() if "|" in m[1] else []
        return "{ " + " | ".join([w] + ([" ".join(x for x in form if not re.fullmatch(r"[DN][+-]?\d", x))] if form else [])) + " }"
    return re.sub(r"\{([^{}]*)\}", one, code)


def read(sc):
    its = json.load(open(D / "items.json"))
    a, b = marks(sc, "m1", len(its)), marks(sc, "m2", len(its))
    keep, no = [], []
    for x, p, q in zip(its, a, b):
        x["disagree"] = sorted(map(list, p ^ q))
        both = {(k, w) for k, w in p & q if re.search(r"SOMEONE|SEX", re.findall(r"\{([^{}]*)\}", x["old"])[k - 1])}
        x["marked"] = sorted(map(list, both))
        x["new"] = swap(x["old"], both)
        assert len(both) == len({k for k, _ in both}) and x["new"].count("{") == x["old"].count("{")
        (keep if both else no).append(x)
    for k, x in enumerate(keep):
        x["block"] = k % BLOCKS
    json.dump(keep, open(D / "codes.json", "w"), indent=0, ensure_ascii=False)
    json.dump(no, open(D / "dropped.json", "w"), indent=0, ensure_ascii=False)
    print(f"kept {len(keep)}, no agreed word {len(no)}; words replaced {sum(len(x['marked']) for x in keep)}, marked by one process only {sum(len(x['disagree']) for x in its)}")
    spec = (RUNS / "v2b2/specs/mc_dec.md").read_text().rstrip() + "\n"
    task, plan = "\n" + (RUNS / "retell1/tasks/dec_sents.md").read_text(), {}
    k = spec.index("\n## Form marks")
    for r, (arm, bl) in READERS.items():
        plan[r] = [i for i, x in enumerate(keep) if x["block"] == bl]
        random.Random(f"pron1-{r}").shuffle(plan[r])
        put(sc / f"read/{r}", {"spec.md": (spec if arm == "old" else spec[:k] + SECTION + spec[k:]) + task, "sents.md": numbered(keep[i][arm] for i in plan[r])})
    json.dump(plan, open(D / "plan.json", "w"))


def readings(sc):
    out = {}
    for r, p in json.load(open(D / "plan.json")).items():
        if r not in LOST["read"]:
            a = {k: x for k, x in parse(sc / f"read/{r}/sents_out.md").items() if x.strip()}  # r10 ended with an empty line "41."
            assert set(a) == set(range(1, len(p) + 1)), (r, len(a))
            out.update({(r, i): a[k] for k, i in enumerate(p, 1)})
    return out


def judge(sc):
    its, rs, g = json.load(open(D / "codes.json")), readings(sc), random.Random("pron1-judge")
    keys = sorted(rs)
    g.shuffle(keys)
    parts, pairs = [keys[j::JUDGES] for j in range(JUDGES)], []
    for j in range(JUDGES):
        part = [{"key": k} for k in parts[j] + parts[j - 1]] + [{"a": a} for a in range(len(ANCHORS))]
        g.shuffle(part)
        out = []
        for t, it in enumerate(part, 1):
            o, x = (ANCHORS[it["a"]]["o"], ANCHORS[it["a"]]["r"]) if "a" in it else (its[it["key"][1]]["s"], rs[it["key"]])
            out.append(f"{t}. ORIGINAL: {o}\n   READING: {x}\n")
            pairs.append(it | {"j": j + 1, "t": t})
        put(sc / f"judge/s{j + 1}", {"task.md": (RUNS / "retell1/tasks/judge_sents.md").read_text(), "items.md": "".join(out)})
    json.dump(pairs, open(D / "pairs.json", "w"))
    print("items per judge", len(pairs) // JUDGES)


def save(sc):
    for st, f in (("mark", "marks.md"), ("read", "sents_out.md")):
        for p in sorted((sc / st).glob("*/" + f)):
            put(D / "answers", {f"{st}_{p.parent.name}.md": p.read_text()})


def score(sc):
    its, rs, S, err = json.load(open(D / "codes.json")), readings(sc), {}, {}
    sj = {j: parse(sc / f"judge/s{j}/scores.md") for j in range(1, JUDGES + 1) if j not in LOST["judge"]}
    for p in json.load(open(D / "pairs.json")):
        if p["j"] in sj:
            v = int(re.match(r"\**([0-3])\b", sj[p["j"]][p["t"]])[1])
            err.setdefault(p["j"], []).append(abs(v - ANCHORS[p["a"]]["want"])) if "a" in p else S.setdefault(tuple(p["key"]), []).append(v)
    err = {j: np.mean(e) for j, e in err.items()}
    assert max(err.values()) <= 0.8, ("replace the judge (dec.md)", err)
    n = len(its)
    # M[arm][block]: readers × sentences of the block; K the same for "all pronouns of the sentence are in the reading"
    M, K = {}, {}
    for arm in ARMS:
        for b in range(BLOCKS):
            rr, ii = [r for r in READERS if READERS[r] == (arm, b) and r not in LOST["read"]], [i for i in range(n) if its[i]["block"] == b]
            M[arm, b] = np.array([[np.mean(S[r, i]) if (r, i) in S else np.nan for i in ii] for r in rr])
            K[arm, b] = np.array([[pronouns(its[i]["s"]) <= pronouns(rs[r, i]) for i in ii] for r in rr], float)
    flat = lambda X, arm: np.concatenate([np.nanmean(X[arm, b], axis=0) for b in range(BLOCKS)])

    def boot(X, readers=True):
        g, out = np.random.default_rng(0), []
        for _ in range(5000):
            d = []
            for b in range(BLOCKS):
                q = X["old", b].shape[1]
                i = g.integers(0, q, q)
                pick = [X[a, b][g.integers(0, len(X[a, b]), len(X[a, b])) if readers else slice(None)][:, i] for a in ARMS]
                d.append(np.nanmean(pick[1], axis=0) - np.nanmean(pick[0], axis=0))
            out.append(np.nanmean(np.concatenate(d)))
        return "[{:+.2f} … {:+.2f}]".format(*np.nanpercentile(out, [2.5, 97.5]))

    o, w = flat(M, "old"), flat(M, "new")
    ko, kw = flat(K, "old"), flat(K, "new")
    two = [v for v in S.values() if len(v) == 2]
    src = np.concatenate([[its[i]["from"].rsplit(" ", 1)[0] for i in range(n) if its[i]["block"] == b] for b in range(BLOCKS)])
    out = ["# pron1 — result", "", f"## {n} sentences with personal pronouns, meaning 0–3; 95 % intervals",
           f"  old {o.mean():.2f}; new {w.mean():.2f}; share ≥ 2: {np.mean(np.concatenate([M['old', b].ravel() for b in range(BLOCKS)]) >= 2):.0%} / {np.mean(np.concatenate([M['new', b].ravel() for b in range(BLOCKS)]) >= 2):.0%}",
           f"  new − old {np.mean(w - o):+.2f} {boot(M)}  ← decides (sentences and readers resampled)",
           f"  only sentences resampled {boot(M, False)}",
           "  readers " + "; ".join(f"{a} " + " / ".join(f"{x:.2f}" for b in range(BLOCKS) for x in np.nanmean(M[a, b], axis=1)) for a in ARMS),
           f"  every pronoun of the sentence is in the reading: old {ko.mean():.0%}, new {kw.mean():.0%}, difference {np.mean(kw - ko):+.2f} {boot(K)}",
           "  by source: " + "; ".join(f"{s} (n={np.sum(src == s)}) {np.mean((w - o)[src == s]):+.2f}" for s in sorted(set(src))),
           f"  words per code {np.mean([x['old'].count('{') for x in its]):.1f}, replaced {np.mean([len(x['marked']) for x in its]):.1f}; roots per code "
           + " → ".join(f"{np.mean([len(re.findall(r'[A-Z]{2,}', re.sub(chr(34) + '[^' + chr(34) + ']*' + chr(34), '', ' '.join(q.split('|')[0] for q in re.findall(r'{([^{}]*)}', x[a]))))) for x in its]):.1f}" for a in ARMS) + " (I not counted)",
           f"  judges: exact {np.mean([a == b for a, b in two]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in two]):.0%}; anchor error {min(err.values()):.2f}–{max(err.values()):.2f}",
           "", "## By sentence, largest gain first"]
    order = np.concatenate([[i for i in range(n) if its[i]["block"] == b] for b in range(BLOCKS)])
    for k in np.argsort(-(w - o), kind="stable"):
        i = int(order[k])
        out.append(f"{i + 1}. {w[k] - o[k]:+.2f} ({its[i]['from']}) {its[i]['s']}")
        for q, a in enumerate(ARMS):
            out.append(f"   {a} {(o, w)[q][k]:.2f}: {its[i][a]}")
            out += [f"        {np.mean(S[r, i]):.1f} {rs[r, i]}" for r in READERS if READERS[r][0] == a and (r, i) in S]
    for p in sorted((sc / "judge").glob("*/scores.md")):
        put(D / "judge", {f"{p.parent.name}.md": p.read_text()})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    n1.launch(sc, sys.argv[3]) if c == "launch" else {"mark": mark, "read": read, "judge": judge, "save": save, "score": score}[c](sc)
