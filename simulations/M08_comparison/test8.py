"""Offline M08 consistency checks. Does not need raw archives or articles."""
import json
import numpy as np
import pandas as pd
from solver import ROOT,material,digest
from compare8 import OUT,THEORY,REF
from qualify8 import COLUMNS

base = OUT/"baseline_completion"
stat = OUT/"statistics"
p = json.loads((base/"plan.json").read_text())
assert p["material"]==material() and all(digest(ROOT/k)==v for k,v in p["hashes"].items())
runs = pd.read_csv(stat/"chains.csv")
assert list(runs.seed)==[81001,81002,81003] and runs.attempts.sum()==6720000000
assert (runs.attempts==(runs.equil+runs.measure)*runs.L**3).all()
assert len(pd.read_csv(stat/"manifest.csv"))==336
b = pd.read_csv(stat/"blocks.csv")
assert (b.groupby("seed").size()==20).all()
dec = pd.read_csv(base/"decisions.csv").set_index("metric")
np.testing.assert_allclose(dec.loc["chi_m","mean"],8000*(b.m2.mean()-b.m.mean()**2)/(615*material()["kB"]))
np.testing.assert_allclose(dec.loc["Qm","mean"],b.m4.mean()/b.m2.mean()**2)
g = pd.read_csv(base/"grid.csv")
assert not g.duplicated(["L","T","metric"]).any()
assert set(g.loc[(g.L==20)&(g["T"]==615),"ids"])=={"81001,81002,81003"}
pk = pd.read_csv(base/"peaks.csv")
f = pd.read_csv(base/"fits.csv")
assert ((f.status=="exploratory").all())==((pk[pk.metric=="chi_m"].status=="PASS").sum()>=4)
assert pd.read_csv(stat/"bootstrap_nodes.csv").shape==(1500,4)
cross = pd.read_csv(base/"crossings.csv")
assert (cross.unique+cross.missing+cross.multiple==1500).all()
ref = pd.read_csv(REF)
assert ref.limitations.notna().all() and ref.page.notna().all()
assert len(ref[(ref.source_location=="Table 1")&(ref.dataset_id=="javaid2025_tc")])==21
assert list(ref[(ref.source=="Kim 2022")&(ref.property=="Tc")].value.astype(float))==[685,642,614,590,572]
comp = pd.read_csv(THEORY/"composition.csv")
for element in ["Mn","Al","C"]:
    np.testing.assert_allclose(comp[element+"_at_pct"],comp[element]*100/comp.total)
s = pd.read_csv(ROOT/"data/digitized/javaid_S2.csv")
assert s.pair_id.isna().all() and s.multiplicity.isna().all()
np.testing.assert_allclose(s.J_meV,(s.py-s.tick_y0)*s.J1tick_meV/(s.tick_y1-s.tick_y0),atol=6e-6)
assert list(s.groupby("panel",sort=False).size())==[3,6,10]
t = pd.read_csv(ROOT/"data/digitized/pasko_F4.csv")
assert len(t)==315 and (t[t.panel=="main"].groupby("branch").size()==118).all()
gate = pd.read_csv(OUT/"exchange_dataset_qualification/gates.csv")
assert gate.simulation_eligible.equals(gate[COLUMNS].eq("V").all(axis=1))
for table in (gate,pd.read_csv(ROOT/"data/source_registry.csv")):
    assert list(table[table.simulation_eligible].dataset_id)==["nieves2017_tau_mnal"]
a = pd.read_csv(THEORY/"derived.csv")
np.testing.assert_allclose(a.J_T,material()["mu0"]*a.M_Am)
np.testing.assert_allclose(a.ideal_BH_Jm3,material()["mu0"]*a.M_Am**2/4)
for ext in ["png","svg"]:
    files = sorted((OUT/"figures").glob("*."+ext))
    assert [int(fp.name[:2]) for fp in files]==list(range(1,14))
    assert all(fp.stat().st_size>1000 for fp in files)
print("PASS M08 trajectory summaries, gates, reported numbers, calibrations, SI scales and 13 figure pairs")
