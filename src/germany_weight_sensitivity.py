import pandas as pd,numpy as np,zipfile
from pathlib import Path
P=Path.cwd(); d=pd.read_csv(P/'germany_train_1997_2013.csv'); m=d.year==1997
z=zipfile.ZipFile(next(P.glob('F00017490*'))); r=pd.read_csv(z.open(z.namelist()[0]),encoding='latin1',sep=None,engine='python');r=r[(r.V215>=18)&(r.V214>0)]
assert np.array_equal(r.V214,d.loc[m,'birth_year']) and np.array_equal(r.V215,d.loc[m,'age'])
d.loc[d.year==2006,'believing']=d.loc[d.year==2006,'F063'].ge(3).where(d.loc[d.year==2006,'F063'].notna()).astype(float)
d['base']=d.weight;d.loc[m,'base']=np.where(r.C_COW_ALPHA.eq(901),.378,1.614)
q=d[d.year==2013].groupby('cohort').base.sum();q=q/q.sum()
rows=[]; cells=[]; cv=[]
for name in ['base','original','unweighted','east15','east22','trim99']:
 d['w']=d.base
 if name=='original':d['w']=d.weight
 if name=='unweighted':d['w']=1.
 if name.startswith('east'):
  p=int(name[4:])/100; e=r.C_COW_ALPHA.eq(901).to_numpy();d.loc[m,'w']=np.where(e,p/e.mean(),(1-p)/(1-e.mean()))
 if name=='trim99':d['w']=d.groupby('year').base.transform(lambda s:s.clip(upper=s.quantile(.99)));d['w']*=d.groupby('year').base.transform('sum')/d.groupby('year').w.transform('sum')
 def est(g,c):
  g=g.dropna(subset=[c]);w=g.w.to_numpy();p=np.average(g[c],weights=w);ne=w.sum()**2/(w@w);z=1.96;den=1+z*z/ne;mid=(p+z*z/(2*ne))/den;h=z*np.sqrt(p*(1-p)/ne+z*z/(4*ne**2))/den;return p,ne,mid-h,mid+h
 for c in ['believing','belonging','practice']:
  v={k:est(g,c) for k,g in d.groupby('cohort')};p=sum(q[k]*v[k][0] for k in q.index);se=np.sqrt(sum(q[k]**2*v[k][0]*(1-v[k][0])/v[k][1] for k in q.index));rows.append([name,c,p,p-1.96*se,p+1.96*se]);
  for k,a in v.items():cells.append([name,c,k,*a])
  for y in [2008,2013]:
   tr=d[d.year<y];te=d[(d.year==y)&d[c].notna()];f={k:est(g,c)[0] for k,g in tr.groupby('cohort')};fallback=est(tr[tr.birth_year>=1980],c)[0];pred=np.average(te.cohort.map(f).fillna(fallback),weights=te.base);actual=np.average(te[c],weights=te.base);cv.append([name,y,c,pred,actual,abs(pred-actual)])
a=pd.DataFrame(rows,columns=['weight','indicator','p','low','high']);a.to_csv(P/'germany_weight_sensitivity.csv',index=False);pd.DataFrame(cells,columns=['weight','indicator','cohort','p','n_eff','low','high']).to_csv(P/'germany_weight_cohort_intervals.csv',index=False);b=pd.DataFrame(cv,columns=['weight','year','indicator','predicted','actual','absolute_error']);b.to_csv(P/'germany_weight_validation.csv',index=False);print(a.round(4).to_string(index=False));print(b.groupby('weight').absolute_error.mean());print(pd.DataFrame(cells,columns=['weight','indicator','cohort','p','n_eff','low','high']).query('weight=="base"').round(3).to_string(index=False))
