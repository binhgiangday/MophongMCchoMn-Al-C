"""Specified S4 replacements, independent of their outcome."""
import pandas as pd
import numpy as np
from base7 import OUT
from baseline7 import OLD, node_draws, peak
from design7 import MATCH, SHELL
from joint import METRICS
from summary7 import S


def follow():
    old = pd.read_csv(OLD/"critical_scan/decisions.csv")
    old = old[(old.L==8)&(old.measure==50000)&(old.start=="fm")&old["T"].isin(MATCH)].assign(model="EX05")
    new = pd.read_csv(OUT/"statistics/decisions.csv")
    new = new[(new.L==8)&(new.start=="fm")]
    blocks = pd.concat([pd.read_csv(f/"statistics/blocks.csv") for f in [OLD,OUT]])
    t = pd.concat([new,old]).sort_values("measure").drop_duplicates(["model","T","metric"],keep="last")
    t.to_csv(S/"updated.csv",index=False)
    rng = np.random.default_rng(7718)
    rows,values = [],{}
    for m in ["EX05","EX04"]+SHELL[:4]:
        k = "chi_A" if m=="EX04" else "chi_m"
        group = t[(t.model==m)&t["T"].isin(MATCH)]
        g = group[group.metric==k].sort_values("T")
        assert list(g["T"])==MATCH
        v = {r["T"]:node_draws(r,blocks,rng)[:,METRICS.index(k)] for _,r in g.iterrows()}
        result,values[m] = peak(g,v)
        ok = result["status"]=="PASS"
        bracket = g[g["T"].isin([result["left"],result["candidate"],result["right"]])]
        long = (bracket.measure==50000).all() and len(bracket)==3
        # Compare the low flank at the closest sampled temperature.
        order = group[group["T"]==result["left"]].set_index("metric")
        target = "A" if m=="EX04" else "m"
        state = False
        if len(order):
            a = order.loc[["m","A","C","G"]].sort_values("mean",ascending=False)
            state = (a.index[0]==target and a.iloc[0].status=="PASS" and
                     a.iloc[0]["mean"]-a.iloc[1]["mean"]>2*a.se.iloc[:2].sum())
        rows.append(dict(model=m,metric=k,**result,long_bracket=long,order_supported=state,
                         usable=bool(ok and long and state)))
    p = pd.DataFrame(rows).set_index("model")
    p.to_csv(S/"confirmation.csv")
    print(p.to_string())
    response = pd.read_csv(S/"response.csv").set_index("shell")
    shifts = []
    for i in [4,5]:
        names = [f"J{i}lo","EX05",f"J{i}hi"]
        group = p.loc[names]
        if not group.usable.all():
            continue
        l,b,h = group.candidate
        lo,base,hi = [values[m] for m in names]
        response.loc[i] = ["PASS",(h-l)/(.2*b),*np.quantile((hi-lo)/(.2*base),[.025,.975])]
        for model in [names[0],names[2]]:
            a,z = np.quantile(values[model]-base,[.025,.975])
            shifts.append(dict(model=model,delta=p.loc[model,"candidate"]-b,low=a,high=z))
    response.to_csv(S/"final_response.csv",na_rep="NA")
    pd.DataFrame(shifts,columns=["model","delta","low","high"]).to_csv(S/"final_shifts.csv",index=False)
    print(response)
    ref = t[t.model=="EX05"]
    diff = t[t.model.isin(SHELL[:4])].merge(ref,on=["metric","T"],suffixes=("","_base"))
    diff["delta"] = diff["mean"]-diff.mean_base
    diff["error"] = np.hypot(diff.se,diff.se_base)
    diff["screen"] = np.where((diff.status=="PASS")&(diff.status_base=="PASS")&
                              (diff.measure==diff.measure_base),"PASS","INCONCLUSIVE")
    diff[["model","T","metric","measure","measure_base","delta","error","screen"]].to_csv(S/"confirmation_deltas.csv",index=False)


if __name__=="__main__":
    follow()
