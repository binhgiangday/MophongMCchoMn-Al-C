"""Pre-planned L8 local refinement, independent of M07 coarse observations."""
import json
import pandas as pd
from run9 import spec,OUT,ST
from evidence9 import RESP

p = pd.read_csv(OUT/'exchange_sensitivity/peaks.csv')
p = p[(p.L==8)&(p.step==10)].set_index('model')
w = []
for i,m in enumerate(RESP):
    row = p.loc[m]
    assert row.usable and row.high-row.low>=10
    for j,T in enumerate((int(row.candidate)-5,int(row.candidate)+5)):
        for k in range(3):
            w.append(spec(8,T,m,95000+i*10+j*3+k))
dest = ST/'fine8.json'
if dest.exists():
    assert json.loads(dest.read_text())==w
else:
    dest.write_text(json.dumps(w,indent=2)+'\n')
print('L8 local 5 K check',[(v['model'],v['T']) for v in w[::3]],'attempts',sum(70000*j['L']**3 for j in w))
