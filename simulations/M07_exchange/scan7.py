"""Independent category D jobs, with immutable M04 checkpoints and EX01 layer snapshots."""
import json
import multiprocessing
import shutil
import sys
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter
from unittest.mock import patch

import numpy as np
import campaign as c
import simulation
from base7 import OUT, RAW
from models7 import PARENT
from solver import advance, digest


def sampler(job):
    begin = perf_counter()
    folder = RAW/str(job["seed"])
    spec = json.loads((OUT/"models.json").read_text())[job["model"]]
    assert spec["parent"] == PARENT
    mat = dict(PARENT,J=spec["J"],model=job["model"],category=spec["category"])
    L = job["L"]
    layers = []

    def observe(s,sums,graph,ku,thermal,rng,sweeps):
        # Split exactly the same PCG draws into single sweeps. Sites use x-fast order.
        trace = []
        for _ in range(sweeps):
            trace.append(advance(s,sums,graph,ku,thermal,rng,1))
            layers.append(np.linalg.norm(s.reshape(L,L*L,3).mean(axis=1),axis=1))
        if len(layers)==5000:
            end = 5000*(len(list(folder.glob("part-*")))+1)
            np.save(folder/f"layers-{end:07d}.npy",np.array(layers))
            layers.clear()
        return np.vstack(trace)

    step = observe if job["model"]=="EX01" else advance
    with patch.object(simulation,"material",return_value=mat), patch.object(simulation,"advance",step):
        x = simulation.run(folder,job,segment=5000)
    assert not layers
    return dict(**job,seconds=perf_counter()-begin,mean_m=float(np.linalg.norm(x[job["equil"]:,1:4],axis=1).mean()))


def batch(name,jobs,rate):
    folder = OUT/"mcs"/name
    folder.mkdir(exist_ok=True,parents=True)
    if (folder/"timings.json").exists():
        assert json.loads((folder/"plan.json").read_text())["jobs"]==jobs
        return
    plan = dict(**c.guard(),jobs=jobs,models_sha=digest(OUT/"models.json"))
    target = folder/"plan.json"
    if target.exists():
        assert json.loads(target.read_text())==plan
    else:
        assert all(not (RAW/str(j["seed"])).exists() for j in jobs)
        c.dump(target,plan)
    size = sum((j["equil"]+j["measure"])*300 for j in jobs)
    free = shutil.disk_usage(OUT).free
    attempts = sum((j["equil"]+j["measure"])*j["L"]**3 for j in jobs)
    assert free>size+500_000_000 and attempts<=2_000_000_000
    print(name,"attempts",attempts,"forecast_s",attempts/rate,"bytes",size,"free",free,flush=True)
    c.compile_kernel()
    t = perf_counter()
    with ProcessPoolExecutor(max_workers=2,mp_context=multiprocessing.get_context("fork")) as pool:
        rows = list(pool.map(sampler,jobs))
    wall = perf_counter()-t
    c.dump(folder/"timings.json",dict(wall=wall,attempts=attempts,chains=rows))
    print(name,"wall",wall,"rate",attempts/wall,flush=True)


def launch(name,base,rate,groups):
    jobs = []
    for model,L,schedule,start,temps in groups:
        eq,n = c.SCHEDULE[schedule]
        for T in temps:
            for _ in range(3):
                jobs.append(dict(model=model,L=L,T=T,start=start,seed=base+len(jobs),equil=eq,measure=n))
    batch(name,jobs,rate)


if __name__=="__main__":
    launch(*json.loads(sys.argv[1]))
