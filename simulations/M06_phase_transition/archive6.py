"""Bundle only M06 checkpoints and MATLAB-compatible traces."""
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
import hashlib
import json
import pandas as pd
from run6 import OUT,RAW
from solver import ROOT,digest


def archive():
    chains=pd.read_csv(OUT/"statistics/chains.csv")
    new=chains[chains.backend.isin(["Octave","Numba"])]
    assert set(new.seed)==set(map(int,[p.name for p in RAW.iterdir()]))
    rows=[]
    path=OUT/"M06_raw.zip"
    with ZipFile(path,"x") as z:
        for r in new.itertuples():
            for p in sorted((RAW/str(r.seed)).rglob("*.*")):
                name=str(p.relative_to(ROOT))
                z.write(p,name,compress_type=ZIP_STORED if p.suffix==".npz" else ZIP_DEFLATED)
                rows.append(dict(seed=r.seed,path=name,sha256=digest(p)))
    with ZipFile(path) as z:
        for row in rows:
            assert hashlib.sha256(z.read(row["path"])).hexdigest()==row["sha256"]
    pd.DataFrame(rows).to_csv(OUT/"statistics/manifest.csv",index=False)
    sha=digest(path)
    (OUT/"SHA256SUMS").write_text(sha+"  "+path.name+"\n")
    print(sha,len(rows),"files")
    print(new.groupby(["backend","L"]).attempts.agg(["size","sum"]))
    times=[json.loads(p.read_text()) for p in (OUT/"mcs").glob("*/timings.json")]
    assert sum(v["attempts"] for v in times)==new[new.backend=="Numba"].attempts.sum()
    print("Numba batches",sum(v["wall"] for v in times),"s")


if __name__=="__main__":
    archive()
