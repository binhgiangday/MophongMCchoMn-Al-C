"""M05 figures depend only on tracked tables. Run in a fresh export for regeneration."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from campaign import OUT

COLORS = ["#03677a","#cf521e","#6744ac","#598026"]
STARTS = ["fm","random","a-afm"]
SIZES = [6,8,12,16]
TEMP = [300,625,900]
plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"font.size":10,
                     "axes.grid":True,"grid.alpha":.2,"svg.fonttype":"none",
                     "axes.prop_cycle":plt.cycler(color=COLORS)})


def read(path):
    return pd.read_csv(OUT/(path+".csv"))


def save(fig,i,title,subtitle):
    fig.suptitle(title,fontsize=14,fontweight="bold",y=.995)
    fig.text(.5,.012,subtitle,fontsize=9,ha="center",color="#324453")
    fig.tight_layout(rect=(0,.06,1,.975))
    for ext in ["png","svg"]:
        p = OUT/"figures"/f"fig{i:02d}.{ext}"
        fig.savefig(p,dpi=250,facecolor="white",bbox_inches="tight")
        if ext=="svg":
            p.write_text("\n".join(line.rstrip() for line in p.read_text().splitlines())+"\n")
    plt.close(fig)


def dynamics():
    chains = read("statistics/chains")
    ref = chains[(chains.L==8)&chains["T"].isin(TEMP)].groupby(["T","start"]).seed.min()
    traces = read("equilibration/traces")
    for i,key,title,label in [(1,"e","Energy relaxation","Energy (meV/spin)"),
                              (2,"m","Magnetization relaxation","Magnitude m"),
                              (3,"mz","Running means of signed magnetization","Mean signed mz")]:
        fig,axes = plt.subplots(1,3,figsize=(12,4.1))
        for ax,t in zip(axes,TEMP):
            for start in STARTS:
                seed = ref[t,start]
                g = traces[(traces.seed==seed)&(traces.field==key)]
                eq = chains.loc[chains.seed==seed,"equil"].iat[0]
                y = g["mean"]
                if i==3:
                    y = y.groupby(g.end>eq).expanding().mean().droplevel(0)
                ax.plot(g.end/1000,y,lw=.8 if i!=3 else 1.5,label=start,alpha=.84)
            ax.axvline(eq/1000,ls="--",color=".25",lw=1)
            ax.set(title=f"{t} K",xlabel="Sweeps (thousands)",ylabel=label)
        axes[0].legend(fontsize=8)
        save(fig,i,title,"Numba · L = 8 · first seed per start · dashed line ends burn-in · "+
             ("means reset at measurement" if i==3 else "100-sweep means"))
    corr = read("statistics/acf")
    fig,axes = plt.subplots(1,3,figsize=(12,4.1))
    for ax,t in zip(axes,TEMP):
        d = corr[corr.seed==ref[t,"fm"]]
        for k in ["e","m","mz","abs_z"]:
            g = d[d.field==k]
            ax.semilogx(g.lag,g.rho,label=k)
        ax.set(title=f"{t} K",xlabel="Lag (sweeps)",ylabel="Autocorrelation")
    axes[0].legend(fontsize=8)
    save(fig,4,"Slow angular modes","Numba · L = 8 · first FM seed after burn-in · selected positive lags")
    d = read("mcs/diagnostics")
    d = d[(d.L==8)&(d.start=="fm")&(d.discard==d.equil)&((d["T"]!=625)|(d.measure==50000))]
    for i,title in [(5,"Effective samples at fixed burn-in"),(6,"Block sensitivity of standard errors")]:
        fig,axes = plt.subplots(1,3,figsize=(12,4.2))
        for ax,t in zip(axes,TEMP):
            for k,col in zip(["e","m","mz","abs_z"],COLORS):
                g = d[(d["T"]==t)&(d.field==k)]
                if i==5:
                    for _,part in g.groupby("seed"):
                        ax.plot(part.length/1000,part.ess,color=col,alpha=.22,lw=1)
                    mid = g.groupby("length").ess.median()
                    ax.plot(mid.index/1000,mid,"o-",ms=3,color=col,label=k)
                else:
                    g = g[g["mode"]=="full"]
                    counts = np.array([100,50,40,20,10,5])
                    val = g[["se"+str(b) for b in counts]].to_numpy()
                    ax.plot(g.length.iat[0]/counts,np.median(val/val[:,3:4],axis=0),
                            "o-",color=col,label=k,ms=4)
            ax.set(title=f"{t} K",xscale="log",yscale="log" if i==5 else "linear",
                   xlabel="Measured sweeps (thousands)" if i==5 else "Block width (sweeps)",
                   ylabel="ESS" if i==5 else "SE / SE at 20 blocks")
            ax.axhline(100 if i==5 else 1,color=".3",lw=1,ls="--")
        axes[0].legend(fontsize=8,ncol=2)
        save(fig,i,title,"Numba · L = 8 · FM starts · medians of three seeds · "+
             ("faint lines show correlated prefixes" if i==5 else "5 to 100 contiguous blocks per chain"))


def scan(table):
    panels = {7:("Magnetization",[("m","Mean magnitude"),("abs_z","Mean |mz|")]),
              8:("Energy",[("e","Energy (meV/spin)")]),
              9:("Magnetic fluctuations",[(k,k+" (1/meV)") for k in ["chi_m","chi_abs","chi_z"]]),
              10:("Magnetic specific heat",[("Cv","Cv (meV/spin/K)")]),
              11:("Easy-axis Binder cumulant",[("binder","U4,z")]),
              12:("Staggered order",[(k,k+" magnitude") for k in "ACG"])}
    for i,(title,cols) in panels.items():
        fig,axes = plt.subplots(1,len(cols),squeeze=False,figsize=(12 if len(cols)>1 else 7.8,4.5))
        for ax,(k,label) in zip(axes[0],cols):
            for L,col in zip(SIZES,COLORS):
                g = table[(table.L==L)&(table.metric==k)].sort_values("T")
                ok = g[g.status=="PASS"]
                ax.plot(g["T"],g["mean"],"o-",ms=4,lw=1,color=col,mfc="white",label=f"L={L}")
                ax.errorbar(ok["T"],ok["mean"],yerr=ok.se,fmt="o",ms=3,color=col,capsize=2)
            ax.set(xlabel="Temperature (K)",ylabel=label)
            ax.legend(fontsize=8,ncol=2)
        save(fig,i,title+" near the finite-size peak",
             "Numba · FM · L=6 reused from M04 · open circles inconclusive · bars show one SE")
    peaks = read("temperature_step/peaks")
    fig,axes = plt.subplots(1,3,figsize=(12,4.4))
    for ax,key in zip(axes,["chi_m","Cv","slope"]):
        for grid,off,col in [("sparse",-.18,COLORS[0]),("combined",.18,COLORS[1])]:
            g = peaks[(peaks.metric==key)&(peaks.grid==grid)]
            for j,(_,r) in enumerate(g.iterrows()):
                ax.vlines(r.L+off,r.low,r.high,color=col,lw=1.6)
                ax.plot(r.L+off,r.candidate,"o",mfc=col if r.status=="PASS" else "white",
                        color=col,label=grid if not j else None)
        ax.set(xticks=SIZES,xlabel="L (cells)",ylabel="Grid candidate (K)",title=key)
    axes[0].legend(fontsize=8)
    save(fig,13,"Finite-size candidates only",
         "Numba · L=6 from M04 · 95% block bootstrap ranges conditional on grid · open markers unresolved")
    fig,axes = plt.subplots(1,3,figsize=(12.4,4.5))
    for ax,L in zip(axes,[8,12,16]):
        g = table[(table.L==L)&(table.metric=="chi_m")].set_index("T")
        for index,grid in enumerate(["sparse","10K","5K","combined"]):
            h = peaks[(peaks.L==L)&(peaks.metric=="chi_m")&(peaks.grid==grid)]
            if h.empty:
                continue
            sub = g.loc[list(map(int,h.temperatures.iat[0].split(",")))]
            ax.plot(sub.index,sub["mean"],["o--","s:","^-.","x-"][index],ms=7-index,lw=1.2,
                    mfc="none",label=grid,color=COLORS[index])
        ax.set(title=f"L={L}",xlabel="Temperature (K)",ylabel="chi_m (1/meV)")
        ax.legend(fontsize=8)
    save(fig,14,"Temperature resolution and peak position",
         "Numba · shared points reuse the same chains · descriptive grid comparison · see Fig. 9 for uncertainty")


def reference():
    d = read("backend_comparison/comparison")
    fig,axes = plt.subplots(1,3,figsize=(11,4.3))
    for ax,k,label in zip(axes,["e","m","chi_m"],["Energy (meV/spin)","Magnitude m","chi_m (1/meV)"]):
        g = d[d.metric==k]
        for off,key,err,name in [(-.09,"octave","oct_se","GNU Octave .m"),(.09,"numba","numba_se","Numba")]:
            ax.errorbar(np.arange(len(g))+off,g[key],yerr=g[err],fmt="o",capsize=4,label=name)
        ax.set(xticks=range(len(g)),xticklabels=g["T"],ylabel=label,xlabel="Temperature (K)",xlim=(-.4,1.4))
    axes[0].legend(fontsize=8)
    save(fig,15,"Independent reference calculations",
         "GNU Octave batch and Numba · L = 4 · three seeds each · nominal one SE · see comparison flags")


if __name__=="__main__":
    dynamics()
    t = read("finite_size/decisions")
    scan(t[(t.start=="fm")&(t.L>=6)&t["T"].between(550,700)&(t.measure<=50000)])
    reference()
