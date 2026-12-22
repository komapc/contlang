"""bench2: 120 new Brown sentences, two parts of 60 (a, b), 6 of each genre in each part.

    NLTK_DATA=data/raw/nltk .venv/bin/python data/eval/items/bench2/pick.py

Same filter as the 120 sentences of bench1 (pick_sents_lexs.py: 8–18 words, no digits, quotes or brackets, at most one capitalized
word after the first, at most 2 commas). Seed 20261222. Excluded: every sentence whose text occurs under data/eval at commit 8d178e3.
Part a is for short1. Part b is not encoded or read until a later confirmation.
"""
import json
import random
import re
import subprocess
from pathlib import Path

from nltk.corpus import brown

D = Path(__file__).resolve().parent
R = D.parents[3]
CATS = ["news", "editorial", "reviews", "hobbies", "lore", "belles_lettres", "learned", "fiction", "adventure", "romance"]


def det(t):
    s = re.sub(r" ([.,!?'])", r"\1", " ".join(t))
    return re.sub(r" n't", "n't", s).replace(" 's", "'s")


def ok(t):
    w = [x for x in t if re.match(r"[A-Za-z]", x)]
    return (8 <= len(w) <= 18 and t[-1] == "." and t[0][:1].isupper() and t.count(",") <= 2
            and not any(re.search(r"[0-9`'\"();:\-&/$%*]", x) and x not in ("'s", "n't") for x in t)
            and sum(x[:1].isupper() for x in t[1:]) <= 1)


BASE = "8d178e3"  # the commit before bench2, so that a re-run gives the same sentences


def git(*a):
    return subprocess.run(["git", *a], cwd=R, capture_output=True, text=True, errors="ignore", check=True).stdout


files = [f for f in git("ls-tree", "-r", "--name-only", BASE, "data/eval").split("\n") if f.endswith((".json", ".md", ".txt"))]
seen = subprocess.run(["git", "cat-file", "--batch"], cwd=R, input="\n".join(f"{BASE}:{f}" for f in files), capture_output=True, text=True, errors="ignore", check=True).stdout
rng = random.Random(20261222)
a, b, taken, skipped = [], [], set(), 0
for c in CATS:
    xs = sorted({det(t) for t in brown.sents(categories=c) if ok(t)})
    rng.shuffle(xs)
    new = []
    for s in xs:
        if s in seen or s in taken:
            skipped += 1
            continue
        new.append(s)
        taken.add(s)
        if len(new) == 12:
            break
    a += [{"id": f"a{len(a) + k}", "cat": c, "s": s} for k, s in enumerate(new[:6], 1)]
    b += [{"id": f"b{len(b) + k}", "cat": c, "s": s} for k, s in enumerate(new[6:], 1)]
assert len(a) == len(b) == 60 and len({x["s"] for x in a + b}) == 120
for n, xs in (("a", a), ("b", b)):
    json.dump(xs, open(D / f"sents_{n}.json", "w"), indent=1, ensure_ascii=False)
print("a", len(a), "b", len(b), "skipped as already used:", skipped)
