"""Use M05 immutable chain driver with an isolated output root."""
import sys, shutil
import campaign as c
from observables import acf, signals
from pilot import load

OUT=c.ROOT/"results/M06"
RAW=OUT/"raw"
if __name__=="__main__":
    c.OUT,c.RAW=OUT,RAW
    name,L,T,case,base,starts=sys.argv[1:]
    eq,n=c.SCHEDULE[int(case)]
    jobs=[dict(L=int(L),T=int(T),start=s,seed=int(base)+i,equil=eq,measure=n)
          for i,s in enumerate(starts.split(","))]
    print("2 CPU, bytes estimate",len(jobs)*(eq+n)*220,"available",shutil.disk_usage(OUT).free,
          "M05 12M/s aggregate seconds",len(jobs)*int(L)**3*(eq+n)/12e6,flush=True)
    c.batch(name,jobs)
    for j in jobs:
        _,x=load(RAW/str(j["seed"]))
        print(j["seed"],"ESS", {k:round(acf(v)[2],1) for k,v in signals(x[eq:]).items()})
