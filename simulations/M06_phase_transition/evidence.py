"""Conditional finite-size evidence, shared bootstrap realizations across observables."""
from joint import *


def roots(x,y,pairs):
    # Include each exact node only once. A zero plateau is ambiguous.
    y=np.atleast_2d(y)
    candidates=[]
    for i in sorted(set(j for pair in pairs for j in pair)):
        candidates.append(np.where(y[:,i]==0,x[i],np.nan))
    for i,j in pairs:
        a,b=y[:,i],y[:,j]
        with np.errstate(divide="ignore",invalid="ignore"):
            candidates.append(np.where(a*b<0,x[i]-a*(x[j]-x[i])/(b-a),np.nan))
    count=np.zeros(len(y),int)
    val=np.full(len(y),np.nan)
    for r in candidates:
        count+=np.isfinite(r)
        val=np.where(np.isfinite(r),r,val)
    return count,np.where(count==1,val,np.nan)


def crossings(d,draws):
    rows=[]
    for l,r in [(8,12),(12,16),(16,20),(20,24)]:
        for k in ["binder","Qm"]:
            a,b=[d[(d.L==L)&(d.metric==k)].set_index("T").sort_index() for L in [l,r]]
            x=np.array(sorted(set(a.index)&set(b.index)))
            pairs=[(i,i+1) for i in range(len(x)-1)
                   if all((f.loc[x[i]:x[i+1],"status"]=="PASS").all() for f in [a,b])]
            y=(a.loc[x,"mean"]-b.loc[x,"mean"]).to_numpy()
            num,t=roots(x,y,pairs)
            bs=np.array([draws[l,T][:,METRICS.index(k)]-draws[r,T][:,METRICS.index(k)] for T in x])
            counts,v=roots(x,bs.T if len(x) else np.empty((1500,0)),pairs)
            ok=np.isfinite(v)
            lo,hi=np.quantile(v[ok],[.025,.975]) if ok.any() else (np.nan,np.nan)
            bracket=next((f"{x[i]}-{x[j]}" for i,j in pairs if x[i]<=t[0]<=x[j]),"")
            rows.append(dict(backend="Numba",L=l,other=r,metric=k,common=len(x),eligible=len(pairs),
                             method="linear difference",roots=num[0],candidate=t[0],bracket=bracket,
                             unique=ok.sum(),missing=(counts==0).sum(),multiple=(counts>1).sum(),
                             low=lo,high=hi,status="provisional" if num[0]==1 and ok.mean()>=.8 else "INCONCLUSIVE"))
    return pd.DataFrame(rows)


def derived(t):
    rows=[]
    for key,scale,label in [("m",MAT["mu0"]*MAT["Ms"],"polarization_T")]+[(k+"2",None,"S_"+k) for k in "mACG"]:
        g=t[t.metric==key].copy()
        g["metric"]=label
        for col in ["mean","se","low","high"]:
            g[col]*=scale if scale else g.L**3
        rows.append(g[IDS+["metric","mean","se","low","high","status"]])
    return pd.concat(rows)


def main():
    b=pd.read_csv(OUT/"statistics/blocks.csv")
    d=pd.read_csv(OUT/"statistics/checks.csv")
    table,all_draws=analyze(b,d)
    draws={(l,t):v for (l,t,n),v in all_draws.items() if n<=50000}
    scan=table[(table.start=="fm")&(table.L>=6)&((table.measure<=50000)|(table.L>=20))]
    peaks=extrema(scan,draws)
    cross=crossings(scan,draws)
    # Preselected sensitivity window, 620 K extended on new independent FM seeds.
    changed=table[(table.start=="fm")&(table.L==16)&(table["T"]==620)&(table.measure==100000)].copy()
    if len(changed):
        alternative=pd.concat([scan[~((scan.L==16)&(scan["T"]==620))],changed])
        alt=dict(draws)
        alt[16,620]=all_draws[16,620,100000]
        special=extrema(alternative,alt)
        special=special[(special.L==16)&special.grid.isin(["combined","5K"])].copy()
        special["grid"]+="_S5at620"
        special["measure"]="50000 except 100000 at 620"
        special["equil"]="20000 except 40000 at 620"
        special.to_csv(OUT/"peak_analysis/longer620.csv",index=False)
    tables={"critical_scan/decisions":table,"finite_size/scan":scan,"peak_analysis/peaks":peaks,
            "binder/crossings":cross,"magnetic_order/derived":derived(table),
            "backend_comparison/results":compare(table)}
    for name,df in tables.items():
        df.to_csv(OUT/(name+".csv"),index=False)
    print(cross.to_string(index=False))
    print(peaks[peaks.grid=="combined"][["L","metric","candidate","low","high","status"]].to_string(index=False))


if __name__=="__main__":
    main()
