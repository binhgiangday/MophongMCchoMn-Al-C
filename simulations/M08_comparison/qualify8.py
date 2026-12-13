"""Publish criteria per dataset, retaining registry compatibility with M00 plain CSV."""
import pandas as pd
from catalog8 import DATA, OUT, SOURCES

# V sufficient, P partial, U unestablished. A verified number alone is not a verified model.
COLUMNS = "composition geometry moments pairs connectivity cutoff Hamiltonian normalization anisotropy provenance".split()
GATES = [
    ("nieves2017_tau_mnal","Mn50Al50","VVVVVVVVVV","Verified five-shell effective Mn spin lattice and directed pair sum; Section III anisotropy"),
    ("javaid2025_exchange","Mn100Al100","VVPPUUPPPV","Only three resolved plot marks; no complete numerical list or cutoff; runtime UCF and anisotropy needed"),
    ("javaid2025_exchange","Mn104Al96","VPPPUUPPPV","Missing relaxed positions and identities of four antisites; overlapping exchange clouds"),
    ("javaid2025_exchange","Mn104Al96C2","VPPPUUPPPV","Missing coordinates including C and displaced Mn; no indexed bonds or actual input files"),
    ("edstrom2014_exchange","MnAl / Mn1.14Al0.86","VPPPUUPPPV","Fig 4 and Table I give trends and sublattice evidence; no validated complete transfer"),
    ("anand2014_exchange","Mn0.54Al0.46","VPPVPPPPUV","Seven pairs; occupancy and reference-spin mapping unresolved; no justified terminal cutoff or matching anisotropy"),
    ("adhikary2025_exchange","MnAl","VPPPUUVPPV","Eq 1 and plot only; pair mapping missing; Fe variants out of scope"),
    ("choi2023_exchange","MnAl","VPPUPUPPPV","J0 aggregate; neighbor counts do not split the sum"),
    ("kim2022_tc","(Mn0.5Al0.5)100-xCx","VPPUUUPPPV","MFA and property model; no pair matrix"),
    ("pasko2013_temperatures","Mn54Al44C2","VPUUUUUUUV","Measured properties and phase structure only"),
]
EXTRA = [
    ("kuo1992","Mn55Al45","Fig 3 p185","verified","Cast; near 635 K; finite field"),
    ("pareti1986","Mn70.5Al29.5 wt.% series","Fig 7 p3827","verified","Different composition units; secondary curve in Nieves"),
    ("koch1960","Mn1.11Al0.89 approximate","Crossref abstract","unverified","Abstract inspected; full Tc protocol unavailable"),
    ("crew1995","Mn70.7Al28.2C1.1 wt.%","Table 1 and Fig 2","verified","Mechanical alloying; mass fractions"),
    ("kohmoto2011","C(x)Mn(55-0.5x) balance Al","Fig 5 and discussion","verified","Methods and discussion differ on heat treatment"),
    ("jian2015","Mn53.3Al45C1.7","Figs 7 and 8","verified","Oriented ball milled powder"),
]


def qualify():
    gate = []
    for key,sample,flags,reason in GATES:
        assert len(flags)==10
        gate.append(dict(dataset_id=key,sample=sample,doi=SOURCES[key][2],**dict(zip(COLUMNS,flags)),
                         simulation_eligible=flags=="V"*10,reason=reason))
    g = pd.DataFrame(gate)
    assert list(g[g.simulation_eligible].dataset_id)==["nieves2017_tau_mnal"]
    g.to_csv(OUT/"exchange_dataset_qualification/gates.csv",index=False)
    return g


def registry(g):
    p = DATA/"source_registry.csv"
    t = pd.read_csv(p,dtype=str,keep_default_na=False).set_index("dataset_id")
    updates = {
        "javaid2025_exchange":("partial","Verified Fig S2; category B only; missing complete indexed exchange"),
        "javaid2025_tc":("verified","Table 1 theoretical reference; see methods"),
        "edstrom2014_exchange":("partial","Table I and Fig 4 inspected; atom mapping incomplete"),
        "anand2014_exchange":("partial","Table 1 verified; distinct J_R and JH_R; occupancy unresolved"),
        "adhikary2025_exchange":("partial","Eq 1 and Fig 4 inspected; no validated pair list"),
        "choi2023_exchange":("verified","Sum J0 only; no unique pairs; DOI 10.1016/j.jmmm.2023.171513"),
        "kim2022_tc":("verified","MFA Table 3; PII S0925838822021648"),
        "pasko2013_temperatures":("verified","Measured heating and cooling; no Fig 6 in this edition")}
    for key,fields in updates.items():
        t.loc[key,["verification_status","notes"]] = fields
    t.loc["javaid2025_exchange","composition"] = "Mn100Al100; Mn104Al96; Mn104Al96C2"
    t.loc["anand2014_exchange","composition"] = "Mn0.54Al0.46"
    for key,c,loc,status,notes in EXTRA:
        t.loc[key] = [SOURCES[key][2],c,loc,"reference",status,"false",notes]
    assert list(t[t.simulation_eligible=="true"].index)==list(g[g.simulation_eligible].dataset_id)
    assert all("," not in v for v in t.to_numpy().ravel())
    t.to_csv(p)


if __name__=="__main__":
    registry(qualify())
