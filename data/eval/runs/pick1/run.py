"""pick1 (dec.md): three independent revised codes per sentence; does choosing the best-read one hold with new readers?

    P=.venv/bin/python; S=data/eval/runs/pick1/run.py;  after every step: $P $S launch SC <stage>
    $P $S enc SC    → SC/enc/{A,B,C}_{1,2,3}     $P $S back SC  → SC/back/…     $P $S rev SC → SC/rev/…
    $P $S fix SC    → SC/fix/{A,B,C} (only codes with errors in form)
    $P $S sel SC    → codes.json, SC/sel/r1..r9   $P $S selj SC → SC/selj/s1..s6   $P $S choose SC → pick.json
    $P $S read SC   → SC/read/r1..r12             $P $S judge SC → SC/judge/s1..s6 $P $S score SC → result.txt, answers/, judge/
Every agent is a separate process outside the repository (launcher of names1).
lost.json: {"chunks": [], "sel": [], "selj": [], "read": [], "judge": []} — what a safeguard stopped.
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
ITEMS = D.parents[1] / "items"
_s = importlib.util.spec_from_file_location("names1_run", RUNS / "names1/run.py")
n1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(n1)
put, numbered, launch_parse = n1.put, n1.numbered, n1.parse
sys.path.insert(0, str(RUNS.parents[2] / "scripts/mincode"))
from validator import Validator  # noqa: E402

SENTS = [x["s"] for x in json.load(open(ITEMS / "bench2/sents_a.json"))]
ANCHORS = json.load(open(ITEMS / "bench1/judge_anchors.json"))
N, CHUNK, SETS, JUDGES = len(SENTS), 20, "ABC", 6
TRIOS = {"sel": 3, "read": 4}
LOST = {"chunks": [], "sel": [], "selj": [], "read": [], "judge": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
KEEP = [i for i in range(N) if i // CHUNK + 1 not in LOST["chunks"]]
PARTS = [c for c in range(1, N // CHUNK + 1) if c not in LOST["chunks"]]
SPEC = {k: (RUNS / f"v2b2/specs/mc_{k}.md").read_text().rstrip() + "\n\n" for k in ("enc", "dec")}
TASK = {"enc": RUNS / "retell1/tasks/enc_sents.md", "back": RUNS / "write1/tasks/readback.md", "rev": RUNS / "write1/tasks/revise.md",
        "read": RUNS / "retell1/tasks/dec_sents.md", "judge": RUNS / "retell1/tasks/judge_sents.md"}
TASK = {k: v.read_text() for k, v in TASK.items()}
FIX = """## Task (errors in form)

`items.md` has numbered codes that break a rule of the spec above, each with the message of the checker. Correct only the error, keep everything else.
Write `codes.md`: one line per item, same numbering, `N. CODE`. No other text.
"""


def prompt(model, src, target, how):
    first = "task.md" if src == "judge" else "spec.md (language and task)"
    items = "items.md" if src in ("judge", "items") else "sents.md"
    return model, target, (f"Read {first} and {items} in the current folder in full, {how}, and write {target} in the same folder. "
                           "Do not open any other file or folder. Report only: done, and anything left unfinished.")


HAND = "do the task yourself by hand, giving every line the same care"
READ, JUDGE = prompt("haiku", "sents", "sents_out.md", HAND), prompt("sonnet", "judge", "scores.md", "judge every item yourself by reading")
CODE = prompt("sonnet", "items", "codes.md", HAND)
n1.PROMPT.update(enc=CODE, back=READ, rev=CODE, fix=CODE, sel=READ, read=READ, selj=JUDGE, judge=JUDGE)


def lines(sc, stage, s, name="codes.md"):
    out = [""] * N
    for c in PARTS:
        a = launch_parse(sc / f"{stage}/{s}_{c}/{name}")
        assert set(a) == set(range(1, CHUNK + 1)), (stage, s, c, len(a))
        for k in range(1, CHUNK + 1):
            out[(c - 1) * CHUNK + k - 1] = a[k].strip().strip("`")
    return out


def rng_of(c):
    return range((c - 1) * CHUNK, c * CHUNK)


def enc(sc):
    for s in SETS:
        for c in PARTS:
            put(sc / f"enc/{s}_{c}", {"spec.md": SPEC["enc"] + TASK["enc"], "items.md": numbered(SENTS[i] for i in rng_of(c))})


def back(sc):
    for s in SETS:
        x = lines(sc, "enc", s)
        for c in PARTS:
            put(sc / f"back/{s}_{c}", {"spec.md": SPEC["dec"] + TASK["back"], "sents.md": numbered(x[i] for i in rng_of(c))})


def rev(sc):
    for s in SETS:
        x, b = lines(sc, "enc", s), lines(sc, "back", s, "sents_out.md")
        assert all("=>" in b[i] for i in KEEP), ("read-back without the word-by-word part", s)
        for c in PARTS:
            put(sc / f"rev/{s}_{c}", {"spec.md": SPEC["enc"] + TASK["rev"],
                "items.md": "".join(f"{k}. ORIGINAL: {SENTS[i]}\n   CODE: {x[i]}\n   READ AS: {b[i]}\n\n" for k, i in enumerate(rng_of(c), 1))})


def errors(code, v=Validator()):
    return [f"{x.kind}: {x.msg}" for x in v.check_braced(code) if x.level == "error"]


def fix(sc):
    for s in SETS:
        bad = [(i, x, errors(x)) for i, x in enumerate(lines(sc, "rev", s)) if i in KEEP and errors(x)]
        print(s, "codes with errors:", len(bad))
        if bad:
            put(sc / f"fix/{s}", {"spec.md": SPEC["enc"] + FIX, "items.md": "".join(f"{i + 1}. {x}\n   ERROR: {'; '.join(e)}\n" for i, x, e in bad)})


def deal(sc, stage, codes):
    """Every reader gets each sentence once, a third from each set; a trio together reads all three codes of every sentence."""
    plan = {}
    for t in range(TRIOS[stage]):
        g = random.Random(f"pick1-{stage}-{t}")
        shift = [k % 3 for k in range(len(KEEP))]
        g.shuffle(shift)
        for h in range(3):
            order = list(range(len(KEEP)))
            g.shuffle(order)
            r = f"r{3 * t + h + 1}"
            plan[r] = [(KEEP[k], SETS[(shift[k] + h) % 3]) for k in order]
            put(sc / f"{stage}/{r}", {"spec.md": SPEC["dec"] + TASK["read"], "sents.md": numbered(codes[s][i] for i, s in plan[r])})
    json.dump(plan, open(D / f"plan_{stage}.json", "w"))


def sel(sc):
    codes, left = {}, []
    for s in SETS:
        codes[s] = lines(sc, "rev", s)
        if (f := sc / f"fix/{s}/codes.md").exists():
            for i, x in launch_parse(f).items():
                codes[s][i - 1] = x.strip().strip("`")
        left += [(s, i + 1, errors(codes[s][i])) for i in KEEP if errors(codes[s][i])]
    json.dump(codes, open(D / "codes.json", "w"), indent=0, ensure_ascii=False)
    print("still with errors:", left or "none")
    deal(sc, "sel", codes)


def read(sc):
    deal(sc, "read", json.load(open(D / "codes.json")))


def save(sc):
    """Everything written so far goes to the run folder; run and commit it before each judging."""
    for st in ("enc", "back", "rev", "fix", "sel", "read"):
        for f in sorted((sc / st).glob("*/*.md")):
            if f.name in ("codes.md", "sents_out.md"):
                put(D / "answers", {f"{st}_{f.parent.name}.md": f.read_text()})


def readings(sc, stage):
    out = {}
    for r, p in json.load(open(D / f"plan_{stage}.json")).items():
        if r in LOST[stage]:
            continue
        a = launch_parse(sc / f"{stage}/{r}/sents_out.md")
        assert set(a) == set(range(1, len(p) + 1)), (stage, r, len(a))
        out.update({(r, i, s): a[k] for k, (i, s) in enumerate(p, 1)})
    return out


def judging(sc, stage, folder):
    rs, g = readings(sc, stage), random.Random(f"pick1-{folder}")
    keys = sorted(rs)
    g.shuffle(keys)
    parts, pairs = [keys[j::JUDGES] for j in range(JUDGES)], []
    for j in range(JUDGES):
        items = [{"key": k} for k in parts[j] + parts[j - 1]] + [{"a": a} for a in range(len(ANCHORS))]
        g.shuffle(items)
        out = []
        for t, it in enumerate(items, 1):
            o, x = (ANCHORS[it["a"]]["o"], ANCHORS[it["a"]]["r"]) if "a" in it else (SENTS[it["key"][1]], rs[it["key"]])
            out.append(f"{t}. ORIGINAL: {o}\n   READING: {x}\n")
            pairs.append(it | {"j": j + 1, "t": t})
        put(sc / f"{folder}/s{j + 1}", {"task.md": TASK["judge"], "items.md": "".join(out)})
    json.dump(pairs, open(D / f"pairs_{folder}.json", "w"))
    print("items per judge", len(pairs) // JUDGES)


def scores(sc, stage, folder):
    """T[trio, sentence, set]: mean of two judges; and lines about the judges."""
    sj = {j: launch_parse(sc / f"{folder}/s{j}/scores.md") for j in range(1, JUDGES + 1) if j not in LOST[folder]}
    S, err = {}, {}
    for p in json.load(open(D / f"pairs_{folder}.json")):
        if p["j"] in sj:
            v = int(re.match(r"\**([0-3])\b", sj[p["j"]][p["t"]])[1])
            if "a" in p:
                err.setdefault(p["j"], []).append(abs(v - ANCHORS[p["a"]]["want"]))
            else:
                S.setdefault(tuple(p["key"]), []).append(v)
    err = {j: np.mean(e) for j, e in err.items()}
    assert max(err.values()) <= 0.8, ("replace the judge (dec.md)", err)
    T = np.full((TRIOS[stage], len(KEEP), 3), np.nan)
    for (r, i, s), v in S.items():
        T[(int(r[1:]) - 1) // 3, KEEP.index(i), SETS.index(s)] = np.mean(v)
    two = [v for v in S.values() if len(v) == 2]
    return T, S, (f"exact {np.mean([a == b for a, b in two]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in two]):.0%}; "
                  f"anchor error {min(err.values()):.2f}–{max(err.values()):.2f}")


def weights(T):
    """The best-read set of every sentence; tied sets share the choice equally."""
    m = np.nanmean(T, axis=0)
    w = np.isclose(m, np.nanmax(m, axis=1, keepdims=True)).astype(float)
    return w / w.sum(1, keepdims=True)


def choose(sc):
    T, _, note = scores(sc, "sel", "selj")
    w = weights(T)
    json.dump({"T": T.tolist(), "w": w.tolist()}, open(D / "pick.json", "w"))
    print("selection judges:", note, "| sets", np.round(np.nanmean(T, axis=(0, 1)), 2), "| one winner", int((w.max(1) == 1).sum()), "of", len(KEEP))


def score(sc):
    T, S, note = scores(sc, "read", "judge")
    p = json.load(open(D / "pick.json"))
    Ts, w = np.array(p["T"]), np.array(p["w"])
    g = np.random.default_rng(0)
    n, nt = len(KEEP), TRIOS["read"]

    def gain(T, w):
        m = np.nanmean(T, axis=0)
        return (w * m).sum(1) - m.mean(1)

    def boot(w, trios=True, sub=None):
        rows, b = np.arange(n) if sub is None else sub, []
        for _ in range(5000):
            i = g.choice(rows, len(rows))
            b.append(gain(T[g.integers(0, nt, nt)][:, i] if trios else T[:, i], w[i]).mean())
        return f"{gain(T[:, rows], w[rows]).mean():+.2f} [{np.nanpercentile(b, 2.5):+.2f} … {np.nanpercentile(b, 97.5):+.2f}]"

    m = np.nanmean(T, axis=0)
    ms = np.nanmean(Ts, axis=0)
    clear = np.where(w.max(1) == 1)[0]
    spread = np.where(ms.max(1) - ms.min(1) >= 1)[0]
    out = ["# pick1 — result", "", f"## Sentences (bench2 a, {n}), meaning 0–3, new readers; 95 % intervals",
           f"  ordinary code (mean of the three sets) {m.mean():.2f}; chosen code {(w * m).sum(1).mean():.2f}; sets " + " / ".join(f"{s} {x:.2f}" for s, x in zip(SETS, m.mean(0))),
           f"  chosen − ordinary {boot(w)}  ← decides (sentences and trios of readers resampled)",
           f"  only sentences resampled {boot(w, trios=False)}",
           "  by trio of readers: " + " / ".join(f"{np.nanmean(gain(T[[t]], w)):+.2f}" for t in range(nt)),
           f"  one winner in {len(clear)} sentences: {boot(w, sub=clear)}; codes at least 1 point apart in the selection ({len(spread)}): {boot(w, sub=spread)} (for information)",
           "  chosen by one selection trio only: " + " / ".join(f"{gain(T, weights(Ts[[t]])).mean():+.2f}" for t in range(len(Ts))) + " (for information)",
           f"  selection readers themselves: chosen − ordinary {((w * ms).sum(1) - ms.mean(1)).mean():+.2f} (inflated by the choice)",
           f"  correlation of the difference from the sentence mean, selection against new readers: {np.corrcoef((ms - ms.mean(1, keepdims=True)).ravel(), (m - m.mean(1, keepdims=True)).ravel())[0, 1]:.2f}",
           f"  judges: {note}", "", "## By sentence, largest gain first"]
    rs, codes, d = readings(sc, "read"), json.load(open(D / "codes.json")), gain(T, w)
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} {SENTS[i]}")
        for q, s in enumerate(SETS):
            out.append(f"   {s}{'*' if w[k, q] else ' '} selection {ms[k, q]:.2f}, new {m[k, q]:.2f}: {codes[s][i]}")
            out += [f"        {np.mean(S[key]):.1f} {rs[key]}" for key in sorted(rs) if key[1:] == (i, s)]
    save(sc)
    for st in ("selj", "judge"):
        for f in sorted((sc / st).glob("*/scores.md")):
            put(D / "judge", {f"{st}_{f.parent.name}.md": f.read_text()})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    if c == "launch":
        n1.launch(sc, sys.argv[3])
    else:
        {"enc": enc, "back": back, "rev": rev, "fix": fix, "sel": sel, "selj": lambda x: judging(x, "sel", "selj"), "choose": choose,
         "read": read, "save": save, "judge": lambda x: judging(x, "read", "judge"), "score": score}[c](sc)
