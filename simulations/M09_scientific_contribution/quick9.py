"""Decision support for remaining budget. Only read complete 12-cell batches."""
import numpy as np
import pandas as pd
from joint import analyze,FIELDS
from reduce9 import ST,KEYS,traces
from measure import stats,diagnose

for model in ['J4lo','J4hi','J5lo','J5hi']:
    if not (ST/f'batches/{model}_12_70000.timing').exists():
        continue
    checks,blocks = [],[]
    for info,x,y in traces(model+'_12'):
        if info['model']!=model or info['L']!=12 or info['measure']!=50000:
            continue
        a=stats(x[-50000:])
        a.update(m4=a['m']**4,**{k+'2':a[k]**2 for k in 'ACG'})
        key = {k:info[k] for k in KEYS+['seed']}
        data = {}
        for k in FIELDS:
            checks.append(dict(**key,field=k,**diagnose(a[k])[0]))
            data[k]=a[k].reshape(20,-1).mean(axis=1)
        for j in range(20):
            blocks.append(dict(**key,block=j,**{k:v[j] for k,v in data.items()}))
    table,_=analyze(pd.DataFrame(blocks),pd.DataFrame(checks))
    print(model,table[table.metric=='chi_m'][['T','mean','se','ess_min','flags','status']].to_string(index=False))
