"""Cross-check the M05 bridge and independent schedules without resampling chains twice."""
import json
import numpy as np
import pandas as pd
from run6 import OUT
from solver import ROOT,digest
from joint import difference


def audit():
    stats=OUT/"statistics"
    chains=pd.read_csv(stats/"chains.csv")
    blocks=pd.read_csv(stats/"blocks.csv")
    assert set(chains.seed)==set(blocks.seed) and (blocks.groupby("seed").size()==20).all()
    assert not blocks.duplicated(["seed","block"]).any()
    table=pd.read_csv(OUT/"critical_scan/decisions.csv")
    prior=pd.read_csv(ROOT/"results/M05/finite_size/decisions.csv")
    keys=["L","T","start","equil","measure","metric"]
    a=table[table.backend.str.startswith("Numba-M")]
    joined=a.merge(prior[prior.L>=6],on=keys,suffixes=("_new","_old"),validate="one_to_one")
    assert len(joined)==17*len(a.drop_duplicates(keys[:-1]))
    for col in ["mean","se","ess_min"]:
        np.testing.assert_allclose(joined[col+"_new"],joined[col+"_old"],rtol=1e-7,atol=1e-10)
    assert (joined.status_new==joined.status_old).all()
    print("PASS prior means, SEs, ESS and status",len(joined))
    for plan in (OUT/"mcs").glob("*/plan.json"):
        meta=json.loads(plan.read_text())
        assert all(digest(ROOT/key)==v for key,v in meta["hashes"].items())
    assert len(chains)==chains.seed.nunique()
    print("PASS plans, solver integrity and block identities")
    base=table[(table["T"]==625)&(table.start=="fm")&(table.measure==50000)]
    extended=table[(table["T"]==625)&(table.measure==100000)&(table.start.isin(["fm","mixed"]))]
    delta=base.merge(extended,on=["L","T","metric"],suffixes=("_S4","_S5"),validate="one_to_one")
    delta["z"]=difference(delta.mean_S4,delta.se_S4,delta.mean_S5,delta.se_S5)
    delta["delta"]=delta.mean_S5-delta.mean_S4
    delta["screen"]=np.where((delta.z<=4)&(delta.delta.abs()<=delta.tolerance_S4)&
                             (delta.status_S4=="PASS")&(delta.status_S5=="PASS"),"PASS","INCONCLUSIVE")
    delta[["L","T","metric","backend_S4","backend_S5","mean_S4","se_S4","mean_S5","se_S5",
           "status_S4","status_S5","delta","z","screen"]].to_csv(stats/"confirmation.csv",index=False)
    print(delta[delta.metric.isin(["m","chi_m","Qm","binder"])][["L","metric","delta","z","screen"]])


if __name__=="__main__":
    audit()
