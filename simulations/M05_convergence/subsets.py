"""Compare matched windows. These are correlated within seed and never pooled."""
import pandas as pd
import numpy as np
from measure import OUT, IDS


def sensitivity(df):
    keys = IDS+["field","mode","discard","length"]
    rows = []
    for group,g in df.groupby(keys):
        info = dict(zip(keys,group))
        rows.append(dict(**info,seeds=len(g),passed=int(g.ok.sum()),
                         mean=g["mean"].mean(),min_ess=g.ess.min(),max_tau=g.tau.max(),
                         se=max(np.linalg.norm(g.se)/len(g),g["mean"].sem()),
                         se_ratio_min=g.ratio.min(),se_ratio_max=g.ratio.max()))
    summary = pd.DataFrame(rows)
    by = IDS+["field"]
    full = summary[summary["mode"]=="full"][by+["mean","se"]]
    matched = summary.merge(full,on=by,suffixes=("","_full"),validate="m:1")
    matched["delta_from_full"] = matched["mean"]-matched.mean_full
    matched["se_vs_full"] = matched.se/matched.se_full
    return matched


if __name__=="__main__":
    df = pd.read_csv(OUT/"mcs/diagnostics.csv")
    result = sensitivity(df[df.L==8])
    result.to_csv(OUT/"mcs/windows.csv",index=False,mode="x")
    print(len(result),"matched rows, no increase to independent seed counts")
