"""Guard against fitting a bulk intercept to insufficient comparable peaks."""
from run6 import OUT
import pandas as pd
import numpy as np


def report():
    p=pd.read_csv(OUT/"peak_analysis/peaks.csv")
    main=p[(p.grid=="combined")&(p.metric=="chi_m")]
    sizes=main[(main.L>=8)&(main.status=="PASS")].L.tolist()
    if len(sizes)>=4:
        raise ValueError("Four eligible sizes reached. Review scaling eligibility.")
    rows=[]
    for group in (sizes,sizes[1:]):
        for key,nu in [("constant",np.nan),("Ising",.63002),("Heisenberg",.7112)]:
            rows.append(dict(model=key,nu=nu,sizes=",".join(map(str,group)),intercept_K=np.nan,
                             residuals=np.nan,status="NOT RUN",reason="fewer than four comparable bracketed sizes"))
    pd.DataFrame(rows).to_csv(OUT/"scaling/sensitivity.csv",index=False,na_rep="NA")
    evidence=[dict(source="Numba grid",L=r.L,T_K=r.candidate,low=r.low,high=r.high,
                   status=r.status,meaning="finite-size chi_m maximum") for r in main.itertuples()]
    for L in (20,24):
        evidence.append(dict(source="Numba pilot",L=L,status="INCONCLUSIVE",meaning="single temperature"))
    evidence.extend([dict(source="finite-size scaling",status="INCONCLUSIVE",meaning="thermodynamic limit"),
                     dict(source="Nieves 2017",T_K=660,status="published",meaning="ASD simulation"),
                     dict(source="Nieves 2017",T_K=653,status="cited",meaning="experiment")])
    pd.DataFrame(evidence).to_csv(OUT/"finite_size/evidence.csv",index=False,na_rep="NA")
    print("Comparable bracketed sizes",sizes,"No bulk estimate")


if __name__=="__main__":
    report()
