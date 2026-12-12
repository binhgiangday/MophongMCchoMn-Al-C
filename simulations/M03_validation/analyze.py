"""Summarize archived Octave cases without re-running the solver."""
import csv
import json
from itertools import combinations
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from statistics_mc import compare, correlation, interval, jackknife

root = Path("results/M03")


def write(path, rows):
    with path.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def cases(group):
    files = sorted((root / group).glob("seed*.json"))
    assert len(files) == dict(A=2, B=15, C=20, D=9, P=6)[group]
    for path in files:
        cfg = json.loads(path.read_text())
        raw = np.genfromtxt(path.with_suffix(".csv"), delimiter=",", names=True)
        assert len(raw) == cfg["equil"] + cfg["measure"]
        assert np.array_equal(raw["sweep"], np.arange(1,len(raw)+1))
        assert np.array_equal(raw["measurement"], raw["sweep"] > cfg["equil"])
        assert round(raw["accept"].sum()*cfg["N"]) == cfg["accepted"]
        yield cfg, raw, raw[cfg["equil"]:]


def exact(group):
    rows = []
    samples = {}
    checks = True
    for cfg, raw, data in cases(group):
        if group == "A":
            checks &= bool(np.all(raw["e"] == 0) and np.all(raw["accept"] == 1)
                           and data["e"].var() == 0)
            for name in ["mx","my","mz","sx2","sy2","sz2","m2"]:
                values = data["m"]**2 if name == "m2" else data[name]
                samples.setdefault(name, []).append(values)
        else:
            x = cfg["J"]/(cfg["kB"]*cfg["T"])
            checks &= np.allclose(2*raw["e"], -cfg["J"]*raw["pair"], atol=1e-10, rtol=0)
            samples.setdefault(x, []).append(data["pair"])
    for key, chains in samples.items():
        if group == "A":
            target = 1/cfg["N"] if key == "m2" else (1/3 if key.startswith("s") else 0.)
        else:
            target = 1/np.tanh(key)-1/key if key else 0.
        stats = interval(chains)
        difference = stats["mean"]-target
        status = "PASS" if abs(difference) <= stats["simultaneous_half"] else "FAIL"
        if stats["blocks"] < 20 or not stats["max_tau"] <= 20 or not stats["se"] > 0:
            status = "INCONCLUSIVE"
        if not checks:
            status = "FAIL"
        row = dict(key=key,target=target,**stats,difference=difference,status=status)
        if group == "B":
            J = key*cfg["kB"]*cfg["T"]
            bounds = sorted([-J*stats["lo"],-J*stats["hi"]])
            row.update(J=J,energy=-J*stats["mean"],energy_exact=-J*target,
                       energy_difference=-J*difference,energy_lo=bounds[0],energy_hi=bounds[1])
        rows.append(row)
        print(group,key,status,round(target,6),round(stats["mean"],6),round(stats["se"],6))
    write(root/group/"comparison.csv",rows)
    fig, ax = plt.subplots(figsize=(7,3.8),layout="constrained")
    ax.errorbar([str(r["key"]) for r in rows],[r["difference"] for r in rows],
                yerr=[r["hi"]-r["mean"] for r in rows],fmt="o",capsize=4)
    ax.axhline(0,color="gray",ls="--")
    ax.set(title=f"Synthetic {group} · MC minus exact, pointwise 95% block intervals",
           xlabel="Moment" if group=="A" else "J / (kB T)",ylabel="Difference")
    fig.savefig(root/group/"comparison.png",dpi=145)
    plt.close(fig)


def diagnostics():
    rows, contrasts, rates = [], [], []
    fig, axes = plt.subplots(7,3,figsize=(14,16),sharex=True,layout="constrained")
    starts = {}
    for cfg, raw, data in cases("D"):
        temp, mode = cfg["T"], cfg["mode"]
        col = [300,650,900].index(temp)
        axes[0,col].set_title(f"{temp} K")
        rates.append(dict(T=temp,start=mode,equil_accept=raw["accept"][:500].mean(),
                          measure_accept=data["accept"].mean()))
        running = {}
        for field in ["e","m","mz","abs_mz","A","C","G"]:
            values = abs(raw["mz"]) if field=="abs_mz" else raw[field]
            averages = []
            for phase in [values[:500], values[500:]]:
                averages.extend(np.cumsum(phase)/np.arange(1,len(phase)+1))
            running[field] = averages
            chain = values[500:]
            _, tau, ess = correlation(chain)
            stats = interval([chain])
            reliable = bool(tau <= 20 and ess >= 50)
            row = dict(T=temp,start=mode,field=field,ess=ess,reliable=reliable,**stats)
            rows.append(row)
            starts.setdefault((temp,field),[]).append(row)
            axis = axes[["e","m","mz","abs_mz","A","C","G"].index(field),col]
            line, = axis.plot(raw["sweep"],averages,label=mode,lw=1.4)
            axis.plot(raw["sweep"],values,color=line.get_color(),alpha=.15,lw=.55)
            axis.set_ylabel(dict(e="meV / spin",m="|m|",mz="Signed mz",abs_mz="|mz|",A="|A-AFM|",C="|C-AFM|",G="|G-AFM|")[field])
        np.savetxt(root/"D"/f"running-{cfg['seed']}.csv",
                   np.column_stack([raw["sweep"],*running.values()]),delimiter=",",
                   header="sweep,"+",".join(running),comments="")
    for (temp,field), entries in starts.items():
        for a,b in combinations(entries,2):
            diff,se = compare(a,b)
            contrasts.append(dict(T=temp,field=field,left=a["start"],right=b["start"],
                                  difference=diff,se=se,flag=abs(diff)>2*se,
                                  reliable=a["reliable"] and b["reliable"]))
    for axis in axes.flat:
        axis.axvline(500,color=".25",ls="--",lw=.8)
    for axis in axes[-1]:
        axis.set_xlabel("Sweep")
    axes[0,0].legend()
    fig.suptitle("MnAl · exploratory traces and phase-wise running means · measurement begins at sweep 501")
    fig.savefig(root/"D"/"chains.png",dpi=140)
    write(root/"D"/"comparisons.csv",contrasts)
    write(root/"D"/"summary.csv",rows)
    write(root/"D"/"acceptance.csv",rates)
    print("D flagged",sum(r["flag"] for r in contrasts),"of",len(contrasts))


def cubic():
    groups = {}
    for cfg, _, data in cases("C"):
        theta = round(cfg["T"]*cfg["kB"]/cfg["J"],2)
        groups.setdefault((round(cfg["N"]**(1/3)),theta),[]).append(data)
    rows = []
    fig,axes = plt.subplots(1,5,figsize=(16,3.8),layout="constrained")
    for L in [6,8]:
        series = []
        for (size,theta),chains in groups.items():
            if size != L:
                continue
            assert len(chains)==2
            T = theta*cfg["J"]/cfg["kB"]
            scale = L**3/(theta*cfg["J"])
            e = np.concatenate([c["e"] for c in chains])
            m = np.concatenate([c["m"] for c in chains])
            row = dict(L=L,theta=theta,T=T)
            functions = dict(m=np.mean,e=np.mean,Cv=lambda v:scale*v.var()/T,
                             chi=lambda v:scale*v.var(),Q=lambda v:np.mean(v**4)/np.mean(v**2)**2)
            for name,func in functions.items():
                values = e if name in ["e","Cv"] else m
                row[name] = func(values)
                row[name+"_jk"] = jackknife(values,25,func)
            series.append(row)
        peak = max(series,key=lambda r:r["chi"])["theta"]
        ok = series[0]["m"]>series[-1]["m"] and series[0]["e"]<series[-1]["e"] and 1.2<=peak<=1.5
        print("C",L,peak,"PASS" if ok else "INCONCLUSIVE")
        rows.extend(series)
        for axis,key,label in zip(axes,functions,["|m|","e (meV/spin)","Cv (meV/spin/K)","χ magnitude (1/meV)","Q = ⟨m⁴⟩ / ⟨m²⟩²"]):
            axis.plot([r["theta"] for r in series],[r[key] for r in series],"o-",label=f"L={L}")
            axis.set(xlabel="kB T / J",title=label)
    axes[0].legend()
    fig.suptitle("Synthetic simple cubic · exploratory finite-size results")
    fig.savefig(root/"C"/"cubic.png",dpi=135)
    write(root/"C"/"summary.csv",rows)


def performance():
    rows = []
    for cfg,_,_ in cases("P"):
        rows.append({k:cfg[k] for k in ["N","batch","seed","kernelSeconds","csvSeconds","checkpointSeconds"]})
        rows[-1]["attempts_per_s"] = cfg["attempted"]/cfg["kernelSeconds"]
        print(rows[-1])
    write(root/"P"/"timing.csv",rows)


for group in sys.argv[1:]:
    if group in ("A","B"):
        exact(group)
    else:
        {"C":cubic,"D":diagnostics,"P":performance}[group]()
