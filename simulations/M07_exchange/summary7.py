"""Matched finite-box contrasts and empirical map. Never interpolate across temperatures."""
import numpy as np
import pandas as pd
from base7 import OUT
from baseline7 import peak, node_draws
from joint import METRICS
from design7 import CUT, SHELL, COMP, MATCH

S = OUT/"sensitivity"
C = OUT/"competing_exchange"


def screen(table,blocks):
    rng = np.random.default_rng(7717)
    rows,draws = [],{}
    for model,g in table.groupby("model"):
        metric = {"EX01":"chi_layer","EX04":"chi_A","A150":"chi_A"}.get(model,"chi_m")
        m = g[g.metric==metric].sort_values("T")
        if len(m)<3:
            continue
        values = {}
        for _,r in m.iterrows():
            b = node_draws(r,blocks,rng,model=="EX01")
            values[r["T"]] = b[:,METRICS.index("chi_m" if model=="EX01" else metric)]
        grids = {"all":m}
        if model in SHELL+["EX05"] and set(MATCH)<=set(m["T"]):
            grids["matched"] = m[m["T"].isin(MATCH)]
        for grid,d in grids.items():
            result,draw = peak(d,values)
            rows.append(dict(model=model,grid=grid,metric=metric,**result))
            draws[model,grid] = draw
    peaks = pd.DataFrame(rows)
    peaks.to_csv(OUT/"exchange_cutoff/peaks.csv",index=False)
    print(peaks[["model","grid","metric","candidate","low","high","edge","status"]].to_string(index=False))
    return peaks,draws


def order_map(t):
    rows = []
    for (model,T),g in t.groupby(["model","T"]):
        v = g.set_index("metric")
        keys = ["m","A","C","G"]
        a = v.loc[keys].sort_values("mean",ascending=False)
        lead = a.index[0]
        # Descriptive channel ranking, no threshold for macroscopic order.
        gap = a["mean"].iloc[0]-a["mean"].iloc[1]
        ok = (a.status=="PASS").all() and gap>2*a.se.iloc[:2].sum()
        rows.append(dict(model=model,T=T,dominant=lead,
                         evidence="layers" if model=="EX01" else lead if ok else "unclear",
                         **{k:v.loc[k,"mean"] for k in keys},
                         **{"S_"+k:512*v.loc[k+"2","mean"] for k in keys},
                         **{"flag_"+k:v.loc[k,"status"] for k in keys}))
    d = pd.DataFrame(rows)
    d.to_csv(C/"map.csv",index=False)
    return d


def contrast(t,p,draws,mapping):
    keys = ["T","metric"]
    ref = t[t.model=="EX05"]
    f = t[t.model.isin(SHELL+COMP+CUT[:-1])].merge(ref,on=keys,suffixes=("","_base"))
    f["difference"] = f["mean"]-f.mean_base
    f["se_difference"] = np.hypot(f.se,f.se_base)
    f["screen"] = np.where((f.status=="PASS")&(f.status_base=="PASS"),"PASS","INCONCLUSIVE")
    f[["model","T","metric","difference","se_difference","screen"]].to_csv(S/"contrasts.csv",index=False)
    q = p[p.grid=="matched"].set_index("model")
    rows,shifts = [],[]
    for i in range(1,6):
        models = [f"J{i}lo","EX05",f"J{i}hi"]
        if not set(models)<=set(q.index):
            continue
        a = q.loc[models]
        good = (a.status=="PASS").all() and a.nodes.nunique()==1
        for model,r in a.iterrows():
            b = mapping[(mapping.model==model)&(mapping["T"]<=r.candidate)&mapping["T"].isin(MATCH)]
            good &= len(b)>0 and (b.dominant=="m").all() and (b.evidence=="m").any()
        row = dict(shell=i,status="PASS" if good else "INCONCLUSIVE",S=np.nan,low=np.nan,high=np.nan)
        if good:
            lo,base,hi = a.candidate
            l,b,h = [draws[m,"matched"] for m in models]
            bounds = np.quantile((h-l)/(.2*b),[.025,.975])
            row.update(S=(hi-lo)/(.2*base),low=bounds[0],high=bounds[1])
            for name,val,v in [(models[0],lo,l),(models[2],hi,h)]:
                lower,upper = np.quantile(v-b,[.025,.975])
                shifts.append(dict(model=name,delta=val-base,low=lower,high=upper))
        rows.append(row)
    pd.DataFrame(rows).to_csv(S/"response.csv",index=False,na_rep="NA")
    pd.DataFrame(shifts,columns=["model","delta","low","high"]).to_csv(S/"shifts.csv",index=False)


if __name__=="__main__":
    full = pd.read_csv(OUT/"statistics/decisions.csv")
    blocks = pd.read_csv(OUT/"statistics/blocks.csv")
    t = full[(full.L==8)&(full.start=="fm")&(full.measure==10000)]
    assert not t.duplicated(["model","metric","T"]).any()
    t[t.model.isin(CUT)].to_csv(OUT/"exchange_cutoff/scan.csv",index=False)
    t[t.model.isin(COMP+["EX04","EX05"])].to_csv(C/"scan.csv",index=False)
    p,draws = screen(t,blocks)
    mapping = order_map(t)
    if set(SHELL)<=set(t.model):
        contrast(t,p,draws,mapping)
