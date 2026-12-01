import numpy as np, pandas as pd
from scipy.stats import chi2, norm
from statsmodels.stats.multitest import multipletests
from pathlib import Path
from itertools import combinations
import zipfile
P=Path.cwd()
D=pd.read_csv(P/'germany_train_1997_2013.csv')
z=zipfile.ZipFile(next(P.glob('F00017490*'))); r=pd.read_csv(z.open(z.namelist()[0]),encoding='latin1',sep=None,engine='python').reset_index(drop=True)
r=r[(r.V215>=18)&(r.V214>0)].reset_index(drop=True); m=D.year==1997
assert np.array_equal(r.V214,D.loc[m,'birth_year']) and np.array_equal(r.V215,D.loc[m,'age'])
D['w']=D.weight; D.loc[m,'w']=np.where(r.C_COW_ALPHA.eq(901),.378,1.614)
D.loc[D.year==2006,'believing']=D.loc[D.year==2006,'F063'].ge(3).where(D.loc[D.year==2006,'F063'].notna()).astype(float)
cols=['believing','belonging','practice','F063_binary','A006_binary','F034_binary']; main=cols[:3]
def est(g,c):
 a=g.dropna(subset=[c]); w=a.w.to_numpy(); x=a[c].to_numpy(); n=len(a)
 if not n:return (0,0,np.nan,np.nan,np.nan)
 p=np.average(x,weights=w); ne=w.sum()**2/(w@w); z=1.95996398454; den=1+z*z/ne; mid=(p+z*z/(2*ne))/den; h=z*np.sqrt(p*(1-p)/ne+z*z/(4*ne**2))/den
 return n,ne,p,max(0,mid-h),min(1,mid+h)
rows=[]; tests=[]; pairs=[]; rates=[]; cv=[]
for spec,d in [('without_2006',D[D.year!=2006]),('with_2006',D)]:
 for y,g in d.groupby('year'):
  for c in cols:
   for k,h in [('All',g),*g.groupby('cohort')]:
    n,ne,p,lo,hi=est(h,c); rows.append([spec,y,k,c,n,ne,p,lo,hi])
   cells=[(k,*est(h,c)) for k,h in g.groupby('cohort')]; cells=[a for a in cells if a[2]>=10]; n=np.array([a[2] for a in cells]); p=np.array([a[3] for a in cells]); pooled=np.average(p,weights=n); stat=np.sum(n*(p-pooled)**2/(pooled*(1-pooled))); tests.append([spec,y,c,len(cells),stat,chi2.sf(stat,len(cells)-1),np.sqrt(stat/n.sum())])
   for a,b in combinations(cells,2):
    delta=a[3]-b[3]; se=np.sqrt(a[3]*(1-a[3])/a[2]+b[3]*(1-b[3])/b[2]); pv=2*norm.sf(abs(delta)/se) if se else 1; pairs.append([spec,y,c,a[0],b[0],delta,delta-1.96*se,delta+1.96*se,pv])
 # pooled cohort rates: all valid observations, survey weights normalized to mean 1 per wave (already near 1)
 def fit(t,c):
  return {k:est(h,c)[2] for k,h in t.groupby('cohort') if h[c].notna().any()}
 def young(t,c):return est(t[t.birth_year>=1980],c)[2]
 for c in main:
  f=fit(d,c); fallback=young(d,c)
  for k,p in f.items(): rates.append([spec,c,k,p,'observed cohort pooled'])
  for k in ['2000-2009','2010-2019']:rates.append([spec,c,k,fallback,'pooled birth year >=1980 assumption'])
  # forward validation, no model selection using 2017/18; standardize to held-out adult cohort distribution
  for y in [2008,2013]:
   tr=d[d.year<y]; te=d[d.year==y]; f=fit(tr,c); fallback=young(tr,c); pred=te.cohort.map(f).fillna(fallback); valid=te[c].notna(); actual=est(te,c)[2]; pr=np.average(pred[valid],weights=te.loc[valid,'w']); base=est(tr[tr.year==tr.year.max()],c)[2]; cv.append([spec,y,c,actual,pr,base,pr-actual,base-actual])
A=pd.DataFrame(rows,columns='spec year cohort indicator n n_eff p low high'.split()); T=pd.DataFrame(tests,columns='spec year indicator k chi2 p cramers_v'.split()); B=pd.DataFrame(pairs,columns='spec year indicator cohort_a cohort_b difference low high p'.split());
for spec in T.spec.unique():
 ix=T.spec==spec; T.loc[ix,'holm']=multipletests(T.loc[ix,'p'],method='holm')[1]
for _,ix in B.groupby(['spec','year','indicator']).groups.items():B.loc[ix,'holm']=multipletests(B.loc[ix,'p'],method='holm')[1]
R=pd.DataFrame(rates,columns='spec indicator cohort p method'.split()); C=pd.DataFrame(cv,columns='spec year indicator actual predicted baseline error baseline_error'.split());
for name,obj in [('intervals',A),('omnibus',T),('pairwise',B),('rates',R),('internal_validation',C)]:obj.to_csv(P/f'germany_model_{name}.csv',index=False)
print(A[(A.spec=='with_2006')&(A.cohort=='All')&A.indicator.isin(main)].round(4).to_string(index=False));print(T[(T.spec=='with_2006')&T.indicator.isin(main)].round(4).to_string(index=False));print(B[(B.spec=='without_2006')&(B.year==2013)&B.indicator.isin(main)&(B.cohort_a=='1940-1949')&(B.cohort_b=='1980-1989')].round(4).to_string(index=False));print(R.round(4).to_string(index=False));print(C.round(4).to_string(index=False));print(C.groupby('spec')[['error','baseline_error']].agg(lambda s:abs(s).mean()))
