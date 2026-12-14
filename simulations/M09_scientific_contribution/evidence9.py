"""Predefined finite-grid analysis. No interpolation of peaks or phase boundaries."""
from itertools import product
import numpy as np
import pandas as pd
from solver import ROOT,material
from core9 import OUT,MODELS
from run9 import ST
from baseline7 import node_draws,peak
from baseline8 import fits
from evidence import crossings
from joint import METRICS

BASE = OUT/'baseline_completion'
SENS = OUT/'exchange_sensitivity'
TAB = OUT/'tables'
PREV = ROOT/'results/M08'
OLD = ROOT/'results/M07'
CHI = METRICS.index('chi_m')
RESP = ['J4lo','J4hi','J5lo','J5hi']


def moments():
    return pd.concat([pd.read_csv(x/'statistics/blocks.csv') for x in
                      [ROOT/'results/M06',OLD,PREV,OUT]],ignore_index=True)


def baseline(t,blocks):
    old = pd.read_csv(PREV/'baseline_completion/grid.csv')
    extra = t[(t.L==20)&(t.model=='EX05')&t.metric.isin(METRICS)]
    g = pd.concat([old,extra],ignore_index=True)
    assert not g.duplicated(['L','T','metric']).any() and len(extra)==len(METRICS)
    g.to_csv(BASE/'grid.csv',index=False)
    rng = np.random.default_rng(707)
    draws = {(r.L,r['T']):node_draws(r,blocks,rng) for _,r in g[g.metric=='m'].iterrows()}
    crossings(g,draws).to_csv(BASE/'crossings.csv',index=False)
    rows,sel = [],{}
    for (L,k),u in g[g.metric.isin(['chi_m','Cv'])].groupby(['L','metric']):
        result,nodes = peak(u,{T:draws[L,T][:,METRICS.index(k)] for T in u['T']})
        if k=='chi_m':
            sel[L] = nodes
        result.update(N=L**3,left_half_K=(result['candidate']-result['left'])/2 if result['left'] else None,
                      right_half_K=(result['right']-result['candidate'])/2 if result['right'] else None,
                      lower_edge=np.mean(nodes==u['T'].min()),upper_edge=np.mean(nodes==u['T'].max()))
        rows.append(dict(L=L,metric=k,**result))
    p = pd.DataFrame(rows)
    p.to_csv(TAB/'03_peaks.csv',index=False)
    fits(p,sel).to_csv(BASE/'fits.csv',index=False,na_rep='NA')
    pd.DataFrame(sel).to_csv(BASE/'bootstrap.csv',index=False)
    print(p[p.metric=='chi_m'][['L','candidate','low','high','edge','status']].to_string(index=False))
    print(g[(g.L==20)&(g.metric=='chi_m')][['T','mean','se','ess_min','status']].to_string(index=False))
    return old,draws


def response_bounds(minus,parent,plus,step):
    half = step/2
    values = [(plus+c-minus-a)/(.2*(parent+b)) for a,b,c in product([-half,half],repeat=3)]
    return min(values),max(values)


def matched(t,old,draws,blocks):
    common = old[old.L.isin([8,12])&old['T'].between(605,645)].copy()
    common['model'] = 'EX05'
    endpoints = pd.read_csv(OLD/'sensitivity/updated.csv')
    endpoints = endpoints[(endpoints.measure==50000)&endpoints.model.isin(RESP)&endpoints['T'].isin([575,675])]
    new = t[t.model.isin(RESP)&t.metric.isin(METRICS)].copy()
    frames = [common,endpoints,new]
    g = pd.concat(frames,ignore_index=True)
    # Explicitly keep the independent S5 rerun if registered, never pool with S4.
    keys = ['L','model','T','metric']
    g = g.sort_values('measure',kind='stable').drop_duplicates(keys,keep='last')
    g = g.sort_values(keys).reset_index(drop=True)
    g.to_csv(SENS/'grid.csv',index=False)
    rng = np.random.default_rng(9700)
    records,candidates = [],{}
    for (L,model),v in g.groupby(['L','model']):
        if model!='EX05' and len(v[v.metric=='chi_m'])<3:
            continue
        d = v[v.metric=='chi_m'].sort_values('T')
        boot = {r['T']:(draws[L,r['T']] if model=='EX05' else node_draws(r,blocks,rng))[:,CHI]
                for _,r in d.iterrows()}
        center = dict(EX05=625,J4hi=595,J5lo=595,J4lo=655,J5hi=655)[model]
        ten = d[(d['T']-625)%10==0]
        if not set(range(center-20,center+21,10))<=set(ten['T']):
            continue
        for step in (10,5):
            if step==10:
                sub = ten
            else:
                sub = d[d['T'].between(coarse-10,coarse+10)]
                if not set(range(coarse-10,coarse+11,5))<=set(sub['T']):
                    continue
            res,z = peak(sub,boot)
            T = res['candidate']
            if step==10:
                coarse = T
            vm = v[v['T']==T].set_index('metric')
            row = vm.loc['m2']
            diffz = min((row['mean']-vm.loc[h,'mean'])/np.hypot(row.se,vm.loc[h,'se']) for h in ['A2','C2','G2'])
            fm = (vm.loc[['m','m2'],'status']=='PASS').all() and diffz>4
            compatible = np.all(np.diff(sub['T'])==step)
            usable = res['status']=='PASS' and fm and compatible
            records.append(dict(L=L,model=model,step=step,**res,order_z_min=diffz,fm=fm,
                                uniform=compatible,usable=usable))
            candidates[L,model,step] = z
    p = pd.DataFrame(records)
    p.to_csv(SENS/'peaks.csv',index=False)
    pd.DataFrame({f'{k[0]}_{k[1]}_{k[2]}':v for k,v in candidates.items()}).to_csv(SENS/'bootstrap.csv',index=False)
    sensitivity(p,candidates)
    print(p[['L','model','step','candidate','low','high','edge','status','fm']].to_string(index=False))


def sensitivity(p,draws):
    rows,models,values = [],[],{}
    for (L,step),g in p.groupby(['L','step']):
        table = g.set_index('model')
        for i in [4,5]:
            keys = [f'J{i}lo','EX05',f'J{i}hi']
            if not all(k in table.index for k in keys):
                continue
            a = table.loc[keys]
            result = dict(L=L,step=step,shell=i,status='INCONCLUSIVE',S=np.nan,low=np.nan,high=np.nan,
                          grid_lo=np.nan,grid_hi=np.nan,blocked_by=','.join(a.index[~a.usable]))
            if a.usable.all():
                minus,base,plus = a.candidate
                l,b,h = [draws[L,m,step] for m in keys]
                s = (h-l)/(.2*b)
                lo,hi = np.quantile(s,[.025,.975])
                gl,gh = response_bounds(minus,base,plus,step)
                result.update(S=(plus-minus)/(.2*base),low=lo,high=hi,grid_lo=gl,grid_hi=gh,status='PASS')
                values[L,step,i] = s
            rows.append(result)
            for model,r in a.iterrows():
                j = MODELS[model]['J'][i-1]
                parent = material()['J'][i-1]
                models.append(dict(**result,model=model,parent_meV=parent,factor=j/parent,J_meV=j,
                                   candidate_K=r.candidate,peak_low=r.low,peak_high=r.high,
                                   peak=r.status,order=r.fm,edge=r.edge))
    fields = ['L','step','shell','status','S','low','high','grid_lo','grid_hi','blocked_by']
    pd.DataFrame(rows,columns=fields).to_csv(SENS/'response.csv',index=False,na_rep='NA')
    pd.DataFrame(models).to_csv(TAB/'04_models.csv',index=False,na_rep='NA')
    summary = []
    for name,a,b in [('S4_12-8',(12,10,4),(8,10,4)),('S5_12-8',(12,10,5),(8,10,5)),
                     ('absS4-absS5_L8',(8,10,4),(8,10,5)),('absS4-absS5_L12',(12,10,4),(12,10,5))]:
        row = dict(contrast=name,status='INCONCLUSIVE',low=np.nan,high=np.nan)
        if a in values and b in values:
            v,w = values[a],values[b]
            diff = abs(v)-abs(w) if name.startswith('abs') else v-w
            lo,hi = np.quantile(diff,[.025,.975])
            row.update(low=lo,high=hi,status='resolved' if lo*hi>0 else 'INCONCLUSIVE')
        summary.append(row)
    pd.DataFrame(summary).to_csv(SENS/'contrasts.csv',index=False,na_rep='NA')


if __name__=='__main__':
    t = pd.read_csv(ST/'decisions.csv')
    b = moments()
    old,draws = baseline(t,b)
    matched(t,old,draws,b)
