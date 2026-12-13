"""Compare explicitly selected observables on native scales. No curve fitting or extrapolation."""
import numpy as np
import pandas as pd
from solver import ROOT, material

RESULTS = ROOT/"results"
OUT = RESULTS/"M08"
THEORY = OUT/"theoretical_comparison"
EXP = OUT/"experimental_comparison"
REF = ROOT/"data/reference_values.csv"


def magnetization():
    g = pd.read_csv(OUT/"baseline_completion/grid.csv")
    g = g[g.metric=="m"].copy()
    g["source"] = np.where(g.measure==200000,"M08 S6","M07 grid incl. M06")
    old = pd.read_csv(RESULTS/"M05/finite_size/decisions.csv")
    a = old[(old.L==8)&(old.start=="fm")&(old.metric=="m")&old["T"].isin([300,900])].copy()
    assert len(a)==2 and (a.status=="PASS").all()
    a["source"] = "M05 decisions"
    t = pd.concat([g,a]).sort_values(["L","T"])
    assert not t.duplicated(["L","T"]).any()
    t = t[["source","backend","ids","L","T","mean","se","low","high","status"]].copy()
    p = material()
    t["Ms_Am"] = t["mean"]*p["Ms"]
    t["polarization_T"] = p["mu0"]*t.Ms_Am
    t["SE_T"] = p["mu0"]*p["Ms"]*t.se
    t.to_csv(THEORY/"project_mc.csv",index=False)
    return t[t["T"]==300].iloc[0]


def properties(a):
    p = material()
    ref = pd.read_csv(REF)
    n = ref[ref.dataset_id=="nieves2017_tau_mnal"]
    K0 = float(n.loc[n.property=="Ku","standardized_value"].item())
    java = ref[(ref.dataset_id=="javaid2025_tc")&(ref.composition=="Mn100Al100")&(ref.property=="μ0Ms")]
    rows = []
    for T,case,m in [(0,"aligned",1.),(300,"estimate",a["mean"]),(300,"low",a.low),(300,"high",a.high)]:
        M = p["Ms"]*m
        J = p["mu0"]*M
        K = K0*m**3
        other = float(java.loc[java.temperature_K.astype(str)==str(T),"value"].item())
        rows.append(dict(T_K=T,case=case,m=m,M_Am=M,J_T=J,Javaid_T=other,delta_T=J-other,
                         Ku_Jm3=K,HA_Am=2*K/J,mu0HA_T=2*K/M,ideal_BH_Jm3=J**2/(4*p["mu0"]),
                         required_H_Am=M/2,provenance="C",source="Nieves + aligned" if T==0 else "Nieves + M05 L8 FM",
                         interval="M05 MC only" if T else "NA"))
    df = pd.DataFrame(rows)
    df.to_csv(THEORY/"derived.csv",index=False)
    print(df.to_string(index=False))


def comparisons():
    rows = [
        ("MC L20 S5 vs S6","chi_m at 615 K","direct","same Hamiltonian and size; independent seeds; S5 drift"),
        ("MC across sizes","m(T) and T*(L)","limited","different L and grid spacing; bootstrap conditional on nodes"),
        ("Nieves Fig 8 ASD","m(T) and 660 K","limited","40 cubed ASD at 0 T; finite L and criteria differ"),
        ("Nieves via Koch","653 K","context","cited experimental number only; measurement details unknown"),
        ("Nieves via Kuo and Pareti","M(T)/M(0)","context","Mn excess; phase and measurement fields; secondary normalization"),
        ("Javaid Mn100Al100","MC ratio and polarization","limited","same nominal composition; different exchange and scale; no joint error model"),
        ("Javaid defect cells and Edström","Tc and M","context","antisites; C; different exchange"),
        ("Kim and Choi","Tc","context","MFA instead of finite grid MC; chemistry differs across series"),
        ("Kim and Kohmoto","mass moment vs J","incompatible","matched density unavailable"),
        ("Pasko cooling","J(T) and Tc","context","Mn54Al44C2 ribbon after transformation; 1.4 T"),
        ("Pasko heating and Tp","fixed-phase Tc","incompatible","structural change or paramagnetic intercept"),
        ("Crew; Kohmoto; Jian","hysteresis vs equilibrium","incompatible","microstructure; phase fractions; demagnetization protocol"),
        ("M07 J perturbations","carbon calibration","incompatible","D hypothetical only")]
    pd.DataFrame(rows,columns=["source","observable","class","limits"]).to_csv(EXP/"comparability.csv",index=False)
    p = pd.read_csv(ROOT/"data/digitized/pasko_F4.csv")
    ends = p.groupby(["branch","panel"]).agg(points=("T_K","size"),min_T=("T_K","min"),max_T=("T_K","max"),
        min_J_mT=("J_mT","min"),max_J_mT=("J_mT","max"),dT_K=("dT_K","max"),dJ_mT=("dJ_mT","max"))
    ends.to_csv(EXP/"branch_windows.csv")
    print(ends.to_string())


if __name__=="__main__":
    properties(magnetization())
    comparisons()
