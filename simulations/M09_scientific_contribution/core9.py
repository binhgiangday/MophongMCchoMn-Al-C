"""M09 direct measurements. No changes to the random-site Metropolis kernel."""
import json
import numpy as np
from numba import njit
from solver import ROOT,material,lattice,evolve,totals
from simulation import create
from models7 import variants,parameters,exchange,Z

OUT = ROOT/'results/M09'
P = material()
STRIDE = 25
MODELS = {k:dict(P,J=(np.array(P['J'])*f).tolist(),model=k,category='A' if k=='EX05' else 'D')
          for k,f,_ in variants() if k in ['EX05','EX04','J4lo','J4hi','J5lo','J5hi']}
ZARR = np.array(Z)


@njit
def shells(s,nb,w,ku,z):
    # Geometric shells survive even if a coupling is explicitly switched off.
    c = np.zeros(5)
    h = a = 0.
    for i in range(len(s)):
        k = 0
        for n in range(5):
            for _ in range(z[n]):
                j = nb[i,k]
                dot = s[i,0]*s[j,0]+s[i,1]*s[j,1]+s[i,2]*s[j,2]
                c[n] += dot
                h += w[k]*dot
                k += 1
        a += s[i,2]**2
    return c/(len(s)*z),-ku*a/len(s),-.5*h/len(s)


def spectrum(s,xyz,q,L):
    turns = q*L/(2*np.pi)
    if not np.allclose(turns,np.rint(turns),atol=1e-11,rtol=0):
        raise ValueError('incompatible q')
    return np.sum(np.abs(np.exp(1j*q@xyz.T)@s)**2,axis=1)/len(s)


@njit
def prepare(u,N):
    # Four independent PCG64 uniforms per attempt, same geometry as solver.draws.
    sites = np.empty(len(u),np.int64)
    proposal = np.empty((len(u),3))
    uniforms = np.empty(len(u))
    for k in range(len(u)):
        sites[k] = int(N*u[k,0])
        z = 2*u[k,1]-1
        phi = 2*np.pi*u[k,2]
        r = np.sqrt(1-z*z)
        proposal[k,0] = r*np.cos(phi)
        proposal[k,1] = r*np.sin(phi)
        proposal[k,2] = z
        uniforms[k] = u[k,3]
    return sites,proposal,uniforms


def chunk(s,sums,graph,rng,mat,L,T,count):
    """One row/sweep for standard observables and one direct sample/25 sweeps."""
    assert count%STRIDE==0
    nb,w,signs = graph
    x = np.empty((count,14))
    y = np.empty((count//STRIDE,9))
    audit = np.empty((0,2))
    for j in range(len(y)):
        inputs = prepare(rng.random((STRIDE*len(s),4)),len(s))
        x[j*STRIDE:(j+1)*STRIDE] = evolve(s,sums,nb,w,signs,mat['ku'],mat['kB']*T,*inputs,audit,np.empty((0,4)))
        c,ea,h = shells(s,nb,w,mat['ku'],ZARR)
        y[j,:5] = c
        y[j,5:8] = ea,h,sums[0]/len(s)
        # The second axial DFT harmonic has period six at L=12, four at L=8.
        planes = s.reshape(L,L*L,3).sum(axis=1)
        y[j,8] = np.sum(np.abs(np.fft.rfft(planes,axis=0)[2])**2)/len(s)
    err = np.abs(y[:,:5]@(-.5*ZARR*mat['J'])-y[:,6])
    de = np.abs(y[:,6]+y[:,5]-y[:,7])
    assert np.max(err)<1e-8 and np.max(de)<1e-8 and np.max(np.abs(y[:,:5]))<=1+1e-11
    np.testing.assert_allclose(sums,totals(s,*graph,mat['ku']),atol=1e-8*len(s),rtol=0)
    assert np.max(np.abs((s*s).sum(axis=1)-1))<1e-11
    return x,y


def check():
    from solver import draws
    parameters()
    spec = json.loads((ROOT/'results/M07/models.json').read_text())
    for key,mat in MODELS.items():
        assert mat['J']==spec[key]['J'] and spec[key]['parent']==P
    path = OUT/'backend_comparison'
    spins = np.loadtxt(path/'spins.csv',delimiter=',').reshape(5,216,3)
    ref = np.loadtxt(path/'reference.csv',delimiter=',')
    q = np.pi*np.array([[0,0,0],[0,0,1],[1,1,0],[1,1,1],[0,0,1/3]])
    expected = [[1]*5,[1,-1,1,-1,-1],[-1,1,1,-1,1],[-1,-1,1,1,-1]]
    rows = []
    for model,mat in MODELS.items():
        xyz,off,nb,w,sign = lattice(6,mat)
        assert len(off)==ZARR.sum()
        jq = np.cos(q@off.T)@w
        np.testing.assert_allclose(jq,exchange(mat['J'],*np.cos(q).T),atol=1e-10,rtol=0)
        for i,s in enumerate(spins):
            c,a,h = shells(s,nb,w,mat['ku'],ZARR)
            en = -.5*ZARR*mat['J']*c
            assert abs(en.sum()-h)<1e-8 and abs(h+a-totals(s,nb,w,sign,mat['ku'])[0]/len(s))<1e-8
            if i<4:
                np.testing.assert_allclose(c,expected[i],atol=1e-11,rtol=0)
            if model=='EX05':
                rows.append(np.r_[c,en,a,h+a,spectrum(s,xyz,q,6),jq])
    np.testing.assert_allclose(rows[0][5:10],[-69.498,-20.926,-30.178,29.824,-20.900],atol=1e-10,rtol=0)
    assert abs(rows[0][11]+111.926412061)<1e-8
    np.testing.assert_allclose(np.array(rows)[:,:5],ref[:,:5],atol=1e-11,rtol=0)
    np.testing.assert_allclose(rows,ref,atol=1e-8,rtol=0)
    np.savetxt(path/'numba.csv',rows,delimiter=',')
    print('PASS Octave vs Numba max abs',np.max(abs(ref-rows)), 'FM',rows[0][:12])
    for n in [64,1728,8000]:
        a = prepare(np.random.default_rng(n).random((25*n,4)),n)
        b = draws(np.random.default_rng(n),25,n)
        for p,r in zip(a,b):
            np.testing.assert_allclose(p,r,atol=2e-15,rtol=0)
    print('PASS production inputs, vector harmonics, geometric EX04 shell and six models')


if __name__=='__main__':
    check()
