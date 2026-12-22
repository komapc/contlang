"""Exploratory, after the result: which entries the codes use, by place in the frequency list; how close the glosses are to words of the original.  python usage.py"""
import json, re
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parent
d, c = json.load(open(D / "dict.json")), json.load(open(D / "codes.json"))["dict"]
S = [x["s"].lower() for x in json.load(open(D.parents[1] / "items/bench2/sents_a.json"))]
place = {x["m"]: k for k, x in enumerate(d)}
use = [place[g] for x in c for g in re.findall(r"\}<([^<>]+)>", x)]
words = sum(x.count("{") for x in c)
print(f"{words} words, {len(use)} are entries ({len(use) / words:.0%}); different entries used {len(set(use))} of {len(d)}")
for n in (100, 200, 300, 500, 700, len(d)):
    print(f"  entries 1–{n}: {sum(u < n for u in use) / words:.0%} of all words")
hit = [any(re.search(r"\b" + re.escape(w.strip()[:max(4, len(w.strip()) - 2)]), s) for w in re.sub(r"\(.*?\)", "", g).split(",")) for x, s in zip(c, S) for g in re.findall(r"\}<([^<>]+)>", x)]
print(f"meaning of the entry stands (about) literally in the original: {np.mean(hit):.0%} of the entries used")
