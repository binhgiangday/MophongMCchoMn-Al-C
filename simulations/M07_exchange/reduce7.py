"""Rebuild chain diagnostics, ordered moments and distributions from checked segments."""
import json
import sys
import numpy as np
import pandas as pd
from base7 import OUT, RAW
from measure import stats, diagnose, IDS
from joint import FIELDS, analyze, compare
from evidence import derived
from pilot import load
from solver import digest, ROOT, material

ST = OUT/"statistics"


def sources():
    specs = json.loads((OUT/"models.json").read_text()) if (OUT/"models.json").exists() else {}
    for plan in sorted((OUT/"mcs").glob("*/plan.json")):
        data = json.loads(plan.read_text())
        if data.get("stop") or not (plan.parent/"timings.json").exists():
            continue
        assert all(digest(ROOT/key)==v for key,v in data["hashes"].items())
        for j in data["jobs"]:
            cfg,x = load(RAW/str(j["seed"]))
            assert cfg["code"]==data["revision"] and all(cfg[k]==v for k,v in j.items())
            if "model" in j:
                assert data["models_sha"]==digest(OUT/"models.json")
                assert cfg["material"]["J"]==specs[j["model"]]["J"]
            else:
                assert cfg["material"]==material()
            yield cfg,x,"Numba",plan.parent.name
    for p in sorted(RAW.glob("*/reference.json")):
        cfg = json.loads(p.read_text())
        x = np.vstack([np.loadtxt(p.parent/f"phase{cfg[k]}.csv",delimiter=",") for k in ["equil","measure"]])
        j = specs[cfg["model"]]["J"] if specs else material()["J"]
        np.testing.assert_allclose(cfg["weights"],np.repeat(j,[4,2,4,8,8]))
        yield cfg,x,"Octave","reference"


def reduce_tables():
    runs,blocks,checks,hist,layers = [],[],[],[],[]
    for c,x,backend,batch in sources():
        seed,n = c["seed"],c["measure"]
        assert x.shape==(n+c["equil"],14) and np.isfinite(x).all()
        row = {k:c[k] for k in IDS[1:]+["seed","code"]}
        row.update(backend=backend,model=c.get("model","EX05"),batch=batch)
        y = stats(x[-n:])
        y["m4"] = y["m"]**4
        for k in "ACG":
            y[k+"2"] = y[k]**2
        if row["model"]=="EX01":
            a = np.vstack([np.load(p) for p in sorted((RAW/str(seed)).glob("layers*.npy"))])
            assert a.shape==(len(x),c["L"]) and np.all((a>=0)&(a<=1.0000001))
            for i,v in enumerate(a[-n:].T):
                layers.append(dict(seed=seed,layer=i,**diagnose(v)[0]))
            y["layer"] = a[-n:].mean(axis=1)
            y["layer2"] = y["layer"]**2
        signs = np.sign(y["mz"][y["orient"]>.5])
        diff = y["m"]-y["A"]
        runs.append(dict(**row,attempts=len(x)*c["L"]**3,flips=np.count_nonzero(np.diff(signs)),
                         fm_fraction=(diff>0).mean(),switches=np.count_nonzero(np.diff(diff>0)),
                         **{k:v.mean() for k,v in y.items()}))
        b = {}
        for k,v in y.items():
            if k=="accept":
                continue
            checks.append(dict(**row,field=k,**diagnose(v)[0]))
            b[k] = v.reshape(20,-1).mean(axis=1)
            if k in ["e","m","A","C","G","layer"]:
                counts,edges = np.histogram(v,40,range=(-160,0) if k=="e" else (0,1))
                assert sum(counts)==n
                hist.append(dict(seed=seed,field=k,lo=edges[0],hi=edges[-1],
                                 **{f"h{i}":cnt for i,cnt in enumerate(counts)}))
        for i in range(20):
            blocks.append(dict(**row,block=i,**{k:v[i] for k,v in b.items()}))
    assert len(set(r["seed"] for r in runs))==len(runs)
    for name,rows in [("chains",runs),("checks",checks),("blocks",blocks),("histograms",hist),("layers",layers)]:
        if rows:
            pd.DataFrame(rows).to_csv(ST/f"{name}.csv",index=False,float_format="%.14g")
    print(len(runs),"chains",sum(r["attempts"] for r in runs),"attempts")


def decisions():
    blocks = pd.read_csv(ST/"blocks.csv")
    checks = pd.read_csv(ST/"checks.csv")
    rows,refs = [],[]
    for model,b in blocks.groupby("model"):
        d = checks[checks.model==model]
        t,_ = analyze(b,d)
        if model=="EX01":
            # Map mean layer magnitude to the m slot. L³ times variance of the
            # layer average equals L² times mean layer variance in independent planes.
            a = b.copy()
            a[["m","m2"]] = a[["layer","layer2"]]
            e = d[~d.field.isin(["m","m2"])].copy()
            e["field"] = e.field.replace({"layer":"m","layer2":"m2"})
            u,_ = analyze(a,e)
            u = u[u.metric.isin(["m","m2","chi_m"])].copy()
            u["metric"] = u.metric.replace({"m":"layer","m2":"layer2","chi_m":"chi_layer"})
            t = pd.concat([t,u],ignore_index=True)
        rows.append(t.assign(model=model))
        if set(t[t.L==4].backend)=={"Octave","Numba"}:
            refs.append(compare(t).assign(model=model))
    table = pd.concat(rows,ignore_index=True)
    table.to_csv(ST/"decisions.csv",index=False,float_format="%.12g")
    order = pd.concat([derived(g).assign(model=m) for m,g in table.groupby("model")])
    order.to_csv(OUT/"magnetic_order/structure.csv",index=False,float_format="%.12g")
    if refs:
        pd.concat(refs).to_csv(OUT/"backend_comparison/results.csv",index=False)
    return table


if __name__=="__main__":
    if "reuse" not in sys.argv:
        reduce_tables()
    decisions()
