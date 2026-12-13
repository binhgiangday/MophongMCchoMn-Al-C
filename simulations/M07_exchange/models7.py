"""Generate isolated model specifications and test all 8 Fourier corners by direct sums."""
from itertools import product
import csv
import json
import numpy as np
import pandas as pd
from solver import ROOT, material, lattice, totals
from base7 import OUT

PARENT = material()
Z = [4,2,4,8,8]
J = np.array(PARENT["J"])


def parameters():
    folder = ROOT/"data/standardized"
    src = json.loads((folder/"nieves2017_material.json").read_text())
    assert [src["lattice"][k]["standard_value"] for k in "abc"] == [2.755,2.755,3.473]
    assert src["magnetic_moments"]["effective_Mn"]["standard_value"] == 2.296
    with (folder/"nieves2017_exchange.csv").open() as f:
        assert [int(r["coordination_number"]) for r in csv.DictReader(f)] == Z
    assert abs(PARENT["ku"]-.248412061)<5e-10 and PARENT["kB"]==.08617333262
    np.testing.assert_array_equal(J,[34.749,20.926,15.089,-7.456,5.225])
    np.testing.assert_allclose(np.cumsum(J*Z),[138.996,180.848,241.204,181.556,223.356],atol=1e-10,rtol=0)
    print("PASS parent",PARENT,"cumulative meV",np.cumsum(J*Z))


def variants():
    for i in range(1,6):
        yield f"EX0{i}",[1]*i+[0]*(5-i),"cutoff" if i<5 else "verified reference"
    for i in [4,5,1,2,3]:
        for v,label in [(.9,"lo"),(1.1,"hi")]:
            f = [1]*5
            f[i-1] = v
            yield f"J{i}{label}",f,"isolated fractional change"
    for name,a,b in [("B05",1,.5),("A125",1.25,1),("A150",1.5,1)]:
        yield name,[1,1,1,a,b],"interplane competition"


def exchange(j,x,y,z):
    return 2*j[0]*(x+y)+2*j[1]*z+4*j[2]*x*y+4*j[3]*(x+y)*z+8*j[4]*x*y*z


def validate():
    parameters()
    specs,rows = {},[]
    for model,f,purpose in variants():
        j = J*f
        spec = dict(parent=PARENT,category="A" if model=="EX05" else "D",purpose=purpose,
                    factors=f,J=j.tolist(),unit="meV",active_coordination=(np.not_equal(f,0)*Z).tolist())
        specs[model] = spec
        xyz,offsets,nb,w,signs = lattice(8,dict(PARENT,J=spec["J"]))
        e = {}
        for q in product([0,1],repeat=3):
            key = "".join(map(str,q))
            lam = exchange(j,*((-1.)**np.array(q)))
            s = np.zeros_like(xyz,dtype=float)
            s[:,2] = (-1.)**(xyz@q)
            direct = totals(s,nb,w,signs,PARENT["ku"])[0]/len(s)
            assert abs(direct+.5*lam+PARENT["ku"])<1e-9
            e[key] = direct
        gap = e["001"]-e["000"]
        assert abs(gap-(2*j[1]+8*j[3]+8*j[4]))<1e-9
        rows.append(dict(model=model,sumJ=Z@j,FM=e["000"],A=e["001"],C=e["110"],G=e["111"],
                         gap=gap,minima="|".join(k for k,v in e.items() if v<min(e.values())+1e-9),
                         **{"e"+k:v for k,v in e.items()}))
    (OUT/"models.json").write_text(json.dumps(specs,indent=2)+"\n")
    table = pd.DataFrame(rows)
    table.to_csv(OUT/"exchange_cutoff/energy.csv",index=False)
    print(table.iloc[:,:8].round(5).to_string(index=False))
    print("thresholds",-(2*J[1]+8*J[4])/(8*J[3]),-(2*J[1]+8*J[3])/(8*J[4]))


if __name__=="__main__":
    validate()
