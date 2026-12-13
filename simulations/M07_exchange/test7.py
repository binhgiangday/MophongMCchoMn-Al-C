"""Synthetic algebra and replay tests. Run after model validation."""
import tempfile
from pathlib import Path
import numpy as np
import pandas as pd
import scan7
from baseline7 import peak
from solver import material, advance
from simulation import create
from pilot import load

g = pd.DataFrame(dict(T=[10,20,30],mean=[0,1,0],status=["PASS"]*3))
v = {10:[0,0],20:[1,1],30:[0,2]}
assert peak(g,v)[0]["status"]=="PASS" and peak(g,v)[0]["edge"]==.5
g.loc[0,"status"]="INCONCLUSIVE"
assert peak(g,v)[0]["status"]=="INCONCLUSIVE"
with tempfile.TemporaryDirectory() as temp:
    scan7.RAW = Path(temp)
    job = dict(model="EX01",L=4,T=400,start="fm",equil=0,measure=5000,seed=0)
    scan7.sampler(job)
    p = Path(temp)/"0"
    cfg,x = load(p)
    mat = cfg["material"]
    s,sums,graph,rng = create(4,"fm",0,mat)
    y = advance(s,sums,graph,mat["ku"],400*mat["kB"],rng,5000)
    np.testing.assert_array_equal(x,y)
    np.testing.assert_allclose(np.load(p/"layers-0005000.npy")[-1],
                               np.linalg.norm(s.reshape(4,16,3).mean(axis=1),axis=1))
    scan7.sampler(job)
    np.testing.assert_array_equal(load(p)[1],x)
print("PASS EX01 320000 replayed proposals, layer index, resume, peak gates")
