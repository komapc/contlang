"""field1 (dec.md): a closed list of 20 fields on existing roots, given by LA before the text. Functions of theme1 with other data.

    P=.venv/bin/python; S=data/eval/runs/field1/run.py
    $P $S list SC   → SC/list/l1 (12 more fields, sentences not seen);        launch SC list
    $P $S choose SC → fields.json, SC/choose/c1 (a field for each sentence);  launch SC choose
    $P $S keep SC   → themes.json;  read SC → lists.json, SC/read/r1..r24;    launch SC read
    $P $S fragments SC;  judges SC;  launch SC judge;  score SC
"""
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

D = Path(__file__).resolve().parent
RUNS = D.parent
_s = importlib.util.spec_from_file_location("theme1_run", RUNS / "theme1/run.py")
t1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(t1)
n1, put, numbered, parse = t1.n1, t1.put, t1.numbered, t1.parse
KEEP, SENTS, CODES, SPEC, ROOTS = t1.KEEP, t1.SENTS, t1.CODES, t1.SPEC, t1.ROOTS
t1.D, t1.JUDGES = D, 12
t1.LOST = json.load(open(D / "lost.json")) if (D / "lost.json").exists() else {"readers": [], "judges": []}
_arms = ["none", "root", "eng"] * 8
random.Random("field1").shuffle(_arms)
t1.ALL = {f"r{k}": a for k, a in enumerate(_arms, 1)}
t1.READERS = {r: a for r, a in t1.ALL.items() if r not in t1.LOST["readers"]}

GIVEN = [("war", "FIGHT(=+5)", "war, army, weapons"), ("sea", "LAND(=-5)", "sea, ships, sailing"), ("law", "RULE(=+5)", "law, courts, police"),
         ("art", "ART(=+5)", "art, music, theatre"), ("technology", "ART(=-5)", "technology, machines, engineering"), ("trade", "VALUE(=-5)", "trade, money, business"),
         ("food", "CONSUME(=+5)", "food, cooking, meals"), ("health", "BODY", "body, health, medicine")]
LIST_TASK = """
# Task: a closed list of fields

A min-co text may be preceded by one code that names the field it comes from. There are exactly 20 fields. Eight are fixed:

{given}

Choose 12 more, so that the 20 together cover ordinary English writing as well as possible: news, essays, stories, letters, science, everyday life.
- Every field has a one-word English name (lower case), a code and a description of three words or short phrases.
- The code is ONE root, with or without a value; two roots only if no single root suggests the field. All 20 codes differ clearly from one another.
- Use only the roots and values of the list above. The code should itself suggest the field to somebody who knows the roots.

Write fields.md: exactly 12 lines, "N. name | CODE | description", for example "1. sea | LAND(=-5) | sea, ships, sailing".
"""
CHOOSE_TASK = """# Task: the field of a sentence

fields.md is a closed list of 20 fields. sents.md has 60 English sentences, each from a different text. For every sentence choose the one field of the list that its text most
probably belongs to. Judge only by the sentence. Write "nofield" only if no field of the list fits.

Write chosen.md: exactly 60 lines, "N. name", with the name exactly as in the list.
"""
SECTION = """
## Field

A line may begin with `LA [ {form} ]`, where the brackets hold only one of the 20 codes below. This is not a condition: it names the field the text comes from.
Read every word after it within that field: when a word can mean several things, take the meaning that belongs there. The field is not a part of the sentence;
do not translate it separately. There are no other fields:

{rows}
"""
_do = t1._do
n1.PROMPT.update({
    "list": ("sonnet", "fields.md", "Read spec.md (language and task) in the current folder, do the task yourself, and write fields.md in the same folder." + _do),
    "choose": ("sonnet", "chosen.md", "Read task.md, fields.md and sents.md in the current folder, do the task yourself by reading every sentence, and write chosen.md in the same folder." + _do),
})


def list_(sc):
    given = "\n".join(f"- {a} | {b} | {c}" for a, b, c in GIVEN)
    put(sc / "list/l1", {"spec.md": SPEC + "\n" + LIST_TASK.replace("{given}", given)})


def choose(sc):
    new = [tuple(x.strip().strip("`") for x in v.split("|")) for _, v in sorted(parse(sc / "list/l1/fields.md").items())]
    F = GIVEN + new
    assert len(F) == 20 and len({a for a, _, _ in F}) == 20 and len({b for _, b, _ in F}) == 20
    for a, b, _ in F:
        rs = re.findall(r"([A-Z]+)(?:\(=([+-]?\d)\))?", b)
        assert re.fullmatch(r"[a-z]+", a) and 1 <= len(rs) <= 2 and all(r in ROOTS and (not v or abs(int(v)) <= 5) for r, v in rs), (a, b)
    json.dump(F, open(D / "fields.json", "w"), indent=0)
    print("\n".join(" | ".join(x) for x in F))
    put(sc / "choose/c1", {"task.md": CHOOSE_TASK, "fields.md": "".join(f"- {a}: {c}\n" for a, _, c in F), "sents.md": numbered(SENTS[i] for i in KEEP)})


def keep(sc):
    code = {a: f"{{ {b} | o }}" for a, b, _ in json.load(open(D / "fields.json"))} | {"nofield": "nofield"}
    got = parse(sc / "choose/c1/chosen.md")
    T = {str(i): {"eng": got[k].strip(), "root": code[got[k].strip()]} for k, i in enumerate(KEEP, 1)}
    json.dump(T, open(D / "themes.json", "w"), indent=0)
    for i in KEEP:
        same = any(CODES[i].startswith(f"LA [ {c} ]") for c in code.values())
        print(f"{i + 1}. {T[str(i)]['eng']} | {SENTS[i]}{'  <<< code itself begins like a field' if same else ''}")


def read(sc):
    T, F = json.load(open(D / "themes.json")), json.load(open(D / "fields.json"))
    task = (RUNS / "retell1/tasks/dec_sents.md").read_text()
    lists = {}
    for r, arm in t1.ALL.items():
        order = list(KEEP)
        random.Random(f"field1-{r}").shuffle(order)
        lists[r] = order
        rows = "\n".join(f"- `{'{ ' + b + ' | o }' if arm == 'root' else a}`: {c}" for a, b, c in F)
        sec = "" if arm == "none" else SECTION.replace("{rows}", rows).replace("{form}", "{ … | o }" if arm == "root" else "…")
        line = [CODES[i] if arm == "none" or T[str(i)]["eng"] == "nofield" else f"LA [ {T[str(i)][arm]} ] {CODES[i]}" for i in order]
        put(sc / f"read/{r}", {"spec.md": SPEC + "\n" + sec + "\n" + task, "sents.md": numbered(line)})
    json.dump(lists, open(D / "lists.json", "w"))


def score(sc):
    T = json.load(open(D / "themes.json"))
    t1.CLOSE = tuple(int(i) + 1 for i, v in T.items() if v["eng"] == "nofield")
    t1.score(sc)
    p = D / "result.txt"
    p.write_text(p.read_text().replace("# theme1", "# field1", 1).replace("sentences with a theme close to the content", "sentences that have no field").replace("     THEME ", "     FIELD "))


if __name__ == "__main__":
    c, sc = sys.argv[1], Path(sys.argv[2])
    if c == "launch":
        n1.launch(sc, sys.argv[3])
    elif c == "fragments":
        print("\n".join(t1.fragments(sc)))
    else:
        {"list": list_, "choose": choose, "keep": keep, "read": read, "judges": t1.judges, "score": score}[c](sc)
