"""One copy of each physical raw trajectory with per-file and per-ZIP checksums."""
import hashlib
import json
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED
import pandas as pd
from campaign import OUT, RAW, ROOT
from solver import digest


def package():
    chains = pd.read_csv(OUT/"statistics/chains.csv")
    files,archives = [],[]
    for L,group in chains[chains.backend!="Numba-M04"].groupby("L"):
        target = OUT/f"raw_L{L}.zip"
        hashes = {}
        with ZipFile(target,"x") as z:
            for row in group.itertuples():
                folder = RAW/str(row.seed)
                paths = sorted(folder.rglob("*.*"))
                assert len(paths)>0
                last = 0
                for p in paths:
                    if row.backend=="Octave":
                        phase = {"phase2000.csv":"equilibration","phase5000.csv":"measurement",
                                 "reference.json":"both"}[p.name]
                    else:
                        end = int(p.parent.name[5:])
                        phase = "equilibration" if end<=row.equil else "measurement"
                        if p.name=="meta.json":
                            meta = json.loads(p.read_text())
                            assert meta["end"]==end and last+meta["steps"]==end
                            assert not last<row.equil<end
                            last = end
                    name = str(p.relative_to(ROOT))
                    hashes[name] = digest(p)
                    z.write(p,name,compress_type=ZIP_STORED if p.suffix==".npz" else ZIP_DEFLATED)
                    files.append(dict(archive=target.name,backend=row.backend,seed=row.seed,
                                      phase=phase,path=name,sha256=hashes[name]))
                assert row.backend=="Octave" or last==row.equil+row.measure
        with ZipFile(target) as z:
            assert len(z.namelist())==len(hashes)
            for name,sha in hashes.items():
                assert hashlib.sha256(z.read(name)).hexdigest()==sha
        h = hashlib.file_digest(target.open("rb"),"sha256").hexdigest()
        archives.append(f"{h}  {target.name}")
        print(L,len(group),len(hashes),target.stat().st_size,h,flush=True)
    with (OUT/"SHA256SUMS").open("x") as f:
        f.write("\n".join(archives)+"\n")
    pd.DataFrame(files).to_csv(OUT/"statistics/manifest.csv",index=False,mode="x")


if __name__=="__main__":
    package()
