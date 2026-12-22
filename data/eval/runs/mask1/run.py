"""mask1 (dec.md): is Toki Pona read better because the model readers know it? The short1 texts with other words in them.

    P=.venv/bin/python; S=data/eval/runs/mask1/run.py
    $P $S read SC      → vocab.json, lists.json, SC/read/{m1..m5,g1..g5} (10 Haiku readers write sents_out.md)
    $P $S fragments SC → lines a reader left unfinished (rule of short1, returned once)
    $P $S judges SC    → pairs.json, SC/judge/s1..s10 (10 Sonnet judges write scores.md)
    $P $S score SC     → result.txt, answers/, judge/

lost.json as in short1: {"readers": ["m1"], "judges": [2]}; absent = nothing.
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
_s = importlib.util.spec_from_file_location("short1_run", RUNS / "short1/run.py")
s1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(s1)
put, numbered, parse, SENTS, ANCHORS, KEEP = s1.put, s1.numbered, s1.parse, s1.SENTS, s1.ANCHORS, s1.KEEP
ARMS = ("tp", "mask", "gloss", "rev")
JUDGES = 10
LOST = {"readers": [], "judges": []}
if (D / "lost.json").exists():
    LOST.update(json.load(open(D / "lost.json")))
NEW = {f"{a[0]}{k}": a for a in ("mask", "gloss") for k in range(1, 6) if f"{a[0]}{k}" not in LOST["readers"]}
OLD = {r: a for r, a in s1.READERS.items() if a in ("tp", "rev")}  # readings of short1, judged again
READERS = {**OLD, **NEW}
CODES = json.load(open(RUNS / "short1/codes.json"))["tp"]
SPEC = s1.spec("tp", "dec")
# One plain English label per word, chosen by Claude from its dictionary meanings before the readings; particles get a grammar label.
LABELS = dict(x.split("=") for x in """a=EMPH akesi=REPTILE ala=NOT alasa=HUNT ale/ali=ALL anpa=DOWN ante=DIFFERENT anu=OR awen=STAY e=OBJ en=AND esun=MARKET
ijo=THING ike=BAD ilo=TOOL insa=INSIDE jaki=DIRTY jan=PERSON jelo=YELLOW jo=HAVE kala=FISH kalama=SOUND kama=COME kasi=PLANT ken=CAN kepeken=USE kili=FRUIT
kiwen=STONE ko=PASTE kon=AIR kule=COLOUR kulupu=GROUP kute=HEAR la=CONTEXT lape=SLEEP laso=BLUE lawa=HEAD len=CLOTH lete=COLD li=PRED lili=SMALL linja=STRING
lipu=PAPER loje=RED lon=AT luka=HAND lukin=SEE lupa=HOLE ma=LAND mama=PARENT mani=MONEY meli=WOMAN mi=ME mije=MAN moku=EAT moli=DEAD monsi=BACK mu=ANIMALNOISE
mun=MOON musi=FUN mute=MANY nanpa=NUMBER nasa=STRANGE nasin=WAY nena=BUMP ni=THIS nimi=WORD noka=FOOT o=COMMAND olin=LOVE ona=THEY open=BEGIN pakala=BREAK
pali=MAKE palisa=STICK pan=GRAIN pana=GIVE pi=OF pilin=FEEL pimeja=BLACK pini=FINISH pipi=INSECT poka=SIDE poki=CONTAINER pona=GOOD pu=BOOK sama=SAME
seli=FIRE selo=SKIN seme=WHAT sewi=UP sijelo=BODY sike=CIRCLE sin=NEW sina=YOU sinpin=FRONT sitelen=IMAGE sona=KNOW soweli=ANIMAL suli=BIG suno=SUN supa=TABLE
suwi=SWEET tan=FROM taso=BUT tawa=TO telo=WATER tenpo=TIME toki=SPEAK tomo=HOUSE tu=TWO unpa=SEX uta=MOUTH utala=FIGHT walo=WHITE wan=ONE waso=BIRD wawa=STRONG
weka=AWAY wile=WANT""".split())


def entries():
    """{word or w1/w2: meaning} from the dictionary of the decoder instructions."""
    t = SPEC[SPEC.index("exist):") + 7:SPEC.index("Phrases:")].strip().rstrip(".")
    e = dict(re.fullmatch(r"([a-z/]+) \((.*)\)", x).groups() for x in re.split(r"(?<=\)), (?=[a-z/]+ \()", t))
    e["pu"] = "a certain book"  # "the official book" would name the language
    assert set(e) == set(LABELS) and len(set(LABELS.values())) == len(LABELS), set(e) ^ set(LABELS)
    return e


def coin(seed):
    """Invented words, as many syllables as the original has vowels; no Toki Pona word, no English word, no two alike."""
    g = random.Random(f"mask1-{seed}")
    ban = set(s1.tp_words()) | {w.strip().lower() for w in open("/usr/share/dict/words")}
    out = {}
    for w in entries():
        n = len(re.findall("[aeiou]", w.split("/")[0]))
        while True:
            x = "".join(g.choice("bdfghrvz") + g.choice("aeiou") + (g.choice("bdfgrvz") if n < 3 and g.random() < .3 else "") for _ in range(n))
            if x not in ban:
                ban.add(x)
                out[w] = x
                break
    return out


def swap(text, vocab):
    v = {x: new for w, new in vocab.items() for x in w.split("/")}
    return re.sub(r"[^\W\d_]+", lambda m: v.get(m[0], m[0]), text)


def spec(vocab, seed):
    e = entries()
    ws = sorted(e, key=lambda w: vocab[w])
    phrases = SPEC[SPEC.index("Phrases:"):].replace('"pi" groups', "`pi` groups")
    # only quoted Toki Pona is replaced; the English around it stays
    phrases = re.sub(r'"[^"]*"|`[^`]*`', lambda m: swap(m[0], vocab), phrases)
    d = ", ".join(f"{vocab[w]} ({swap_x(e[w], vocab)})" for w in ws)
    return f"# Decoder instructions\n\nDictionary of the language (120 words; no other words exist):\n{d}.\n{phrases}"


def swap_x(meaning, vocab):
    return re.sub(r'"[^"]*"', lambda m: swap(m[0], vocab), meaning)


def read(sc):
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists, vocabs = {}, {}
    for r, arm in NEW.items():
        v = coin(r) if arm == "mask" else LABELS
        vocabs[r] = v
        order = list(KEEP)
        random.Random(f"mask1-{r}").shuffle(order)
        lists[r] = order
        put(sc / f"read/{r}", {"spec.md": spec(v, r) + "\n" + task, "sents.md": numbered(swap(CODES[i], v) for i in order)})
    s1_lists = json.load(open(RUNS / "short1/lists.json"))
    lists.update({r: s1_lists[r] for r in OLD})
    json.dump(lists, open(D / "lists.json", "w"))
    json.dump(vocabs, open(D / "vocab.json", "w"), indent=0)


def out_path(sc, r):
    return sc / f"read/{r}/sents_out.md" if r in NEW else RUNS / f"short1/answers/{r}_sents_out.md"


def readings(sc):
    rs = {}
    lists = json.load(open(D / "lists.json"))
    for r in READERS:
        a = parse(out_path(sc, r))
        assert set(a) == set(range(1, len(KEEP) + 1)), (r, len(a))
        rs.update({(r, i): a[k] for k, i in enumerate(lists[r], 1)})
    return rs


def fragments(sc):
    s1.READERS = NEW
    return s1.fragments(sc)


def judges(sc):
    rs, rng = readings(sc), random.Random(43)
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
    out = ["# mask1 — result", "", f"## Sentences (bench2 a, {len(KEEP)}), meaning 0–3; 97.5 % intervals"]
    for a in ARMS:
        x = [np.mean(S[r, i]) for r in of[a] for i in KEEP]
        out.append(f"  {a}: {per[a].mean():.2f}; share ≥ 2: {np.mean(np.array(x) >= 2):.0%}; readers " + " / ".join(f"{by[r].mean():.2f}" for r in of[a]))
    s1.READERS = READERS
    for a, b in (("mask", "rev"), ("gloss", "rev"), ("mask", "tp"), ("gloss", "tp"), ("gloss", "mask"), ("tp", "rev")):
        note = "" if (a, b) in (("mask", "rev"), ("gloss", "rev")) else " (for information)"
        out.append(f"  {a} − {b}: {s1.boot(per[a] - per[b])}; readers resampled {s1.boot2(by, a, b)}; without the lowest reader of each arm {s1.boot(rest[a] - rest[b])}{note}")
    ov = [v for v in S.values() if len(v) == 2]
    out.append(f"  judges on {len(ov)} shared items: exact {np.mean([a == b for a, b in ov]):.0%}, ±1 {np.mean([abs(a - b) <= 1 for a, b in ov]):.0%}")
    out.append("  anchor error by judge: " + " / ".join(f"{v:.2f}" for v in err.values()))
    out += ["", "## By sentence, largest mask − tp first"]
    d = per["mask"] - per["tp"]
    for k in np.argsort(-d, kind="stable"):
        i = KEEP[k]
        out.append(f"{i + 1}. {d[k]:+.2f} (" + ", ".join(f"{a} {per[a][k]:.2f}" for a in ARMS) + f") {SENTS[i]}")
        out.append(f"     tp: {CODES[i]}")
        out += [f"        {READERS[r]} {np.mean(S[r, i]):.1f} {rs[r, i]}" for r in NEW]
    for r in NEW:
        put(D / "answers", {f"{r}_{f}": (sc / f"read/{r}/{f}").read_text() for f in ("spec.md", "sents.md", "sents_out.md")})
    for j in JS:
        put(D / "judge", {f"s{j}_{f}": (sc / f"judge/s{j}/{f}").read_text() for f in ("items.md", "scores.md")})
    (D / "result.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out[:18]))


if __name__ == "__main__":
    f = {"read": read, "fragments": lambda sc: print("\n".join(fragments(sc))), "judges": judges, "score": score}
    f[sys.argv[1]](Path(sys.argv[2]))
