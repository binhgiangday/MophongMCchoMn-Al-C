"""Translate predeclared flags to a starting schedule or a conditional retest."""
import numpy as np
import pandas as pd
from campaign import OUT


def recommend():
    d = pd.read_csv(OUT/"finite_size/decisions.csv")
    rows = []
    for (L,T,k),g in d[(d.L>=6)&d.metric.isin(["e","m","Cv","chi_m","chi_abs",
                                                       "chi_z","binder","A","C","G"])].groupby(["L","T","metric"]):
        groups = []
        for (eq,n),s in g.groupby(["equil","measure"]):
            groups.append(dict(L=L,T=T,metric=k,backend=s.backend.iat[0],equil=eq,measure=n,
                               starts="/".join(sorted(s.start)),seeds_each=int(s.seeds.min()),
                               passed=int((s.status=="PASS").sum()),tested=len(s),
                               ess_min=s.ess_min.min(),tau_max=s.tau_max.max()))
        row = groups[-1]
        passed = row["passed"]==row["tested"]
        target = 200 if 575<=T<=650 else 100
        # Do not shorten a tested production configuration based on a single estimated tau.
        est = 2*target*row["tau_max"]
        base = max(row["measure"],est)
        if not passed:
            base = max(base,2*row["measure"])
        next_n = int(np.ceil(base/5000)*5000)
        action = "recheck" if passed else "retest_only"
        if L==6:
            action = "M04_baseline_only"
        rows.append(dict(**row,action=action,ess_target=target,trial_measure=next_n,
                         trial_discard=row["equil"],trial_seeds_each=max(3,row["seeds_each"])))
    pd.DataFrame(rows).to_csv(OUT/"finite_size/M06_candidates.csv",index=False,mode="x")
    print(len(rows),"conditional schedule rows")


if __name__=="__main__":
    recommend()
