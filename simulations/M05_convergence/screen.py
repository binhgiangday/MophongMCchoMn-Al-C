"""Print seed, T, m, chi_m, Cv and single-chain ESS for e, m, mz, abs_z."""
import json
import sys
from campaign import OUT, RAW
from pilot import load
from solver import material
from observables import estimate, signals, acf

if __name__=="__main__":
    for path in sorted((OUT/"mcs").glob("*/timings.json")):
        if len(sys.argv)>1 and path.parent.name not in sys.argv[1:]:
            continue
        for row in json.loads(path.read_text())["chains"]:
            if row["status"]!="complete":
                continue
            cfg,x = load(RAW/str(row["seed"]))
            y = x[cfg["equil"]:]
            obs = estimate(y,cfg["L"]**3,cfg["T"],material())
            print(cfg["seed"],cfg["T"],*[round(obs[k],5) for k in ("m","chi_m","Cv")],
                  *[round(acf(a)[2]) for a in signals(y).values()])
