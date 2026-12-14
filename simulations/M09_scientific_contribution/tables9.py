"""Source-preserving long and wide exports. No Monte Carlo sampling here."""
from itertools import product
import json
import pandas as pd
import numpy as np
from core9 import OUT,P,MODELS,ZARR
from solver import ROOT,lattice
from models7 import exchange
from reduce9 import C,E,KEYS
from evidence9 import BASE,ST,TAB,PREV,OLD,SENS

MAG = OUT/'magnetic_order'
COR = OUT/'shell_correlations'
ENE = OUT/'shell_energies'
SRC = ROOT/'data/standardized'


def fourier():
    j = np.array(P['J'])
    _,a,b,c,d = j
    at1 = -(2*a+8*d)/(8*c)
    bt1 = -(2*a+8*c)/(8*d)
    assert abs(at1-1.4024)<.0001 and abs(bt1-.4257)<.0001
    alpha = np.linspace(0,2,201)
    pd.DataFrame(dict(alpha=alpha,beta=-(2*a+8*alpha*c)/(8*d))).to_csv(MAG/'boundary.csv',index=False)
    cell = json.loads((SRC/'nieves2017_material.json').read_text())
    lengths = np.array([cell['lattice'][k]['standard_value'] for k in 'abc'])
    rows,gaps = [],[]
    for name,mat in MODELS.items():
        _,off,_,w,_ = lattice(12,mat)
        q = np.pi*np.array([*product([0,1],repeat=3),*[(0,0,i/6) for i in range(1,6)]])
        v = np.cos(q@off.T)@w
        np.testing.assert_allclose(v,exchange(mat['J'],*np.cos(q).T),atol=1e-10,rtol=0)
        assert max(v)<=max(v[:8])+1e-10
        for coord,Jq in zip(q,v):
            rows.append(dict(model=name,qx=coord[0],qy=coord[1],qz=coord[2],Qx=coord[0]/lengths[0],
                             Qy=coord[1]/lengths[1],Qz=coord[2]/lengths[2],Jq_meV=Jq))
        gap = (v[0]-v[1])/2
        assert abs(gap-2*mat['J'][1]-8*sum(mat['J'][3:]))<1e-9
        gaps.append(dict(model=name,alpha=mat['J'][3]/c,beta=mat['J'][4]/d,alpha_beta1=at1,beta_alpha1=bt1,
                         gap_meV_spin=gap,J_FM=v[0],J_A=v[1],J_C=v[6],J_G=v[7],J_period6=v[9]))
    pd.DataFrame(rows).to_csv(MAG/'fourier.csv',index=False)
    pd.DataFrame(gaps).to_csv(MAG/'gaps.csv',index=False)
    print('Two-state thresholds',at1,bt1,'parent gap',gaps[1]['gap_meV_spin'])


def references():
    refs = pd.read_csv(ROOT/'data/reference_values.csv',keep_default_na=False)
    m = refs[(refs.dataset_id==P['dataset'])&~refs.property.isin(['Tc','lattice'])].copy()
    m['symbol'] = m.property.replace({'atomic anisotropy':'ku','effective Mn':'μ_eff','Al site':'μ_Al','Mn site':'μ_Mn'})
    m['use'] = 'published input or reference'
    m.loc[(m.symbol=='ku')&(m.source_location=='Table I'),'use'] = 'discrepancy only'
    m.loc[(m.symbol=='ku')&(m.source_location=='Section III'),'use'] = 'active'
    assert abs(float(m[m.use=='active'].standardized_value.item())-P['ku'])<1e-10
    for symbol,value,unit,source in [('kB',P['kB'],'meV/K','central loader'),
                                    ('sum(z)',ZARR.sum(),'neighbors','sum of Table I coordination'),
                                    ('sum(zJ)',ZARR @ P['J'],'meV','dot product from Table I')]:
        m.loc[len(m)+1000] = dict(dataset_id=P['dataset'],composition='Mn50Al50',property=symbol,
            value=value,unit=unit,source='python/solver.py' if symbol=='kB' else 'Nieves 2017',
            source_location=source,verification_status='verified',symbol=symbol,use='constant or check',
            standardized_value=value,standardized_unit=unit)
    m.to_csv(TAB/'01_material.csv',index=False)
    selected = refs[refs.property.isin(['Tc','Tp','μ0Ms','Ku','σs','BHmax','μ0Hc','epsilon to tau','Mr','Hc'])].copy()
    q = pd.read_csv(PREV/'theoretical_comparison/derived.csv')
    selected['project'] = 'NA'
    selected['comparison'] = 'context only; other sample, method or observable'
    for i,r in selected.iterrows():
        if r['property']=='Tc':
            selected.loc[i,'comparison']='no bulk Tc; finite-grid evidence in Table 3 only'
        if r['property']=='μ0Ms' and r.composition in ['Mn50Al50','Mn100Al100']:
            selected.loc[i,'project'] = f"{q.iloc[int(r.temperature_K=='300')].J_T:.6f} T"
            selected.loc[i,'comparison']='fixed effective cell scale; aligned at zero or M05 Numba L8 at 300 K'
    selected.to_csv(TAB/'07_literature.csv',index=False)
    selected[selected.source.isin(['Javaid 2025','Kim 2022','Pasko 2013'])].to_csv(
        OUT/'mnalc_discussion/published.csv',index=False)
    comp = pd.read_csv(PREV/'theoretical_comparison/composition.csv')
    np.testing.assert_allclose(comp.C_at_pct,100*comp.C/comp.total)
    kinetics = pd.read_csv(OLD/'competing_exchange/map.csv')
    kinetics.to_csv(MAG/'map_M07.csv',index=False)


def wide(t,fields):
    u = t[t.metric.isin(fields)]
    index = KEYS+['ids']
    cols = ['mean','se','low','high','status']
    w = u.pivot(index=index,columns='metric',values=cols)
    w.columns = [f'{k}_{v}' for v,k in w.columns]
    return w.infer_objects().reset_index()


def summarize(t):
    base = pd.read_csv(BASE/'grid.csv')
    grid = pd.read_csv(SENS/'grid.csv')
    rec = pd.concat([base.assign(model='EX05'),grid[grid.model!='EX05'],t],ignore_index=True)
    rec = rec.drop_duplicates(['ids','metric'],keep='last')
    rec[KEYS+['seeds','ids','metric','mean','se','low','high','ess_min','tau_max','flags','status']].to_csv(
        TAB/'02_conditions.csv',index=False)
    table = wide(t,C+['C4minus5'])
    table.columns = [k.replace('corr','C') for k in table.columns]
    table.to_csv(TAB/'05_correlations.csv',index=False)
    energy = wide(t,E+['ea','ex','et'])
    c = pd.read_csv(ST/'chains.csv')
    for err in ['max_ex_error','max_H_error']:
        lookup = c.set_index('seed')[err]
        energy[err] = [lookup.loc[list(map(int,s.split(',')))].max() for s in energy.ids]
    energy['numerical'] = np.where(energy[['max_ex_error','max_H_error']].max(axis=1)<1e-8,'PASS','FAIL')
    np.testing.assert_allclose(energy[[k+'_mean' for k in E]].sum(axis=1),energy.ex_mean,atol=1e-8,rtol=0)
    np.testing.assert_allclose(energy.ex_mean+energy.ea_mean,energy.et_mean,atol=1e-8,rtol=0)
    energy.to_csv(TAB/'06_energies.csv',index=False)
    for ks,dest in [(C+['C4minus5'],COR),(E+['ea','ex','et'],ENE)]:
        t[t.metric.isin(ks)].to_csv(dest/'diagnostics.csv',index=False)
    order = t[t.metric.isin(['m','A','C','G'])].copy()
    order.to_csv(MAG/'order.csv',index=False)
    sf = t[t.metric.isin(['m2','A2','C2','G2','q2norm'])].copy()
    sf['q'] = sf.metric.map({'m2':'FM','A2':'A','C2':'C','G2':'G','q2norm':'axial k=2'})
    sf['period_c'] = np.where(sf.metric=='q2norm',sf.L//2,np.where(sf.metric.isin(['G2','A2']),2,1))
    for col in ['mean','se','low','high']:
        sf['S_'+col] = sf[col]*sf.L**3
    sf.to_csv(MAG/'structure.csv',index=False)
    print('Shell groups',len(energy),'closure max',energy.max_H_error.max())
    print(table[(table.L==8)&(table.model=='EX05')&(table.start=='fm')][
        ['T']+[f'C{i}_mean' for i in range(1,6)]+['C4minus5_mean','C4minus5_status']].to_string(index=False))


def contrasts(t):
    """Independent groups at common L,T and FM start only. No interpolation."""
    g=t[(t.L==8)&(t.start=='fm')&t.metric.isin(C+E+['C4minus5','ex','ea','et'])]
    x=g[g.model!='EX05'].merge(g[g.model=='EX05'],on=['T','metric'],suffixes=('','_ref'))
    x['delta']=x['mean']-x.mean_ref
    x['se_combined']=np.hypot(x.se,x.se_ref)
    x['both_screened']=(x.status=='PASS')&(x.status_ref=='PASS')
    x[['model','L','T','start','metric','ids','ids_ref','mean','mean_ref','delta','se_combined',
       'status','status_ref','both_screened']].to_csv(COR/'common_T.csv',index=False)


if __name__=='__main__':
    fourier()
    references()
    t = pd.read_csv(ST/'decisions.csv')
    summarize(t)
    contrasts(t)
