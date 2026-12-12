"""Check all plans and reproduce scan point estimates and SEs from Git alone."""
from collections import defaultdict
import csv
import hashlib
import json
import sys
from zipfile import ZipFile

import numpy as np
from solver import OUTPUT, material
from observables import reduce_moments


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def verify(directory, label, raw):
    extended = label == "extended8"
    plans = [p for p in directory.glob("*/plan.json") if p.parent.name.startswith("extended")==extended]
    tables = directory/label if extended else directory
    jobs = {}
    for plan in plans:
        batch = json.loads(plan.read_text())
        assert batch["attempts"] == sum((j["equil"]+j["measure"])*j["L"]**3 for j in batch["jobs"])
        for job in batch["jobs"]:
            seed = str(job["seed"])
            assert seed not in jobs
            jobs[seed] = dict(**job,code=batch["revision"])
    runs = rows(tables/"runs.csv")
    assert len(runs)==len(jobs) and {r["seed"] for r in runs}==set(jobs)
    for run in runs:
        assert all(run[k]==str(v) for k,v in jobs[run["seed"]].items())
    segments = rows(tables/"segments.csv")
    assert {s["seed"] for s in segments}==set(jobs)
    for seed,job in jobs.items():
        parts = [s for s in segments if s["seed"]==seed]
        assert [s["status"] for s in parts]==["partial"]*(len(parts)-1)+["complete"]
        assert int(parts[-1]["end"])==job["equil"]+job["measure"]
    if raw:
        with ZipFile(OUTPUT/(label+".zip")) as archive:
            assert len(archive.namelist())==2*len(segments)
            for s in segments:
                for name,key in (("meta.json","hash"),("chain.npz","sha256")):
                    content = archive.read(s["file"].replace("meta.json",name))
                    assert hashlib.sha256(content).hexdigest()==s[key]
    blocks = defaultdict(list)
    for block in rows(tables/"moments.csv"):
        blocks[block["seed"]].append(block)
    assert set(blocks)==set(jobs) and all(len(group)==20 for group in blocks.values())
    if directory.name=="temperature_scan":
        prefix = "extended" if extended else "final"
        data = rows(directory/(prefix+"_summary.csv"))
        assert {(int(r["L"]),int(r["T"])) for r in data}=={(j["L"],j["T"]) for j in jobs.values()}
        for point in data:
            L,T = int(point["L"]),int(point["T"])
            group = [b for key,j in jobs.items() if j["L"]==L and j["T"]==T for b in blocks[key]]
            n = len(group)
            assert n==20*int(point["chains"])
            # Recompute by explicitly omitting each block in turn.
            values = {k:np.array([float(b[k]) for b in group]) for k in group[0] if k not in ("seed","block")}
            mat = material()
            result = reduce_moments({k:v.mean() for k,v in values.items()},L**3,T,mat)
            loo = [reduce_moments({k:np.delete(v,i).mean() for k,v in values.items()},L**3,T,mat)
                   for i in range(n)]
            for k,v in result.items():
                se = np.std([r[k] for r in loo])*np.sqrt(n-1)
                np.testing.assert_allclose([v,se],[float(point[k]),float(point[k+"_se"])],atol=1e-11,rtol=1e-9)
    print("PASS",label,len(runs),"chains",len(segments),"segments",len(blocks)*20,"blocks",
          "including both SHA-256 hashes per segment" if raw else "from compact records")


if __name__=="__main__":
    for label in ("equilibration","temperature_scan","extended8"):
        verify(OUTPUT/("temperature_scan" if label=="extended8" else label),label,"--raw" in sys.argv)
