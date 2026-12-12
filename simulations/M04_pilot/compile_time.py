"""Compile the exact float64/int64 kernel signature without executing a sweep."""
from time import perf_counter
from numba import typeof
import numpy as np
from solver import evolve, material, draws
from simulation import create

mat = material()
s, sums, graph, rng = create(6, "fm", 4599, mat)
args = (s, sums, *graph, mat["ku"], 650*mat["kB"], *draws(rng,1,len(s)),
        np.empty((0,2)), np.empty((0,4)))
signature = tuple(map(typeof,args))
start = perf_counter()
evolve.compile(signature)
print("Numba compilation only (s)",perf_counter()-start)
