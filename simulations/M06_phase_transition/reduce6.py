"""Recover higher moments from real trajectories. Keep confirmation groups distinct."""
import json
import numpy as np
import pandas as pd
from measure import stats,diagnose,MAT,IDS
from pilot import load
from run6 import OUT,RAW
from solver import ROOT,digest
from joint import FIELDS


def sources():
    old=ROOT/"results/M05"
    prior=pd.read_csv(old/"statistics/chains.csv")
    for row in prior.itertuples():
        if row.L<6 or not 550<=row.T<=700: continue
        if row.L==6:
            folder=next((ROOT/"results/M04/temperature_scan").glob(f"*/seed{row.seed}"))
        else:
            folder=old/"raw"/str(row.seed)
        cfg,x=load(folder)
        assert cfg["material"]==MAT and cfg["code"]==row.code
        yield cfg,x,"Numba-M04" if row.L==6 else "Numba-M05"
    for p in sorted((OUT/"mcs").glob("*/plan.json")):
        plan=json.loads(p.read_text())
        assert (p.parent/"timings.json").exists()
        for j in plan["jobs"]:
            cfg,x=load(RAW/str(j["seed"]))
            assert cfg["material"]==MAT and cfg["code"]==plan["revision"] and all(cfg[k]==v for k,v in j.items())
            yield cfg,x,"Numba"
    for p in sorted(RAW.glob("*/reference.json")):
        cfg=json.loads(p.read_text())
        x=np.vstack([np.loadtxt(p.parent/f"phase{n}.csv",delimiter=",") for n in (2000,5000)])
        yield cfg,x,"Octave"


def reduce_all():
    blocks,checks,runs=[],[],[]
    for c,x,backend in sources():
        n=c["measure"]
        assert len(x)==c["equil"]+n
        info={k:c[k] for k in IDS[1:]+["seed","code"]}
        info["backend"]=backend
        info["actual_start"]=c["start"]
        if backend=="Numba" and c["T"]==625 and c["L"] in (12,16) and n==100000:
            info["start"]="mixed"
        y=stats(x[-n:])
        y["m4"]=y["m"]**4
        for k in "ACG": y[k+"2"]=y[k]**2
        signs=np.sign(y["mz"][y["orient"]>.5])
        runs.append(dict(**info,attempts=len(x)*c["L"]**3,acceptance=y["accept"].mean(),
                         flips=np.count_nonzero(np.diff(signs)),**{k:v.mean() for k,v in y.items()}))
        b={}
        for k in FIELDS:
            d,_=diagnose(y[k])
            checks.append(dict(**info,field=k,**d))
            b[k]=y[k].reshape(20,-1).mean(axis=1)
        for i in range(20):
            blocks.append(dict(**info,block=i,**{k:v[i] for k,v in b.items()}))
    assert len(set(r["seed"] for r in runs))==len(runs)
    for name,rows in [("chains",runs),("checks",checks),("blocks",blocks)]:
        pd.DataFrame(rows).to_csv(OUT/f"statistics/{name}.csv",index=False,mode="x")
    print("chains including historical",len(runs))


if __name__=="__main__":
    reduce_all()
