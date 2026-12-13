"""Joint moment propagation with chain-aware uncertainty and stability checks."""
from itertools import combinations
import numpy as np
import pandas as pd
from measure import OUT, MAT, IDS, FIELDS

DEPS = {k:[k] for k in FIELDS}
DEPS.update(Cv=["e","e2"],chi_m=["m","m2"],chi_abs=["abs_z","mz2"],
            chi_z=["mz","abs_z","mz2"],binder=["mz","abs_z","mz2","mz4"])
METRICS = list(DEPS)


def estimates(arr,L,T):
    x = dict(zip(FIELDS,np.moveaxis(arr,-1,0)))
    f = L**3/(MAT["kB"]*T)
    x.update(Cv=f*(x["e2"]-x["e"]**2)/T,chi_m=f*(x["m2"]-x["m"]**2),
             chi_z=f*(x["mz2"]-x["mz"]**2),chi_abs=f*(x["mz2"]-x["abs_z"]**2),
             binder=1-x["mz4"]/(3*x["mz2"]**2))
    return np.stack([x[key] for key in METRICS],axis=-1)


def tolerance(k,v):
    if k=="e":
        return .5
    if k=="e2":
        return max(1.,np.sqrt(v))
    if k in ("m","A","C","G"):
        return .015
    if k=="binder":
        return .06
    if k in ("Cv","chi_z","chi_abs","chi_m"):
        return max(.005,.15*abs(v))
    return .03


def jackknife(b,L,T):
    # b has independent seeds, blocks, moments. Keep seed weights equal after deletion.
    k,n,_ = b.shape
    chain_mu = b.mean(axis=1)
    mu = chain_mu.mean(axis=0)
    per = estimates(chain_mu,L,T)
    deleted = chain_mu[:,None,:]+(chain_mu[:,None,:]-b)/(n-1)
    pseudo = estimates(deleted,L,T)
    se_i = pseudo.std(axis=1)*np.sqrt(n-1)
    joint = estimates(mu+(deleted-chain_mu[:,None,:])/k,L,T)
    jk = np.sqrt((n-1)*joint.var(axis=1).sum(axis=0))
    between = per.std(axis=0,ddof=1)/np.sqrt(k)
    return estimates(mu,L,T),np.maximum(jk,between),jk,between,per,se_i


def bootstrap(b,L,T,rng,count=1500):
    k,n,_ = b.shape
    seed_idx = rng.integers(k,size=(count,k,1))
    block_idx = rng.integers(n,size=(count,k,n))
    return estimates(b[seed_idx,block_idx].mean(axis=(1,2)),L,T)


def difference(x,sx,y,sy):
    return abs(x-y)/np.hypot(sx,sy)


def analyze(blocks,diag):
    results = []
    draws = {}
    rng = np.random.default_rng(5052026)
    for group,g in blocks.groupby(IDS):
        info = dict(zip(IDS,group))
        engine,L,T,start,eq,n = group
        seeds = sorted(g.seed.unique())
        assert len(g)==20*len(seeds)
        b = g.sort_values(["seed","block"])[FIELDS].to_numpy().reshape(len(seeds),20,-1)
        d = diag[diag.seed.isin(seeds)]
        val,se,jk,between,per,si = jackknife(b,L,T)
        short,ss,*_ = jackknife(b[:,:10],L,T)
        boot = bootstrap(b,L,T,rng)
        if start=="fm" and L>=6 and 550<=T<=700 and n<=50000:
            assert (L,T) not in draws
            draws[L,T] = boot
        lo,hi = np.quantile(boot,[.025,.975],axis=0)
        for i,k in enumerate(METRICS):
            dep = d[d.field.isin(DEPS[k])]
            assert len(dep)==len(seeds)*len(DEPS[k])
            pair = max(difference(per[a,i],si[a,i],per[c,i],si[c,i])
                       for a,c in combinations(range(len(seeds)),2))
            tol = tolerance(k,val[i])
            checks = dict(seeds=len(seeds)>=3,channels=dep.ok.all(),pair=pair<=4,
                          drift=abs(val[i]-short[i])<=tol,se=se[i]<=tol,
                          stability=.5<=ss[i]/se[i]<=3)
            flags = [key for key,v in checks.items() if not v]
            results.append(dict(**info,dims=f"{L}x{L}x{L}",seeds=len(seeds),
                         ids=",".join(map(str,seeds)),metric=k,mean=val[i],se=se[i],jk=jk[i],
                         between_se=between[i],low=lo[i],high=hi[i],tau_max=dep.tau.max(),
                         ess_min=dep.ess.min(),block=n//20,passed_channels=int(dep.ok.sum()),
                         channels=len(dep),max_pair_z=pair,half_mean=short[i],half_se=ss[i],
                         tolerance=tol,flags="|".join(flags),start_z=np.nan,start_delta=np.nan))
    table = pd.DataFrame(results)
    for _,g in table.groupby(["backend","L","T","equil","measure","metric"]):
        if len(g)<2:
            continue
        for i,r in g.iterrows():
            rest = g.drop(i)
            z = difference(r["mean"],r.se,rest["mean"],rest.se).max()
            dx = abs(r["mean"]-rest["mean"]).max()
            table.loc[i,["start_z","start_delta"]] = [z,dx]
            if z>4 or dx>r.tolerance:
                table.loc[i,"flags"]=(r["flags"]+"|start").strip("|")
    table["status"] = np.where(table["flags"]=="","PASS","INCONCLUSIVE")
    return table,draws


def compare(table):
    rows = []
    for (T,k),g in table[table.L==4].groupby(["T","metric"]):
        o = g[g.backend=="Octave"].iloc[0]
        p = g[g.backend=="Numba"].iloc[0]
        z = difference(o["mean"],o.se,p["mean"],p.se)
        delta = abs(o["mean"]-p["mean"])
        ok = (g.status=="PASS").all() and z<=4 and delta<=min(o.tolerance,p.tolerance)
        rows.append(dict(T=T,metric=k,octave=o["mean"],oct_se=o.se,numba=p["mean"],numba_se=p.se,
                         z=z,delta=delta,status="PASS" if ok else "INCONCLUSIVE"))
    return pd.DataFrame(rows)


def extrema(table,draws):
    rows = []
    for L in sorted({L for L,T in draws}):
        all_t = sorted(T for size,T in draws if size==L and 550<=T<=700)
        grids = {"sparse":np.array([t for t in all_t if t%25==0 and 575<=t<=675])}
        if len(all_t)>len(grids["sparse"]):
            # Only include contiguous grids bracketing the original 625 K node.
            for step in (10,5):
                lo = hi = 625
                while lo-step in all_t:
                    lo -= step
                while hi+step in all_t:
                    hi += step
                if lo<625<hi:
                    grids[f"{step}K"] = np.arange(lo,hi+1,step)
            grids["combined"] = np.array(all_t)
        for grid,t in grids.items():
            assert len(t)>=3
            for k in ["chi_m","Cv","chi_abs","slope"]:
                metric = "m" if k=="slope" else k
                d = table[(table.L==L)&(table.start=="fm")&(table.metric==metric)&(table.measure<=50000)].set_index("T").loc[t]
                boot = np.array([draws[L,v][:,METRICS.index(metric)] for v in t])
                value = d["mean"].to_numpy()
                valid = d.status.to_numpy()=="PASS"
                nodes = t
                if k=="slope":
                    nodes = (t[:-1]+t[1:])/2
                    value = -np.diff(value)/np.diff(t)
                    boot = -np.diff(boot,axis=0)/np.diff(t)[:,None]
                    valid = valid[1:] & valid[:-1]
                i = int(value.argmax())
                bounds = i==0 or i==len(nodes)-1
                neighborhood = valid[max(0,i-1):i+2].all()
                indices = np.argmax(boot,axis=0)
                low,high = np.quantile(nodes[indices],[.025,.975],method="nearest")
                rows.append(dict(backend=d.backend.iloc[0],L=L,grid=grid,metric=k,
                    temperatures=",".join(map(str,t)),candidate=nodes[i],value=value[i],
                    left_step=nodes[i]-nodes[i-1] if i else np.nan,
                    right_step=nodes[i+1]-nodes[i] if i+1<len(nodes) else np.nan,
                    low=low,high=high,boundary=bounds,local_ok=neighborhood,
                    all_ok=valid.all(),edge_fraction=np.mean((indices==0)|(indices==len(nodes)-1)),
                    status="INCONCLUSIVE" if bounds or not neighborhood else "PASS"))
    return pd.DataFrame(rows)


if __name__=="__main__":
    blocks = pd.read_csv(OUT/"statistics/blocks.csv")
    diag = pd.read_csv(OUT/"mcs/diagnostics.csv")
    table,draws = analyze(blocks,diag[diag["mode"]=="full"])
    peaks = extrema(table,draws)
    table.to_csv(OUT/"finite_size/decisions.csv",index=False,mode="x")
    compare(table).to_csv(OUT/"backend_comparison/comparison.csv",index=False,mode="x")
    peaks.to_csv(OUT/"temperature_step/peaks.csv",index=False,mode="x")
    print(table.groupby(["metric","status"]).size())
    print(peaks[["L","grid","metric","candidate","low","high","status"]].to_string(index=False))
