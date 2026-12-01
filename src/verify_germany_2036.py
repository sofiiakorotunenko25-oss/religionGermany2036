"""Verify forecast from saved model parameters and original Destatis export.
Run: python verify_germany_2036.py (requires numpy, pandas).
All probabilities in output CSVs are fractions, not percentages.
"""
from pathlib import Path
import csv, re, zipfile
import numpy as np
import pandas as pd
P=Path.cwd()
C=['Before 1940']+[f'{y}-{y+9}' for y in range(1940,2020,10)]
I=['believing','belonging','practice']
R=pd.read_csv(P/'germany_model_rates.csv').query('spec == "with_2006"')
E=pd.read_csv(P/'germany_weight_cohort_intervals.csv').query('weight == "base"')
with zipfile.ZipFile(P/'12421-0002_de.zip') as z:
    rows=list(csv.reader(z.read(z.namelist()[0]).decode('utf-8-sig').splitlines(),delimiter=';'))
j=rows[8].index('31.12.2036'); pop=[]
for a in rows:
    if len(a)<=j or not a[0].startswith('BEV-VARIANTE') or a[2]!='Insgesamt': continue
    m=re.match(r'(\d+)',a[3])
    if not m or int(m[1])<18: continue
    age=int(m[1]); y=2036-age; c=C[0] if y<1940 else f'{y//10*10}-{y//10*10+9}'
    pop.append((int(a[0].split('-')[-1]),c,float(a[j].replace(',','.'))*1000))
Pops=pd.DataFrame(pop,columns=['variant','cohort','population'])
assert Pops.groupby('variant').size().eq(83).all()
Q=Pops.groupby(['variant','cohort']).population.sum().unstack().reindex(columns=C)
Q=Q.div(Q.sum(axis=1),axis=0)
assert np.allclose(Q.sum(axis=1),1)
cohort_rows=[]; national=[]; rng=np.random.default_rng(2036)
for i in I:
    f=R.query('indicator==@i').set_index('cohort').p.reindex(C).to_numpy()
    n=E.query('indicator==@i').set_index('cohort').n_eff.reindex(C[:7]).to_numpy()
    draws=rng.beta(f[:7]*n+.5,(1-f[:7])*n+.5,size=(20000,7))
    # Recover the pooled young weighted average from the two known rates.
    # Use shared draws to preserve dependence of both future cohorts.
    a=(f[7]-f[6])/(f[5]-f[6]); assert 0<=a<=1 and np.isclose(f[7],f[8])
    young=draws[:,5]*a+draws[:,6]*(1-a)
    S=np.column_stack([draws,young,young]); lo,hi=np.quantile(S,[.025,.975],axis=0)
    # Illustrative stress test: +/- 5 pp in all cohorts, and an extra +/- 5 pp in unobserved cohorts.
    delta=np.array([.05]*7+[.10]*2)
    for k,c in enumerate(C):
        cohort_rows.append([c,i,Q.loc[2,c],f[k],lo[k],hi[k],max(0,lo[k]-delta[k]),min(1,hi[k]+delta[k]),'observed historical cohort' if k<7 else 'extrapolated from 1980-1999'])
    central=f@Q.loc[2].to_numpy(); sim=S@Q.loc[2].to_numpy(); low,high=np.quantile(sim,[.025,.975])
    # envelope across all 27 demographics and low/high social scenarios; not a 95% prediction interval
    lows=np.quantile(np.clip(S-delta,0,1)@Q.to_numpy().T,.025,axis=0)
    highs=np.quantile(np.clip(S+delta,0,1)@Q.to_numpy().T,.975,axis=0)
    national.append([i,central,low,high,lows.min(),highs.max()])
A=pd.DataFrame(cohort_rows,columns='cohort indicator population_share baseline sampling_low sampling_high scenario_low scenario_high basis'.split()); A.cohort=A.cohort.replace({'2010-2019':'2010-2018 (adults only)'})
B=pd.DataFrame(national,columns='indicator baseline sampling_low sampling_high scenario_low scenario_high'.split())
A.to_csv(P/'germany_2036_cohort_ranges.csv',index=False); B.to_csv(P/'germany_2036_national_ranges.csv',index=False)
print(A.round(4).to_string(index=False)); print(B.round(4).to_string(index=False))
