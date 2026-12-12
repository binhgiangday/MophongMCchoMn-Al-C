"""Trace diagnostics. All lags and block lengths are in recorded sweeps."""
import numpy as np
from scipy.stats import t


def correlation(x):
    """Biased normalized ACF and initial-positive-pair estimate of tau."""
    x = np.asarray(x, dtype=float)
    if x.size < 4 or not np.isfinite(x).all() or np.ptp(x) == 0:
        return np.full(x.size, np.nan), np.nan, np.nan
    centered = x - x.mean()
    cov = np.correlate(centered, centered, mode="full")[x.size - 1:]
    acf = cov / cov[0]
    total = 0.
    for lag in range(0, x.size - 1, 2):
        pair = acf[lag] + acf[lag + 1]
        if pair <= 0:
            break
        total += pair
    else:
        return acf, np.nan, np.nan
    tau = max(.5, total - .5)
    return acf, tau, x.size / (2 * tau)


def blocks(x, size):
    x = np.asarray(x)
    if size < 1 or len(x) % size:
        raise ValueError("Require full blocks")
    return x.reshape(-1, size)


def interval(chains, size=100):
    """Pool blocks, never crossing a chain boundary."""
    means = np.concatenate([blocks(x, size).mean(axis=1) for x in chains])
    taus = np.array([correlation(x)[1] for x in chains])
    n = len(means)
    se = means.std(ddof=1) / np.sqrt(n) if n >= 2 and np.ptp(means) else np.nan
    avg = means.mean()
    half = se * t.ppf(.975, n-1)
    family = se * t.ppf(1-.025/12, n-1)
    return dict(mean=avg, se=se, lo=avg-half, hi=avg+half,
                simultaneous_half=family, blocks=n, max_tau=taus.max())


def jackknife(x, size, statistic):
    """Delete one full time block per replicate."""
    data = blocks(x, size)
    n = len(data)
    if n < 3 or not np.ptp(data):
        return np.nan
    values = [statistic(np.delete(data, j, axis=0).ravel()) for j in range(n)]
    return np.sqrt(n-1)*np.std(values)


def compare(a, b):
    """Difference and combined standard error of independent means."""
    return a["mean"]-b["mean"], np.hypot(a["se"], b["se"])


if __name__ == "__main__":
    rng = np.random.default_rng(170)
    iid = rng.normal(size=10000)
    assert abs(correlation(iid)[1]-.5) < .1
    ar = np.zeros_like(iid)
    for i in range(1,len(ar)):
        ar[i] = .7*ar[i-1]+iid[i]
    assert abs(correlation(ar)[1]-(1+.7)/(2*(1-.7))) < .65
    for x in (np.ones(100), [1,2]):
        assert np.isnan(correlation(x)[1])
    assert np.isnan(interval([np.ones(100)])["se"])
    assert np.isclose(jackknife(np.arange(6),2,np.mean),2/np.sqrt(3))
    assert np.isclose(jackknife(np.arange(6),2,np.var),2.)
    assert compare(dict(mean=4,se=3),dict(mean=1,se=4)) == (3,5)
    print("PASS: synthetic IID, AR(1), constants, short traces, block means, nonlinear jackknife and independent differences")
