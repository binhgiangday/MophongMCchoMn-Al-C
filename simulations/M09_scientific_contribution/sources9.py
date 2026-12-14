"""Optional offline source identity check using legal local copies from M08."""
import sys
from pathlib import Path
import pandas as pd
from solver import ROOT,digest

where = Path(sys.argv[1])
sources = pd.read_csv(ROOT/'results/M08/literature_verification/sources.csv')
for r in sources.itertuples():
    if r.source.split()[0] in ['Nieves','Edström','Anand','Javaid','Kim','Pasko']:
        assert digest(where/r.local_alias)==r.sha256
        print('PASS',r.source,r.doi,r.examined)
sato = Path(sys.argv[2])
assert digest(sato)=='80f43978bca88dab523363f24345805ee080c8d9b46e1383409bc692e0331c0c'
print('PASS Sato et al. Sci Rep 10 12489',digest(sato))
