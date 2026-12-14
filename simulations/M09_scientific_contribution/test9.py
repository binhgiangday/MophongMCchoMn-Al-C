"""Offline tests on the committed numerical evidence, without starting a simulation."""
import numpy as np
import pandas as pd
from tables9 import TAB, ST, BASE, SENS, OUT, MAG, MODELS, ZARR, P
from reduce9 import C, E, LIN, FIELDS, BACK
from solver import material

assert P==material()
c=pd.read_csv(ST/'chains.csv')
b=pd.read_csv(ST/'blocks.csv')
d=pd.read_csv(ST/'checks.csv')
t=pd.read_csv(ST/'decisions.csv')
assert len(c)==c.seed.nunique()==188 and set(c.seed).isdisjoint([94011,94012,94013])
assert ((c.equil+c.measure)*c.L**3==c.attempts).all() and c.attempts.sum()==14388608000
assert len(b)==3760 and b.groupby('seed').block.apply(list).apply(lambda v:v==list(range(20))).all()
assert not d.duplicated(['seed','field']).any() and len(d)==len(c)*(len(FIELDS)+len(LIN))
assert set(d.field)==set(FIELDS+LIN) and not set(FIELDS)&set(LIN)
np.testing.assert_allclose(b.groupby('seed')[FIELDS+LIN].mean(),c.set_index('seed').sort_index()[FIELDS+LIN],atol=1e-10)
for model,g in b.groupby('model'):
    np.testing.assert_allclose(-g[C].values*ZARR*MODELS[model]['J']/2,g[E],atol=1e-11)
np.testing.assert_allclose(b[E].sum(axis=1)+b.ea,b.et,atol=1e-8,rtol=0)
np.testing.assert_allclose(b.corr4-b.corr5,b.C4minus5,atol=1e-12)
assert (b[b.model=='EX04'].en5==0).all()
assert c[['max_H_error','max_ex_error']].max().max()<1e-8
for k in ['numba','reference']:
    a=np.loadtxt(BACK/(k+'.csv'),delimiter=',')
    np.testing.assert_allclose(a[:4,12:16],216*np.eye(4),atol=1e-9)
    np.testing.assert_allclose(a[0,5:10],[-69.498,-20.926,-30.178,29.824,-20.9],atol=1e-10)
np.testing.assert_allclose(a,np.loadtxt(BACK/'numba.csv',delimiter=','),atol=1e-8,rtol=0)
assert pd.read_csv(BACK/'sampling.csv').status.value_counts().to_dict()==dict(PASS=30,INCONCLUSIVE=11)
assert t.status.value_counts().to_dict()==dict(PASS=2276,INCONCLUSIVE=266)
print('PASS 188 chains, backend records, all moment blocks, decomposition and screens')
for r in t[t.metric=='chi_m'].itertuples():
    g=b[b.seed.isin(map(int,r.ids.split(',')))]
    np.testing.assert_allclose(r.mean,r.L**3*(g.m2.mean()-g.m.mean()**2)/(P['kB']*r.T),atol=1e-10)
sel=pd.read_csv(BASE/'bootstrap.csv')['20']
assert (sel==635).sum()==448 and (sel==625).sum()==1052
p=pd.read_csv(SENS/'peaks.csv')
v=pd.read_csv(SENS/'bootstrap.csv')
grid=pd.read_csv(SENS/'grid.csv')
for r in p.itertuples():
    nodes=list(map(int,r.nodes.split(',')))
    g=grid[(grid.L==r.L)&(grid.model==r.model)&(grid.metric=='chi_m')].set_index('T').loc[nodes]
    assert g['mean'].idxmax()==r.candidate and r.usable and r.order_z_min>4
    assert g.loc[[r.left,r.candidate,r.right]].status.eq('PASS').all()
    draws=v[f'{r.L}_{r.model}_{r.step}']
    assert len(draws)==1500 and set(draws)<=set(nodes)
    assert list(np.quantile(draws,[.025,.975],method='nearest'))==[r.low,r.high]
for r in pd.read_csv(SENS/'response.csv').itertuples():
    w=p[(p.L==r.L)&(p.step==r.step)].set_index('model')
    names=[f'J{r.shell}lo','EX05',f'J{r.shell}hi']
    lo,mid,hi=w.loc[names].candidate
    assert abs(r.S-5*(hi-lo)/mid)<1e-12 and r.grid_lo<r.S<r.grid_hi
    lo,mid,hi=[v[f'{r.L}_{name}_{r.step}'] for name in names]
    np.testing.assert_allclose(np.quantile(5*(hi-lo)/mid,[.025,.975]),[r.low,r.high])
assert pd.read_csv(SENS/'contrasts.csv').status.eq('INCONCLUSIVE').all()
assert pd.read_csv(SENS/'response_before_S5.csv').status.eq('INCONCLUSIVE').sum()==1
assert pd.read_csv(TAB/'06_energies.csv').numerical.eq('PASS').all()
gaps=pd.read_csv(MAG/'gaps.csv').set_index('model')
np.testing.assert_allclose(gaps.loc[['EX04','EX05']].gap_meV_spin,[-17.796,24.004])
for ext in ['png','svg']:
    assert sorted(int(x.name[:2]) for x in (OUT/'figures').glob('*.'+ext))==list(range(1,21))
print('PASS chi_m, 1500 peak draws, response gates and intervals, gaps and 20 figure pairs')
