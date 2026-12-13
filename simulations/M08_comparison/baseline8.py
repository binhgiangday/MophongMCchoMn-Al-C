"""Verify new S6 trajectories, re-screen observables and recompute finite-size evidence."""
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
import hashlib
import json
import numpy as np
import pandas as pd

from solver import ROOT, material, digest
from run8 import OUT, RAW, JOBS
from pilot import load
from measure import stats, diagnose
from joint import FIELDS, METRICS, analyze
from baseline7 import node_draws, peak
from evidence import crossings

BASE = OUT/"baseline_completion"
ST = OUT/"statistics"
PREV = ROOT/"results/M07"


def reduce():
    plan = json.loads((BASE/"plan.json").read_text())
    assert plan["jobs"]==JOBS and plan["material"]==material()
    assert all(digest(ROOT/k)==v for k,v in plan["hashes"].items())
    checks,blocks,runs = [],[],[]
    for j in JOBS:
        c,x = load(RAW/str(j["seed"]))
        assert c["code"]==plan["revision"] and c["material"]==material()
        assert all(c[k]==v for k,v in j.items()) and len(x)==280000
        meta = dict(**j,backend="Numba",code=c["code"])
        y = stats(x[-j["measure"]:])
        y["m4"] = y["m"]**4
        for k in "ACG":
            y[k+"2"] = y[k]**2
        runs.append(dict(**meta,attempts=len(x)*20**3,**{k:v.mean() for k,v in y.items()}))
        b = {}
        for k in FIELDS:
            checks.append(dict(**meta,field=k,**diagnose(y[k])[0]))
            b[k] = y[k].reshape(20,-1).mean(axis=1)
        for i in range(20):
            blocks.append(dict(**meta,block=i,**{k:v[i] for k,v in b.items()}))
    for name,rows in [("chains",runs),("checks",checks),("blocks",blocks)]:
        pd.DataFrame(rows).to_csv(ST/f"{name}.csv",index=False)
    waves = [json.loads(p.read_text()) for p in sorted(BASE.glob("wave*.json"))]
    assert sorted(w["end"] for w in waves)==[70000,140000,210000,280000]
    assert sum(w["attempts"] for w in waves)==sum(r["attempts"] for r in runs)==6720000000
    print("PASS M08 integrity and attempts",sum(w["attempts"] for w in waves),"wall",sum(w["wall"] for w in waves))


def fits(p,draws):
    sizes = p.loc[(p.metric=="chi_m")&(p.status=="PASS"),"L"].to_numpy()
    results = []
    for start in (0,1):
        L = sizes[start:]
        for name,nu in [("constant",None),("Ising",.63002),("Heisenberg",.7112)]:
            row = dict(model=name,nu=nu,sizes=",".join(map(str,L)),intercept=np.nan,slope=np.nan,
                       low=np.nan,high=np.nan,rms=np.nan,residuals="NA",status="NOT RUN")
            if len(sizes)>=4:
                X = np.ones((len(L),1))
                if nu:
                    X = np.column_stack((X,L**(-1/nu)))
                y = p[p.metric=="chi_m"].set_index("L").loc[L,"candidate"].to_numpy()
                mat = np.linalg.pinv(X)
                coef = mat@y
                residuals = y-X@coef
                lo,hi = np.quantile((mat@np.vstack([draws[l] for l in L]))[0],[.025,.975])
                row.update(intercept=coef[0],slope=coef[1] if nu else np.nan,low=lo,high=hi,
                           rms=np.sqrt(np.mean(residuals**2)),residuals=",".join(f"{v:.4f}" for v in residuals),
                           status="exploratory")
            results.append(row)
    return pd.DataFrame(results)


def evidence():
    b = pd.read_csv(ST/"blocks.csv")
    d = pd.read_csv(ST/"checks.csv")
    t,_ = analyze(b,d)
    t.to_csv(BASE/"decisions.csv",index=False)
    print(t[t.metric.isin(["m","m2","m4","chi_m","Qm","Cv","binder"])][
        ["metric","mean","se","ess_min","half_mean","max_pair_z","flags","status"]].to_string(index=False))
    old = pd.read_csv(PREV/"baseline_completion/grid.csv")
    grid = pd.concat([old[~((old.L==20)&(old["T"]==615))],t],ignore_index=True)
    assert not grid.duplicated(["L","T","metric"]).any()
    grid.to_csv(BASE/"grid.csv",index=False)
    blocks = pd.concat([pd.read_csv(p/"statistics/blocks.csv") for p in [ROOT/"results/M06",PREV,OUT]])
    rng = np.random.default_rng(707)
    draws = {(r.L,r["T"]):node_draws(r,blocks,rng) for _,r in grid[grid.metric=="m"].iterrows()}
    cross = crossings(grid,draws)
    cross.to_csv(BASE/"crossings.csv",index=False)
    print(cross[cross.metric=="Qm"].to_string(index=False))
    rows,sel = [],{}
    for (L,k),g in grid[grid.metric.isin(["chi_m","Cv"])].groupby(["L","metric"]):
        values = {T:draws[L,T][:,METRICS.index(k)] for T in g["T"]}
        result,nodes = peak(g,values)
        if k=="chi_m":
            sel[L] = nodes
        rows.append(dict(L=L,metric=k,**result))
    p = pd.DataFrame(rows)
    p.to_csv(BASE/"peaks.csv",index=False)
    print(p.drop(columns="nodes").to_string(index=False))
    fits(p,sel).to_csv(BASE/"fits.csv",index=False,na_rep="NA")
    pd.DataFrame(sel).to_csv(ST/"bootstrap_nodes.csv",index=False)


def archive():
    dest = OUT/"M08_raw.zip"
    members = []
    with ZipFile(dest,"x") as z:
        for p in sorted(RAW.rglob("*")):
            if p.is_file():
                name = str(p.relative_to(ROOT))
                z.write(p,name,compress_type=ZIP_STORED if p.suffix==".npz" else ZIP_DEFLATED)
                members.append(dict(path=name,bytes=p.stat().st_size,sha256=digest(p)))
    with ZipFile(dest) as z:
        assert len(z.namelist())==len(members)==336
        for row in members:
            assert hashlib.sha256(z.read(row["path"])).hexdigest()==row["sha256"]
    pd.DataFrame(members).to_csv(ST/"manifest.csv",index=False)
    (OUT/"SHA256SUMS").write_text(digest(dest)+"  "+dest.name+"\n")
    print("PASS all ZIP members",len(members),dest.stat().st_size,digest(dest))


if __name__=="__main__":
    import sys
    if "--raw" in sys.argv:
        reduce()
    evidence()
    if "--archive" in sys.argv:
        archive()
