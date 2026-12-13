"""Choose extra temperatures from descriptive pilot maxima. No convergence claims."""
import sys
import json
import numpy as np
import pandas as pd
from base7 import OUT, RAW
from pilot import load
from solver import material

rows = []
for batch in sys.argv[1:]:
    for j in json.loads((OUT/"mcs"/batch/"plan.json").read_text())["jobs"]:
        if j["L"]!=8 or j["start"]!="fm":
            continue
        p = RAW/str(j["seed"])
        _,x = load(p)
        m,a = [np.linalg.norm(x[-10000:,i:i+3],axis=1) for i in [1,4]]
        v = a if j["model"] in ["EX04","A150"] else m
        if j["model"]=="EX01":
            v = np.vstack([np.load(f) for f in sorted(p.glob("layers*.npy"))])[-10000:].mean(axis=1)
        rows.append(dict(model=j["model"],T=j["T"],m=m.mean(),A=a.mean(),u=v.mean(),
                         chi=512*v.var()/(j["T"]*material()["kB"])))
t = pd.DataFrame(rows).groupby(["model","T"]).mean().reset_index()
t.to_csv(OUT/"statistics"/(sys.argv[1]+"_pilot.csv"),index=False)
print(t.loc[t.groupby("model").chi.idxmax()].round(4).to_string(index=False))
print(t.pivot(index="model",columns="T",values="chi").round(3).to_string())
