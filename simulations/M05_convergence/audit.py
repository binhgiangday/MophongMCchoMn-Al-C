"""Check compact records and reconstruct nonlinear estimates and peak ranges offline."""
import json
import pandas as pd
import numpy as np
from campaign import OUT, ROOT
from inference import analyze, compare, extrema
from solver import digest


def check_frame(result,path):
    expected = pd.read_csv(OUT/path)
    actual = result.replace("",np.nan).reset_index(drop=True)
    pd.testing.assert_frame_equal(actual,expected,check_dtype=False,check_exact=False,atol=1e-10,rtol=1e-9)


def audit():
    runs = pd.read_csv(OUT/"statistics/chains.csv")
    assert runs.seed.is_unique
    fresh = runs[runs.backend!="Numba-M04"]
    summary = []
    for path in sorted((OUT/"mcs").glob("*/plan.json")):
        plan = json.loads(path.read_text())
        data = json.loads((path.parent/"timings.json").read_text())
        assert all(digest(ROOT/k)==v for k,v in plan["hashes"].items())
        for job in plan["jobs"]:
            r = runs.loc[runs.seed==job["seed"]].iloc[0]
            assert all(r[k]==v for k,v in job.items()) and r.code==plan["revision"]
        times = pd.DataFrame(data["chains"])
        summary.append(dict(batch=path.parent.name,L=times.L.iat[0],attempts=data["attempts"],
                            complete=(times.status=="complete").sum(),wall=data["wall"],
                            rate=data["attempts"]/data["wall"],
                            **times[["init","sampling","npz_io","checkpoint_other","analysis"]].sum().to_dict()))
    totals = pd.DataFrame(summary)
    numba = fresh[fresh.backend=="Numba"]
    assert totals.complete.sum()==len(numba) and totals.attempts.sum()==numba.attempts.sum()
    print("new chains and attempts",fresh.groupby("backend").attempts.agg(["size","sum"]))
    print("Numba wall without JIT, summed worker times",totals.drop(columns=["batch","rate","L"]).sum())
    print("Numba batches by L",totals.groupby("L")[["attempts","wall"]].sum())
    for phase in ("statistics","equilibration"):
        b = pd.read_csv(OUT/phase/"blocks.csv")
        assert set(b.seed)==set(runs.seed) and (b.groupby("seed").size()==20).all()
        assert not b.duplicated(["seed","block"]).any()
    b = pd.read_csv(OUT/"statistics/blocks.csv")
    np.testing.assert_allclose(b.groupby("seed")[["m","e","mz"]].mean(),
                               runs.set_index("seed").sort_index()[["m","e","mz"]],atol=1e-10)
    d = pd.read_csv(OUT/"mcs/diagnostics.csv")
    table,draws = analyze(b,d[d["mode"]=="full"])
    check_frame(table,"finite_size/decisions.csv")
    check_frame(compare(table),"backend_comparison/comparison.csv")
    check_frame(extrema(table,draws),"temperature_step/peaks.csv")
    print("PASS solver hashes, plans, counts, both phases, estimates, uncertainty and peak resampling")


if __name__=="__main__":
    audit()
