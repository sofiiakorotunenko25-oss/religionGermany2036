from pathlib import Path
import pandas as pd,numpy as np,zipfile,csv,re
from scipy.stats import chi2
P=Path.cwd()
D=pd.read_csv(P/'germany_train_1997_2013.csv'); m=D.year==1997
z=zipfile.ZipFile(next(P.glob('F00017490*')));r=pd.read_csv(z.open(z.namelist()[0]),encoding='latin1',sep=None,engine='python');r=r[(r.V215>=18)&(r.V214>0)]
assert np.array_equal(r.V214,D.loc[m,'birth_year']) and np.array_equal(r.V215,D.loc[m,'age'])
D['w']=D.weight;D.loc[m,'w']=np.where(r.C_COW_ALPHA.eq(901),.378,1.614);D.loc[D.year==2006,'believing']=D.loc[D.year==2006,'F063'].ge(3).where(D.loc[D.year==2006,'F063'].notna()).astype(float)
cols=['believing','belonging','practice']; R=pd.read_csv(P/'germany_model_rates.csv'); C=['Before 1940']+[f'{y}-{y+9}' for y in range(1940,2020,10)]
def cohort(y):return 'Before 1940' if y<1940 else f'{int(y)//10*10}-{int(y)//10*10+9}'
def est(g,c,w='w'):
 g=g.dropna(subset=[c]);a=g[w].to_numpy();return np.average(g[c],weights=a),a.sum()**2/(a@a)
def fit(d,c):return {k:est(g,c)[0] for k,g in d.groupby('cohort') if g[c].notna().any()}
# frozen parameters, verified against training data
for spec,d in [('with_2006',D),('without_2006',D[D.year!=2006])]:
 for c in cols:
  f=fit(d,c); old=R.query('spec==@spec and indicator==@c').set_index('cohort').p
  assert all(abs(old[k]-v)<1e-8 for k,v in f.items())
# official population, both sexes, one year of age, no total row
z=zipfile.ZipFile(P/'12421-0002_de.zip'); rows=list(csv.reader(z.read(z.namelist()[0]).decode('utf-8-sig').splitlines(),delimiter=';')); j=rows[8].index('31.12.2036'); pop=[]
for a in rows:
 if len(a)<=j or not a[0].startswith('BEV-VARIANTE') or a[2]!='Insgesamt':continue
 match=re.match(r'(\d+)',a[3]);
 if not match:continue
 age=int(match[1]);
 if age<18:continue
 pop.append([int(a[0].split('-')[-1]),a[1],age,float(a[j].replace(',','.'))*1000,cohort(2036-age)])
pop=pd.DataFrame(pop,columns=['variant','description','age','population','cohort']);assert pop.groupby('variant').size().eq(83).all();q=pop.groupby(['variant','cohort']).population.sum().unstack().reindex(columns=C); q=q.div(q.sum(axis=1),axis=0);q.to_csv(P/'germany_2036_population_shares.csv')
# proxy and missingness diagnostics
proxy=[]; missing=[]; stability=[]
for k,g in D[D.year!=2006].groupby('cohort'):
 a=g.dropna(subset=['F050','F063']); y=a.F050==1; p=a.F063>=3;w=a.w
 proxy.append([k,len(a),np.average(y==p,weights=w),np.average(p[y],weights=w[y]),np.average(~p[~y],weights=w[~y]),np.average(p.astype(int)-y.astype(int),weights=w)])
for k,g in D.groupby('cohort'):
 for c in cols:
  missing.append([k,c,len(g),g[c].isna().mean(),np.average(g[c].isna(),weights=g.w)])
  a=[est(h,c) for _,h in g.groupby('year') if h[c].notna().any()];p=np.array([x[0] for x in a]);n=np.array([x[1] for x in a]);mean=np.average(p,weights=n);stat=np.sum(n*(p-mean)**2/(mean*(1-mean)));stability.append([k,c,len(a),p.min(),p.max(),chi2.sf(stat,len(a)-1) if len(a)>1 else np.nan])
for name,x,head in [('proxy_cohorts',proxy,'cohort n accuracy sensitivity specificity bias'),('missing_cohorts',missing,'cohort indicator n missing weighted_missing'),('cohort_stability',stability,'cohort indicator waves min max p_approx')]:pd.DataFrame(x,columns=head.split()).to_csv(P/f'germany_{name}.csv',index=False)
# test files extracted from original trend files via supplied SAV decoder (2017-18 filter)
t=[]
for s in ['EVS','WVS']:
 a=pd.read_csv('/tmp/'+s+'_test.csv');a=a[(a.X003>=18)&(a.X002>0)&(a.S017>0)].copy();a['cohort']=a.X002.map(cohort);a['w']=a.S017;a['survey']=s
 for c,raw,valid,rule in [('believing','F050',[0,1],lambda x:x==1),('belonging','F025',range(10),lambda x:x>=1),('practice','F028',range(1,9),lambda x:x<=3)]:a[c]=rule(a[raw]).astype(float).where(a[raw].isin(valid))
 t.append(a)
T=pd.concat(t);back=[]; detail=[]
for name,d in [('EVS',t[0]),('WVS',t[1]),('Combined',T)]:
 d=d.copy();
 if name=='Combined':d['w']=d.w/d.groupby('survey').w.transform('sum') # equal survey contribution
 for c in cols:
  g=d.dropna(subset=[c]);actual,ne=est(g,c)
  for spec in R.spec.unique():
   f=R.query('spec==@spec and indicator==@c').set_index('cohort').p;pred=np.average(g.cohort.map(f),weights=g.w);base=est(D[D.year==2013],c)[0];back.append([name,spec,c,len(g),ne,actual,pred,pred-actual,base,base-actual])
   for k,h in g.groupby('cohort'):
    v,n=est(h,c);detail.append([name,spec,c,k,len(h),n,v,f[k],f[k]-v])
b=pd.DataFrame(back,columns='sample spec indicator n n_eff actual predicted error baseline baseline_error'.split());b.to_csv(P/'germany_backcast.csv',index=False);pd.DataFrame(detail,columns='sample spec indicator cohort n n_eff actual predicted error'.split()).to_csv(P/'germany_backcast_cohorts.csv',index=False)
# source sensitivity standardized to V2 demographic structure; forecast frozen, no test fitting
rng=np.random.default_rng(2036); forecasts=[]; sensitivity=[]
for c in cols:
 f=R.query('spec=="with_2006" and indicator==@c').set_index('cohort').p.reindex(C).to_numpy(); n=np.array([est(g,c)[1] for k in C[:7] for g in [D[D.cohort==k]]]); draws=rng.beta(f[:7]*n+.5,(1-f[:7])*n+.5,size=(20000,7)); young=est(D[D.birth_year>=1980],c)[1]; # derive pooled young draws from existing cohort draws, preserving correlation
 yg=D[(D.birth_year>=1980)&D[c].notna()].groupby('cohort').w.sum().reindex(C[5:7]);yg=yg/yg.sum();new=draws[:,5:7]@yg.to_numpy(); sims=np.column_stack([draws,new,new]);
 for v,w in q.iterrows():
  a=sims@w.to_numpy(); center=f@w.to_numpy(); forecasts.append([v,c,center,*np.quantile(a,[.025,.975])])
 for name,g in [('EVS_only',D[D.survey=='EVS']),('WVS_only',D[D.survey=='WVS']),('without_2006',D[D.year!=2006])]:
  rates=fit(g,c);fallback=est(g[g.birth_year>=1980],c)[0]; x=np.array([rates.get(k,fallback) for k in C]);sensitivity.append([name,c,x@q.loc[2].to_numpy()])
 for shift in [-.05,0,.05]:
  x=f.copy();x[-2:]=np.clip(x[-2:]+shift,0,1);sensitivity.append([f'new_cohort_shift_{shift}',c,x@q.loc[2].to_numpy()])
 for shift in [-.05,.05]:sensitivity.append([f'all_cohort_shift_{shift}',c,np.clip(f+shift,0,1)@q.loc[2].to_numpy()])
f=pd.DataFrame(forecasts,columns='variant indicator estimate low_sampling high_sampling'.split());f.to_csv(P/'germany_2036_forecast.csv',index=False);s=pd.DataFrame(sensitivity,columns='scenario indicator estimate'.split());s.to_csv(P/'germany_2036_sensitivity.csv',index=False)
print('population',pop.variant.nunique(),pop.groupby('variant').population.sum().loc[2],q.loc[2]);print('proxy',pd.DataFrame(proxy).round(3).to_string(index=False));print('missing',pd.DataFrame(missing).round(3).to_string(index=False));print('stability',pd.DataFrame(stability).round(3).to_string(index=False));print('test sizes',T.groupby('survey').size());print(b.round(4).to_string(index=False));print(b.groupby(['sample','spec'])[['error','baseline_error']].agg(lambda x:x.abs().mean()));print('V2',f.query('variant==2'));print('demographic envelope',f.groupby('indicator').estimate.agg(['min','max']));print(s.round(4).to_string(index=False))
