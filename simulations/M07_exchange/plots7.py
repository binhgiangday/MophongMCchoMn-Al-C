"""Draw only measured nodes and analytic quantities. All inputs are tracked tables."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from base7 import OUT
from design7 import COMP,CUT
from models7 import J,Z

plt.rcParams.update({"axes.spines.right":False,"axes.spines.top":False,"axes.grid":True,
                     "grid.alpha":.17,"font.size":10,"svg.hashsalt":"M07","axes.titleweight":"bold"})
colors = ["#126782","#b44127","#277b53","#8550a0","#ae7206"]
blue,red = colors[:2]
note = "Numba, longest selected nodes  •  mean ± SE  •  × inconclusive  •  lines connect sampled nodes only"


def read(path):
    return pd.read_csv(OUT/(path+".csv"))


def panel(title,n=1,w=9,h=4.8):
    fig,axes = plt.subplots(1,n,figsize=(w,h),squeeze=False)
    fig.suptitle(title,fontsize=15,fontweight="bold",x=.09,ha="left",color="#12344d")
    return axes[0]


def save(i,caption=note):
    fig = plt.gcf()
    fig.text(.09,.025,caption,color="#45576a",fontsize=9)
    fig.tight_layout(rect=(0,.06,1,.98))
    for ext in ["svg","png"]:
        fig.savefig(OUT/f"figures/fig{i:02d}.{ext}",dpi=170,metadata={"Date":None} if ext=="svg" else None)
    svg = OUT/f"figures/fig{i:02d}.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
    plt.close(fig)


def series(ax,f,k,label,c,y):
    d = f[f.metric==k].sort_values("T")
    ax.plot(d["T"],d["mean"],color=c,lw=1,alpha=.55)
    for ok,marker in [(True,"o"),(False,"x")]:
        v = d[(d.status=="PASS")==ok]
        ax.errorbar(v["T"],v["mean"],v.se,fmt=marker,color=c,ms=5,capsize=2,label=label if ok else None)
    ax.set(xlabel="Temperature (K)",ylabel=y)
    ax.legend(frameon=False,fontsize=9,ncol=2)


def ranges(ax,t,col,labels,axis):
    for i,(_,r) in enumerate(t.iterrows()):
        ok = r.status=="PASS"
        if np.isfinite(r[col]):
            ax.hlines(i,r.low,r.high,color=blue if ok else red,lw=3)
            ax.scatter(r[col],i,marker="o" if ok else "x",color=blue if ok else red,zorder=3)
        else:
            ax.text(.04,i,"inconclusive",transform=ax.get_yaxis_transform(),va="center",color=red)
    ax.set(yticks=np.arange(len(labels)),yticklabels=labels,xlabel=axis,ylim=(len(labels)-.5,-.5))


def baseline():
    b = read("baseline_completion/grid")
    ax = panel("01    Baseline near the transition",2,11)
    for i,L in enumerate([8,12,16,20]):
        f = b[(b.L==L)&b["T"].between(600,650)]
        series(ax[0],f,"m",f"L = {L}",colors[i],"m")
        series(ax[1],f,"chi_m",f"L = {L}",colors[i],"χₘ (1/meV)")
    save(1)
    p = read("baseline_completion/peaks")
    a, = panel("02    Finite-box maxima of χₘ")
    p = p[p.metric=="chi_m"]
    ranges(a,p,"candidate",[f"L = {L}" for L in p.L],"Grid maximum (K)")
    save(2,"Numba  •  95% bootstrap node ranges  •  × failed bracket  •  no bulk extrapolation")
    ref = read("backend_comparison/results")
    ax = panel("03    Independent EX05 reference at L = 4, 635 K",3,11,4)
    for a,k,unit in zip(ax,["e","m","chi_m"],["e (meV/spin)","m","χₘ (1/meV)"]):
        r = ref[(ref.model=="EX05")&(ref.metric==k)].iloc[0]
        a.errorbar([0,1],[r.octave,r.numba],[r.oct_se,r.numba_se],fmt="o",capsize=5,color=blue)
        a.set(xticks=[0,1],xticklabels=["Octave","Numba"],xlim=(-.6,1.6),ylabel=unit,title=r.status)
    save(3,"Mean ± SE  •  three new seeds per solver  •  joint statistical and practical tests")


def cutoffs(t):
    ax = panel("04    Exchange weights and collinear competition",2,11)
    e = read("exchange_cutoff/energy").iloc[:5]
    for a,v,y in zip(ax,[J*Z,e.gap],["zᵢ Jᵢ (meV)","e(A) − e(FM) (meV/spin)"]):
        a.bar(range(5),v,color=np.where(np.array(v)<0,red,blue))
        a.axhline(0,color="k",lw=.7)
        a.set(ylabel=y,xticks=range(5),xticklabels=CUT if a==ax[1] else list("12345"))
    save(4,"Analytic  •  single shells at left and cumulative cutoffs at right  •  positive gap favors FM")
    for num,k,title,y in [(5,"m","Uniform and layer amplitudes","Normalized amplitude"),
                          (6,"e","Energy","meV/spin"),(7,"chi_m","Ordering fluctuations","1/meV"),
                          (8,"Cv","Magnetic heat capacity","meV/(spin K)")]:
        a, = panel(f"{num:02d}    {title} at L = 8")
        for i,m in enumerate(CUT):
            key = {"EX04":"chi_A","EX01":"chi_layer"}.get(m,k) if num==7 else k
            series(a,t[t.model==m],key,m+(" "+key if num==7 else ""),colors[i],y)
        if num==5:
            series(a,t[t.model=="EX01"],"layer","EX01 layers","#555555",y)
        save(num)
    ax = panel("09    Ordering channels at L = 8",2,11)
    for a,m in zip(ax,["EX04","EX05"]):
        for k,c in zip(["m","A","C","G"],colors):
            series(a,t[t.model==m],k,k,c,"Amplitude")
        a.set_title(m)
    save(9)


def sensitivity(t):
    u = read("sensitivity/final_response")
    ax = panel("10    Individual shell sensitivity at L = 8",2,11)
    ranges(ax[0],u,"S",[f"J{i}" for i in u.shell],"Dimensionless grid response")
    for i in range(1,6):
        f = t[(t["T"]==625)&(t.metric=="m")].set_index("model")
        lo,hi = f.loc[f"J{i}lo"],f.loc[f"J{i}hi"]
        ax[1].errorbar(hi["mean"]-lo["mean"],i,np.array([0]),xerr=np.hypot(lo.se,hi.se),
                       fmt="o" if lo.status==hi.status=="PASS" else "x",color=blue,capsize=3)
    ax[1].set(yticks=range(1,6),yticklabels=[f"J{i}" for i in range(1,6)],xlabel="m(1.1 Jᵢ) − m(0.9 Jᵢ) at 625 K")
    ax[1].invert_yaxis()
    for a in ax:
        a.axvline(0,color="gray",lw=.7)
    save(10,"Numba  •  left 95% bootstrap on 25 K grid  •  right ± SE  •  × inconclusive")
    p = read("exchange_cutoff/peaks")
    extra = read("sensitivity/confirmation")
    p = pd.concat([p[(p.grid=="matched")&~p.model.isin(extra.model)],extra[extra.metric=="chi_m"]]).sort_values("model")
    a, = panel("11    Matched finite-size indicators at L = 8",h=5.6)
    ranges(a,p,"candidate",p.model,"χₘ grid maximum (K)")
    save(11,"Numba  •  95% bootstrap  •  × inconclusive  •  lo = 0.9 and hi = 1.1  •  EX05 is the unmodified reference")


def competition(t):
    a, = panel("12    Zero-temperature FM and A energy equality")
    x = np.linspace(.6,1.7)
    a.plot(x,-(2*J[1]+8*x*J[3])/(8*J[4]),color=red)
    a.text(.7,1,"FM lower",color=blue)
    a.text(1.4,.28,"A lower",color=red)
    for m,x,y in zip(["EX05","EX04"]+COMP,[1,1,1,1.25,1.5],[1,0,.5,1,1]):
        a.scatter(x,y,color=blue)
        a.annotate(m,(x,y),xytext=(6,5),textcoords="offset points")
    a.set(xlabel="α  (J₄ factor)",ylabel="β  (J₅ factor)",ylim=(-.1,1.45))
    save(12,"Analytic  •  markers locate tested parameters  •  no finite-temperature inference")
    d = read("competing_exchange/map")
    a, = panel("13    Sampled order at L = 8",h=4.5)
    labels = ["EX04","B05","A150","A125","EX05"]
    d = d[d.model.isin(labels)]
    for k,c in zip(["m","A","unclear"],[blue,red,"#808080"]):
        g = d[d.evidence==k]
        a.scatter(g["T"],g.model.map(labels.index),s=20+240*g[["A","m"]].max(axis=1),
                  marker="x" if k=="unclear" else "o",color=c,label=k)
    a.set(yticks=range(5),yticklabels=labels,ylim=(-.6,5),xlabel="Temperature (K)")
    a.legend(ncol=3,frameon=False,loc="upper left")
    save(13,"Numba S2  •  FM starts  •  size tracks larger amplitude  •  dominant channel alone does not establish order")
    ax = panel("14    Selected exchange sections at L = 8",3,12)
    for a,model in zip(ax,COMP):
        for k,c in zip(["m","A"],colors):
            series(a,t[t.model==model],k,k,c,"Amplitude")
        a.set_title(model)
    save(14)


def reliability():
    d = read("statistics/decisions")
    d = d[(d.L==8)&(d.metric.isin(["chi_m","chi_A"]))&(d.start=="fm")]
    ax = panel("15    Independent-chain reliability at L = 8",2,11)
    for flag,c,marker in [("PASS",blue,"o"),("INCONCLUSIVE",red,"x")]:
        v = d[d.status==flag]
        for a,k,label in zip(ax,["ess_min","se"],["Minimum ESS","SE (1/meV)"]):
            a.scatter(v["T"],v[k],s=19,alpha=.65,c=c,marker=marker,label=flag)
            a.set(xlabel="Temperature (K)",ylabel=label,yscale="log")
            a.legend(frameon=False)
    ax[0].axhline(100,color="black",ls="--",lw=.8)
    save(15,"Numba  •  χₘ and χ_A for all FM starts  •  ESS ≥ 100 is one of several requirements")


if __name__=="__main__":
    d = read("statistics/decisions")
    t = read("sensitivity/updated")
    baseline()
    cutoffs(t)
    sensitivity(t)
    competition(t)
    reliability()
