"""Portable measurement-only arrays, keyed by seed, bitwise equal to full y rows."""
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
from io import BytesIO
import numpy as np
from reduce9 import traces,OUT,digest,STRIDE
path=OUT/'M09_shell_samples.zip'
with ZipFile(path,'w',ZIP_DEFLATED) as z:
    for info,x,y in traces():
        buf=BytesIO()
        np.save(buf,y[info['equil']//STRIDE:])
        z.writestr(ZipInfo(str(info['seed'])+'.npy'),buf.getvalue(),compress_type=ZIP_DEFLATED)
with ZipFile(path) as z:
    assert len(z.namelist())==188
    for info,x,y in traces():
        arr=np.load(BytesIO(z.read(str(info['seed'])+'.npy')))
        np.testing.assert_array_equal(arr,y[info['equil']//STRIDE:])
s=OUT/'SHA256SUMS'
s.write_text(s.read_text().splitlines()[0]+'\n'+digest(path)+'  '+path.name+'\n')
print('PASS',path,path.stat().st_size,digest(path))
