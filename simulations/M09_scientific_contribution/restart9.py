"""Validate exact continuation and rejection of damaged M09 prefixes in a scratch fixture."""
import tempfile
from pathlib import Path
import numpy as np
import run9
from simulation import create
from core9 import MODELS,chunk

with tempfile.TemporaryDirectory() as td:
    run9.RAW=Path(td)
    j=run9.spec(4,625,'J4hi',90111,5000,5000)
    run9.task((j,5000))
    report=run9.task((j,10000))
    assert run9.task((j,10000))==report
    mat=MODELS[j['model']]
    z=create(4,'fm',j['seed'],mat)
    x,y=chunk(*z,mat,4,625,10000)
    root=Path(td)/str(j['seed'])
    with np.load(root/'10000/data.npz') as data:
        for key,arr in [('x',x[5000:]),('y',y[200:]),('s',z[0]),('sums',z[1])]:
            np.testing.assert_array_equal(data[key],arr)
    extra = run9.spec(4,625,'EX05',90112,2000,5000)
    run9.task((extra,7000))
    assert np.load(Path(td)/'90112/7000/data.npz')['x'].shape==(2000,14)
    print('PASS partial segment 5000+2000')
    (root/'5000/data.npz').write_bytes(b'fixture')
    try:
        run9.task((j,10000))
    except AssertionError:
        print('PASS continuation, exact arrays and corrupt checkpoint rejection')
    else:
        raise RuntimeError('Undetected corruption')
