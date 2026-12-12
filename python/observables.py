"""Population moments in meV, K and tesla. Blocks never straddle chains."""
import numpy as np
from scipy.signal import correlate


def signals(trace):
    return dict(e=trace[:,0], m=np.linalg.norm(trace[:,1:4],axis=1),
                mz=trace[:,3], abs_z=abs(trace[:,3]))


def moments(trace):
    x = signals(trace)
    for k in ("e","m","mz"):
        x[k+"2"] = x[k]**2
    x["mz4"] = x["mz"]**4
    for k, i in zip("ACG", (4,7,10)):
        x[k] = np.linalg.norm(trace[:,i:i+3],axis=1)
        x[k+"z"] = trace[:,i+2]
        x[k+"abs"] = abs(trace[:,i+2])
        x[k+"z2"] = trace[:,i+2]**2
        x[k+"2"] = x[k]**2
    x["accept"] = trace[:,13]
    return x


def reduce_moments(x, N, T, mat):
    scale = N/(mat["kB"]*T)
    result = {key:x[key] for key in ("e","m","mz","abs_z","accept")}
    result["polarization_T"] = x["m"]*mat["Ms"]*mat["mu0"]
    result["Cv"] = scale*(x["e2"]-x["e"]**2)/T
    result["chi_z"] = scale*(x["mz2"]-x["mz"]**2)
    result["chi_abs"] = scale*(x["mz2"]-x["abs_z"]**2)
    result["chi_m"] = scale*(x["m2"]-x["m"]**2)
    with np.errstate(invalid="ignore",divide="ignore"):
        result["binder"] = 1-np.divide(x["mz4"],3*x["mz2"]**2)
    for k in "ACG":
        result[k] = x[k]
        result["chi_"+k] = scale*(x[k+"z2"]-x[k+"z"]**2)
        result["chi_abs_"+k] = scale*(x[k+"z2"]-x[k+"abs"]**2)
        result["chi_mag_"+k] = scale*(x[k+"2"]-x[k]**2)
    return result


def estimate(trace, N, T, mat):
    return reduce_moments({k:v.mean() for k,v in moments(trace).items()},N,T,mat)


def acf(x):
    if len(x)<4 or not np.isfinite(x).all() or np.ptp(x)==0:
        return np.full(len(x),np.nan),np.nan,np.nan
    y = x-x.mean()
    cov = correlate(y,y,mode="full",method="fft")[len(x)-1:]
    rho = cov/cov[0]
    pairs = rho[:len(x)//2*2].reshape(-1,2).sum(axis=1)
    stop = np.flatnonzero(pairs<=0)
    if not len(stop):
        return rho,np.nan,np.nan
    tau = max(.5,pairs[:stop[0]].sum()-.5)
    return rho,tau,len(x)/(2*tau)
