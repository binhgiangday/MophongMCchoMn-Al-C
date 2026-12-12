"""Small analytical and structural regression fixtures, no physical campaign."""
import numpy as np
from measure import diagnose, stats, windows, MAT, FIELDS
from inference import estimates, jackknife, bootstrap, METRICS, extrema
from observables import estimate
import pandas as pd

rng = np.random.default_rng(198)
x = rng.normal(size=(3,2000,14))
b = np.array([np.column_stack([stats(y)[k] for k in FIELDS]).reshape(20,100,-1).mean(axis=1) for y in x])
v,s,jk,between,per,si = jackknife(b,8,625)
expected = estimate(x.reshape(-1,14),512,625,MAT)
for k in ["e","m","chi_m","chi_z","chi_abs","Cv","binder","A","C","G"]:
    np.testing.assert_allclose(v[METRICS.index(k)],expected[k],rtol=1e-11)
np.testing.assert_allclose(jk[0],np.linalg.norm(b[:,:,0].std(axis=1,ddof=1)/np.sqrt(20))/3)
assert np.all(s>=between)
constant = np.ones((3,20,len(FIELDS)))
constant[:,:,0] = np.arange(3)[:,None]
boot = bootstrap(constant,8,625,rng)
np.testing.assert_allclose(boot[:,0]*3,np.rint(boot[:,0]*3))
assert boot[:,0].std()>.35
assert (2000,5000) in windows(20000,50000)
assert not diagnose(np.repeat(rng.normal(size=20),500))[0]["ok"]
draws = {(8,t):np.full((100,len(METRICS)),float(t)) for t in (575,600,625)}
data = pd.DataFrame([dict(backend="test",L=L,T=T,start="fm",measure=50000,metric=k,mean=T,status="PASS")
                      for L,T in draws for k in ("m","Cv","chi_m","chi_abs")])
res = extrema(data,draws)
assert res.boundary.all() and (res.status=="INCONCLUSIVE").all()
print("PASS nonlinear normalization, stratified jackknife, hierarchical resampling, windows, slow modes, boundary peaks")

# A nominal step must have no missing internal nodes, including on M04 grids.
for t in (550,575,600,625,650,675,700,615,620,630,635):
    draws[8,t] = np.full((100,len(METRICS)),float(t))
data = pd.DataFrame([dict(backend="test",L=L,T=T,start="fm",measure=50000,metric=k,mean=T,status="PASS")
                     for L,T in draws for k in ("m","Cv","chi_m","chi_abs")])
res = extrema(data,draws)
assert set(res.loc[res.grid=="10K","temperatures"])=={"615,625,635"}
assert set(res.loc[res.grid=="5K","temperatures"])=={"615,620,625,630,635"}
print("PASS local 5 K and 10 K step continuity")
