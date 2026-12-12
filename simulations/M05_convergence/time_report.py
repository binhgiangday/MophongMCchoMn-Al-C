"""Separate worker costs, wall clocks and one-time compilation."""
import json
from pathlib import Path
import re
import pandas as pd
from campaign import OUT, ROOT, RAW
from solver import material


def timings():
    text = (ROOT/"milestones/M05_Convergence/EXECUTION.log").read_text()
    compiles = dict(re.findall(r"^(\w+) attempts \d+ estimate_s_at_5M .*\ncompile_s ([0-9.]+)",text,re.M))
    rows = []
    for path in sorted((OUT/"mcs").glob("*/timings.json")):
        key = path.parent.name
        record = json.loads(path.read_text())
        c = pd.DataFrame(record["chains"])
        rows.append(dict(batch=key,backend="Numba",L=c.L.iat[0],complete=(c.status=="complete").sum(),
                         attempts=record["attempts"],wall=record["wall"],jit=float(compiles[key]),
                         init=c.init.sum(),sampling=c.sampling.sum(),trajectory_io=c.npz_io.sum(),
                         checkpoint_other=c.checkpoint_other.sum(),analysis=c.analysis.sum()))
    octv = []
    for f in sorted(RAW.glob("*/reference.json")):
        r = json.loads(f.read_text())
        assert r["ku"]==material()["ku"] and r["kB"]==material()["kB"]
        octv.append(r)
    o = pd.DataFrame(octv)
    assert len(o)==6
    o.to_csv(OUT/"backend_comparison/octave.csv",mode="x",index=False)
    match = re.search(r"compare_reference\nOctave batch,.*?real\s+(\d+)m([\d.]+)s",text,re.S)
    rows.append(dict(batch="reference_m",backend="Octave",L=4,complete=len(o),attempts=o.attempts.sum(),
                     wall=int(match[1])*60+float(match[2]),jit=0.,init=o.init.sum(),sampling=o.sampling.sum(),
                     trajectory_io=o.io.sum(),checkpoint_other=None,analysis=None))
    df = pd.DataFrame(rows)
    df["wall_rate"] = df.attempts/df.wall
    df["worker_rate"] = df.attempts/df.sampling
    df.to_csv(OUT/"statistics/times.csv",index=False,mode="x")
    print(df.groupby(["backend","L"])[["complete","attempts","wall","jit","sampling"]].sum())
    print(df.groupby("backend")[["complete","attempts","wall","jit","sampling","init",
                                 "trajectory_io","checkpoint_other","analysis"]].sum().to_string())


if __name__=="__main__":
    timings()
