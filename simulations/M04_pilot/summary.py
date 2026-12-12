"""Summarize matched chain blocks, report provisional errors and discrete peak variability."""
import csv
from collections import defaultdict
import json
import numpy as np
from solver import OUTPUT, material
from observables import moments, reduce_moments, acf
from pilot import load, write, diagnostic

scan = OUTPUT/"temperature_scan"


def collect(prefix):
    data = defaultdict(list)
    for plan in sorted(scan.glob("*/plan.json")):
        name = plan.parent.name
        if name.startswith("extended") != (prefix=="extended"):
            continue
        if prefix=="coarse" and name.startswith("refine"):
            continue
        for job in json.loads(plan.read_text())["jobs"]:
            cfg,raw = load(plan.parent/f"seed{job['seed']}")
            assert all(cfg[k]==v for k,v in job.items())
            data[cfg["L"],cfg["T"]].append((cfg,raw[cfg["equil"]:]))
    return data


def summarize(data):
    rows,checks = [],[]
    draws = defaultdict(dict)
    rng = np.random.default_rng(7404)
    mat = material()
    for (L,T),cases in sorted(data.items()):
        chains = []
        for cfg,trace in cases:
            x = moments(trace)
            chains.append({k:v.reshape(20,-1).mean(axis=1) for k,v in x.items()})
            for field in ("e","m","mz","abs_z","A","C","G"):
                checks.append(dict(L=L,T=T,seed=cfg["seed"],field=field,**diagnostic(x[field])))
        # Equal numbers of full blocks for all replicates within a point.
        b = {k:np.concatenate([chain[k] for chain in chains]) for k in x}
        n = 20*len(cases)
        means = {k:v.mean() for k,v in b.items()}
        values = reduce_moments(means,L**3,T,mat)
        deleted = reduce_moments({k:(n*means[k]-v)/(n-1) for k,v in b.items()},L**3,T,mat)
        err = {k+"_se":np.std(v)*np.sqrt(n-1) for k,v in deleted.items()}
        rows.append(dict(L=L,T=T,chains=len(cases),sweeps=len(trace),**values,**err))
        # Resample complete blocks jointly for all moments and recompute peak indices.
        ids = rng.integers(0,n,(2000,n))
        boot = reduce_moments({k:v[ids].mean(axis=1) for k,v in b.items()},L**3,T,mat)
        draws[L][T] = {k:boot[k] for k in ("chi_m","Cv")}
    peaks = []
    for L,group in draws.items():
        group_rows = [r for r in rows if r["L"]==L]
        grid = np.array(list(group))
        for metric in ("chi_m","Cv"):
            samples = np.stack([v[metric] for v in group.values()])
            index = np.argmax([r[metric] for r in group_rows])
            candidates = grid[np.argmax(samples,axis=0)]
            lo,hi = np.quantile(candidates,[.025,.975],method="nearest")
            peaks.append(dict(L=L,metric=metric,grid_peak=grid[index],low=lo,high=hi,
                              left=grid[max(index-1,0)],right=grid[min(index+1,len(grid)-1)]))
    return rows,checks,peaks


if __name__=="__main__":
    import sys
    prefix = sys.argv[1]
    rows,checks,peaks = summarize(collect(prefix))
    for name,entries in zip(("summary","checks","peaks"),(rows,checks,peaks)):
        write(scan/f"{prefix}_{name}.csv",entries)
    print(peaks)
