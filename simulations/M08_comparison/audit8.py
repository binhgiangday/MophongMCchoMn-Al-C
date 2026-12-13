"""Read-only preflight of previous archives and primary M07 findings."""
import hashlib
import re
import pandas as pd
from solver import ROOT
from models7 import parameters

parameters()
m4 = ROOT/"results/M04"
for name,h in re.findall(r'\| (\w+\.zip) [^\n]+?([0-9a-f]{64})',(m4/"README.md").read_text()):
    with (m4/name).open("rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==h
    print("PASS",name,h)
m7 = ROOT/"results/M07"
chains = pd.read_csv(m7/"statistics/chains.csv")
assert len(chains)==chains.seed.nunique()==627 and chains.attempts.sum()==19958016000
p = pd.read_csv(m7/"baseline_completion/peaks.csv")
g = p[p.metric=="chi_m"]
assert list(g.L)==[8,12,16,20] and list(g.candidate)==[625,635,625,625]
assert list(g.status)==["PASS"]*3+["INCONCLUSIVE"]
c = pd.read_csv(m7/"baseline_completion/confirm.csv")
assert c.loc[(c.L==20)&(c["T"]==615)&(c.metric=="chi_m"),"flags"].item()=="drift"
q = pd.read_csv(m7/"baseline_completion/crossings.csv")
v = q[q.status=="provisional"]
assert len(v)==1 and v.L.item()==16 and v.other.item()==20 and v.metric.item()=="Qm"
assert round(v.candidate.item(),2)==627.22
s = pd.read_csv(m7/"sensitivity/confirmation.csv").set_index("model")
assert list(s.loc[["J4lo","J4hi","J5lo","J5hi"],"candidate"])==[650,600,600,650]
print("PASS M07 totals, peaks, drift, provisional crossing and hypothetical responses")
