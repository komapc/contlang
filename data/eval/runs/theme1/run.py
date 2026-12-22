"""theme1 (dec.md): does one theme word before a min-co text help the reader? The same codes without a theme, with a theme in roots, with a theme in English.

    P=.venv/bin/python; S=data/eval/runs/theme1/run.py
    $P $S themes SC → SC/theme/t1 (English theme word per sentence);  launch SC theme
    $P $S words SC  → themes checked, SC/word/w1 (theme words → min-co);  launch SC word
    $P $S keep SC   → themes.json
    $P $S read SC   → lists.json, SC/read/r1..r18;  launch SC read
    $P $S fragments SC;  judges SC → pairs.json, SC/judge/s1..s9;  launch SC judge
    $P $S score SC  → result.txt, answers/, judge/

Every agent is a separate `claude -p` process outside the repository (names1 launch). lost.json as in short1.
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
s1, put, numbered, parse = n1.s1, n1.put, n1.numbered, n1.parse
SENTS, ANCHORS, KEEP, CODES, SPEC, ROOTS = n1.SENTS, n1.ANCHORS, n1.KEEP, n1.CODES, n1.SPEC, n1.ROOTS
ARMS = ("none", "root", "eng")
JUDGES = 9
CLOSE = (18, 27, 42, 46, 47, 48, 49, 57)  # numbers of sentences whose theme names a state or event of the sentence, not a field (dec.md)
LOST = {"readers": [], "judges": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
ALL = {f"r{k}": a for k, a in enumerate("none root eng eng none root root eng none none eng root eng root none root none eng".split(), 1)}
READERS = {r: a for r, a in ALL.items() if r not in LOST["readers"]}

THEME_TASK = """# Task: the theme of a sentence

sents.md has 60 English sentences, each from a different text. For every sentence give its THEME: one common English noun that names the field or setting
the sentence belongs to, as a heading of a section in a newspaper or library would (for example: court, kitchen, sailing, marriage).

- The theme is a field, not a summary: it must not say what happens in the sentence.
- Do not use a word of the sentence, another form of it, or a synonym of it.
- Judge only by the sentence. If it could stand in many texts, choose the most likely field.
- One word, lower case, no name.

Write themes.md: exactly 60 lines, "N. theme".
"""
WORD_TASK = """
# Task: write words in min-co

words.md has English nouns, each the name of a field or setting. Write every one as ONE min-co word by the rules above: 1 to 3 roots, part of speech `o`,
inside braces, for example `{ PLACE LIVE | o }`. No quotes, no link words, no marks except the noun roles. Choose the roots by which a reader who sees only
the code would guess the field best.

Write codes.md: exactly one line per word, "N. { ... | o }".
"""
SECTION = """
## Theme

Every line begins with `THEME {word} :`. The theme names the field or setting the sentence comes from, for example {example}. Read every word after it within that
field: when a word can mean several things, take the meaning that belongs there. The theme is not a part of the sentence; do not translate it separately.
"""
_do = " Do not open any other file or folder. Report only: done, and anything left unfinished."
n1.PROMPT.update({
    "theme": ("sonnet", "themes.md", "Read task.md and sents.md in the current folder, do the task yourself by reading every sentence, and write themes.md in the same folder." + _do),
    "word": ("sonnet", "codes.md", "Read spec.md (language and task) and words.md in the current folder, do the task yourself, and write codes.md in the same folder." + _do),
})


def themes(sc):
    put(sc / "theme/t1", {"task.md": THEME_TASK, "sents.md": numbered(SENTS[i] for i in KEEP)})


def got(sc):
    return {i: parse(sc / "theme/t1/themes.md")[k].strip().lower() for k, i in enumerate(KEEP, 1)}


def words(sc):
    t = got(sc)
    for i, w in t.items():
        assert re.fullmatch(r"[a-z]+", w), (i, w)
        same = [x for x in re.findall(r"[a-z]+", SENTS[i].lower()) if len(x) > 3 and x[:5] == w[:5]]
        print(f"{i + 1}. {w}{'  <<< IN SENTENCE ' + str(same) if same else ''} | {SENTS[i]}")
    put(sc / "word/w1", {"spec.md": SPEC + "\n" + WORD_TASK, "words.md": numbered(sorted(set(t.values())))})


def keep(sc):
    t = got(sc)
    code = {w: parse(sc / "word/w1/codes.md")[k].strip().strip("`") for k, w in enumerate(sorted(set(t.values())), 1)}
    for w, c in code.items():
        m = re.fullmatch(r"\{ ([^|]+) \| o( (agent|tool|result|quality))? \}", c)
        rs = re.findall(r"[A-Z]+", m[1]) if m else []
        assert m and 1 <= len(rs) <= 3 and set(rs) <= set(ROOTS), (w, c)
        print(w, c)
    json.dump({str(i): {"eng": w, "root": code[w]} for i, w in t.items()}, open(D / "themes.json", "w"), indent=0)


def read(sc):
    T = json.load(open(D / "themes.json"))
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    ex = {"root": "`{ PLACE LIVE | o }` = house", "eng": "`house`"}
    how = {"root": "THEME { ... } :", "eng": "THEME word :"}
    lists = {}
    for r, arm in ALL.items():
        order = list(KEEP)
        random.Random(f"theme1-{r}").shuffle(order)
        lists[r] = order
        sec = "" if arm == "none" else SECTION.replace("THEME {word} :", how[arm]).replace("{example}", ex[arm])
        put(sc / f"read/{r}", {"spec.md": SPEC + "\n" + sec + "\n" + task,
                               "sents.md": numbered(CODES[i] if arm == "none" else f"THEME {T[str(i)][arm]} : {CODES[i]}" for i in order)})
    json.dump(lists, open(D / "lists.json", "w"))


def readings(sc):
    rs, lists = {}, json.load(open(D / "lists.json"))
    for r in READERS:
        a = parse(sc / f"read/{r}/sents_out.md")
        assert set(a) == set(range(1, len(KEEP) + 1)), (r, len(a))
        rs.update({(r, i): a[k] for k, i in enumerate(lists[r], 1)})
    return rs


def fragments(sc):
    s1.READERS = READERS
    return s1.fragments(sc)


def judges(sc):
    rs, rng = readings(sc), random.Random(45)
    parts = [[] for _ in range(JUDGES)]
    for n, r in enumerate(READERS):
        order = list(KEEP)
        rng.shuffle(order)
        for k, i in enumerate(order):
            parts[(k + n) % JUDGES].append((r, i))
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
        print(f"s{j + 1}: {len(items)} items", {a: sum(READERS.get(x.get("r")) == a for x in items) for a in ARMS})
    json.dump(pairs, open(D / "pairs.json", "w"))


def score(sc):
    rs, pairs, T = readings(sc), json.load(open(D / "pairs.json")), json.load(open(D / "themes.json"))
    JS = [j for j in range(1, JUDGES + 1) if j not in LOST["judges"]]
    sj = {j: parse(sc / f"judge/s{j}/scores.md") for j in JS}
    S, err = {}, {j: [] for j in JS}
    for p in pairs:
        if p["j"] in JS:
            v = int(sj[p["j"]][p["t"]][0])
            assert 0 <= v <= 3
            if "a" in p:
                err[p["j"]].append(abs(v - ANCHORS[p["a"]]["want"]))
            else:
                S.setdefault((p["r"], p["i"]), []).append(v)
    err = {j: np.mean(v) for j, v in err.items()}
    print("anchor error", {j: round(float(v), 2) for j, v in err.items()})
    assert max(err.values()) <= 0.8, "replace the judge (dec.md)"
    by = {r: np.array([np.mean(S[r, i]) for i in KEEP]) for r in READERS}
    of = {a: [r for r in READERS if READERS[r] == a] for a in ARMS}
    per = {a: np.mean([by[r] for r in of[a]], axis=0) for a in ARMS}
    rest = {a: np.mean([by[r] for r in of[a] if r != min(of[a], key=lambda r: by[r].mean())], axis=0) for a in ARMS}
    out = ["# theme1 — result", "", f"## Sentences (bench2 a, {len(KEEP)}), meaning 0–3; 97.5 % intervals"]
    for a in ARMS:
        x = [np.mean(S[r, i]) for r in of[a] for i in KEEP]
        out.append(f"  {a}: {per[a].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in of[a]))
    s1.READERS = READERS
    for a, b in (("eng", "none"), ("root", "none"), ("eng", "root")):
        d = per[a] - per[b]
        out.append(f"  {a} − {b}: {s1.boot(d)}; readers resampled {s1.boot2(by, a, b)}; without the lowest reader of each arm {s1.boot(rest[a] - rest[b])}; "
                   f"sentences higher {(d > 0).sum()}, equal {(d == 0).sum()}, lower {(d < 0).sum()}")
    far = np.array([i + 1 not in CLOSE for i in KEEP])
    out.append(f"  without the {(~far).sum()} sentences with a theme close to the content: eng − none {s1.boot((per['eng'] - per['none'])[far])}; root − none {s1.boot((per['root'] - per['none'])[far])}")
    said = {a: np.mean([bool(re.search(rf"\b{T[str(i)]['eng']}\b", rs[r, i].lower())) for r in of[a] for i in KEEP]) for a in ARMS}
    out.append("  readings that contain the English theme word: " + ", ".join(f"{a} {v:.0%}" for a, v in said.items()))
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchor error by judge: " + " / ".join(f"{v:.2f}" for v in err.values()))
    d = per["eng"] - per["none"]
    out += ["", "## By sentence, largest gain of eng first"]
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} (" + ", ".join(f"{a} {per[a][k]:.2f}" for a in ARMS) + f") {SENTS[i]}")
        out.append(f"     THEME {T[str(i)]['eng']} = {T[str(i)]['root']}")
        out.append(f"     {CODES[i]}")
        out += [f"        {a} {np.mean(S[r, i]):.1f} {rs[r, i]}" for a in ARMS for r in of[a]]
    for r in READERS:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("spec.md", "sents.md", "sents_out.md")})
    for j in JS:
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    if c == "launch":
        n1.launch(sc, sys.argv[3])
    elif c == "fragments":
        print("\n".join(fragments(sc)))
    else:
        {"themes": themes, "words": words, "keep": keep, "read": read, "judges": judges, "score": score}[c](sc)
