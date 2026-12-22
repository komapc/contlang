"""write1: the 150 word roots, picked by rule before any code exists → word_roots.json.

    NLTK_DATA=data/raw/nltk .venv/bin/python data/eval/runs/write1/pick_roots.py     (about 20 s)

The most frequent Brown nouns (bench1 dev and hold sentences removed) that are
- used as a noun in at least 60 % of cases and longer than 2 letters, not already a min-co root;
- singular, and the first WordNet sense is named after the word;
- concrete: the first sense, and at least 60 % of the SemCor-tagged noun uses, are an artifact, food, body part, animal, plant,
  natural object, substance or person.
"""
import collections
import json
import re
from pathlib import Path

from nltk.corpus import brown, wordnet as wn

D = Path(__file__).resolve().parent
ITEMS = D.parents[1] / "items/bench1"
LEX = {"noun." + x for x in "artifact food body animal plant object substance person".split()}


def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())


test = {norm(x["s"]) for f in ("sents_dev", "sents_hold") for x in json.load(open(ITEMS / f"{f}.json"))}
c = collections.defaultdict(collections.Counter)
base = {}
for s in brown.tagged_sents():
    if norm("".join(w for w, _ in s)) in test:
        continue
    for w, t in s:
        w, t = w.lower(), t.split("-")[0].rstrip("$*")
        p = "n" if t in ("NN", "NNS") else "v" if t.startswith("VB") else "a" if t.startswith("JJ") else None
        if p and w.isalpha():
            if (w, p) not in base:
                base[w, p] = wn.morphy(w, p) or w
            c[base[w, p]][p] += 1
taken = {m.lower() for m in re.findall(r"^- ([A-Z]+):", (D.parent / "v2b2/specs/mc_dec.md").read_text(), re.M)}
out = []
for w in sorted(c, key=lambda w: (-c[w]["n"], w)):
    ss = wn.synsets(w, "n")
    if len(w) < 3 or not ss or w in taken or c[w]["n"] < 0.6 * sum(c[w].values()):
        continue
    if ss[0].name().split(".")[0] != w or ss[0].lexname() not in LEX or (w.endswith("s") and wn.synsets(w[:-1], "n")):
        continue
    n = [(x.lexname() in LEX, sum(y.count() for y in x.lemmas() if y.name() == w)) for x in ss]
    if sum(k for _, k in n) and sum(k for ok, k in n if ok) < 0.6 * sum(k for _, k in n):
        continue
    out.append(w)
    if len(out) == 150:
        break
json.dump(out, open(D / "word_roots.json", "w"))
print(" ".join(out))
