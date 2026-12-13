"""Synthetic tests of ratio normalization, roots, endpoints and missing data."""
from evidence import roots
from joint import *
a=np.ones(len(FIELDS))
q=estimates(a,8,625)
assert q[METRICS.index("Qm")]==1
assert abs(q[METRICS.index("binder")]-2/3)<1e-12
assert q[METRICS.index("chi_A")]==0
n,t=roots(np.array([1,2,3]),np.array([[-1,1,2],[1,-1,1],[1,1,1],[-1,0,1]]),[(0,1),(1,2)])
assert list(n)==[1,2,0,1] and t[0]==1.5 and t[-1]==2
assert roots(np.array([1,2]),[-1,1],[])[0][0]==0
print("PASS Qm, U, staggered variance, single, multiple, missing and exact-node roots")
