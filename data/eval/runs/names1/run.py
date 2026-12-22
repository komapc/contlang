"""names1 (dec.md): do the English names of the min-co roots mislead readers? The same codes with English and with invented root names.

    P=.venv/bin/python; S=data/eval/runs/names1/run.py
    $P $S read SC      → vocab.json, lists.json, SC/read/r1..r12
    $P $S launch SC read|judge → every folder as a separate `claude -p` process, started inside that folder (agent.json = its log)
    $P $S fragments SC → lines a reader left unfinished (rule of short1, returned once)
    $P $S judges SC    → pairs.json, SC/judge/s1..s6
    $P $S score SC     → result.txt, answers/, judge/

SC must be outside the repository: the processes then see no branch, commit title or project note.
lost.json as in short1: {"readers": ["r1"], "judges": [2]}; absent = nothing.
"""
import importlib.util
import json
import random
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parent
RUNS = D.parent
_s = importlib.util.spec_from_file_location("short1_run", RUNS / "short1/run.py")
s1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(s1)
put, numbered, parse, SENTS, ANCHORS, KEEP = s1.put, s1.numbered, s1.parse, s1.SENTS, s1.ANCHORS, s1.KEEP
ARMS = ("eng", "inv")
JUDGES = 6
LOST = {"readers": [], "judges": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
ALL = {f"r{k}": a for k, a in enumerate("inv eng eng inv eng inv inv eng inv eng eng inv".split(), 1)}
READERS = {r: a for r, a in ALL.items() if r not in LOST["readers"]}
CODES = json.load(open(RUNS / "short1/codes.json"))["rev"]
SPEC = s1.spec("rev", "dec")
ROOTS = re.findall(r"^- ([A-Z]+):", SPEC[SPEC.index("## Roots"):SPEC.index("## Form marks")], re.M)
# Meaning without a value: the English name itself, or what the spec says about the plain root.
PLAIN = {"ART": "skill, craft", "LAND": "land, country, region", "LONG": "long object", "SAY": "speak, say", "GRAIN": "powder, grain", "VALUE": "price, worth",
         "HAPPEN": "", "BODY": "", "SEE": "", "DO": "", "PLACE": "", "TEXT": ""}  # "" = the line already gives it


def coin(seed):
    """Invented names in capitals, as many syllables as a short English word; no English word, no two alike."""
    g = random.Random(f"names1-{seed}")
    ban = {w.strip().lower() for w in open("/usr/share/dict/words")}
    ban |= set("mega meta mono nano kilo giga tele poli homo sino paro peri rovin toki pona tomo suli mama sona seli sama kama lili mani meli mije moku musi nasa nimi noka vivir venir mana mage kover mami nuda fema dormir kanon notas kudir tomar saber poder deber padre madre".split())
    out = {}
    for w in ROOTS:
        while True:
            x = g.choice("bdfgkmnprstvz") + g.choice("aeiou") + g.choice("bdfgkmnprstvz") + g.choice("aeiou") + g.choice(["", "", "n", "s", "r"])
            if x not in ban:
                ban.add(x)
                out[w] = x.upper()
                break
    return out


def swap(text, vocab):
    """Only whole words in capitals that are roots, and nothing inside quotes of a code."""
    return re.sub(r'"[^"]*"|\b[A-Z]{2,}\b', lambda m: m[0] if m[0][0] == '"' else vocab.get(m[0], m[0]), text)


def spec(vocab):
    t = SPEC
    for w in ROOTS:
        p = PLAIN.get(w, w.lower())
        if p:
            assert t.count(f"\n- {w}: ") == 1, w
            t = t.replace(f"\n- {w}: ", f"\n- {w} (plain: {p}): ")
    return swap(t, vocab)


def read(sc):
    assert len(ROOTS) == 45
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists, vocabs = {}, {}
    for r, arm in ALL.items():
        v = coin(r) if arm == "inv" else {w: w for w in ROOTS}
        order = list(KEEP)
        random.Random(f"names1-{r}").shuffle(order)
        lists[r], vocabs[r] = order, v
        put(sc / f"read/{r}", {"spec.md": spec(v) + "\n" + task, "sents.md": numbered(swap(CODES[i], v) for i in order)})
    json.dump(lists, open(D / "lists.json", "w"))
    json.dump(vocabs, open(D / "vocab.json", "w"), indent=0)


PROMPT = {
    "read": ("haiku", "sents_out.md", "Read spec.md in full (language and task) and sents.md (60 lines) in the current folder, do the task yourself by hand, and write sents_out.md in the "
             "same folder: exactly 60 numbered lines, each a complete, fluent English sentence. Give every line the same care, the last ones as much as the first. "
             "Do not open any other file or folder. Report only: done, and anything left unfinished."),
    "judge": ("sonnet", "scores.md", "Read task.md (the scoring scale) and items.md in full (numbered items; read it in parts if needed) in the current folder, score every item yourself by "
              "reading it, and write scores.md in the same folder with exactly one line per item in the form \"N. score\" (score 0, 1, 2 or 3). "
              "Do not open any other file or folder. Report only: done, and anything left unfinished."),
}


def command(model, prompt):
    return ["claude", "-p", "--model", model, "--tools", "Read,Write", "--permission-mode", "acceptEdits", "--setting-sources", "", "--strict-mcp-config",
            "--disable-slash-commands", "--output-format", "json", prompt]


def launch(sc, stage):
    """Starts folders without a result. A safeguard stop is never run again; a technical failure that wrote nothing is (dec.md)."""
    assert RUNS.parents[2] not in sc.resolve().parents, "SC must be outside the repository"
    model, target, prompt = PROMPT[stage]

    def one(d):
        try:
            p = subprocess.run(command(model, prompt), cwd=d, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1500)
            text = p.stdout or p.stderr
        except subprocess.TimeoutExpired:
            text = "timeout"
        try:
            j = json.loads(text)
        except ValueError:
            j = {"is_error": True, "result": text}
        n = len(parse(d / target)) if (d / target).exists() else 0
        stop = bool(j.get("is_error")) and "can't help with this" in str(j.get("result"))
        j["status"] = "safeguard" if stop else "done" if n else "technical failure"
        (d / "agent.json").write_text(json.dumps(j, indent=1, ensure_ascii=False))
        print(f"== {d.name}: {j['status']}, {n} lines, {(j.get('duration_ms') or 0) // 1000} s; {str(j.get('result'))[:500]}", flush=True)

    def wanted(d):
        f = d / "agent.json"
        return not f.exists() or json.loads(f.read_text())["status"] == "technical failure"

    with ThreadPoolExecutor(12) as ex:
        list(ex.map(one, [d for d in sorted((sc / stage).iterdir()) if wanted(d)]))


def readings(sc):
    rs = {}
    lists = json.load(open(D / "lists.json"))
    for r in READERS:
        a = parse(sc / f"read/{r}/sents_out.md")
        assert set(a) == set(range(1, len(KEEP) + 1)), (r, len(a))
        rs.update({(r, i): a[k] for k, i in enumerate(lists[r], 1)})
    return rs


def fragments(sc):
    s1.READERS = READERS
    return s1.fragments(sc)


def judges(sc):
    rs, rng = readings(sc), random.Random(44)
    parts = [[] for _ in range(JUDGES)]
    for r in READERS:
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
        print(f"s{j + 1}: {len(items)} items", {a: sum(READERS.get(x.get("r")) == a for x in items) for a in ARMS})
    json.dump(pairs, open(D / "pairs.json", "w"))


def score(sc):
    rs, pairs = readings(sc), json.load(open(D / "pairs.json"))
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
    d = per["inv"] - per["eng"]
    out = ["# names1 — result", "", f"## Sentences (bench2 a, {len(KEEP)}), meaning 0–3; 97.5 % intervals"]
    for a in ARMS:
        x = [np.mean(S[r, i]) for r in of[a] for i in KEEP]
        out.append(f"  {a}: {per[a].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in of[a]))
    s1.READERS = READERS
    out.append(f"  inv − eng: {s1.boot(d)}; readers resampled {s1.boot2(by, 'inv', 'eng')}; without the lowest reader of each arm {s1.boot(rest['inv'] - rest['eng'])}")
    out.append(f"  sentences: inv higher {(d > 0).sum()}, equal {(d == 0).sum()}, lower {(d < 0).sum()}")
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchor error by judge: " + " / ".join(f"{v:.2f}" for v in err.values()))
    out += ["", "## By sentence, largest gain of inv first"]
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} (" + ", ".join(f"{a} {per[a][k]:.2f}" for a in ARMS) + f") {SENTS[i]}")
        out.append(f"     {CODES[i]}")
        out += [f"        {a} {np.mean(S[r, i]):.1f} {rs[r, i]}" for a in ARMS for r in of[a]]
    for r in READERS:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("spec.md", "sents.md", "sents_out.md")})
    for j in JS:
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:10]))


if __name__ == "__main__":
    f = {"read": read, "fragments": lambda sc: print("\n".join(fragments(sc))), "judges": judges, "score": score}
    if sys.argv[1] == "launch":
        launch(Path(sys.argv[2]), sys.argv[3])
    else:
        f[sys.argv[1]](Path(sys.argv[2]))
