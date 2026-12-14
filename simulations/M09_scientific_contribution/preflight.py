"""Check archived M08 and current eligibility before any new sampling."""
import numpy as np
import pandas as pd
from solver import ROOT,material
from models7 import parameters
from baseline7 import node_draws
from joint import METRICS

parameters()
folder = ROOT/'results/M08'
p = pd.read_csv(folder/'baseline_completion/peaks.csv')
p = p[p.metric=='chi_m']
assert (p.status=='PASS').all()
np.testing.assert_array_equal(p[['L','candidate','low','high']],[[8,625,620,635],[12,635,615,635],[16,625,620,630],[20,625,625,635]])
g = pd.read_csv(folder/'baseline_completion/grid.csv')
v = g[(g.L==20)&(g.metric=='chi_m')].sort_values('T')
np.testing.assert_allclose(v[['mean','se']],[[.282658,.015911],[.40686,.02575],[.39160,.01376]],atol=5e-6)
b = pd.concat([pd.read_csv(ROOT/f'results/M0{i}/statistics/blocks.csv') for i in [6,7,8]])
rng = np.random.default_rng(707)
draws = {r['T']:d[:,METRICS.index('chi_m')] for _,r in g[g.metric=='m'].iterrows()
         for d in [node_draws(r,b,rng)] if r.L==20}
selected = np.array(sorted(draws))[np.argmax([draws[t] for t in sorted(draws)],axis=0)]
np.testing.assert_array_equal(selected,pd.read_csv(folder/'statistics/bootstrap_nodes.csv')['20'])
assert sum(selected==635)==448
ref = pd.read_csv(ROOT/'data/reference_values.csv')
for name,expected,method in [('Javaid 2025',[600,630,610],'published MC'),('Kim 2022',[685,642,614,590,572],'MFA'),
                             ('Pasko 2013',[592],'experiment VSM'),('Nieves 2017',[660],'ASD'),('Nieves 2017',[653],'experiment cited')]:
    assert list(ref[(ref.source==name)&(ref.property=='Tc')&(ref.reference_type==method)].value.astype(float))==expected
assert float(ref[(ref.source=='Pasko 2013')&(ref.property=='Tp')].value.item())==610
q = pd.read_csv(folder/'theoretical_comparison/derived.csv').iloc[1]
assert round(q.m*material()['mu0']*material()['Ms'],5)==.82294 and q.Javaid_T==.81
gate = pd.read_csv(folder/'exchange_dataset_qualification/gates.csv')
assert list(gate[gate.simulation_eligible].dataset_id)==[material()['dataset']]
print('PASS prior evidence, reconstructed bootstrap upper edge',sum(selected==635),len(selected),np.mean(selected==635))
print(v[['T','mean','se','status']])
print('PASS reference methods, eligibility and fixed-scale 300 K polarization',q.J_T,q.Javaid_T)
