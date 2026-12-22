"""Exploratory, after the result: how often each pronoun of the original is in the reading, by arm; gain by kind of pronoun.  python kept.py SC"""
import re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run as R
sc = Path(sys.argv[1]); its = R.json.load(open(R.D / "codes.json")); rs = R.readings(sc); S = {}
for p in R.json.load(open(R.D / "pairs.json")):
    if "key" in p:
        S.setdefault(tuple(p["key"]), []).append(int(R.parse(sc / f"judge/s{p['j']}/scores.md")[p["t"]][0]))
for w in R.WORDS:
    q = {a: [w in R.pronouns(x) for (r, i), x in rs.items() if R.READERS[r][0] == a and w in R.pronouns(its[i]["s"])] for a in R.ARMS}
    print(f"{w}: {sum(w in R.pronouns(x['s']) for x in its)} sentences, kept old {np.mean(q['old']):.0%}, new {np.mean(q['new']):.0%}")
d = np.array([np.mean([np.mean(v) for (r, i), v in S.items() if i == k and R.READERS[r][0] == "new"]) - np.mean([np.mean(v) for (r, i), v in S.items() if i == k and R.READERS[r][0] == "old"]) for k in range(len(its))])
hs = np.array([bool({"HE", "SHE"} & R.pronouns(x["s"])) for x in its])
print(f"new - old: with he/she (n={hs.sum()}) {d[hs].mean():+.2f}; only I/you/we/they (n={(~hs).sum()}) {d[~hs].mean():+.2f}")
