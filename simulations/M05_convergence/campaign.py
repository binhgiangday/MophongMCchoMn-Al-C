"""Independent chains on Linux, with the unmodified validated M04 segment writer."""
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from unittest.mock import patch
from pathlib import Path
import json
import multiprocessing
import platform
import shutil
import subprocess
import sys
from time import perf_counter as now

import numba
import numpy as np
import simulation
from solver import ROOT, digest, material, evolve, draws
from observables import estimate

OUT = ROOT/"results/M05"
RAW = OUT/"raw"
SCHEDULE = {1:(2000,5000),2:(5000,10000),3:(10000,20000),4:(20000,50000),
            5:(40000,100000),6:(80000,200000)}


def dump(file, data):
    with file.open("x") as stream:
        json.dump(data,stream,indent=2)
        stream.write("\n")


def guard():
    gate = json.loads((ROOT/"results/M04/validation/gates.json").read_text())
    assert gate["status"]=="PASS" and gate["mat"]==material()
    subprocess.run(["git","diff","--exit-code",gate["revision"],"--","python","matlab","data"],
                   cwd=ROOT,check=True)
    assert not subprocess.check_output(["git","status","--porcelain","--","python","matlab","data",
                                       str(Path(__file__).resolve())],cwd=ROOT)
    return dict(revision=simulation.revision(),material=material(),backend="numba-sequential-pcg64",
                python=platform.python_version(),numpy=np.__version__,numba=numba.__version__,
                hashes={str(p.relative_to(ROOT)):digest(p) for p in (ROOT/"python").glob("*.py")})


def compile_kernel():
    mat = material()
    s,sums,graph,rng = simulation.create(8,"fm",0,mat)
    args = (s,sums,*graph,mat["ku"],625*mat["kB"],*draws(rng,1,len(s)),
            np.empty((0,2)),np.empty((0,4)))
    t = now()
    evolve.compile(tuple(map(numba.typeof,args)))
    print("compile_s",now()-t,flush=True)


def timed(fn,times,key):
    def measured(*args,**kwargs):
        t = now()
        result = fn(*args,**kwargs)
        times[key] += now()-t
        return result
    return measured


def worker(task):
    cfg,stop = task
    folder = RAW/str(cfg["seed"])
    times = dict(init=0.,npz_io=0.,sampling=0.)
    t = now()
    with ExitStack() as stack:
        for module,fn,key in [(simulation,"create","init"),(simulation,"advance","sampling"),
                              (np,"savez_compressed","npz_io")]:
            stack.enter_context(patch.object(module,fn,timed(getattr(module,fn),times,key)))
        x = simulation.run(folder,cfg,segment=1000 if cfg["equil"]==2000 else 5000,stop=stop)
    times["checkpoint_other"] = now()-t-sum(times.values())
    t = now()
    if not stop:
        obs = estimate(x[cfg["equil"]:],cfg["L"]**3,cfg["T"],material())
        print(cfg["seed"],cfg["L"],cfg["T"],"m",round(obs["m"],6),flush=True)
    times["analysis"] = now()-t
    return dict(**cfg,**times,status="partial" if stop else "complete")


def batch(name,jobs,stop=None):
    info = guard()
    folder = OUT/"mcs"/name
    folder.mkdir(parents=True,exist_ok=True)
    RAW.mkdir(exist_ok=True,parents=True)
    counts = []
    for cfg in jobs:
        path = RAW/str(cfg["seed"])
        parts = sorted(path.glob("part-*"))
        done = int(parts[-1].name[5:]) if parts else 0
        counts.append(cfg["L"]**3*((stop or cfg["equil"]+cfg["measure"])-done))
    attempts = sum(counts)
    assert 0<=attempts<=2_000_000_000 and min(counts)>=0
    free = shutil.disk_usage(OUT).free
    assert free>sum((j["equil"]+j["measure"])*220 for j in jobs)+500_000_000
    plan = dict(**info,jobs=jobs,stop=stop)
    path = folder/"plan.json"
    if path.exists():
        assert json.loads(path.read_text())==plan
    else:
        dump(path,plan)
    assert not (folder/"timings.json").exists()
    print(name,"attempts",attempts,"estimate_s_at_5M",attempts/5e6,"free",free,flush=True)
    compile_kernel()
    t = now()
    with ProcessPoolExecutor(max_workers=min(2,len(jobs)),mp_context=multiprocessing.get_context("fork")) as pool:
        rows = list(pool.map(worker,[(j,stop) for j in jobs]))
    elapsed = now()-t
    dump(folder/"timings.json",dict(wall=elapsed,attempts=attempts,chains=rows))
    print(name,"wall_s",elapsed,"attempts/s",attempts/elapsed,flush=True)


if __name__=="__main__":
    # name L case seed temperatures starts repeats [stop]
    name,L,case,seed,temps,starts,reps,*cut = sys.argv[1:]
    eq,n = SCHEDULE[int(case)]
    jobs = []
    for T in temps.split(","):
        for start in starts.split(","):
            for rep in range(int(reps)):
                jobs.append(dict(L=int(L),T=int(T),start=start,seed=int(seed)+len(jobs),equil=eq,measure=n))
    batch(name,jobs,int(cut[0]) if cut else None)
