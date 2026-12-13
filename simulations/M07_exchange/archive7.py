"""Account for unique production attempts and verify every delivered member."""
import json
import hashlib
import zipfile
from pathlib import Path
import pandas as pd
from base7 import RAW, OUT
from solver import ROOT, digest


def audit():
    st = OUT/"statistics"
    c = pd.read_csv(st/"chains.csv")
    b = pd.read_csv(st/"blocks.csv")
    assert c.seed.is_unique and len(c)==627
    assert set(c.seed)==set(b.seed)=={int(f.name) for f in RAW.iterdir()}
    assert not b.duplicated(["seed","block"]).any() and (b.groupby("seed").size()==20).all()
    rows = []
    for p in sorted((OUT/"mcs").glob("*/timings.json")):
        x = json.loads(p.read_text())
        cfg = json.loads((p.parent/"plan.json").read_text())
        rows.append(dict(batch=p.parent.name,backend="Numba",revision=cfg["revision"],
                         attempts=x["attempts"],seconds=x["wall"],unit="wall excluding compilation"))
    for p in sorted(RAW.glob("*/reference.json")):
        j = json.loads(p.read_text())
        rows.append(dict(batch=j["seed"],backend="Octave",revision=j["code"],
                         attempts=j["attempts"],seconds=j["sampling"],unit="sampling"))
    runs = pd.DataFrame(rows)
    assert runs.attempts.sum()==c.attempts.sum()==19958016000
    print(runs.groupby("backend")[["attempts","seconds"]].sum())
    runs.to_csv(st/"cost.csv",index=False)
    print("PASS chain, block and attempt accounting",len(c))
    return st


def archive(st):
    dest = OUT/"M07_raw.zip"
    items = []
    with zipfile.ZipFile(dest,"x") as z:
        for p in sorted(RAW.rglob("*")):
            if p.is_file():
                name = str(p.relative_to(ROOT))
                z.write(p,name,compress_type=zipfile.ZIP_STORED if p.suffix==".npz" else zipfile.ZIP_DEFLATED)
                items.append(dict(path=name,bytes=p.stat().st_size,sha256=digest(p)))
    with zipfile.ZipFile(dest) as z:
        assert len(z.namelist())==len(items)
        for item in items:
            assert hashlib.sha256(z.read(item["path"])).hexdigest()==item["sha256"]
    pd.DataFrame(items).to_csv(st/"manifest.csv",index=False)
    with dest.open("rb") as f:
        h = hashlib.file_digest(f,"sha256").hexdigest()
    (OUT/"SHA256SUMS").write_text(f"{h}  {dest.name}\n")
    print("PASS ZIP members",len(items),dest.stat().st_size,h)


if __name__=="__main__":
    archive(audit())
