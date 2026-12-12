import csv
import json
from time import perf_counter
import numpy as np
from solver import OUTPUT, material, advance
from simulation import create, revision
from observables import estimate


def benchmark():
    folder = OUTPUT/"performance"
    assert json.loads((OUTPUT/"validation/gates.json").read_text())["status"]=="PASS"
    seed = 4500
    with (folder/"numba.csv").open("x",newline="") as f:
        writer = csv.writer(f,lineterminator="\n")
        writer.writerow("kernel L seed init jit sampling analysis io rate".split())
        for L in [6,8,12,16]:
            for rep in range(2):
                seed += 1
                timer = perf_counter()
                mat = material()
                s,sums,graph,rng = create(L,"fm",seed,mat)
                init = perf_counter()-timer
                thermal = mat["kB"]*650
                jit = 0
                if seed==4501:
                    # Discard one first call, including compilation and a single warm-up sweep.
                    timer = perf_counter()
                    advance(s.copy(),sums.copy(),graph,mat["ku"],thermal,np.random.default_rng(4599),1)
                    jit = perf_counter()-timer
                timer = perf_counter()
                trace = advance(s,sums,graph,mat["ku"],thermal,rng,8)
                sampling = perf_counter()-timer
                timer = perf_counter()
                obs = estimate(trace,L**3,650,mat)
                analysis = perf_counter()-timer
                record = dict(kernel="numba",T=650,L=L,seed=seed,dataset=mat["dataset"],
                              revision=revision(),e=obs["e"],trace=trace.tolist())
                timer = perf_counter()
                with (folder/f"numba{seed}.json").open("x") as stream:
                    json.dump(record,stream)
                io = perf_counter()-timer
                writer.writerow(["numba",L,seed,init,jit,sampling,analysis,io,8*L**3/sampling])


if __name__=="__main__":
    benchmark()
