"""Run explicit, budgeted batches or read their archived diagnostics."""
import csv
import json
import subprocess
import sys
from itertools import combinations
from pathlib import Path
from time import perf_counter

import numpy as np
from solver import ROOT, OUTPUT, material
from observables import acf, signals, estimate
from simulation import run, revision, read_segment

SCHEDULES = {3:(2000,5000),4:(5000,10000),5:(10000,20000),6:(20000,50000)}
STARTS = ("fm","random","a-afm")


def write(path, rows):
    with path.open("x",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load(folder):
    chunks = []
    previous = ""
    for i,path in enumerate(sorted(folder.glob("part-*"))):
        if i==0:
            cfg = json.loads((path/"meta.json").read_text())["config"]
        meta,trace,*_ = read_segment(path,cfg,previous)
        chunks.append(trace)
        from solver import digest
        previous = digest(path/"meta.json")
    if not chunks or meta["status"]!="complete" or sum(map(len,chunks))!=cfg["equil"]+cfg["measure"]:
        raise ValueError(f"Incomplete {folder}")
    return cfg,np.vstack(chunks)


def diagnostic(x):
    n = len(x)
    blocks = x.reshape(20,-1).mean(axis=1)
    se = blocks.std(ddof=1)/np.sqrt(20)
    small = x.reshape(40,-1).mean(axis=1).std(ddof=1)/np.sqrt(40)
    halves = blocks.reshape(2,10)
    half_se = np.sqrt(halves.var(axis=1,ddof=1).sum()/10)
    half_z = abs(halves[0].mean()-halves[1].mean())/half_se
    running_z = abs(blocks[:15].mean()-x.mean())/se
    _,tau,ess = acf(x)
    ok = (ess>=100 and n/20>=5*tau and .6<=se/small<=1.6 and half_z<=4 and running_z<=3)
    return dict(mean=x.mean(),se=se,se_small=small,ratio=se/small,half_z=half_z,
                running_z=running_z,tau=tau,ess=ess,ok=ok)


def diagnose(folder):
    rows = []
    for path in sorted(folder.glob("seed*")):
        cfg,raw = load(path)
        trace = raw[cfg["equil"]:]
        for field,x in signals(trace).items():
            row = dict(T=cfg["T"],start=cfg["start"],seed=cfg["seed"],field=field,
                       equil_accept=raw[:cfg["equil"],13].mean(),measure_accept=trace[:,13].mean(),
                       **diagnostic(x))
            rows.append(row)
    for T in sorted({r["T"] for r in rows}):
        for field in ("e","m","abs_z","mz"):
            group = [r for r in rows if r["T"]==T and r["field"]==field]
            worst = max(abs(a["mean"]-b["mean"])/np.hypot(a["se"],b["se"])
                        for a,b in combinations(group,2))
            passed = sum(r["ok"] for r in group)
            for r in group:
                r["max_pair_z"] = worst
            print(T,field,"passing chains",passed,"of",len(group),"min ESS",
                  round(min(r["ess"] for r in group),1),"max z",round(worst,2))
    write(folder/"diagnostics.csv",rows)


def plan(stage, case, L, temps, replicates, base):
    equil,measure = SCHEDULES[case]
    jobs = []
    for T in temps:
        for start in (STARTS if stage=="equilibration" else ("fm",)):
            for rep in range(replicates):
                jobs.append(dict(T=T,L=L,start=start,seed=base+len(jobs),equil=equil,measure=measure))
    return jobs


def execute(stage,name,jobs):
    gate = json.loads((OUTPUT/"validation/gates.json").read_text())
    if gate["status"]!="PASS" or gate["mat"]!=material():
        raise ValueError("Validation required")
    subprocess.run(["git","diff","--exit-code",gate["revision"],"--","python","matlab","data"],
                   cwd=ROOT,check=True)
    folder = OUTPUT/stage/name
    folder.mkdir(exist_ok=True)
    attempts = sum(j["L"]**3*(j["equil"]+j["measure"]) for j in jobs)
    print(name,attempts,"attempts; estimate",round(attempts/5e6,1),"s at conservative 5M/s + I/O",flush=True)
    info = dict(jobs=jobs,revision=revision(),attempts=attempts)
    config = folder/"plan.json"
    if config.exists():
        if json.loads(config.read_text())!=info:
            raise ValueError("Changed plan")
    else:
        with config.open("x") as f:
            json.dump(info,f,indent=2)
    mat = material()
    for j in jobs:
        timer = perf_counter()
        raw = run(folder/f"seed{j['seed']}",j)
        obs = estimate(raw[j["equil"]:],j["L"]**3,j["T"],mat)
        print(j["seed"],j["T"],j["start"],"m",round(obs["m"],5),
              "wall",round(perf_counter()-timer,3),flush=True)
    if stage=="equilibration" and not (folder/"diagnostics.csv").exists():
        diagnose(folder)


if __name__=="__main__":
    stage,name,case,L,temperatures,reps,base = sys.argv[1:]
    assert stage in ("equilibration","temperature_scan")
    execute(stage,name,plan(stage,int(case),int(L),list(map(int,temperatures.split(","))),int(reps),int(base)))
