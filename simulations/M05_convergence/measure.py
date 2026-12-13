"""Read archived checkpoints, no calls to a sampler. Keep starts and seeds separate."""
import json
import sys
import numpy as np
import pandas as pd
from campaign import OUT, RAW, ROOT, SCHEDULE
from pilot import load
from solver import material
from observables import acf, moments

FIELDS = "e e2 m m2 mz abs_z mz2 mz4 orient A C G".split()
IDS = ["backend","L","T","start","equil","measure"]
MAT = material()


def sources():
    for path in sorted((OUT/"mcs").glob("*/plan.json")):
        data = json.loads(path.read_text())
        if data["stop"]:
            continue
        assert (path.parent/"timings.json").exists()
        for j in data["jobs"]:
            cfg,raw = load(RAW/str(j["seed"]))
            assert all(cfg[k]==v for k,v in j.items()) and cfg["code"]==data["revision"]
            assert cfg["material"]==MAT
            yield dict(**j,backend="Numba",code=cfg["code"]),raw
    for path in sorted(RAW.glob("*/reference.json")):
        data = json.loads(path.read_text())
        x = np.vstack([np.loadtxt(path.parent/f"phase{n}.csv",delimiter=",") for n in (2000,5000)])
        yield {**{k:data[k] for k in IDS+["seed","code"]}, "backend":"Octave"},x
    # Use actual M04 raw segments for the small-size comparison.
    for name in ["middle6","refine6"]:
        folder = ROOT/"results/M04/temperature_scan"/name
        for j in json.loads((folder/"plan.json").read_text())["jobs"]:
            if 550<=j["T"]<=700:
                cfg,x = load(folder/f"seed{j['seed']}")
                assert cfg["material"]==MAT
                yield dict(**j,code=cfg["code"],backend="Numba-M04"),x


def stats(x):
    vals = moments(x)
    vals["orient"] = np.abs(vals["mz"])/vals["m"]
    return {k:vals[k] for k in FIELDS+["accept"]}


def diagnose(v):
    n = len(v)
    rho,tau,ess = acf(v)
    means = v.reshape(20,-1).mean(axis=1)
    se = means.std(ddof=1)/np.sqrt(20)
    halves = means.reshape(2,10)
    half_z = np.ptp(halves.mean(axis=1))/np.sqrt(halves.var(axis=1,ddof=1).sum()/10)
    running_z = abs(means[:15].mean()-means.mean())/se
    sizes = {f"se{b}":v.reshape(b,-1).mean(axis=1).std(ddof=1)/np.sqrt(b)
             for b in [5,10,20,40,50,100]}
    ratio = se/sizes["se40"]
    checks = dict(ess=ess>=100,width=n/20>=5*tau,ratio=.6<=ratio<=1.6,
                  halves=half_z<=4,running=running_z<=3)
    flags = "|".join(k for k,v in checks.items() if not v)
    return dict(mean=v.mean(),se=se,tau=tau,ess=ess,width=n//20,ratio=ratio,
                half_z=half_z,running_z=running_z,ok=not flags,flags=flags,**sizes),rho


def windows(eq,n):
    out = {(eq,n):"full"}
    for a,b in SCHEDULE.values():
        if a+b<=eq+n:
            out.setdefault((a,b),"schedule")
    for a in [2000,5000,10000,20000,40000]:
        if a<eq:
            out.setdefault((a,n),"discard")
    for b in [5000,10000,20000,50000]:
        if b<n:
            out.setdefault((eq,b),"length")
    return out


def tables():
    diagnostics,blocks,chains,phase,curves,corr = [],[],[],[],[],[]
    seen = set()
    for row,x in sources():
        seed,eq,n = row["seed"],row["equil"],row["measure"]
        assert seed not in seen and x.shape==(eq+n,14) and np.isfinite(x).all()
        seen.add(seed)
        y = stats(x[eq:])
        sector = np.sign(y["mz"][y["orient"]>.5])
        chains.append(dict(**row,attempts=len(x)*row["L"]**3,eq_accept=x[:eq,13].mean(),
                           acceptance=y["accept"].mean(),reversals=np.count_nonzero(np.diff(sector)),
                           positive_fraction=np.mean(y["mz"]>0),**{k:v.mean() for k,v in y.items()}))
        for label,z in [("equilibration",x[:eq]),("measurement",x[eq:])]:
            fields = stats(z)
            chunks = {k:v.reshape(20,-1).mean(axis=1) for k,v in fields.items()}
            for i in range(20):
                target = blocks if label=="measurement" else phase
                target.append(dict(**row,phase=label,block=i+1,
                                   **{k:v[i] for k,v in chunks.items()}))
        focus = row["L"]==8 and row["T"] in [300,575,625,650,900]
        if focus and row["T"] in [300,625,900]:
            for key in ("e","m","mz","abs_z"):
                v = stats(x)[key]
                width = 100
                for i,avg in enumerate(v.reshape(-1,width).mean(axis=1)):
                    curves.append(dict(seed=seed,field=key,end=(i+1)*width,mean=avg))
        for (a,b),mode in (windows(eq,n) if focus else {(eq,n):"full"}).items():
            fields = y if mode=="full" else stats(x[a:a+b])
            for key in FIELDS if mode=="full" else ["e","m","mz","abs_z","e2","m2","mz2","mz4"]:
                d,rho = diagnose(fields[key])
                diagnostics.append(dict(**row,mode=mode,discard=a,length=b,field=key,**d))
                if focus and mode=="full" and key in ("e","m","mz","abs_z"):
                    for lag in np.unique(np.geomspace(1,b//5,180).astype(int)):
                        corr.append(dict(seed=seed,field=key,lag=lag,rho=rho[lag]))
    for path,rows in [("statistics/chains",chains),("statistics/blocks",blocks),
                      ("equilibration/blocks",phase),("mcs/diagnostics",diagnostics),
                      ("equilibration/traces",curves),("statistics/acf",corr)]:
        pd.DataFrame(rows).to_csv(OUT/(path+".csv"),index=False,mode="x")
    print("chain records including M04",len(chains),"diagnostic rows",len(diagnostics))


if __name__=="__main__":
    tables()
