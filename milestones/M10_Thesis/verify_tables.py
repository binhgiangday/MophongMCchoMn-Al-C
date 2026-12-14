"""From repository root: python3 milestones/M10_Thesis/verify_tables.py"""
import csv
import hashlib
import math
from pathlib import Path

def read(name):
    with Path("results/M09",name+".csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def check():
    for m in (8,9):
        lines = Path(f"results/M0{m}/analysis.sha256").read_text().splitlines()
        for line in lines:
            digest,path = line.split(maxsplit=1)
            assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest, path
        print("PASS M0%d manifest %d files" % (m,len(lines)))
    for path in Path('thesis/tables').glob('*.csv'):
        assert path.read_bytes()==(Path("results/M09/tables")/path.name).read_bytes()
    for path in Path('thesis/code').rglob('*.m'):
        root = Path('matlab') if path.parent.name=='matlab' else Path('simulations/M09_scientific_contribution')
        assert path.read_bytes()==(root/path.name).read_bytes()
    print("PASS exact copies of MATLAB listings and M09 tables")
    data=read("baseline_completion/grid")
    for k,t in zip((8,12,16,20),(625,635,625,625)):
        xs=[x for x in data if x["metric"]=="chi_m" and int(x["L"])==k]
        xs.sort(key=lambda x:float(x["T"]))
        i=max(range(len(xs)),key=lambda j:float(xs[j]["mean"]))
        assert int(xs[i]["T"])==t and 0<i<len(xs)-1
        assert all(x["status"]=="PASS" for x in xs[i-1:i+2])
        print("PASS L",k,"grid peak",t,"K")
    pairs=read("backend_comparison/sampling")
    assert len(pairs)==41 and sum(x["status"]=="PASS" for x in pairs)==30
    print("PASS 30/41 supported comparisons, 11 inconclusive")
    for k in (8,12):
        for step in ([5,10] if k==8 else [10]):
            for n in (4,5):
                x=sorted([a for a in read("tables/04_models") if (int(a["L"]),int(a["step"]),int(a["shell"]))==(k,step,n)],key=lambda a:float(a["factor"]))
                lo,mid,hi=[float(r["candidate_K"]) for r in x]
                assert math.isclose((hi-lo)/(0.2*mid),float(x[0]["S"]))
                assert (float(x[0]["high"])<0 if n==4 else float(x[0]["low"])>0)
    print("PASS 6 finite differences and signs of conditional intervals")
    c=read("tables/05_correlations")
    e=read("tables/06_energies")
    assert len(c)==len(e)==62
    assert sum(x[f"C{i}_status"]=="PASS" for x in c for i in range(1,6))==307
    for x,y in zip(c,e):
        assert x["ids"]==y["ids"]
        J=[34.749,20.926,15.089,-7.456,5.225]
        model=x['model']
        if model=="EX04":
            J[4]=0
        if model.startswith("J"):
            J[int(model[1])-1]*=1.1 if model.endswith("hi") else 0.9
        for i,(z,j) in enumerate(zip([4,2,4,8,8],J),1):
            assert abs(-0.5*z*j*float(x[f"C{i}_mean"])-float(y[f"en{i}_mean"]))<1e-8
        assert abs(sum(float(y[f"en{i}_mean"]) for i in range(1,6))+float(y["ea_mean"])-float(y["et_mean"]))<1e-8
    print("PASS arithmetic for 310 class energies and 62 mean energies. Convergence 307/310 correlations.")
    print("Scope: committed summaries, no regeneration of raw chains.")
if __name__=="__main__":
    check()

