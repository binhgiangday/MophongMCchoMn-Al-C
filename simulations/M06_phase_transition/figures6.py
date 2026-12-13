"""Render only tracked estimates. Open points retain unresolved observations."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from run6 import OUT

plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,
                     "grid.alpha":.18,"svg.fonttype":"none","font.size":10})
colors=["#647281","#027383","#c44c19","#6f46ac","#598a18","#a33367"]
scan=pd.read_csv(OUT/"finite_size/scan.csv")
peaks=pd.read_csv(OUT/"peak_analysis/peaks.csv")
cross=pd.read_csv(OUT/"binder/crossings.csv")
ref=pd.read_csv(OUT/"backend_comparison/results.csv")


def save(fig,n,title,note):
    fig.suptitle(title,weight="bold",fontsize=14)
    fig.text(.5,.015,note,ha="center",fontsize=9)
    fig.tight_layout(rect=(0,.06,1,.97))
    for ext in ("png","svg"):
        path=OUT/f"figures/fig{n:02}.{ext}"
        fig.savefig(path,dpi=250,bbox_inches="tight")
        if ext=="svg":
            path.write_text("\n".join(x.rstrip() for x in path.read_text().splitlines())+"\n")
    plt.close(fig)


def curves(n,title,series):
    fig,axes=plt.subplots(1,len(series),figsize=(max(7,4*len(series)),4.6),squeeze=False)
    for ax,(k,label) in zip(axes[0],series):
        for (L,g),color in zip(scan[scan.metric==k].groupby("L"),colors):
            g=g.sort_values("T")
            good=g[g.status=="PASS"]
            ax.plot(g["T"],g["mean"],"o-",color=color,mfc="white",ms=5,lw=1,label=str(L))
            ax.errorbar(good["T"],good["mean"],good.se,fmt="o",color=color,ms=3,capsize=2)
        ax.set(xlabel="Temperature (K)",ylabel=label)
    axes[0,0].legend(title="L",fontsize=8,ncol=2)
    save(fig,n,title,"Numba · FM starts · open points inconclusive · filled points ± SE · L=6 historical")


for num,title,series in [
 (1,"Ferromagnetic order",[("m","Mean magnitude")]),
 (2,"Internal energy",[("e","Energy (meV/spin)")]),
 (3,"Magnitude fluctuations",[("chi_m","χm (1/meV)")]),
 (4,"Longitudinal estimators",[("chi_z","Signed (1/meV)"),("chi_abs","Absolute (1/meV)")]),
 (5,"Magnetic specific heat",[("Cv","Cv (meV/spin/K)")]),
 (6,"Easy-axis Binder statistic",[("binder","U4,z")]),
 (7,"Vector moment ratio",[("Qm","Qm")]),
 (11,"Ordering amplitudes",[(k,k) for k in ["m","A","C","G"]])]:
    curves(num,title,series)

fig,axes=plt.subplots(1,2,figsize=(10,4.5))
for ax,(l,r) in zip(axes,[(8,12),(12,16)]):
    a,b=[scan[(scan.L==size)&(scan.metric=="Qm")].set_index("T") for size in (l,r)]
    x=a.index.intersection(b.index).sort_values()
    ok=(a.loc[x,"status"]=="PASS")&(b.loc[x,"status"]=="PASS")
    y=a.loc[x,"mean"]-b.loc[x,"mean"]
    se=np.hypot(a.loc[x,"se"],b.loc[x,"se"])
    row=cross[(cross.L==l)&(cross.metric=="Qm")].iloc[0]
    ax.axhline(0,color=".3",ls="--")
    ax.errorbar(x[ok],y[ok],se[ok],fmt="o",color=colors[1],capsize=3)
    if np.isfinite(row.low): ax.axvspan(row.low,row.high,color=colors[2],alpha=.13)
    ax.set(title=f"L = {l}, {r} · {row['unique']}/1500 unique",xlabel="Temperature (K)",ylabel="Qm difference")
save(fig,8,"Vector crossing diagnostics","Numba · eligible points ± SE · shaded conditional range · axial crossings unresolved")

for n in [9,13]:
    fig,ax=plt.subplots(figsize=(8,4.8))
    for j,key in enumerate(["chi_m","Cv","slope"] if n==9 else ["sparse","10K","5K","combined"]):
        sub=peaks[(peaks.grid=="combined")&(peaks.metric==key)] if n==9 else peaks[(peaks.grid==key)&(peaks.metric=="chi_m")]
        for i,(_,r) in enumerate(sub.iterrows()):
            x=r.L+.17*(j-1)
            ax.vlines(x,r.low,r.high,color=colors[j])
            ax.plot(x,r.candidate,"o",color=colors[j],mfc="white" if r.status!="PASS" else colors[j],label=key if i==0 else None)
    ax.legend(ncol=2)
    ax.set(xlabel="L (cells)",ylabel="Candidate (K)",xticks=sorted(peaks.L.unique()))
    save(fig,n,"Finite-size indicators" if n==9 else "Magnitude peak by grid","Numba · conditional bootstrap ranges · open points unresolved")

fig,axes=plt.subplots(1,2,figsize=(10,4.5))
for L,g in scan[(scan.metric=="chi_m")&(scan.L>=8)].groupby("L"):
    axes[0].plot(g["T"],g.ess_min,"o-",label=str(L))
    axes[1].plot(g["T"],g.se,"o-")
axes[0].axhline(100,ls="--",color=".3")
axes[0].legend(title="L",fontsize=8)
for ax,k in zip(axes,["Minimum ESS","SE of χm (1/meV)"]):
    ax.set(xlabel="Temperature (K)",ylabel=k,yscale="log")
save(fig,12,"Effective sampling and uncertainty","Numba · χm requires both m and m² · nominal errors include flagged points")

fig,axes=plt.subplots(1,3,figsize=(10,4.2))
for ax,k in zip(axes,["m","chi_m","Cv"]):
    r=ref[ref.metric==k].iloc[0]
    ax.errorbar([0,1],[r.octave,r.numba],[r.oct_se,r.numba_se],fmt="o",capsize=5)
    ax.set(xticks=[0,1],xticklabels=["Octave","Numba"],xlim=(-.5,1.5),title=k+" · "+r.status)
save(fig,14,"Independent solver comparison at 635 K","GNU Octave batch and Numba · L=4 · three seeds · nominal SE")

fig,ax=plt.subplots(figsize=(8,4))
for _,r in peaks[(peaks.grid=="combined")&(peaks.metric=="chi_m")].iterrows():
    ax.hlines(str(r.L),r.low,r.high,color=colors[1],lw=3)
    ax.plot(r.candidate,str(r.L),"o",color=colors[1])
for temp,lab,c in [(653,"Cited experiment",2),(660,"Published ASD",3)]:
    ax.axvline(temp,label=f"{lab} {temp} K",color=colors[c],ls="--")
ax.legend(loc="upper left",bbox_to_anchor=(1,1))
ax.set(xlabel="Temperature (K)",ylabel="L (cells)")
save(fig,15,"Finite-grid maxima and published context","Numba χm · conditional ranges · Nieves et al. (2017) · no bulk estimate")
