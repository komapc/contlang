"""Exploratory, after the result: stability of the interval and how much there was to choose from.  .venv/bin/python data/eval/runs/pick1/room.py SC"""
import sys,json,warnings,numpy as np
from pathlib import Path
warnings.filterwarnings("ignore"); sys.path.insert(0,str(Path(__file__).resolve().parent))
import run as R
sc=Path(sys.argv[1])
T,_,_=R.scores(sc,"read","judge"); p=json.load(open(R.D/"pick.json")); Ts,w=np.array(p["T"]),np.array(p["w"])
def gain(T,w):
    m=np.nanmean(T,axis=0); return (w*m).sum(1)-m.mean(1)
def ci(T,seed,n=5000):
    g=np.random.default_rng(seed); nt=len(T); b=[]; nan=0
    for _ in range(n):
        i=g.choice(np.arange(60),60); x=gain(T[g.integers(0,nt,nt)][:,i],w[i]).mean(); nan+=np.isnan(x); b.append(x)
    return "[%.4f … %.4f] nan %d"%(*np.nanpercentile(b,[2.5,97.5]),nan)
for s in range(4): print("seed",s,ci(T,s))
F=T[[0,2,3]]; print("full trios only %.3f"%gain(F,w).mean(),ci(F,0))
A=np.concatenate([Ts,F]); 
# signal between codes of one sentence: covariance of centred scores between different reader trios
c=lambda x:x-x.mean(-1,keepdims=True)
C=[c(A[a])*c(A[b]) for a in range(6) for b in range(a)]
v=np.mean(C)*3/2; e=np.mean([(c(A[a])**2).mean() for a in range(6)])*3/2-v
print("sd of true differences between codes %.2f, noise sd of one reading %.2f"%(max(v,0)**.5,e**.5))
g=np.random.default_rng(1); q=g.normal(0,max(v,0)**.5,(200000,3)); print("perfect choice of 3 (normal model) %.2f"%(q.max(1).mean()))
for k in (3,6,12): z=q+g.normal(0,(e/k)**.5,q.shape); print(k,"readings per code -> gain %.2f"%np.take_along_axis(q,z.argmax(1)[:,None],1).mean())
