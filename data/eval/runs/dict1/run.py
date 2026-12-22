"""dict1 (dec.md): a real shared dictionary of about 1000 common words written with the 45 roots; are sentences coded with it easier to understand?

    P=.venv/bin/python; S=data/eval/runs/dict1/run.py;  after each step that makes folders: $P $S launch SC <stage>
    $P $S words SC → words.json, SC/lex/…           $P $S clash SC N (N = 1, 2, 3) → SC/clashN/1..4       $P $S dict SC → dict.json, dict.md
    $P $S enc SC → SC/enc/1..3    $P $S back SC → SC/back/…    $P $S rev SC → SC/rev/…    $P $S fix SC → SC/fix/1 (only if there are errors in form)
    $P $S read SC → codes.json, plan.json, SC/read/r1..r24     $P $S judge SC → pairs.json, SC/judge/s1..s12
    $P $S save SC → answers/      $P $S score SC → result.txt, judge/
Every agent is a separate process outside the repository (launcher of names1). lost.json: {"chunks": [], "read": [], "judge": []}.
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
_s = importlib.util.spec_from_file_location("pick1_run", RUNS / "pick1/run.py")
p1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(p1)
n1, put, numbered, parse, SENTS, ANCHORS, SPEC, TASK, errors = p1.n1, p1.put, p1.numbered, p1.launch_parse, p1.SENTS, p1.ANCHORS, p1.SPEC, p1.TASK, p1.errors
N, CHUNK, JUDGES, PER, SIZE, PART = len(SENTS), 20, 12, 8, 1000, 55
ARMS = ("base", "dict", "unlearned")
READERS = {f"r{k + 1}": ARMS[k % 3] for k in range(3 * PER)}
LOST = {"chunks": [], "read": [], "judge": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
PARTS = [c for c in range(1, N // CHUNK + 1) if c not in LOST["chunks"]]
KEEP = [i for i in range(N) if i // CHUNK + 1 in PARTS]
T = {k: (D / f"tasks/{k}.md").read_text() for k in ("entries", "clash", "dict_enc", "dict_dec")}
ROLES = ("agent", "tool", "result", "quality")
# Function words: the language has particles, marks or SOMEONE for them, or they have no content of their own.
FUNC = set("""i me my mine myself you your yours yourself he him his himself she her hers herself it its itself we us our ours ourselves they them their theirs themselves one
who whom whose which what why how when where be have a an the of to in on at by for with from into onto out up down off over under about as than and or but not no so if there here
this that these those such do will would shall should may might must can could then only also even very too yet thus however therefore moreover while otherwise else af""".split())
CODE = ("sonnet", "codes.md", "Read spec.md (language and task), dict1.md, dict2.md, dict3.md (the dictionary) and items.md in the current folder in full, all of them to the last line, " + p1.HAND +
        ", and write codes.md in the same folder. Do not open any other file or folder. Report only: done, and anything left unfinished.")
n1.PROMPT.update(enc=CODE, rev=CODE, fix=CODE)
n1.PROMPT.update(lex=p1.prompt("sonnet", "items", "entries.md", p1.HAND), **{f"clash{k}": ("sonnet", "entries.md", "Read spec.md (language and task), items.md and taken.md in the current folder in full, do the "
    "task yourself by hand, and write entries.md in the same folder. Do not open any other file or folder. Report only: done, and anything left unfinished.") for k in (1, 2, 3)})


def words(sc):
    """The most frequent Brown lemmas (list of lexn1) without function words; an inflected form is dropped if its lemma is in the list."""
    from nltk.corpus import wordnet as wn
    rank = json.load(open(RUNS / "lexn1/ranks.json"))
    out = []
    for w in rank:
        lem = {m for p in "nva" if (m := wn.morphy(w, p))} - {w}
        if w in FUNC or len(w) < 2 or lem & (FUNC | set(rank)) or not wn.synsets(w):
            continue
        out.append(w)
    out = out[:1265]
    json.dump(out, open(D / "words.json", "w"), indent=0)
    for c in range(0, len(out), PART):
        put(sc / f"lex/{c // PART + 1:02d}", {"spec.md": SPEC["enc"] + T["entries"], "items.md": numbered(out[c:c + PART])})
    print(len(out), out[:12], out[-8:])


def split(code):
    """ROOTS | FORM → (roots with values, part of speech, noun role)."""
    a, _, b = code.strip().strip("`").strip("{} ").partition("|")
    f = b.split()
    return " ".join(a.split()), (f[0] if f else ""), next((x for x in f if x in ROLES), "")


def entry(text):
    m = re.fullmatch(r"(.+?)\s*=\s*(\{?\s*[A-Z].*)", text.strip().strip("`"))
    return (m[1].strip(), split(m[2])) if m else None


def show(c):
    return f"{c[0]} | {c[1]}" + (f" {c[2]}" if c[2] else "")


def wrong(c):
    e = errors("{ " + show(c) + " }")
    return e + ([] if c[1] in ("o", "i", "a", "e") else ["no part of speech"]) + (["a quoted word"] if '"' in c[0] else [])


def state(sc, upto):
    """Entries in order of frequency after the first `upto` rounds of clashes: list of {w, m, c, bad or by}; a word merged with another one is added to its meaning."""
    ws, es = json.load(open(D / "words.json")), []
    for c in range(0, len(ws), PART):
        a = parse(sc / f"lex/{c // PART + 1:02d}/entries.md")
        assert set(a) == set(range(1, len(ws[c:c + PART]) + 1)), (c, len(a))
        es += [{"w": w, "e": entry(a[k])} for k, w in enumerate(ws[c:c + PART], 1) if "SKIP" not in a[k]]
    es = [{"w": x["w"], "m": x["e"][0], "c": x["e"][1]} if x["e"] else {"w": x["w"], "m": x["w"], "c": ("", "", "")} for x in es]
    for k in range(upto + 1):
        by = {}
        for x in es:
            x.pop("bad", None), x.pop("by", None)
            if x.get("same"):
                continue
            if wrong(x["c"]):
                x["bad"] = wrong(x["c"])
            elif x["c"] in by:
                x["by"] = by[x["c"]]
            else:
                by[x["c"]] = x
        if k == upto:
            return es
        todo = [x for x in es if "bad" in x or "by" in x]
        for q in range(4):
            part = todo[q::4]
            if not part:
                continue
            a = parse(sc / f"clash{k + 1}/{q + 1}/entries.md")
            assert set(a) == set(range(1, len(part) + 1)), (k, q)
            for n, x in enumerate(part, 1):
                if re.match(r"SAME\b", a[n]) and "by" in x:
                    x["same"] = x["by"]["w"]
                elif e := entry(a[n]):
                    x["c"] = e[1]


def clash(sc, k):
    es = state(sc, k - 1)
    todo = [x for x in es if "bad" in x or "by" in x]
    taken = "\n".join(sorted(f"{show(x['c'])} = {x['m']}" for x in es if not (x.get("same") or "bad" in x or "by" in x))) + "\n"
    for q in range(4):
        if part := todo[q::4]:
            put(sc / f"clash{k}/{q + 1}", {"spec.md": SPEC["enc"] + T["clash"], "taken.md": taken, "items.md": "".join(
                f"{n}. {x['m']} = {show(x['c'])}\n   " + (f"TAKEN BY: {x['by']['m']}\n" if "by" in x else f"ERROR: {'; '.join(x['bad'])}\n") for n, x in enumerate(part, 1))})
    print(f"round {k}: {len(es)} words, to do {len(todo)} (clash {sum('by' in x for x in todo)}, error {sum('bad' in x for x in todo)})")


def dictionary(sc):
    rounds = max([k for k in (1, 2, 3) if (sc / f"clash{k}").exists()], default=0)
    es, by, n = state(sc, rounds), {}, 0
    for x in es:
        if "bad" in x or "by" in x or n == SIZE:
            continue
        if x.get("same"):
            if x["same"] not in by:
                continue
            by[x["same"]]["m"] += ", " + x["w"]
        else:
            by[x["w"]] = {"m": x["m"], "c": list(x["c"])}
        n += 1
    json.dump(list(by.values()), open(D / "dict.json", "w"), indent=0, ensure_ascii=False)
    (D / "dict.md").write_text("".join(f"{x['m']} = {show(x['c'])}\n" for x in by.values()))
    cs = [x["c"] for x in by.values()]
    vals = lambda c: ([w.split("(")[0] for w in c[0].split()] + c[1:], [int(m[1]) if (m := re.search(r"=([+-]?\d+)", w)) else 0 for w in c[0].split()])
    vs = [vals(c) for c in cs]
    near = sum(vs[a][0] == vs[b][0] and sum(abs(p - q) for p, q in zip(vs[a][1], vs[b][1])) == 1 for a in range(len(vs)) for b in range(a))
    print(f"pairs of entries that differ by one step on one root: {near}; size of dict.md {(D / 'dict.md').stat().st_size}")
    print(f"{n} words in {len(by)} entries; dropped {sum('bad' in x or 'by' in x for x in es)}; roots per entry {np.mean([len(re.findall(r'[A-Z]+', x['c'][0])) for x in by.values()]):.2f}")


def gloss():
    """Function: code → the same code with <meaning> after every word that is an entry. The exact part of speech comes first, then another one."""
    d, exact, loose = json.load(open(D / "dict.json")), {}, {}
    for x in d:
        r, p, o = x["c"]
        exact[r, p, o] = x["m"]
        loose.setdefault((r, o), x["m"])

    def one(m):
        r, p, o = split(m[1])
        g = exact.get((r, p, o)) or loose.get((r, o))
        return m[0] + (f"<{g}>" if g else "")
    return lambda code: re.sub(r"\{([^{}]*)\}", one, code)


def dspec(kind):
    s = SPEC[kind] + T["dict_" + kind]
    return s + ("The entries are in dict1.md, dict2.md and dict3.md.\n\n" if kind == "enc" else "\n")


def dfiles():
    x = (D / "dict.md").read_text().splitlines(True)
    k = -(-len(x) // 3)
    return {f"dict{j + 1}.md": "".join(x[j * k:(j + 1) * k]) for j in range(3)}


def lines(sc, st, name="codes.md"):
    out = [""] * N
    for c in PARTS:
        a = parse(sc / f"{st}/{c}/{name}")
        assert set(a) == set(range(1, CHUNK + 1)), (st, c, len(a))
        for k in a:
            out[(c - 1) * CHUNK + k - 1] = re.sub(r"\}\s*<[^<>]*>", "}", a[k].strip().strip("`"))
    return out


def rng(c):
    return range((c - 1) * CHUNK, c * CHUNK)


def enc(sc):
    for c in PARTS:
        put(sc / f"enc/{c}", dfiles() | {"spec.md": dspec("enc") + TASK["enc"], "items.md": numbered(SENTS[i] for i in rng(c))})


def back(sc):
    x, g = lines(sc, "enc"), gloss()
    for c in PARTS:
        put(sc / f"back/{c}", {"spec.md": dspec("dec") + TASK["back"], "sents.md": numbered(g(x[i]) for i in rng(c))})


def rev(sc):
    x, b = lines(sc, "enc"), lines(sc, "back", "sents_out.md")
    assert all("=>" in b[i] for i in KEEP), "read-back without the word-by-word part"
    for c in PARTS:
        put(sc / f"rev/{c}", dfiles() | {"spec.md": dspec("enc") + TASK["rev"],
                              "items.md": "".join(f"{k}. ORIGINAL: {SENTS[i]}\n   CODE: {x[i]}\n   READ AS: {b[i]}\n\n" for k, i in enumerate(rng(c), 1))})


def fix(sc):
    bad = [(i, x, errors(x)) for i, x in enumerate(lines(sc, "rev")) if i in KEEP and errors(x)]
    print("codes with errors:", len(bad))
    if bad:
        put(sc / "fix/1", dfiles() | {"spec.md": dspec("enc") + p1.FIX, "items.md": "".join(f"{i + 1}. {x}\n   ERROR: {'; '.join(e)}\n" for i, x, e in bad)})


def read(sc):
    new, g = lines(sc, "rev"), gloss()
    if (f := sc / "fix/1/codes.md").exists():
        for i, x in parse(f).items():
            new[i - 1] = re.sub(r"\}\s*<[^<>]*>", "}", x.strip().strip("`"))
    codes = {"base": json.load(open(RUNS / "pick1/codes.json"))["A"], "dict": [g(x) for x in new], "unlearned": new}
    json.dump(codes, open(D / "codes.json", "w"), indent=0, ensure_ascii=False)
    print("still with errors:", [(i + 1, errors(new[i])) for i in KEEP if errors(new[i])] or "none")
    print(f"words that are entries: {share(codes['dict']):.0%}; words per code {np.mean([codes['base'][i].count('{') for i in KEEP]):.1f} → {np.mean([new[i].count('{') for i in KEEP]):.1f}")
    plan = {}
    for r, arm in READERS.items():
        plan[r] = random.Random(f"dict1-{r}").sample(KEEP, len(KEEP))
        put(sc / f"read/{r}", {"spec.md": (dspec("dec") if arm == "dict" else SPEC["dec"]) + TASK["read"], "sents.md": numbered(codes[arm][i] for i in plan[r])})
    json.dump(plan, open(D / "plan.json", "w"))


def share(xs):
    return sum(len(re.findall(r"\}<", xs[i])) for i in KEEP) / sum(xs[i].count("{") for i in KEEP)


def readings(sc):
    out = {}
    for r, p in json.load(open(D / "plan.json")).items():
        if r not in LOST["read"]:
            a = {k: x for k, x in parse(sc / f"read/{r}/sents_out.md").items() if x.strip()}
            assert set(a) == set(range(1, len(p) + 1)), (r, len(a))
            out.update({(r, i): a[k] for k, i in enumerate(p, 1)})
    return out


def judge(sc):
    rs, g = readings(sc), random.Random("dict1-judge")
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
            if f.name in ("entries.md", "codes.md", "sents_out.md"):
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
    m = {a: np.nanmean(M[a], axis=0) for a in ARMS}
    n = len(KEEP)

    def boot(a, b, readers=True):
        g, out = np.random.default_rng(0), []
        for _ in range(5000):
            i = g.integers(0, n, n)
            x = [np.nanmean(M[q][g.integers(0, len(M[q]), len(M[q])) if readers else slice(None)][:, i], axis=0) for q in (a, b)]
            out.append(np.nanmean(x[0] - x[1]))
        return f"{np.mean(m[a] - m[b]):+.2f} [{np.nanpercentile(out, 2.5):+.2f} … {np.nanpercentile(out, 97.5):+.2f}]"

    cov = np.array([len(re.findall(r"\}<", codes["dict"][i])) / codes["dict"][i].count("{") for i in KEEP])
    d, two = m["dict"] - m["base"], [v for v in S.values() if len(v) == 2]
    hi = cov >= np.median(cov)
    out = ["# dict1 — result", "", f"## Sentences (bench2 a, {n}), meaning 0–3; 95 % intervals"]
    out += [f"  {a}: {m[a].mean():.2f}; share ≥ 2: {np.nanmean(M[a] >= 2):.0%}; readers " + " / ".join(f"{x:.2f}" for x in np.nanmean(M[a], axis=1)) for a in ARMS]
    out += [f"  dict − base {boot('dict', 'base')}  ← decides (sentences and readers resampled)", f"  only sentences resampled {boot('dict', 'base', False)}",
            f"  dict − unlearned {boot('dict', 'unlearned')} (what knowing the entries gives)", f"  unlearned − base {boot('unlearned', 'base')} (the codes alone)",
            f"  words that are entries: {share(codes['dict']):.0%}; sentences with more of them {d[hi].mean():+.2f}, with fewer {d[~hi].mean():+.2f}",
            f"  words per code {np.mean([codes['base'][i].count('{') for i in KEEP]):.1f} → {np.mean([codes['dict'][i].count('{') for i in KEEP]):.1f}",
            f"  judges: exact {np.mean([a == b for a, b in two]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in two]):.0%}; anchor error {min(err.values()):.2f}–{max(err.values()):.2f}",
            "", "## By sentence, largest gain first"]
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} {SENTS[i]}")
        for a in ARMS:
            out.append(f"   {a} {m[a][k]:.2f}: {codes[a][i]}")
            out += [f"        {np.mean(S[r, i]):.1f} {rs[r, i]}" for r in READERS if READERS[r] == a and (r, i) in S]
    for f in sorted((sc / "judge").glob("*/scores.md")):
        put(D / "judge", {f"{f.parent.name}.md": f.read_text()})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:14]))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    if c == "launch":
        n1.launch(sc, sys.argv[3])
    elif c == "clash":
        clash(sc, int(sys.argv[3]))
    else:
        {"words": words, "dict": dictionary, "enc": enc, "back": back, "rev": rev, "fix": fix, "read": read, "judge": judge, "save": save, "score": score}[c](sc)
