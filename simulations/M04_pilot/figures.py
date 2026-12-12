"""Render all figures from archived run outputs and summaries."""
import csv
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from solver import OUTPUT
from pilot import load, STARTS
from observables import acf, signals

plt.rcParams.update({"font.size":10, "axes.spines.top":False, "axes.spines.right":False,
                     "axes.grid":True,"grid.alpha":.18, "svg.fonttype":"none",
                     "axes.prop_cycle":plt.cycler(color=["#096484","#c74d22","#398457"])})
colors = ["#096484","#c74d22","#398457"]
prefix = OUTPUT/"figures"


def finish(fig,number,title):
    fig.suptitle(title,fontsize=14,fontweight="bold")
    fig.tight_layout(pad=1.4)
    for extension in ("png","svg"):
        fig.savefig(prefix/f"fig{number:02d}.{extension}",dpi=240,bbox_inches="tight")
    # Normalize Matplotlib's SVG path line endings for Git diffs.
    svg = prefix/f"fig{number:02d}.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
    plt.close(fig)


def table(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def validation():
    folder = OUTPUT/"validation"
    octv = np.loadtxt(folder/"energy.csv",delimiter=",")/216
    py = np.array(json.loads((folder/"gates.json").read_text())["energies"])/216
    fig,ax = plt.subplots(figsize=(7,4))
    ax.plot(range(5),octv,"o",ms=11,markerfacecolor="none",label="Octave")
    ax.plot(range(5),py,"x",ms=7,label="Numba")
    ax.set_xticks(range(5),["FM z","A-AFM","C-AFM","G-AFM","FM x"])
    ax.set_ylabel("Energy (meV/spin)")
    ax.legend()
    finish(fig,1,"Prescribed configurations · 216 spins")
    records = table(OUTPUT/"performance/octave.csv")+table(OUTPUT/"performance/numba.csv")
    fig,ax = plt.subplots(figsize=(7.8,4.5))
    for k,label in zip(("reference","batch","numba"),("Octave reference","Octave batch","Numba")):
        values = np.array([[float(r["rate"]) for r in records if int(r["L"])==L and r["kernel"]==k]
                           for L in (6,8,12,16)])
        ax.errorbar([6,8,12,16],values.mean(axis=1),yerr=np.ptp(values,axis=1)/2,
                    fmt="o-",capsize=4,label=label)
    ax.set(yscale="log",xlabel="L (cells)",ylabel="Attempted updates / second",xticks=[6,8,12,16])
    ax.legend(loc="center right")
    finish(fig,2,"Sampling throughput · mean and range of two timings")


def equilibration():
    panel = {}
    cache = OUTPUT/"equilibration"/"figure_traces.npz"
    compressed = {}
    if cache.exists():
        with np.load(cache) as saved:
            compressed = dict(saved)
    for case,T in [(6,300),(4,650),(3,900)]:
        folder = OUTPUT/"equilibration"/f"case{case}"
        jobs = json.loads((folder/"plan.json").read_text())["jobs"]
        for start in STARTS:
            job = next(j for j in jobs if j["start"]==start and j["T"]==T)
            key = str(job["seed"])
            if key not in compressed:
                cfg,raw = load(folder/f"seed{key}")
                selected = signals(raw)
                compressed[key] = np.column_stack([selected[k] for k in ("e","m","mz")])
            e,m,mz = compressed[key].T
            panel[T,start] = (job,dict(e=e,m=m,mz=mz,abs_z=abs(mz)))
    if not cache.exists():
        np.savez_compressed(cache,**compressed)
    for number,metrics in [(3,["e"]),(4,["m"]),(5,["mz","abs_z"])]:
        fig, axes = plt.subplots(len(metrics),3,squeeze=False,figsize=(13,3.9*len(metrics)))
        for row,field in enumerate(metrics):
            for col,T in enumerate([300,650,900]):
                ax = axes[row,col]
                for start,color in zip(STARTS,colors):
                    cfg,series = panel[T,start]
                    cut = cfg["equil"]
                    y = series[field]
                    width = len(y)//500
                    ax.plot(np.arange(width,len(y)+1,width)/1000,y.reshape(-1,width).mean(axis=1),
                            alpha=.32,lw=.75,color=color)
                    for lo,hi in [(0,cut),(cut,len(y))]:
                        ax.plot(np.arange(lo+1,hi+1)/1000,np.cumsum(y[lo:hi])/np.arange(1,hi-lo+1),
                                lw=1.25,color=color,label=start if lo==0 else None)
                ax.axvline(cut/1000,color=".3",ls="--",lw=.9)
                ax.set(title=f"{T} K",xlabel="Sweeps (thousands)",ylabel={"m":"|m|","e":"Energy (meV/spin)",
                       "mz":"Signed mz","abs_z":"|mz|"}[field])
                if col==0 and row==0:
                    ax.legend(fontsize=8)
        finish(fig,number,"First replicate per start · block means and phase-wise running means")
    fig,axes = plt.subplots(1,3,figsize=(12,3.9))
    for ax,T in zip(axes,[300,650,900]):
        cfg,series = panel[T,"fm"]
        for field in ["e","m","mz","abs_z"]:
            rho = acf(series[field][cfg["equil"]:])[0]
            ax.plot(rho[:len(rho)//5],label=field,lw=1.15)
        ax.set(title=f"{T} K",xlabel="Lag (sweeps)",ylabel="ACF")
    axes[0].legend()
    finish(fig,6,"Autocorrelation · first FM-start measurement trace")
    fig,axes = plt.subplots(2,3,figsize=(12,6.4))
    for col,(case,T) in enumerate([(6,300),(4,650),(3,900)]):
        records = table(OUTPUT/"equilibration"/f"case{case}/diagnostics.csv")
        labels = ["e","m","mz","abs_z"]
        for ax,key in zip(axes[:,col],["ess","ratio"]):
            for i,start in enumerate(STARTS):
                for k,field in enumerate(labels):
                    vals = [float(r[key]) for r in records if int(r["T"])==T and
                            r["start"]==start and r["field"]==field]
                    ax.scatter(k+(i-1)*.18+np.linspace(-.04,.04,3),vals,color=colors[i],
                               s=18,label=start if k==0 else None)
            ax.set_xticks(range(4),labels)
            if key=="ess":
                ax.axhline(100,ls="--",color=".3")
                ax.set(title=f"{T} K",yscale="log",ylabel="Effective samples")
            else:
                ax.axhspan(.6,1.6,color=".5",alpha=.12)
                ax.set_ylabel("SE ratio · doubled blocks")
    axes[1,0].legend(fontsize=7,ncol=3,loc="lower center")
    finish(fig,7,"Sampling diagnostics · all nine chains per temperature")


def curves():
    directory = OUTPUT/"temperature_scan"
    rows = table(directory/"final_summary.csv")
    checks = table(directory/"final_checks.csv")
    panels = {8:[("m","Mean |m|"),("abs_z","Mean |mz|"),("polarization_T","Polarization (T)")],
              9:[("e","Energy (meV/spin)")],
              10:[("chi_z","Signed z"),("chi_abs","Absolute z"),("chi_m","Magnitude")],
              11:[("Cv","Specific heat (meV/spin/K)")],12:[("binder","Easy-axis Binder cumulant")],
              13:[(k,f"{k}-AFM magnitude") for k in "ACG"]}
    extended = table(directory/"extended_summary.csv")
    for number,fields in panels.items():
        fig,axes = plt.subplots(1,len(fields),figsize=(12.6 if len(fields)>1 else 7.4,4.3),squeeze=False)
        for ax,(key,label) in zip(axes[0],fields):
            for L,color in zip([6,8],colors):
                group = [r for r in rows if int(r["L"])==L]
                t = np.array([int(r["T"]) for r in group])
                y = np.array([float(r[key]) for r in group])
                errors = np.array([float(r[key+"_se"]) for r in group])
                channel = {"chi_z":"mz","chi_abs":"abs_z","binder":"abs_z","Cv":"e",
                           "chi_m":"m","polarization_T":"m"}.get(key,key)
                bad = {int(r["T"]) for r in checks if int(r["L"])==L and
                       r["field"]==channel and r["ok"]!="True"}
                good = ~np.isin(t,list(bad))
                ax.plot(t,y,"o-",color=color,mfc="white",ms=4,lw=1,label=f"L={L}")
                ax.errorbar(t[good],y[good],yerr=errors[good],fmt="o",ms=3,capsize=2,color=color)
            if key in ("Cv","chi_m","m"):
                ax.errorbar([int(r["T"]) for r in extended],[float(r[key]) for r in extended],
                            yerr=[float(r[key+"_se"]) for r in extended],fmt="x",ms=6,
                            color="#242424",capsize=2,label="L=8 longer runs")
            ax.set(xlabel="Temperature (K)",ylabel=label+(" (1/meV)" if number==10 else ""))
            ax.legend()
        finish(fig,number,"Preliminary τ-MnAl · open markers flag sampling limits · bars show block SE")


if __name__=="__main__":
    validation()
    equilibration()
    curves()
