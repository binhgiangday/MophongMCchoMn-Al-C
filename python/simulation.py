"""Immutable, checksummed segments. Resume validates inputs and the entire prefix."""
import json
import platform
import subprocess
import tempfile
from time import perf_counter
import numpy as np
import numba
from solver import ROOT, COLUMNS, digest, material, lattice, directions, totals, advance


def revision():
    return subprocess.check_output(["git","rev-parse","HEAD"], cwd=ROOT, text=True).strip()


def create(L, start, seed, mat):
    *_, nb,w,signs = lattice(L,mat)
    rng = np.random.default_rng(seed)
    s = np.zeros((L**3,3))
    if start == "random":
        s = directions(rng.random((len(s),2)))
    elif start in ("fm","a-afm","c-afm","g-afm"):
        s[:,2] = 1 if start=="fm" else signs[:,"acg".index(start[0])]
    else:
        raise ValueError("Invalid start")
    return s, totals(s,nb,w,signs,mat["ku"]), (nb,w,signs), rng


def read_segment(path, config, previous):
    metadata = json.loads((path/"meta.json").read_text())
    file = path/"chain.npz"
    if metadata["config"] != config or metadata["previous"] != previous or digest(file)!=metadata["sha256"]:
        raise ValueError(f"Incompatible or corrupt segment: {path}")
    with np.load(file,allow_pickle=False) as data:
        trace = data["trace"]
        if trace.shape != (metadata["steps"],len(COLUMNS)) or not np.isfinite(trace).all():
            raise ValueError("Invalid trace")
        return metadata, trace, data["spins"], data["sums"], json.loads(str(data["rng"]))


def run(folder, cfg, segment=5000, stop=None):
    mat = material()
    if cfg["T"]<=0 or cfg["equil"]<0 or cfg["measure"]<2 or segment<1:
        raise ValueError("Invalid run configuration")
    signature = dict(cfg,material=mat,code=revision(),backend="numba-sequential-pcg64",
                     python=platform.python_version(),numpy=np.__version__,numba=numba.__version__,
                     columns=COLUMNS)
    s,sums,graph,rng = create(cfg["L"],cfg["start"],cfg["seed"],mat)
    folder = folder.resolve()
    folder.mkdir(parents=True,exist_ok=True)
    previous = ""
    completed = 0
    chunks = []
    limit = cfg["equil"]+cfg["measure"]
    if stop is not None:
        if not 0 < stop <= limit:
            raise ValueError("Stop must be a sweep within the run")
        limit = stop
    for path in sorted(folder.glob("part-*")):
        meta,trace,s,sums,state = read_segment(path,signature,previous)
        completed += len(trace)
        if completed != meta["end"] or completed > limit:
            raise ValueError("Invalid segment order")
        rng.bit_generator.state = state
        previous = digest(path/"meta.json")
        chunks.append(trace)
    while completed < limit:
        count = min(segment,limit-completed)
        timer = perf_counter()
        # Bound the proposal buffer independently of segment size.
        trace = np.vstack([advance(s,sums,graph,mat["ku"],cfg["T"]*mat["kB"],rng,min(128,count-i))
                           for i in range(0,count,128)])
        seconds = perf_counter()-timer
        np.testing.assert_allclose(sums,totals(s,*graph,mat["ku"]),rtol=0,atol=1e-8*len(s))
        np.testing.assert_allclose(np.sum(s*s,axis=1),1,atol=1e-12,rtol=0)
        completed += count
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            path = folder / tmp
            file = path/"chain.npz"
            np.savez_compressed(file,trace=trace,spins=s,sums=sums,rng=json.dumps(rng.bit_generator.state))
            meta = dict(config=signature,previous=previous,sha256=digest(file),steps=count,
                        end=completed,seconds=seconds,status="complete" if completed==cfg["equil"]+cfg["measure"] else "partial")
            (path/"meta.json").write_text(json.dumps(meta,indent=2)+"\n")
            previous = digest(path/"meta.json")
            path.rename(folder/f"part-{completed:07d}")
        chunks.append(trace)
    return np.vstack(chunks)
