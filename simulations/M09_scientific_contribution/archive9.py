"""Pack every original checkpoint including the rejected prefixes and verify readback."""
import csv, hashlib, json, zipfile
from pathlib import Path
import pandas as pd
from reduce9 import RAW, BACK, ST, OUT

def archive():
    chains = pd.read_csv(ST/'chains.csv')
    assert set(int(p.name) for p in RAW.iterdir())==set(chains[chains.backend=='Numba'].seed)|{94011,94012,94013}
    files = [(p,'results/M09/raw/'+p.relative_to(RAW).as_posix()) for p in sorted(RAW.rglob('*')) if p.is_file()]
    files.extend((p,'results/M09/backend_comparison/'+p.name) for p in sorted(BACK.glob('oct*')))
    dest = RAW.parent/'M09_raw.zip'
    manifest = {}
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
        for p,name in files:
            data=p.read_bytes()
            manifest[name]=(len(data),hashlib.sha256(data).hexdigest())
            z.writestr(zipfile.ZipInfo(name),data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=1)
    with zipfile.ZipFile(dest) as z:
        assert z.namelist()==list(manifest)
        for name,ref in manifest.items():
            data=z.read(name)
            assert (len(data),hashlib.sha256(data).hexdigest())==ref
    with (ST/'manifest.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['path','bytes','sha256'])
        w.writerows((k,*v) for k,v in manifest.items())
    with dest.open('rb') as f:
        h=hashlib.file_digest(f,'sha256').hexdigest()
    (OUT/'SHA256SUMS').write_text(f'{h}  {dest.name}\n')
    print('PASS',dest,len(files),dest.stat().st_size,h)

def cost():
    rows=[]
    for p in sorted((ST/'batches').glob('*.timing')):
        info=json.loads(p.read_text())
        rows.append([p.stem,info['attempts'],info['wall'],'valid'])
    for p in sorted(BACK.glob('oct*.json')):
        info=json.loads(p.read_text())
        rows.append([p.stem,info['attempts'],info['seconds'],'valid'])
    old=json.loads((ST/'incomplete/backend_7000.timing').read_text())
    assert all([p.name for p in (RAW/str(j['seed'])).iterdir()]==['5000'] for j in old['records'])
    rows.append(['truncated',3*64*5000,old['wall'],'rejected'])
    t=pd.DataFrame(rows,columns=['batch','attempts','wall_s','use'])
    t.to_csv(ST/'cost.csv',index=False)
    print(t.groupby('use')[['attempts','wall_s']].sum())
    assert t.attempts.sum()<15e9

if __name__=='__main__':
    cost()
    archive()
