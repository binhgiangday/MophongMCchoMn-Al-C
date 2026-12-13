"""Reassemble independent grid nodes, retaining the previous decisions alongside replacements."""
import numpy as np
import pandas as pd
from base7 import OUT
from solver import ROOT
from evidence import crossings
from joint import FIELDS, METRICS, bootstrap

A = OUT/"baseline_completion"
OLD = ROOT/"results/M06"


def node_draws(g,blocks,rng,layer=False):
    ids = [int(i) for i in str(g.ids).split(",")]
    b = blocks[blocks.seed.isin(ids)].sort_values(["seed","block"]).copy()
    assert len(b)==20*len(ids) and len(ids)==len(set(ids))
    if layer:
        b[["m","m2"]] = b[["layer","layer2"]]
    return bootstrap(b[FIELDS].to_numpy().reshape(len(ids),20,-1),g.L,g["T"],rng)


def peak(g,values):
    g = g.sort_values("T")
    t = g["T"].to_numpy()
    assert len(set(t))==len(t)
    i = g["mean"].to_numpy().argmax()
    selected = np.array([values[k] for k in t]).argmax(axis=0)
    limits = np.quantile(t[selected],[.025,.975],method="nearest")
    interior = 0<i<len(t)-1
    ok = interior and (g.status.iloc[i-1:i+2]=="PASS").all()
    return dict(nodes=",".join(map(str,t)),candidate=t[i],left=t[i-1] if i else None,
                right=t[i+1] if i+1<len(t) else None,low=limits[0],high=limits[1],
                edge=np.mean((selected==0)|(selected==len(t)-1)),
                status="PASS" if ok else "INCONCLUSIVE"),t[selected]


def baseline():
    old = pd.read_csv(OLD/"critical_scan/decisions.csv")
    new = pd.read_csv(OUT/"statistics/decisions.csv")
    new = new[(new.model=="EX05")&(new.L>=16)]
    new.to_csv(A/"confirm.csv",index=False)
    grid = old[(old.start=="fm")&(old.measure==50000)&old.L.isin([8,12,16])].copy()
    extra = old[(old.L==16)&(old["T"]==620)&(old.measure==100000)]
    grid = grid[~((grid.L==16)&grid["T"].isin([620,630]))]
    grid = pd.concat([grid,extra,new[new.start=="fm"]],ignore_index=True)
    grid.to_csv(A/"grid.csv",index=False)
    blocks = pd.concat([pd.read_csv(p/"statistics/blocks.csv") for p in [OLD,OUT]])
    rng = np.random.default_rng(707)
    draws = {(r.L,r["T"]):node_draws(r,blocks,rng) for _,r in grid[grid.metric=="m"].iterrows()}
    crossings(grid,draws).to_csv(A/"crossings.csv",index=False)
    rows = []
    for (L,k),g in grid[grid.metric.isin(["chi_m","Cv"])].groupby(["L","metric"]):
        values = {t:draws[L,t][:,METRICS.index(k)] for t in g["T"]}
        result,_ = peak(g,values)
        rows.append(dict(L=L,metric=k,**result))
    p = pd.DataFrame(rows)
    p.to_csv(A/"peaks.csv",index=False)
    print(p.to_string(index=False))
    print(new[new.metric.isin(["m","chi_m","m2","m4","Qm"])][
        ["L","T","start","metric","mean","se","ess_min","max_pair_z","start_z","flags","status"]].to_string(index=False))


if __name__=="__main__":
    baseline()
