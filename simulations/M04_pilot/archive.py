"""Package immutable raw D/E segments separately and build compact Git tables."""
import csv
import json
import zipfile
import numpy as np
from solver import OUTPUT, ROOT, digest, material
from pilot import load, write
from observables import moments, estimate, signals, acf


def archive(stage, extended=False):
    directory = OUTPUT/stage
    records,blocks,metadata = [],[],[]
    label = "extended8" if extended else stage
    path = OUTPUT/f"{label}.zip"
    with zipfile.ZipFile(path,"x",compression=zipfile.ZIP_STORED) as package:
        for plan in sorted(directory.glob("*/plan.json")):
            if plan.parent.name.startswith("extended") != extended:
                continue
            spec = json.loads(plan.read_text())
            for job in spec["jobs"]:
                folder = plan.parent/f"seed{job['seed']}"
                cfg,trace = load(folder)
                assert cfg["code"]==spec["revision"] and cfg["material"]==material()
                assert all(cfg[k]==v for k,v in job.items())
                for file in sorted(folder.glob("part-*/*")):
                    package.write(file,file.relative_to(ROOT))
                    if file.suffix==".json":
                        meta = json.loads(file.read_text())
                        metadata.append(dict(seed=cfg["seed"],file=str(file.relative_to(ROOT)),
                                             hash=digest(file),sha256=meta["sha256"],end=meta["end"],
                                             status=meta["status"],seconds=meta["seconds"]))
                samples = trace[cfg["equil"]:]
                obs = estimate(samples,cfg["L"]**3,cfg["T"],cfg["material"])
                # Successive opposite signs need not imply complete sector reversals.
                z = samples[:,3]
                sectors = np.sign(z[np.abs(z)>.5])
                records.append(dict(**job,code=cfg["code"],**obs,
                                    equil_accept=trace[:cfg["equil"],13].mean(),
                                    strong_sign_changes=int(np.count_nonzero(np.diff(sectors)))))
                x = moments(samples)
                by_block = {k:v.reshape(20,-1).mean(axis=1) for k,v in x.items()}
                for i in range(20):
                    blocks.append(dict(seed=cfg["seed"],block=i+1,**{k:v[i] for k,v in by_block.items()}))
    with zipfile.ZipFile(path) as package:
        assert package.testzip() is None
    if extended:
        directory = directory/"extended8"
    write(directory/"segments.csv",metadata)
    write(directory/"moments.csv",blocks)
    write(directory/"runs.csv",records)
    print(stage,len(records),len(metadata),sum(r["L"]**3*(r["equil"]+r["measure"]) for r in records),
          "attempts, ZIP sha256",digest(path))
    return records


def compare_octave(records):
    with (ROOT/"results/M03/D/summary.csv").open() as f:
        old = list(csv.DictReader(f))
    rows = []
    for r in old:
        if r["field"] not in ("e","m","mz","abs_mz"):
            continue
        group = [v for v in records if v["T"]==int(r["T"]) and v["start"]==r["start"] and v["measure"]==5000]
        values = [g[r["field"].replace("abs_mz","abs_z")] for g in group]
        rows.append(dict(T=r["T"],start=r["start"],field=r["field"],octave=r["mean"],
                         octave_se=r["se"],octave_reliable=r["reliable"],
                         numba_mean=np.mean(values),numba_rep_se=np.std(values,ddof=1)/np.sqrt(len(values))))
    write(OUTPUT/"validation/mnal_check.csv",rows)


if __name__=="__main__":
    compare_octave(archive("equilibration"))
    archive("temperature_scan")
    archive("temperature_scan",extended=True)
