"""Chain checks and joint time blocks. Only process completed batches."""
from pathlib import Path
from itertools import combinations
import json,subprocess,hashlib
import numpy as np
import pandas as pd
from scipy.io import loadmat

from solver import digest
from core9 import STRIDE,MODELS,ZARR,OUT
from run9 import ST,RAW,VERSION,UNITS
from joint import FIELDS,analyze,compare
from measure import diagnose,stats,IDS

C = [f'corr{i}' for i in range(1,6)]
E = [f'en{i}' for i in range(1,6)]
LIN = C+E+['ex','ea','et','q2norm','accept','C4minus5']
KEYS = ['model']+IDS
BACK = OUT/'backend_comparison'


def traces(only=None):
    for plan in sorted((ST/'batches').glob('*.json')):
        p = json.loads(plan.read_text())
        if only and p['name']!=only:
            continue
        assert p['models']==MODELS
        for name,h in p['versions'].items():
            if VERSION[name]!=h:
                source = subprocess.check_output(['git','show',p['revision']+':'+name])
                assert hashlib.sha256(source).hexdigest()==h
        for j in p['jobs']:
            stop = j['equil']+j['measure']
            file = plan.with_name(f"{p['name']}_{stop}.timing")
            if not file.exists():
                continue
            report = json.loads(file.read_text())
            row, = [z for z in report['records'] if z['seed']==j['seed']]
            chain,x,y = '',[],[]
            for start in range(0,stop,UNITS):
                end = min(start+UNITS,stop)
                part = RAW/str(j['seed'])/str(end)
                meta = json.loads((part/'meta.json').read_text())
                assert meta['end']==end and meta['job']==j and meta['version']==p['versions']
                assert meta['previous']==chain and digest(part/'data.npz')==meta['hash']
                chain = digest(part/'meta.json')
                with np.load(part/'data.npz') as a:
                    x.append(a['x'])
                    y.append(a['y'])
            assert chain==row['last']
            yield dict(**j,backend='Numba',code=p['revision'],seconds=row['seconds'],batch=p['name'],
                       last=chain),np.vstack(x),np.vstack(y)
    files = sorted(BACK.glob('oct*.json'))
    if len(files)==3:
        for p in files:
            meta = json.loads(p.read_text())
            a = loadmat(p.with_suffix('.mat'))
            assert np.array_equal(meta['J'],MODELS['EX05']['J']) and abs(meta['ku']-MODELS['EX05']['ku'])<1e-14
            yield dict(**{k:meta[k] for k in KEYS+['code','seed','seconds']},batch='octave',
                       last=digest(p.with_suffix('.mat'))),a['x'],a['y']


def collect():
    chains,checks,blocks = [],[],[]
    for info,x,y in traces():
        eq,n,N = info['equil'],info['measure'],info['L']**3
        assert x.shape==(eq+n,14) and y.shape==((eq+n)//STRIDE,9)
        assert np.isfinite(x).all() and np.isfinite(y).all()
        en = y[:,:5]*(-.5*ZARR*MODELS[info['model']]['J'])
        xe = en.sum(axis=1)
        err = abs(xe-y[:,6]).max()
        drift = abs(xe+y[:,5]-y[:,7]).max()
        assert max(err,drift)<1e-8 and abs(y[:,:5]).max()<=1+1e-11
        np.testing.assert_allclose(x[STRIDE-1::STRIDE,0],y[:,7],rtol=0,atol=1e-11)
        # Alternate split for discard sensitivity, last 10% of equilibration versus first 10% of measurement.
        burn_m = np.linalg.norm(x[9*eq//10:eq,1:4],axis=1).mean()
        a = stats(x[eq:])
        a.update(m4=a['m']**4,**{k+'2':a[k]**2 for k in 'ACG'})
        a.update(dict(zip(C+E,np.column_stack([y[:,:5],en])[eq//STRIDE:].T)))
        a.update(ex=xe[eq//STRIDE:],ea=y[eq//STRIDE:,5],et=y[eq//STRIDE:,7],
                 q2norm=y[eq//STRIDE:,8]/N,C4minus5=a['corr4']-a['corr5'])
        chains.append(dict(**info,attempts=(eq+n)*N,max_ex_error=err,max_H_error=drift,
                           late_burn_m=burn_m,early_m=a['m'][:n//10].mean(),
                           **{k:v.mean() for k,v in a.items()}))
        assert not set(FIELDS) & set(LIN)
        b = {}
        keys = {k:info[k] for k in KEYS+['seed']}
        for k in FIELDS+LIN:
            values = a[k]
            stride = n//len(values)
            if k=='en5' and info['model']=='EX04':
                assert (values==0).all()
                check = dict(ok=True,flags='exact_zero',mean=0.,se=0.)
            else:
                check = diagnose(values)[0]
            checks.append(dict(**keys,field=k,stride=stride,**check))
            b[k] = values.reshape(20,-1).mean(axis=1)
        for i in range(20):
            blocks.append(dict(**keys,block=i,**{k:v[i] for k,v in b.items()}))
    assert len(set(c['seed'] for c in chains))==len(chains)
    for key,rows in [('chains',chains),('checks',checks),('blocks',blocks)]:
        pd.DataFrame(rows).to_csv(ST/(key+'.csv'),index=False)
    print(len(chains),'chains',sum(c['attempts'] for c in chains),'attempts. Max exchange/total errors',
          max(c['max_ex_error'] for c in chains),max(c['max_H_error'] for c in chains))


def linear(b,d):
    # Equal-weight linear jackknife. Average over independent seed variances.
    def estimate(x):
        seeds = x.mean(axis=1)
        si = x.std(axis=1,ddof=1)/np.sqrt(x.shape[1])
        jk = np.linalg.norm(si,axis=0)/len(seeds)
        between = seeds.std(axis=0,ddof=1)/np.sqrt(len(seeds))
        return seeds.mean(axis=0),np.maximum(jk,between),jk,between,seeds,si

    rng = np.random.default_rng(909)
    result = []
    for group,g in b.groupby(KEYS):
        meta = dict(zip(KEYS,group))
        ids = sorted(g.seed.unique())
        count = len(ids)
        x = g.sort_values(['seed','block'])[LIN].to_numpy().reshape(count,20,-1)
        mu,se,jk,between,means,si = estimate(x)
        half,short,*_ = estimate(x[:,:10])
        u = rng.integers(count,size=(1500,count,1))
        w = rng.integers(20,size=(1500,count,20))
        lo,hi = np.quantile(x[u,w].mean(axis=(1,2)),[.025,.975],axis=0)
        subset = d[d.seed.isin(ids)]
        for i,k in enumerate(LIN):
            dep = subset[subset.field==k]
            assert len(dep)==count
            tol = .015 if k in C+['C4minus5'] else .03 if k in ['accept','q2norm'] else .5
            exact = k=='en5' and meta['model']=='EX04'
            z = 0 if exact else max(abs(means[r,i]-means[t,i])/np.hypot(si[r,i],si[t,i])
                             for r,t in combinations(range(count),2))
            rules = dict(seeds=count>=3,channels=dep.ok.all(),pair=z<=4,
                         drift=abs(mu[i]-half[i])<=tol,se=se[i]<=tol,
                         stability=exact or (se[i]>0 and .5<=short[i]/se[i]<=3))
            stride = int(dep.stride.iloc[0])
            result.append(dict(**meta,seeds=count,ids=','.join(map(str,ids)),metric=k,
                mean=mu[i],se=se[i],jk=jk[i],between_se=between[i],low=lo[i],high=hi[i],
                tau_max=dep.tau.max()*stride,ess_min=dep.ess.min(),block=meta['measure']//20,
                passed_channels=dep.ok.sum(),channels=count,max_pair_z=z,half_mean=half[i],half_se=short[i],
                tolerance=tol,flags='|'.join(a for a,v in rules.items() if not v),
                exact=exact,stride=stride,start_z=np.nan,start_delta=np.nan))
    t = pd.DataFrame(result)
    for _,g in t.groupby(['model','backend','L','T','equil','measure','metric']):
        if len(g)<2:
            continue
        for i,r in g.iterrows():
            rest = g.drop(i)
            delta = abs(r['mean']-rest['mean'])
            z = (delta/np.hypot(r.se,rest.se)).max()
            t.loc[i,['start_z','start_delta']] = z,delta.max()
            if z>4 or delta.max()>r.tolerance:
                t.loc[i,'flags'] = (r['flags']+'|start').strip('|')
    t['status'] = np.where(t['flags']=='','PASS','INCONCLUSIVE')
    return t


def decisions():
    b = pd.read_csv(ST/'blocks.csv')
    d = pd.read_csv(ST/'checks.csv')
    allrows = []
    for model,g in b.groupby('model'):
        u,_ = analyze(g,d[d.seed.isin(g.seed)])
        allrows.append(u.assign(model=model,stride=1,exact=False))
    t = pd.concat(allrows+[linear(b,d)],ignore_index=True)
    t.to_csv(ST/'decisions.csv',index=False)
    if t[t.L==4].backend.nunique()==2:
        compare(t).to_csv(BACK/'sampling.csv',index=False)
    t[(t.L==8)&(t['T']==625)&(t.model=='EX05')].to_csv(ST/'starts.csv',index=False)
    print(t[t.metric=='chi_m'][['model','L','T','start','mean','se','ess_min','flags','status']].to_string(index=False))


if __name__=='__main__':
    import sys
    if '--raw' in sys.argv:
        collect()
    decisions()
