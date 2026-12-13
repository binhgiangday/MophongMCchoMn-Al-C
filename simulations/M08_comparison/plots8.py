"""M08 figures. Every plotted series comes from a tabulated source or a named run."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
import pandas as pd
from compare8 import ROOT, OUT, THEORY, RESULTS, REF
from qualify8 import COLUMNS

DIG = ROOT/"data/digitized"
BASE = OUT/"baseline_completion"
FIG = OUT/"figures"
COL = ["#14668b","#c14a22","#0c8272","#8b5495","#66778c","#ac7300"]
plt.rcParams.update({"svg.hashsalt":"M08","font.size":10,"axes.spines.top":False,
    "axes.spines.right":False,"text.color":"#1b3448","axes.labelcolor":"#1b3448",
    "axes.prop_cycle":plt.cycler(color=COL),"axes.titleweight":"bold","legend.frameon":False,
    "legend.fontsize":9,"axes.grid":True,"axes.axisbelow":True,"grid.alpha":.22,"lines.markersize":5})


def sheet(title,source,n=1,height=4.8,rows=1):
    f,ax = plt.subplots(rows,n,figsize=(10,height),layout="constrained")
    f.suptitle(title,fontsize=15,fontweight="bold")
    f.supxlabel(source,fontsize=9,color="#41566b")
    return f,ax


def save(f,name):
    f.savefig(FIG/(name+".png"),dpi=180,metadata={"Software":"M08"})
    svg = FIG/(name+".svg")
    f.savefig(svg,metadata={"Date":None})
    svg.write_text("\n".join(x.rstrip() for x in svg.read_text().splitlines())+"\n")
    plt.close(f)


def current(mc):
    f,(a,b) = sheet("Ideal τ-MnAl   /   Magnetization magnitude at zero field",
        "Numba MC • Nieves parameters • open symbols at left show M04 pilots • right bars show ±1 SE",2)
    pilot = pd.read_csv(RESULTS/"M04/temperature_scan/final_summary.csv")
    for i,(L,g) in enumerate(pilot.groupby("L")):
        a.plot(g["T"],g.m,"o-",lw=1,mfc="white",label=f"L = {L} pilot",color=COL[2+i])
    t = mc[mc.source=="M05 decisions"]
    a.scatter(t["T"],t["mean"],label="L = 8   M05",zorder=5)
    for L,g in mc[mc.source!="M05 decisions"].groupby("L"):
        b.errorbar(g["T"],g["mean"],yerr=g.se,fmt="o-",lw=1,capsize=2,label=f"L = {L}")
    for ax in [a,b]:
        ax.set(xlabel="Temperature (K)",ylabel="⟨|Σs|⟩ / N")
        ax.legend()
    save(f,"01_current")
    f,axes = sheet("Magnetization on the original normalized scales",
        "B • markers read from each figure, no renormalization • black dots show L = 8 project MC (0 T)",2,5.2)
    d = pd.read_csv(DIG/"normalized.csv")
    for ax,name,loc in zip(axes,["Nieves","Javaid"],["Nieves 2017 • Fig. 8","Javaid 2025 • Fig. 2"]):
        for i,((sample,method),g) in enumerate(d[d.source==name].groupby(["composition","method"])):
            field = "" if name=="Javaid" else f" • {g.field_T.iloc[0]:g} T"
            ax.scatter(g.T_K,g.ratio,marker=["s","^","D"][i],s=14,label=f"{sample}  {method}{field}")
        m = mc[mc.L==8]
        ax.scatter(m["T"],m["mean"],color="#162938",s=13)
        ax.set(title=loc,ylabel="M(T) / M(0)",xlabel="Temperature (K)",ylim=(-.03,1.06))
        ax.legend(loc="lower left")
    save(f,"02_normalized")


def properties(ref,derived):
    k = ref[ref.source=="Kim 2022"]
    j = ref[(ref.dataset_id=="javaid2025_tc")&(ref.source_location=="Table 1")]
    g = j[(j.property=="μ0Ms")&(j.temperature_K=="300")]
    x = derived.iloc[1]
    f,(a,b) = sheet("Magnetization at 300 K   /   volume and mass scales",
        "Project L = 8 MC vs Javaid Table 1 (DFT + MC) • Kim Table 3, equiatomic host, Brillouin model • no density assumed",2)
    names = ["Project Mn50Al50",*g.composition]
    vals = [x.J_T,*g.value]
    a.barh(names,vals,color=[COL[0]]+[COL[2]]*3)
    a.bar_label(a.containers[0],fmt="%.3f",padding=4)
    a.set(xlim=(0,1),xlabel="Polarization (T)")
    a.invert_yaxis()
    g = k[k.property=="σs"]
    b.plot(g.carbon_at_pct,g.value,"o-",color=COL[1])
    b.set(xlabel="Kim • carbon (at.%)",ylabel="Specific magnetization (emu/g)")
    save(f,"03_room_temperature")
    f,axes = sheet("Javaid   /   Theoretical properties of three supercells",
        "Table 1 • DFT, MC, Callen–Callen scaling and energy-product estimate • C₂ in the last label means 2/202 atoms",2,6.6,2)
    for ax,q,u in zip(axes.flat,["Tc","μ0Ms","Ku","BHmax"],["MC transition (K)","Polarization (T)","Anisotropy (MJ/m³)","Energy product (kJ/m³)"]):
        s = j[j.property==q]
        for i,T in enumerate(s.temperature_K.unique()):
            z = s[s.temperature_K==T]
            xx = np.arange(3)
            ax.bar(xx if q=="Tc" else xx+.34*(i-.5),z.value,width=.35,label=f"{T} K")
            ax.set_xticks(xx,z.composition)
        ax.set_title(u)
        if q!="Tc":
            ax.legend(ncol=2,loc="upper right")
        ax.set_ylim(0,s.value.max()*1.35)
    save(f,"06_javaid")
    for name,fields,units,title in [
        ("07_kim_tc",["Tc"],["Mean-field temperature (K)"],"Kim   /   Mean-field Curie temperature"),
        ("08_kim_properties",["σs","Ku"],["Specific magnetization (emu/g)","Anisotropy (MJ/m³)"],"Kim   /   Modeled properties at 300 K")]:
        f,axes = sheet(title,"Table 3 • (Mn₀.₅Al₀.₅)₁₀₀₋ₓCₓ • lines connect calculated concentrations",len(fields))
        for i,(ax,q,u) in enumerate(zip(np.atleast_1d(axes),fields,units)):
            g = k[k.property==q]
            ax.plot(g.carbon_at_pct,g.value,"o-",color=COL[i])
            ax.set(xlabel="Carbon x (at.%)",ylabel=u,xticks=g.carbon_at_pct)
            ax.margins(y=.16,x=.10)
            for r in g.itertuples():
                ax.annotate(f"{r.value:g}",(r.carbon_at_pct,r.value),xytext=(0,9),textcoords="offset points",ha="center")
        save(f,name)
    f,ax = sheet("Reported magnetic temperatures by composition",
        "Source values only • nominal at.% C • different host stoichiometries and methods • no common trend fit",height=5.6)
    t = ref[(ref.property.isin(["Tc","Tp"]))&ref.carbon_at_pct.notna()]
    for i,((name,method,q),g) in enumerate(t.groupby(["source","reference_type","property"])):
        label = "50:50 host" if name.startswith("Kim") else ", ".join(g.composition)
        ax.scatter(g.carbon_at_pct,g.value,marker="os^DvxP*"[i],s=82 if "Choi" in name else 40,
                   label=f"{name} • {method} {q}\n{label}",alpha=.85,color=COL[i%6])
    ax.set(xlabel="Carbon (at.%)",ylabel="Temperature (K)")
    ax.legend(loc="center left",bbox_to_anchor=(1,0.5))
    save(f,"05_composition")


def published():
    t = pd.read_csv(DIG/"pasko_F4.csv")
    f,axes = sheet("Pasko   /   Mn54Al44C2 melt-spun ribbon",
        "Fig. 4 • VSM at 1.4 T, 5 K/min • inset repeats a portion of the sweep • structural transition on heating",2)
    for ax,panel in zip(axes,["main","inset"]):
        for branch,g in t[t.panel==panel].groupby("branch"):
            ax.plot(g.T_K,g.J_mT,"o-",ms=3,lw=.9,label=branch)
        if panel=="inset":
            ax.axvline(786,lw=1,ls="--",color=COL[3],label="ε → τ near 786 K")
        ax.set(title=panel.capitalize(),xlabel="Temperature (K)",ylabel="Polarization J (mT)")
        ax.legend()
    save(f,"09_pasko")
    s = pd.read_csv(DIG/"javaid_S2.csv")
    f,axes = sheet("Javaid   /   Exchange markers and unresolved groups",
        "SI Fig. S2 • approximate centers ± graphical extent • crosses mark clouds • identities and multiplicities unknown",3)
    for ax,(sample,g) in zip(axes,s.groupby("composition",sort=False)):
        for kind,u in g.groupby("kind"):
            cloud = kind.startswith("unresolved")
            ax.errorbar(u.distance_A,u.J_meV,xerr=u.dx_A,yerr=u.dJ_meV,fmt="x" if cloud else "o",capsize=2,
                        lw=1,color=COL[int(cloud)])
        ax.axhline(0,lw=.7,color=COL[4])
        ax.set(title=sample,xlabel="Mn–Mn distance (Å)",ylabel="Plotted J (meV)")
    save(f,"10_exchange")
    g = pd.read_csv(OUT/"exchange_dataset_qualification/gates.csv")
    f,ax = sheet("Can this dataset define a spin Hamiltonian?",
        "M08 • V verified   /   P partial   /   U unresolved • every column must be V for use",height=6.7)
    v = g[COLUMNS].to_numpy()
    ax.imshow(np.vectorize({"V":2,"P":1,"U":0}.get)(v),cmap=ListedColormap(["#f2d4ca","#f4e7bd","#a3dbcf"]),aspect="auto")
    ax.set_xticks(range(10),COLUMNS,rotation=28,ha="right")
    ax.set_yticks(range(len(g)),[f"{k.split('_')[0]}   {c}" for k,c in zip(g.dataset_id,g["sample"])])
    ax.grid(False)
    for (i,j),value in np.ndenumerate(v):
        ax.text(j,i,value,ha="center",va="center")
    save(f,"11_eligibility")


def diagnostics(ref,derived):
    p = pd.read_csv(BASE/"peaks.csv")
    f,ax = sheet("Finite-lattice peak indicators and published reference temperatures",
        "Nieves Hamiltonian • Numba • bars span 95% bootstrap grid selections • open markers indicate unresolved peaks")
    for i,(k,g) in enumerate(p.groupby("metric")):
        for n,r in enumerate(g.itertuples()):
            ax.errorbar(r.L+.24*(2*i-1),r.candidate,yerr=[[r.candidate-r.low],[r.high-r.candidate]],capsize=4,
                        fmt=["s","o"][i],color=COL[i],mfc=COL[i] if r.status=="PASS" else "white",
                        label=["Heat capacity","Magnitude fluctuation"][i] if n==0 else None)
    for i,row in enumerate(ref[(ref.source=="Nieves 2017")&(ref.property=="Tc")].itertuples()):
        ax.axhline(row.value,color=COL[2+i],ls="--",lw=1,label=f"Nieves • {row.reference_type} {row.value:g} K")
    ax.set(xlabel="Linear size L (cells)",ylabel="Temperature (K)",xticks=sorted(p.L.unique()),ylim=(575,672))
    ax.legend(bbox_to_anchor=(1,.95),loc="upper left")
    save(f,"04_finite_size")
    old = pd.read_csv(RESULTS/"M07/baseline_completion/confirm.csv")
    new = pd.read_csv(BASE/"decisions.csv")
    f,(a,b) = sheet("L = 20   /   Stability at 615 K",
        "Numba MC • Mn50Al50 • first half vs full sample, ±1 SE • dashed line marks the drift tolerance",2)
    ks = ["m","m2","m4","chi_m","Qm","Cv"]
    for i,t in enumerate([old,new]):
        g = t[(t.L==20)&(t["T"]==615)].set_index("metric").loc[ks]
        r = g.loc["chi_m"]
        label = ["M07 S5","M08 S6"][i]
        a.errorbar(np.arange(2)+.06*(2*i-1),[r.half_mean,r["mean"]],yerr=[r.half_se,r.se],
                   fmt="o-",capsize=4,label=label)
        b.bar(np.arange(len(ks))+.17*(2*i-1),np.abs(g["mean"]-g.half_mean)/g.tolerance,.34,label=label)
    a.set_xticks([0,1],["First half","Full"])
    a.set_ylabel("Magnitude fluctuation (1/meV)")
    a.margins(x=.3)
    b.axhline(1,ls="--",color=COL[4])
    b.set_xticks(range(len(ks)),["m","m²","m⁴","χₘ","Qₘ","Cᵥ"])
    b.set_ylabel("Absolute shift / tolerance")
    a.legend(loc="lower right")
    b.legend()
    save(f,"12_drift")
    f,(a,b) = sheet("Sampling uncertainty   /   What the intervals cover",
        "M05 L = 8 FM at 300 K, fixed polarization scale • right panel uses M06–M08 grid resampling (1,500 draws per size)",2)
    f.get_layout_engine().set(wspace=.08)
    v,lo,hi = 1000*derived.delta_T.iloc[1:].to_numpy()
    a.errorbar(v,0,xerr=[[v-lo],[hi-v]],fmt="o",capsize=6)
    a.set(yticks=[],xlabel="Project − Javaid Mn100Al100 (mT)",title="MC-only central 95% interval",ylim=(-1,1))
    a.text(v,.22,f"{v:.2f} mT",ha="center")
    a.text(.5,.15,"Published 0.81 T held fixed\nModel and rounding errors excluded",transform=a.transAxes,ha="center")
    nodes = pd.read_csv(OUT/"statistics/bootstrap_nodes.csv")
    for i,L in enumerate(nodes):
        freq = nodes[L].value_counts(normalize=True).sort_index()
        b.bar(freq.index+1*(i-1.5),100*freq,width=.95,label=f"L = {L}")
    b.set(title="Magnitude peak selections",xlabel="Grid temperature (K)",ylabel="Draws (%)",ylim=(0,110))
    b.legend()
    save(f,"13_uncertainty")


if __name__=="__main__":
    data = pd.read_csv(REF,keep_default_na=False,dtype={"temperature_K":str})
    data["value"] = pd.to_numeric(data.value,errors="coerce")
    data["carbon_at_pct"] = pd.to_numeric(data.carbon_at_pct,errors="coerce")
    derived = pd.read_csv(THEORY/"derived.csv")
    current(pd.read_csv(THEORY/"project_mc.csv"))
    properties(data,derived)
    published()
    diagnostics(data,derived)
    print("13 figures in PNG + SVG")
