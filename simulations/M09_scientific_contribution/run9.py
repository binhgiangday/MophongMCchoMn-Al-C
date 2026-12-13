"""Bounded two-worker production, resume by linked checksums of immutable 5k parts."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import json,platform,sys,time,os,shutil,tempfile
import numpy as np
import numba
from simulation import create,revision
from solver import ROOT,digest
from core9 import OUT,MODELS,chunk,STRIDE

RAW = Path(os.environ.get('M09_RAW',OUT/'raw'))
ST = OUT/'statistics'
VERSION = {str(p.relative_to(ROOT)):digest(p) for p in [ROOT/'python/solver.py',ROOT/'python/simulation.py',
           Path(__file__),Path(__file__).with_name('core9.py'),ROOT/'simulations/M07_exchange/models7.py']}
UNITS = 5000


def spec(L,T,model,seed,eq=20000,n=50000,start='fm'):
    return dict(L=L,T=T,model=model,seed=seed,equil=eq,measure=n,start=start)


def design():
    cases = {'upper':[spec(20,645,'EX05',91000+i,40000,100000) for i in range(3)]}
    for L in [8,12]:
        for k,m in enumerate(['J4lo','J4hi','J5lo','J5hi']):
            center = 655 if m in ('J4lo','J5hi') else 595
            temps = range(center-20,center+21,10)
            cases[f'{m}_{L}'] = [spec(L,t,m,92000+(L-8)*100+k*50+j*3+i)
                    for j,t in enumerate(temps) if L!=8 or t not in (575,675) for i in range(3)]
    cases['starts'] = [spec(8,625,'EX05',93000+3*j+i,start=a)
                       for j,a in enumerate(['fm','random','a-afm']) for i in range(3)]
    cases['shells'] = [spec(8,t,m,93100+k*50+j*3+i,10000,20000,'fm' if k==0 else 'a-afm')
             for k,(m,temps) in enumerate([('EX05',[100,300,500,575,600,650,700,900]),('EX04',[300,600,700])])
             for j,t in enumerate(temps) for i in range(3)]
    return cases


def task(args):
    job,stop = args
    folder = RAW/str(job['seed'])
    folder.mkdir(parents=True,exist_ok=True)
    mat = MODELS[job['model']]
    L = job['L']
    s,sums,graph,rng = create(L,job['start'],job['seed'],mat)
    previous = ''
    duration = 0.
    for start in range(0,stop,UNITS):
        end = min(start+UNITS,stop)
        part = folder/str(end)
        if part.exists():
            info = json.loads((part/'meta.json').read_text())
            assert info['job']==job and info['end']==end and info['version']==VERSION
            assert info['previous']==previous and info['hash']==digest(part/'data.npz')
            with np.load(part/'data.npz') as f:
                s,sums = f['s'],f['sums']
                rng.bit_generator.state = json.loads(str(f['rng']))
        else:
            tick = time.perf_counter()
            x,y = chunk(s,sums,graph,rng,mat,L,job['T'],end-start)
            with tempfile.TemporaryDirectory(dir=folder) as tmp:
                p = Path(tmp)
                np.savez(p/'data.npz',x=x,y=y,s=s,sums=sums,rng=json.dumps(rng.bit_generator.state))
                info = dict(job=job,end=end,version=VERSION,previous=previous,
                            hash=digest(p/'data.npz'),seconds=time.perf_counter()-tick)
                (p/'meta.json').write_text(json.dumps(info,sort_keys=True))
                p.rename(part)
        duration += info['seconds']
        previous = digest(part/'meta.json')
    return dict(seed=job['seed'],stop=stop,last=previous,seconds=duration)


def batch(name,jobs):
    RAW.mkdir(exist_ok=True,parents=True)
    folder = ST/'batches'
    folder.mkdir(exist_ok=True)
    path = folder/(name+'.json')
    plan = dict(name=name,jobs=jobs,revision=revision(),versions=VERSION,models=MODELS,stride=STRIDE,
                backend='Numba float64 PCG64',numpy=np.__version__,numba=numba.__version__,python=platform.python_version())
    if path.exists():
        assert json.loads(path.read_text())==plan
    else:
        assert not any((RAW/str(j['seed'])).exists() for j in jobs)
        path.write_text(json.dumps(plan,indent=2)+'\n')
    count = jobs[0]['equil']+jobs[0]['measure']
    assert all(j['equil']+j['measure']==count and j['L']==jobs[0]['L'] for j in jobs)
    total = len(jobs)*count*jobs[0]['L']**3
    size = count*len(jobs)*125+len(jobs)*((count+UNITS-1)//UNITS)*jobs[0]['L']**3*24
    hist = [json.loads(p.read_text()) for p in folder.glob('*.timing')]
    rate = sum(h['attempts'] for h in hist)/sum(h['wall'] for h in hist) if hist else 5.41e6
    print('plan',name,jobs[0]['L']**3,'sites',len(jobs),'chains',jobs[0]['equil'],jobs[0]['measure'],
          'attempts',total,'estimate s',round(total/rate,1),'bytes',size,'free',shutil.disk_usage(RAW).free,flush=True)
    assert total<=3.36e9 and size<shutil.disk_usage(RAW).free
    warm = create(4,'fm',0,MODELS['EX05'])
    chunk(*warm,MODELS['EX05'],4,625,STRIDE)
    with ProcessPoolExecutor(max_workers=2) as pool:
        for stop in ([70000,140000] if name=='upper' else [count]):
            report = folder/f'{name}_{stop}.timing'
            if report.exists():
                continue
            t = time.perf_counter()
            rows = list(pool.map(task,[(j,stop) for j in jobs]))
            elapsed = time.perf_counter()-t
            attempts = total//2 if name=='upper' else total
            report.write_text(json.dumps(dict(attempts=attempts,wall=elapsed,records=rows),indent=2)+'\n')
            print(name,stop,'wall',elapsed,'rate',attempts/elapsed,flush=True)


if __name__=='__main__':
    cases = design()
    for arg in sys.argv[1:]:
        if arg.endswith('.json'):
            batch(Path(arg).stem,json.loads(Path(arg).read_text()))
        else:
            batch(arg,cases[arg])
