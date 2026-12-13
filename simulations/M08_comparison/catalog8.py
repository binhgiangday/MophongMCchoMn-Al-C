"""Single-source transcriptions with locators. All material inputs remain in standardized/."""
from pathlib import Path
import hashlib
import sys
import numpy as np
import pandas as pd

DATA = Path("data")
LIT = DATA/"literature"
OUT = Path("results/M08")
SRC = OUT/"literature_verification"
# Local file numbers are independent of repository paths. No Drive IDs or papers in Git.
SOURCES = {
    "nieves2017_tau_mnal":("4.pdf","Nieves 2017","10.1103/PhysRevB.96.224411","II.A; Table I; III Eq 3; Fig 8; references 2 34 35"),
    "javaid2025_tc":("37.pdf","Javaid 2025","10.1016/j.jmmm.2025.172921","Sections 2 and 3; Table 1; Fig 1 and 2; availability"),
    "javaid2025_exchange":("1.docx","Javaid 2025 SI","10.1016/j.jmmm.2025.172921","Table S1 and Fig S2; DOCX cached pagination"),
    "kim2022_tc":("33.pdf","Kim 2022","10.1016/j.jallcom.2022.165773","Accepted manuscript S0925838822021648 pp 5-7 and 20 Table 3; Crossref PII"),
    "pasko2013_temperatures":("18.pdf","Pasko 2013","10.1051/epjconf/20134006008","pp 1-4 Table 1 Figs 3-5; no Fig 6"),
    "edstrom2014_exchange":("2.pdf","Edström 2014","10.1103/PhysRevB.90.014402","014402-2 Table I; -3 Fig 4"),
    "anand2014_exchange":("41.pdf","Anand 2014","10.1016/j.jallcom.2014.01.251","pp 235-236 Sec 3.3 Table 1"),
    "adhikary2025_exchange":("30.pdf","Adhikary 2025","10.1007/s00339-025-08777-4","p 3 Eq 1 and p 9 Fig 4"),
    "choi2023_exchange":("34.pdf","Choi 2023","10.1016/j.jmmm.2023.171513","Accepted manuscript S0304885323011630 pp 7 and 14 Table IV"),
    "kuo1992":("6.pdf","Kuo 1992","10.1016/0304-8853(92)90053-Q","pp 183-185 experiment and Fig 3"),
    "pareti1986":("8.pdf","Pareti 1986","10.1063/1.336723","pp 3825 and 3827 Sec II and Fig 7"),
    "crew1995":("10.pdf","Crew 1995","10.1016/S0956-716X(99)80057-0","pp 315-317 Table 1 Fig 2"),
    "kohmoto2011":("16.pdf","Kohmoto 2011","10.1088/1742-6596/266/1/012016","printed pp 2-5 Figs 4-5"),
    "jian2015":("21.pdf","Jian 2015","10.1016/j.jallcom.2014.10.138","pp 524-528 Figs 7-8"),
    "koch1960":(None,"Koch 1960","10.1063/1.1984610","Crossref abstract only; no direct Tc verification")
}
rows = []


def add(key,comp,page,loc,method,prop,value,unit,T="NA",C="NA",field="NA",limit="",factor=1,si=None,kind="A",status="verified"):
    rows.append(dict(dataset_id=key,composition=comp,property=prop,value=value,unit=unit,
                     reference_type=method,source_location=loc,carbon_at_pct=C,temperature_K=T,
                     applied_field_T=field,provenance_type=kind,DOI_or_article_id=SOURCES[key][2],
                     verification_status=status,page=page,source=SOURCES[key][1],
                     standardized_value=value if factor==1 else float(value)*factor,
                     standardized_unit=si or unit,limitations=limit))


def theoretical():
    n = "nieves2017_tau_mnal"
    c = "Mn50Al50"
    for i,r in pd.read_csv(DATA/"standardized/nieves2017_exchange.csv").iterrows():
        for prop,val,unit in [("J"+str(i+1),r.J_standard_meV,"meV"),("z"+str(i+1),r.coordination_number,"neighbors")]:
            add(n,c,"224411-3","Table I","DFT exchange model",prop,val,unit,C=0,limit="Mn lattice; do not rescale by moment")
    for prop,val,u in [("a",2.755,"Å"),("b",2.755,"Å"),("c",3.473,"Å"),("Mn site",2.352,"μB"),
                       ("Al site",-.056,"μB"),("effective Mn",2.296,"μB")]:
        add(n,c,"224411-3","Table I","DFT model",prop,val,u,C=0,limit="ideal equiatomic")
    for v,p,loc in [(39,"224411-3","Table I"),(39.8,"224411-5","Section III")]:
        add(n,c,p,loc,"DFT model","atomic anisotropy",v,"1e-24 J/atom",0,0,
            limit="Section III selected; discrepancy retained",factor=1e-24/1.602176634e-22,si="meV/spin")
    add(n,c,"224411-2","Section II.A","DFT","Ku",1.51,"MJ/m3",0,0,limit="bulk uniaxial",factor=1e6,si="J/m3")
    add(n,c,"224411-2","Section II.A","DFT","μ0Ms",1.02,"T",0,0,limit="reported rounded")
    add(n,c,"224411-5","Section III and Fig 8","ASD","Tc",660,"K",C=0,field=0,limit="40³ spins")
    add(n,c,"224411-5","Section III","ASD","lattice","40 x 40 x 40","spins per axis",C=0,field=0,limit="finite simulation")
    add(n,"MnAl; exact Tc sample NA","224411-5","Section III ref 2","experiment cited","Tc",653,"K",
        limit="Reported by Nieves; Koch abstract lacks this number; sample not verified",status="verified citation only")
    add("koch1960","Mn1.11Al0.89","abstract","Crossref abstract","experiment metadata","approximate tau composition",
        "1.11:0.89","Mn:Al",limit="Cannot assign to specific 653 K measurement",status="abstract only")
    labels = ["Mn100Al100","Mn104Al96","Mn104Al96C2"]
    triples = [(600,1.02,.81,1.65,.83,102.10,64.69),(630,.96,.80,1.77,1.02,90.32,62.94),
               (610,.95,.78,1.75,.95,89.28,59.36)]
    fields = [("Tc","K","NA","published MC"),("μ0Ms","T",0,"DFT"),("μ0Ms","T",300,"DFT + published MC"),
              ("Ku","MJ/m3",0,"DFT SOC"),("Ku","MJ/m3",300,"Callen-Callen from MC"),
              ("BHmax","kJ/m3",0,"ideal estimate from DFT"),("BHmax","kJ/m3",300,"ideal estimate from MC")]
    for i,(comp,vals) in enumerate(zip(labels,triples)):
        carbon = 200/202 if i==2 else 0
        for (prop,u,T,method),val in zip(fields,vals):
            add("javaid2025_tc",comp,3,"Table 1",method,prop,val,u,T,carbon,limit="model only; n≈3; BH assumes 0.7 Ms",
                factor={"Ku":1e6,"BHmax":1e3}.get(prop,1),si={"Ku":"J/m3","BHmax":"J/m3"}.get(prop))
        for site,val in [("Mn(N)",2.37),("Mn(Anti)",-3.01),("Mn(C)",-2.02)][:i+1]:
            add("javaid2025_exchange",comp,"SI 2","Table S1","DFT site moment",site,val,"μB",0,carbon,
                limit="Signed projection; Mn(C) nearest to C; not a separate negative spin magnitude")
    for prop,v,u in [("a",2.750,"Å"),("c",3.474,"Å"),("supercell","5 x 5 x 4","primitive cells"),("n",3,"dimensionless")]:
        add("javaid2025_tc","Javaid parent",2,"Section 2","DFT geometry or scaling",prop,v,u,limit="Parent cell; n approximate")
    add("javaid2025_tc",labels[2],2,"Section 3","DFT geometry","C to Mn antisite distance",1.87,"Å",C=200/202,limit="approximate; positions unavailable")
    for x,tc,ms,ku in [(0,685,137.96,1.11),(.78,642,135.50,1.07),(1.54,614,132.64,1.05),(2.33,590,129.14,1.02),(3.03,572,126.42,1.01)]:
        for prop,v,u,tmp,method,scale,si in [("Tc",tc,"K","NA","MFA",1,"K"),("σs",ms,"emu/g",300,"Brillouin model",1,"A m2/kg"),
                                            ("Ku",ku,"MJ/m3",300,"thermal scaling Eq 4",1e6,"J/m3")]:
            add("kim2022_tc","(Mn0.5Al0.5)100-xCx",20,"Table 3; methods pp 5-7",method,prop,v,u,tmp,x,
                limit="Nominal x at.%; no density conversion",factor=scale,si=si)
    for prop,v,u in [("J0",4.88,"mRy"),("Tc",685,"K")]:
        add("choi2023_exchange","MnAl",14,"Table IV","MFA" if prop=="Tc" else "aggregate exchange",prop,v,u,C=0,
            limit="J0 summed; not a pair")
    add("edstrom2014_exchange","Mn1.14Al0.86","014402-2","Table I","published MC","Tc",670,"K",C=0,
        limit="Mn-rich; no numerical equiatomic MnAl Tc in that column")
    for i,(n,R,d,j,jh) in enumerate([(8,"1/2 1/2 1/2",2.659,4.423,-.612),(4,"1 0 0",2.771,3.498,.601),
        (2,"0 0 1",3.597,6.746,1.158),(4,"1 1 0",3.919,5.107,.877),(8,"1 0 1",4.541,-2.978,-.511),
        (16,"3/2 1/2 1/2",4.736,3.679,-.509),(8,"1 1 1",5.319,1.763,.3023)],1):
        for prop,v in [("J_R",j),("JH_R",jh)]:
            add("anand2014_exchange","Mn0.54Al0.46",236,"Table 1","DFT linear response",prop+str(i),v,"meV",C=0,
                limit=f"n={n}; R=({R}); d={d} Å; spin {'down' if i in [1,6] else 'up'}; different normalization")


def experiments():
    for prop,v,u,page,loc,T,B,note in [
        ("Tc",592,"K",3,"Fig 5","NA",1.4,"cooling J² ferro-side intercept"),
        ("Tp",610,"K",3,"Fig 5","NA",1.4,"cooling inverse J paramagnetic intercept"),
        ("epsilon to tau",786,"K",3,"Fig 4 inset","NA",1.4,"structural on heating"),
        ("μ0Hc",.19,"T",4,"Conclusion",300,"NA","both anneals"),
        ("μ0Hc",.23,"T",4,"Conclusion",100,"NA","in situ then cooled"),
        ("tau fraction",100,"wt.%",2,"Table 1 HT","NA","NA","XRD after 823 K furnace anneal"),
        ("epsilon fraction",100,"wt.%",2,"Table 1 AQ","NA","NA","XRD before heating"),
        ("ramp",5,"K/min",3,"Fig 4 discussion","NA",1.4,"300 to 900 K then cooling; not furnace ramp")]:
        add("pasko2013_temperatures","Mn54Al44C2",page,loc,"experiment XRD" if u=="wt.%" else "experiment VSM",
            prop,v,u,T,2,B,note)
    add("kuo1992","Mn55Al45",185,"Fig 3 discussion","experiment","Tc",635,"K",C=0,field=.8,limit="near; resistivity and M(T); composition per Nieves ref 34")
    for prop,v,u,scale,si in [("Ms",442,"kA/m",1000,"A/m"),("Mr",203,"kA/m",1000,"A/m"),
                              ("Hc",271,"kA/m",1000,"A/m"),("BHmax",10.3,"kJ/m3",1000,"J/m3")]:
        add("crew1995","Mn70.7Al28.2C1.1 wt.%",317,"Alloy B discussion; Fig 2; Table 1 p316","experiment VSM",prop,v,u,
            limit="24 h milling; compact; ageing 600 °C 10 min; not atomic %",factor=scale,si=si)
    for prop,v,u,x,scale,unit in [("σs",66,"emu/g",0,1,"A m2/kg"),("σs",52,"emu/g",4,1,"A m2/kg"),
        ("σ16",40,"emu/g",4,1,"A m2/kg"),("Hc",2.6,"kOe",4,1e6/(4*np.pi),"A/m")]:
        add("kohmoto2011",f"Mn{55-x//2}Al{45-x//2}C{x}",4,"Fig 5 and discussion (PDF 5)","experiment VSM",prop,v,u,C=x,
            limit="10 h milling; σ16 at 16 kOe; σs extrapolation; thermal protocol differs by section",factor=scale,si=unit)
    for prop,v,u in [("Mr",54.8,"A m2/kg"),("μ0iHc",.28,"T")]:
        add("jian2015","Mn53.3Al45C1.7",526,"Figs 7-8 discussion","experiment VSM",prop,v,u,"RT",1.7,
            limit="5 h milled; 773 K 30 min; aligned; field sweep up to 2 T")


def write(folder):
    sources = []
    for key,(f,author,doi,loc) in SOURCES.items():
        sources.append(dict(dataset_id=key,source=author,doi=doi,examined=loc,local_alias=f or "NA",
                            sha256=hashlib.sha256((folder/f).read_bytes()).hexdigest() if f else "NA"))
    pd.DataFrame(sources).to_csv(SRC/"sources.csv",index=False)
    t = pd.DataFrame(rows)
    assert len(t[t.source.eq("Kim 2022")])==15
    assert not t.duplicated(["dataset_id","composition","property","temperature_K","carbon_at_pct","source_location"]).any()
    for file,table in [(DATA/"reference_values.csv",t),(DATA/"experimental/measurements.csv",t[t.reference_type.str.startswith("experiment")]),
                       (LIT/"published.csv",t[~t.reference_type.str.startswith("experiment")])]:
        table.to_csv(file,index=False,float_format="%.12g")
    print("verified and scoped records",len(t),"sources",len(sources))


if __name__=="__main__":
    theoretical()
    experiments()
    write(Path(sys.argv[1]))
